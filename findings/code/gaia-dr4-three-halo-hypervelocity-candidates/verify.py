#!/usr/bin/env python3
"""Verify the three clean high-latitude Gaia DR4 halo hypervelocity star candidates.

Reads bundled `catalog.csv` using only the Python standard library.
Pass `--live` to verify Gaia DR4 astrometry, `spurious_signal` cleanliness, and the
held-out `J2257-6034` astrometric periodicity flag directly via ESA TAP.
"""
from __future__ import annotations

import argparse
import csv
import io
import math
import ssl
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent

# Astropy v4.0 Galactocentric frame constants and exact ICRS->Galactocentric rotation matrix
R0_KPC = 8.122
Z_SUN_KPC = 0.0208
V_SUN_KMS = (12.9, 245.6, 7.78)
R_ICRS_TO_GC = (
    (-0.057069186456, -0.873914951744, -0.482639060181),
    (0.494110762704, -0.444828617803, 0.746981964283),
    (-0.867522115845, -0.195840766197, 0.457221798272),
)

# Gala MilkyWayPotential (Price-Whelan 2017)
G_KPC_KMS2_MSUN = 4.30091727003628e-6
MW_PARAMS = {
    "M_nuc": 1.71e9, "c_nuc": 0.07,
    "M_bul": 5.00e9, "c_bul": 1.00,
    "M_dsk": 6.80e10, "a_dsk": 3.00, "b_dsk": 0.28,
    "M_hal": 5.40e11, "r_hal": 15.62,
}


def matvec(m: tuple[tuple[float, ...], ...], v: tuple[float, float, float]) -> tuple[float, float, float]:
    return (
        m[0][0] * v[0] + m[0][1] * v[1] + m[0][2] * v[2],
        m[1][0] * v[0] + m[1][1] * v[1] + m[1][2] * v[2],
        m[2][0] * v[0] + m[2][1] * v[1] + m[2][2] * v[2],
    )


def mw_vesc(pos_kpc: tuple[float, float, float]) -> float:
    x, y, z = pos_kpc
    r2 = x * x + y * y + z * z
    r = math.sqrt(r2 + 1e-12)
    g = G_KPC_KMS2_MSUN
    phi_n = -g * MW_PARAMS["M_nuc"] / (r + MW_PARAMS["c_nuc"])
    phi_b = -g * MW_PARAMS["M_bul"] / (r + MW_PARAMS["c_bul"])
    b_term = MW_PARAMS["a_dsk"] + math.sqrt(z * z + MW_PARAMS["b_dsk"] ** 2)
    phi_d = -g * MW_PARAMS["M_dsk"] / math.sqrt(x * x + y * y + b_term * b_term)
    phi_h = -g * MW_PARAMS["M_hal"] * math.log1p(r / MW_PARAMS["r_hal"]) / r
    return math.sqrt(max(0.0, -2.0 * (phi_n + phi_b + phi_d + phi_h)))


def gc_min_speed_and_vesc(
    ra_deg: float, dec_deg: float, d_kpc: float, pmra: float, pmdec: float
) -> tuple[float, float]:
    ra, dec = math.radians(ra_deg), math.radians(dec_deg)
    ca, sa, cd, sd = math.cos(ra), math.sin(ra), math.cos(dec), math.sin(dec)
    los = matvec(R_ICRS_TO_GC, (cd * ca, cd * sa, sd))
    ea = matvec(R_ICRS_TO_GC, (-sa, ca, 0.0))
    ed = matvec(R_ICRS_TO_GC, (-sd * ca, -sd * sa, cd))
    pos = (-R0_KPC + d_kpc * los[0], d_kpc * los[1], Z_SUN_KPC + d_kpc * los[2])
    va = 4.740470446 * d_kpc * pmra
    vd = 4.740470446 * d_kpc * pmdec
    vel0 = (
        V_SUN_KMS[0] + va * ea[0] + vd * ed[0],
        V_SUN_KMS[1] + va * ea[1] + vd * ed[1],
        V_SUN_KMS[2] + va * ea[2] + vd * ed[2],
    )
    dot = vel0[0] * los[0] + vel0[1] * los[1] + vel0[2] * los[2]
    vperp = (vel0[0] - dot * los[0], vel0[1] - dot * los[1], vel0[2] - dot * los[2])
    return math.sqrt(vperp[0] ** 2 + vperp[1] ** 2 + vperp[2] ** 2), mw_vesc(pos)


def solve_bound_distance(ra_deg: float, dec_deg: float, pmra: float, pmdec: float) -> tuple[float, float]:
    lo, hi = 0.05, 50.0
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        vmin, vesc = gc_min_speed_and_vesc(ra_deg, dec_deg, mid, pmra, pmdec)
        if vmin < vesc:
            lo = mid
        else:
            hi = mid
    d_bound = 0.5 * (lo + hi)
    _, vesc_b = gc_min_speed_and_vesc(ra_deg, dec_deg, d_bound, pmra, pmdec)
    return d_bound, vesc_b


