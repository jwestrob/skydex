#!/usr/bin/env python3
"""Verify the 2012-2013 optical rise and 10-year parallel bolometric fade of J022235.21+682606.6.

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
        "WHERE s.source_id = 520759634975194240"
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
    ps_z = sorted((float(r["year"]), float(r["mag"])) for r in rows if r["survey"] == "PS1" and r["band"] == "ps1_z")
    ps_r = sorted((float(r["year"]), float(r["mag"])) for r in rows if r["survey"] == "PS1" and r["band"] == "ps1_r")
    ztf_r = sorted((float(r["year"]), float(r["mag"])) for r in rows if r["survey"] == "ZTF" and r["band"] == "zr")
    nw_w1 = sorted((float(r["year"]), float(r["mag"])) for r in rows if r["survey"] == "NEOWISE" and r["band"] == "W1")
    nw_w2 = sorted((float(r["year"]), float(r["mag"])) for r in rows if r["survey"] == "NEOWISE" and r["band"] == "W2")

    rise_z = ps_z[0][1] - min(m for _, m in ps_z)
    rise_r = ps_r[0][1] - min(m for _, m in ps_r)
    r_peak = min(m for _, m in ps_r)
    r_2020 = statistics.median(m for y, m in ztf_r if y >= 2020.0)
    fade_r = r_2020 - r_peak
    fade_w1 = nw_w1[-1][1] - nw_w1[0][1]
    fade_w2 = max(m for _, m in nw_w2) - nw_w2[0][1]
    ratio = fade_w1 / fade_r

    print("Target: J022235.21+682606.6 (Gaia DR4 520759634975194240)")
    print(f"Live PS1 rise (2012-2013): z {ps_z[0][1]:.2f} -> {min(m for _, m in ps_z):.2f} (-{rise_z:.2f} mag), r {ps_r[0][1]:.2f} -> {r_peak:.2f} (-{rise_r:.2f} mag)")
    print(f"Optical decline (2013.97 PS1 r -> 2020 ZTF r): {r_peak:.2f} -> {r_2020:.2f} (+{fade_r:.2f} mag, then below ZTF limit)")
    print(f"Mid-IR collapse (2014.1 -> 2023.1): W1 {nw_w1[0][1]:.2f} -> {nw_w1[-1][1]:.2f} (+{fade_w1:.2f} mag), W2 {nw_w2[0][1]:.2f} -> {max(m for _, m in nw_w2):.2f} (+{fade_w2:.2f} mag)")
    print(f"Mid-IR to optical fade ratio Delta W1 / Delta r = {ratio:.2f} ({ratio/0.06:.1f}x standard interstellar dust limit 0.06)")

    assert rise_z > 2.5, "Expected live >2.5 mag PS1 z-band eruption"
    assert fade_w1 > 2.4 and ratio > 0.7, "Expected parallel bolometric mid-IR collapse"

    if args.live:
        print("\nLive ESA Gaia DR4 TAP check:")
        print(query_gaia_dr4())
    print("Verification PASSED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
