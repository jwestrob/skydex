#!/usr/bin/env python3
"""Verify the three eccentric underluminous Gaia DR4 binaries and the 243-star WD desert.

Reads bundled `catalog.csv` and `wd_primaries_background.csv` by default. Pass `--live`
to check Gaia DR4 orbital and mass tables via ESA TAP.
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


def load_csv(name: str) -> list[dict[str, str]]:
    with (HERE / name).open(newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def query_gaia_dr4(source_ids: list[str]) -> dict[str, dict[str, str]]:
    id_list = ", ".join(source_ids)
    adql = (
        "SELECT source_id, m1, m2, fluxratio, combination_method "
        f"FROM gaiadr4.nss_masses WHERE source_id IN ({id_list})"
    )
    url = "https://gea.esac.esa.int/tap-server/tap/sync?" + urllib.parse.urlencode(
        {"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": adql}
    )
    req = urllib.request.Request(url, headers={"User-Agent": "skydex-verify/1.0"})
    ctx = ssl.create_default_context()
    with urllib.request.urlopen(req, timeout=25, context=ctx) as resp:
        txt = resp.read().decode("utf-8", errors="replace")
    return {row["source_id"].strip(): row for row in csv.DictReader(io.StringIO(txt))}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--live", action="store_true", help="Also verify companion masses and flux ratios via ESA Gaia DR4 TAP")
    args = ap.parse_args()

    trio = load_csv("catalog.csv")
    wds = load_csv("wd_primaries_background.csv")
    assert len(trio) == 3, f"Expected 3 binaries, got {len(trio)}"
    assert len(wds) == 243, f"Expected 243 WD primaries, got {len(wds)}"

    # Check the post-common-envelope circularization desert (P < 150 d, e - 3*sigma > 0.15)
    desert_hits = [
        w for w in wds
        if float(w["period_d"]) < 150.0
        and w["eccentricity_err"] != ""
        and (float(w["eccentricity"]) - 3.0 * float(w["eccentricity_err"])) > 0.15
    ]
    assert len(desert_hits) == 0, f"Unexpected WD primary desert breach: {len(desert_hits)}"
    print(f"White-dwarf circularization desert check: {len(desert_hits)} of {len(wds)} primaries inside P < 150 d, e - 3*sigma > 0.15.")

    print("\nTarget          | Period (d) | e (astro/SB1) | m1 / m2 (Msun) | Flux ratio | Faintness vs 1 MS")
    print("-" * 96)
    for r in trio:
        p_a, p_s = float(r["period_astro_d"]), float(r["period_sb1_d"])
        e_a, e_s = float(r["ecc_astro"]), float(r["ecc_sb1"])
        fr = float(r["fluxratio_g"])
        assert abs(p_a - p_s) / p_a < 0.005, f"Period mismatch on {r['name']}"
        assert fr < 0.025, f"Companion not underluminous on {r['name']}"
        print(
            f"{r['name']:<15s} | {p_a:10.4f} | {e_a:5.3f} / {e_s:5.3f} | "
            f"{float(r['m1_msun']):.3f} / {float(r['m2_msun']):.3f}  | {fr:10.4f} | {float(r['faintness_factor_vs_single_ms']):5.0f}x"
        )

    # Verify HD 132375 B dynamical checks (mass function, Mardling-Aarseth stability, GR precession)
    hd = next(r for r in trio if r["name"] == "HD 132375 B")
    P_sec = float(hd["period_sb1_d"]) * 86400.0
    K1_ms = float(hd["k1_kms"]) * 1000.0
    e_sb1 = float(hd["ecc_sb1"])
    G = 6.6743e-11
    M_sun = 1.98847e30
    f_m = (P_sec * (K1_ms ** 3) / (2.0 * math.pi * G)) * ((1.0 - e_sb1 ** 2) ** 1.5) / M_sun
    m1, m2 = float(hd["m1_msun"]), float(hd["m2_msun"])
    a_m = (G * (m1 + m2) * M_sun * (P_sec / (2.0 * math.pi)) ** 2) ** (1.0 / 3.0)
    a_rsun = a_m / 6.957e8
    # Mardling-Aarseth stability limit for coplanar M+M inner binary
    q_out = m1 / m2
    crit_ratio = 2.8 * ((1.0 + q_out) * (1.0 + e_sb1) / math.sqrt(1.0 - e_sb1)) ** 0.4
    a_in_max_rsun = a_rsun / crit_ratio
    p_in_max_d = math.sqrt((a_in_max_rsun * 6.957e8) ** 3 * 4.0 * math.pi ** 2 / (G * m2 * M_sun)) / 86400.0
    # GR apsidal precession timescale
    c = 2.99792458e8
    domega_gr = 6.0 * math.pi * G * (m1 + m2) * M_sun / (c ** 2 * a_m * (1.0 - e_sb1 ** 2))
    t_gr_kyr = (2.0 * math.pi / domega_gr) * float(hd["period_sb1_d"]) / 365.25 / 1000.0

    assert 0.095 < f_m < 0.105, f"Unexpected mass function: {f_m}"
    assert 0.60 < p_in_max_d < 0.72, f"Unexpected inner period limit: {p_in_max_d}"
    assert 17.0 < t_gr_kyr < 21.0, f"Unexpected GR precession timescale: {t_gr_kyr}"
    print(f"\nHD 132375 B checks: f(M) = {f_m:.4f} Msun, a = {a_rsun:.2f} Rsun, P_in < {p_in_max_d:.2f} d, t_GR = {t_gr_kyr:.1f} kyr.")

    if args.live:
        print("\nLive ESA Gaia DR4 TAP verification:")
        live = query_gaia_dr4([r["gaia_dr4_source_id"] for r in trio])
        for r in trio:
            sid = r["gaia_dr4_source_id"]
            assert sid in live, f"Missing {sid} in Gaia DR4 nss_masses"
            lr = live[sid]
            assert abs(float(lr["m2"]) - float(r["m2_msun"])) < 0.01
            assert abs(float(lr["fluxratio"]) - float(r["fluxratio_g"])) < 0.002
            print(f"  OK {r['name']:<15s} ({sid}): m2={float(lr['m2']):.3f} Msun, fluxratio={float(lr['fluxratio']):.4f}")

    print("Verification PASSED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