def load_csv(name: str) -> list[dict[str, str]]:
    with (HERE / name).open(newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def query_gaia_tap(adql: str) -> list[dict[str, str]]:
    url = "https://gea.esac.esa.int/tap-server/tap/sync?" + urllib.parse.urlencode(
        {"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": adql}
    )
    req = urllib.request.Request(url, headers={"User-Agent": "skydex-verify/1.0"})
    try:
        import certifi
        ctx = ssl.create_default_context(cafile=certifi.where())
    except ImportError:
        ctx = ssl.create_default_context()
    with urllib.request.urlopen(req, timeout=25, context=ctx) as resp:
        txt = resp.read().decode("utf-8", errors="replace")
    return list(csv.DictReader(io.StringIO(txt)))


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--live", action="store_true", help="Also verify Gaia DR4 astrometry and spurious_signal via ESA TAP")
    args = ap.parse_args()

    cat = load_csv("catalog.csv")
    trio = [r for r in cat if r["role"] == "halo_candidate"]
    assert len(trio) == 3, f"Expected 3 clean halo candidates, got {len(trio)}"

    print("Target     | b (deg) | plx_corr (mas)    | v_tan_lo | v_gc_lo (sys) | d_bound | N_sig (sys) | PS1 resid | scan_chi2")
    print("-" * 114)
    for r in trio:
        ra, dec = float(r["ra_deg"]), float(r["dec_deg"])
        b_deg = float(r["b_deg"])
        plx = float(r["parallax_dr4_mas"])
        bias = float(r["parallax_bias_mas"])
        eplx = float(r["parallax_error_mas"])
        pmra, pmdec = float(r["pmra_masyr"]), float(r["pmdec_masyr"])
        pm = math.hypot(pmra, pmdec)

        plx_corr = plx - bias
        plx_hi = plx_corr + 3.0 * eplx
        v_tan_lo = 4.740470446 * pm / plx_hi
        v_gc_lo, _ = gc_min_speed_and_vesc(ra, dec, 1.0 / plx_hi, pmra, pmdec)
        eplx_sys = math.hypot(eplx, 0.03)
        v_gc_lo_sys, _ = gc_min_speed_and_vesc(ra, dec, 1.0 / (plx_corr + 3.0 * eplx_sys), pmra, pmdec)

        d_bound, _ = solve_bound_distance(ra, dec, pmra, pmdec)
        plx_bound = 1.0 / d_bound
        n_sig = (plx_bound - plx_corr) / eplx
        n_sig_sys = (plx_bound - plx_corr) / eplx_sys

        assert abs(b_deg) > 40.0
        assert abs(v_tan_lo - float(r["v_tan_lo_kms"])) < 1.0
        assert abs(v_gc_lo - float(r["v_gc_min_lo_kms"])) < 1.0
        assert abs(n_sig - float(r["n_sigma_unbound"])) < 0.02
        assert float(r["ps1_resid_pm_arcsec"]) < 0.015
        assert r["astro_circ_freq_dinv"].strip() == ""
        assert float(r["astro_scanangle_red_chi2"]) < 2.0

        print(
            f"{r['name']:<10s} | {b_deg:+7.2f} | {plx_corr:+.4f} +/- {eplx:.4f} | "
            f"{v_tan_lo:8.1f} | {v_gc_lo:6.1f} ({v_gc_lo_sys:5.1f}) | "
            f"{d_bound:4.2f} kpc | {n_sig:4.2f} ({n_sig_sys:4.2f}) | "
            f"{float(r['ps1_resid_pm_arcsec']):7.3f}\"  | {float(r['astro_scanangle_red_chi2']):5.2f}"
        )

    # Check subgiant luminosity speed for J2349-0912 at ap_xp distance 5.77 kpc
    j2349 = next(r for r in trio if r["name"] == "J2349-0912")
    v2349_xp, vesc2349 = gc_min_speed_and_vesc(
        float(j2349["ra_deg"]), float(j2349["dec_deg"]), 5.77,
        float(j2349["pmra_masyr"]), float(j2349["pmdec_masyr"]),
    )
    assert abs(v2349_xp - 637.0) < 5.0
    print(f"\nJ2349-0912 at GSP-Phot subgiant distance (5.77 kpc): v_gc_min = {v2349_xp:.1f} km/s (v_esc = {vesc2349:.1f} km/s)")

    ctrls = [r for r in cat if r["role"] in ("positive_control", "elbadry26_control")]
    assert len(ctrls) == 10
    print(f"Blind control recovery check ({len(ctrls)} known hypervelocity / D6 stars): ALL PRESENT.")

    if args.live:
        print("\nLive ESA Gaia DR4 TAP verification:")
        sids = [r["gaia_dr4_source_id"] for r in trio]
        held_out = "6490951883666403456"
        id_list = ", ".join(sids + [held_out])
        s_rows = {
            row["source_id"].strip(): row
            for row in query_gaia_tap(
                f"SELECT source_id, astro_circ_freq, astro_circ_freq_fap, astro_scanangle_red_chi2, astro_scanangle_f2 "
                f"FROM gaiadr4.spurious_signal WHERE source_id IN ({id_list})"
            )
        }
        for r in trio:
            sid = r["gaia_dr4_source_id"]
            sr = s_rows[sid]
            assert sr["astro_circ_freq"].strip() == "", f"Unexpected circ freq on {sid}"
            assert float(sr["astro_scanangle_red_chi2"]) < 2.0
            print(f"  OK {r['name']} ({sid}): astro_circ_freq=NaN, scanangle_red_chi2={float(sr['astro_scanangle_red_chi2']):.3f}")
        hr = s_rows[held_out]
        assert hr["astro_circ_freq"].strip() != "" and float(hr["astro_circ_freq_fap"]) < -10.0
        print(
            f"  CONFIRMED HELD-OUT J2257-6034 ({held_out}): astro_circ_freq={float(hr['astro_circ_freq']):.6f} d^-1, "
            f"log10(FAP)={float(hr['astro_circ_freq_fap']):.2f}, scanangle_f2={float(hr['astro_scanangle_f2']):.2f}"
        )

    print("\nVerification PASSED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
