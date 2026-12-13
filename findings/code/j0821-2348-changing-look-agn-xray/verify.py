#!/usr/bin/env python3
"""Verify the 12x optical turn-on and 14-year mid-IR rise of active galaxy J082124.39+234800.7.

Reads the bundled archival photometry table (`photometry.csv`) by default.
Pass `--live` to additionally query ESA Gaia DR4 TAP.
"""
from __future__ import annotations

import argparse
import csv
import statistics
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load_rows() -> list[dict[str, str]]:
    with (HERE / "photometry.csv").open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def query_gaia_dr4() -> str:
    adql = (
        "SELECT s.source_id, s.parallax, s.parallax_error, s.pm, s.ruwe, "
        "v.min_mag_g_fov, v.max_mag_g_fov, v.range_mag_g_fov, v.abbe_mag_g_fov "
        "FROM gaiadr4.gaia_source s JOIN gaiadr4.vari_summary v ON s.source_id = v.source_id "
        "WHERE s.source_id = 678958600634951424"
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
    ps1_r = [float(r["mag"]) for r in rows if r["survey"] == "PS1" and r["band"] == "ps1_r"]
    ps1_g = [float(r["mag"]) for r in rows if r["survey"] == "PS1" and r["band"] == "ps1_g"]
    ztf_r = [float(r["mag"]) for r in rows if r["survey"] == "ZTF" and r["band"] == "zr"]
    ztf_g = [float(r["mag"]) for r in rows if r["survey"] == "ZTF" and r["band"] == "zg"]
    w1_all = sorted((float(r["year"]), float(r["mag"])) for r in rows if r["band"] == "W1")
    w2_all = sorted((float(r["year"]), float(r["mag"])) for r in rows if r["band"] == "W2")

    delta_r = statistics.median(ztf_r) - statistics.median(ps1_r)
    delta_g = statistics.median(ztf_g) - statistics.median(ps1_g)
    flux_gain = 10.0 ** (-0.4 * delta_r)
    delta_w1 = w1_all[-1][1] - w1_all[0][1]
    delta_w2 = w2_all[-1][1] - w2_all[0][1]

    print("Target: J082124.39+234800.7 (Gaia DR4 678958600634951424)")
    print(f"Quiescent PS1 (2010-2014): r={statistics.median(ps1_r):.3f} (n={len(ps1_r)}), g={statistics.median(ps1_g):.3f} (n={len(ps1_g)})")
    print(f"Active ZTF (2018-2025):    r={statistics.median(ztf_r):.3f} (n={len(ztf_r)}), g={statistics.median(ztf_g):.3f} (n={len(ztf_g)})")
    print(f"Optical turn-on:           Delta r={delta_r:+.2f} mag ({flux_gain:.1f}x flux), Delta g={delta_g:+.2f} mag")
    print(f"14-year mid-IR rise:       W1 {w1_all[0][1]:.3f} -> {w1_all[-1][1]:.3f} ({delta_w1:+.2f} mag), W2 {w2_all[0][1]:.3f} -> {w2_all[-1][1]:.3f} ({delta_w2:+.2f} mag)")
    print(f"Dust-clearing prediction for {abs(delta_r):.2f}-mag optical rise: Delta W1 ~ {-0.06*abs(delta_r):+.2f} mag (observed is {abs(delta_w1/(0.06*delta_r)):.1f}x larger)")

    assert delta_r < -2.5 and flux_gain > 10.0, "Expected >10x optical flux turn-on"
    assert delta_w1 < -1.0, "Expected >1.0 mag 14-year mid-IR brightening"

    if args.live:
        print("\nLive ESA Gaia DR4 TAP check:")
        print(query_gaia_dr4())
    print("Verification PASSED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
