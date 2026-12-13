#!/usr/bin/env python3
"""Verify Gaia DR4 5329230094152932864 (J0839-4758) kinematics, dust exclusion, and controls.

Reads bundled `catalog.csv` and `sightline_dust.csv` using only the Python standard library.
Pass `--live` to confirm Gaia DR4 astrometry and `spurious_signal` diagnostics via ESA TAP.
"""
from __future__ import annotations

import argparse
import csv
import io
import math
import ssl
import statistics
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
    """Bisect for exact distance (kpc) where v_gc_min(d) == v_esc(d)."""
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
    ap.add_argument("--live", action="store_true", help="Also verify Gaia DR4 source and spurious_signal via ESA TAP")
    args = ap.parse_args()

    cat = load_csv("catalog.csv")
    dust = load_csv("sightline_dust.csv")
    assert len(dust) == 904, f"Expected 904 sightline dust calibration stars, got {len(dust)}"

    lead = next(r for r in cat if r["gaia_dr4_source_id"] == "5329230094152932864")
    ra, dec = float(lead["ra_deg"]), float(lead["dec_deg"])
    plx = float(lead["parallax_dr4_mas"])
    bias = float(lead["parallax_bias_mas"])
    eplx = float(lead["parallax_error_mas"])
    pmra, pmdec = float(lead["pmra_masyr"]), float(lead["pmdec_masyr"])
    pm = math.hypot(pmra, pmdec)
    gmag = float(lead["phot_g_mean_mag"])

    plx_corr = plx - bias
    plx_hi = plx_corr + 3.0 * eplx
    d_lo = 1.0 / plx_hi
    v_tan_lo = 4.740470446 * pm / plx_hi
    v_gc_lo, v_esc_lo = gc_min_speed_and_vesc(ra, dec, d_lo, pmra, pmdec)

    eplx_sys = math.hypot(eplx, 0.03)
    d_lo_sys = 1.0 / (plx_corr + 3.0 * eplx_sys)
    v_gc_lo_sys, _ = gc_min_speed_and_vesc(ra, dec, d_lo_sys, pmra, pmdec)

    d_bound, vesc_b = solve_bound_distance(ra, dec, pmra, pmdec)
    plx_bound = 1.0 / d_bound
    n_sig = (plx_bound - plx_corr) / eplx
    n_sig_sys = (plx_bound - plx_corr) / eplx_sys
    p_tail = 0.5 * math.erfc(n_sig / math.sqrt(2.0))
    exp_fp = p_tail * 2.0e5

    assert abs(pm - 189.88) < 0.05
    assert abs(v_tan_lo - 927.9) < 1.0
    assert abs(v_gc_lo - 932.1) < 1.0
    assert abs(v_gc_lo_sys - 927.4) < 1.0
    assert abs(n_sig - 5.40) < 0.02
    assert abs(n_sig_sys - 5.37) < 0.02
    assert exp_fp < 0.007

    print("Gaia DR4 5329230094152932864 (J0839-4758) kinematic audit:")
    print(f"  plx_corr      = {plx_corr:+.4f} +/- {eplx:.4f} mas  (raw {plx:+.4f}, bias {bias:+.4f})")
    print(f"  pm            = {pm:.2f} mas/yr  (pmra={pmra:.2f}, pmdec={pmdec:.2f})")
    print(f"  3-sigma floor = d_lo={d_lo:.3f} kpc -> v_tan_lo={v_tan_lo:.1f} km/s, v_gc_min_lo={v_gc_lo:.1f} km/s (sys {v_gc_lo_sys:.1f} km/s)")
    print(f"  Bound limit   = d_bound={d_bound:.3f} kpc (plx_bound={plx_bound:.4f} mas, v_esc={vesc_b:.1f} km/s)")
    print(f"  Significance  = {n_sig:.2f} sigma ({n_sig_sys:.2f} sigma with 0.03 mas floor), p={p_tail:.2e}, expected FP/2e5={exp_fp:.4f}")

    # Empirical 3D sightline dust check and white-dwarf cooling-track rejection
    print("\nEmpirical 904-star 10-arcmin sightline dust profile:")
    for lo, hi in ((0.2, 0.5), (0.5, 0.8), (0.8, 1.2), (1.2, 1.8), (1.8, 2.5), (2.5, 4.0)):
        sub = [r for r in dust if lo <= (1.0 / float(r["parallax"])) < hi]
        med_ag = statistics.median(float(r["ag"]) for r in sub)
        med_ebr = statistics.median(float(r["ebpminrp"]) for r in sub)
        print(f"  d = {lo:.1f}-{hi:.1f} kpc (N={len(sub):3d}): median A_G = {med_ag:.2f} mag, E(BP-RP) = {med_ebr:.2f} mag")

    # Cool WD exclusion: 0.6 Msun (M_G = 13.5) and low-mass 0.3 Msun (M_G = 12.5)
    ag_near = statistics.median(float(r["ag"]) for r in dust if 0.2 <= (1.0 / float(r["parallax"])) < 0.5)
    d_wd06_0 = 10.0 ** ((gmag - 13.5 + 5.0) / 5.0) / 1000.0
    d_wd06_dust = 10.0 ** ((gmag - ag_near - 13.5 + 5.0) / 5.0) / 1000.0
    d_wd03_dust = 10.0 ** ((gmag - ag_near - 12.5 + 5.0) / 5.0) / 1000.0
    sig_wd06_0 = ((1.0 / d_wd06_0) - plx_corr) / eplx
    sig_wd06_dust = ((1.0 / d_wd06_dust) - plx_corr) / eplx
    sig_wd03_dust = ((1.0 / d_wd03_dust) - plx_corr) / eplx
    assert sig_wd06_0 > 16.0 and sig_wd06_dust > 20.0 and sig_wd03_dust > 13.0
    print(f"\nNormal cool WD rejection (foreground 0.2-0.5 kpc median A_G = {ag_near:.2f} mag):")
    print(f"  0.6 Msun WD (M_G=13.5, A_G=0.00): d={d_wd06_0*1000:.0f} pc, plx={1/d_wd06_0:.2f} mas -> ruled out at {sig_wd06_0:.1f} sigma")
    print(f"  0.6 Msun WD (M_G=13.5, A_G={ag_near:.2f}): d={d_wd06_dust*1000:.0f} pc, plx={1/d_wd06_dust:.2f} mas -> ruled out at {sig_wd06_dust:.1f} sigma")
    print(f"  0.3 Msun WD (M_G=12.5, A_G={ag_near:.2f}): d={d_wd03_dust*1000:.0f} pc, plx={1/d_wd03_dust:.2f} mas -> ruled out at {sig_wd03_dust:.1f} sigma")

    # Control recovery check
    ctrls = [r for r in cat if r["role"] in ("positive_control", "elbadry26_control")]
    assert len(ctrls) == 10, f"Expected 10 recovered controls (7 classic + 3 El-Badry+26), got {len(ctrls)}"
    print(f"\nRecovered control benchmark check ({len(ctrls)} known hypervelocity / D6 stars): ALL PRESENT.")

    if args.live:
        print("\nLive ESA Gaia DR4 TAP verification:")
        sid = "5329230094152932864"
        g_rows = query_gaia_tap(
            f"SELECT source_id, parallax, parallax_error, tentative_parallax_bias, pm, ruwe, blended, phot_g_mean_mag, bp_rp "
            f"FROM gaiadr4.gaia_source WHERE source_id = {sid}"
        )
        assert len(g_rows) == 1, "Target missing from gaiadr4.gaia_source"
        gr = g_rows[0]
        assert abs(float(gr["parallax"]) - plx) < 1e-3
        assert abs(float(gr["pm"]) - pm) < 0.05
        assert float(gr["ruwe"]) < 1.05 and int(gr["blended"]) == 0
        s_rows = query_gaia_tap(
            f"SELECT source_id, astro_circ_freq, astro_scanangle_red_chi2, astro_scanangle_f2, phot_g_scanangle_red_chi2 "
            f"FROM gaiadr4.spurious_signal WHERE source_id = {sid}"
        )
        assert len(s_rows) == 1
        sr = s_rows[0]
        assert sr["astro_circ_freq"].strip() == "", f"Unexpected astro_circ_freq: {sr['astro_circ_freq']}"
        assert float(sr["astro_scanangle_red_chi2"]) < 1.1
        print(
            f"  OK Gaia DR4 {sid}: plx={float(gr['parallax']):+.4f}+/-{float(gr['parallax_error']):.4f} mas, "
            f"pm={float(gr['pm']):.2f} mas/yr, ruwe={float(gr['ruwe']):.3f}, "
            f"astro_circ_freq=NaN, scanangle_red_chi2={float(sr['astro_scanangle_red_chi2']):.3f}"
        )

    print("\nVerification PASSED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
