#!/usr/bin/env python3
"""Verify the late-2017 mid-infrared shut-off and 0.61" photocenter jump of J050930.66-205436.2.

Reads the bundled archival photometry table (`photometry.csv`) by default.
Pass `--live` to additionally query ESA Gaia DR4 TAP for both binary components.
"""
from __future__ import annotations

import argparse
import csv
import math
import statistics
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
COMP_A = (77.37774440330162, -20.91005928942807)
COMP_B = (77.37798058256419, -20.910228656410453)


def sep_arcsec(ra1: float, dec1: float, ra2: float, dec2: float) -> float:
    cosd = math.cos(math.radians(0.5 * (dec1 + dec2)))
    return math.hypot((ra1 - ra2) * cosd, dec1 - dec2) * 3600.0


def load_rows() -> list[dict[str, str]]:
    with (HERE / "photometry.csv").open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def query_gaia_dr4() -> str:
    adql = (
        "SELECT source_id, ra, dec, parallax, parallax_error, pmra, pmdec, "
        "phot_g_mean_mag, bp_rp, ruwe, phot_g_n_obs "
        "FROM gaiadr4.gaia_source "
        "WHERE source_id IN (2962800420831260288, 2962800420833120768)"
    )
    url = "https://gea.esac.esa.int/tap-server/tap/sync?" + urllib.parse.urlencode(
        {"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": adql}
    )
    with urllib.request.urlopen(url, timeout=20) as resp:
        return resp.read().decode("utf-8").strip()


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--live", action="store_true", help="Also query ESA Gaia DR4 TAP live")
    args = ap.parse_args()

    rows = load_rows()
    nw_w1 = [r for r in rows if r["survey"] == "NEOWISE" and r["band"] == "W1"]
    pre = [r for r in nw_w1 if float(r["year"]) < 2017.9]
    post = [r for r in nw_w1 if float(r["year"]) >= 2017.9]

    pre_w1 = statistics.median(float(r["mag"]) for r in pre)
    post_w1 = statistics.median(float(r["mag"]) for r in post)
    delta_w1 = post_w1 - pre_w1
    flux_retained = 10.0 ** (-0.4 * delta_w1)

    pre_ra = statistics.median(float(r["ra_deg"]) for r in pre)
    pre_dec = statistics.median(float(r["dec_deg"]) for r in pre)
    post_ra = statistics.median(float(r["ra_deg"]) for r in post)
    post_dec = statistics.median(float(r["dec_deg"]) for r in post)

    pre_dA = sep_arcsec(pre_ra, pre_dec, *COMP_A)
    pre_dB = sep_arcsec(pre_ra, pre_dec, *COMP_B)
    post_dA = sep_arcsec(post_ra, post_dec, *COMP_A)
    post_dB = sep_arcsec(post_ra, post_dec, *COMP_B)
    jump_ab = sep_arcsec(pre_ra, pre_dec, post_ra, post_dec)

    ztf_r = [float(r["mag"]) for r in rows if r["survey"] == "ZTF_compB" and r["band"] == "zr"]
    ztf_g = [float(r["mag"]) for r in rows if r["survey"] == "ZTF_compB" and r["band"] == "zg"]

    pair_sep = sep_arcsec(*COMP_A, *COMP_B)
    print("Target: J050930.66-205436.2 (Gaia DR4 2962800420831260288 + 2962800420833120768)")
    print(f"Binary separation (A to B): {pair_sep:.3f} arcsec")
    print(f"NEOWISE W1 visits: {len(pre)} pre-2017.9, {len(post)} post-2017.9 ({sum(int(r['n_frames']) for r in nw_w1)} clean frames)")
    print(f"Pre-2018 median W1:  {pre_w1:.3f} mag  (centroid {pre_dA:.3f}\" from A, {pre_dB:.3f}\" from B)")
    print(f"Post-2018 median W1: {post_w1:.3f} mag  (centroid {post_dA:.3f}\" from A, {post_dB:.3f}\" from B)")
    print(f"Step drop Delta W1:  +{delta_w1:.3f} mag (retained blended W1 flux: {100*flux_retained:.1f}%)")
    print(f"Photocenter jump:    {jump_ab:.3f} arcsec toward Component B")
    print(f"ZTF Component B (2018-2025): n_r={len(ztf_r)} (med {statistics.median(ztf_r):.3f}, std {statistics.stdev(ztf_r):.3f}), n_g={len(ztf_g)} (med {statistics.median(ztf_g):.3f})")

    assert delta_w1 > 1.0, "Expected >1.0 mag permanent W1 drop"
    assert jump_ab > 0.50 and post_dB < 0.30, "Expected centroid jump onto Component B"

    if args.live:
        print("\nLive ESA Gaia DR4 TAP check:")
        print(query_gaia_dr4())
    print("Verification PASSED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
