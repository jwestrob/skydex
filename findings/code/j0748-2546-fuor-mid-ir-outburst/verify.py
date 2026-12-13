#!/usr/bin/env python3
"""Verify the five-month mid-IR ignition and six-year plateau of J074844.39-254601.0.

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
        "WHERE s.source_id = 5602296349545452288"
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
    nw_w1 = [(float(r["year"]), float(r["mag"])) for r in rows if r["survey"] == "NEOWISE" and r["band"] == "W1"]
    nw_w2 = [(float(r["year"]), float(r["mag"])) for r in rows if r["survey"] == "NEOWISE" and r["band"] == "W2"]
    ztf_r = [(float(r["year"]), float(r["mag"])) for r in rows if r["survey"] == "ZTF" and r["band"] == "zr"]

    pre_w1 = [m for y, m in nw_w1 if y < 2018.0]
    w1_before = [m for y, m in nw_w1 if 2017.5 < y < 2018.0][0]
    w1_peak = [m for y, m in nw_w1 if 2018.0 < y < 2018.5][0]
    w2_before = [m for y, m in nw_w2 if 2017.5 < y < 2018.0][0]
    w2_peak = [m for y, m in nw_w2 if 2018.0 < y < 2018.5][0]
    plateau_w1 = [m for y, m in nw_w1 if y >= 2021.0]

    jump_w1 = w1_peak - w1_before
    jump_w2 = w2_peak - w2_before
    dust_pred_w1 = -0.06 * 4.12

    r_2019 = statistics.median(m for y, m in ztf_r if 2019.0 <= y < 2020.0)
    r_2022 = statistics.median(m for y, m in ztf_r if 2022.0 <= y < 2023.0)
    r_2025 = statistics.median(m for y, m in ztf_r if 2025.0 <= y < 2026.0)

    print("Target: J074844.39-254601.0 (Gaia DR4 5602296349545452288)")
    print(f"Pre-outburst NEOWISE W1 (2014-2017.8): median={statistics.median(pre_w1):.3f} (n={len(pre_w1)} visits)")
    print(f"Five-month jump (2017.83 -> 2018.26):  Delta W1={jump_w1:+.3f} mag, Delta W2={jump_w2:+.3f} mag")
    print(f"Dust-clearing prediction for 4.12-mag optical rise: Delta W1 ~ {dust_pred_w1:+.2f} mag (observed is {abs(jump_w1/dust_pred_w1):.1f}x larger)")
    print(f"2021-2024 W1 plateau ({len(plateau_w1)} visits): min={min(plateau_w1):.3f}, max={max(plateau_w1):.3f}, span={max(plateau_w1)-min(plateau_w1):.3f} mag")
    print(f"ZTF r medians: 2019={r_2019:.3f} -> 2022={r_2022:.3f} -> 2025={r_2025:.3f} (n={len(ztf_r)})")

    assert jump_w1 < -2.0, "Expected >2 mag mid-IR brightening"
    assert (max(plateau_w1) - min(plateau_w1)) < 0.08, "Expected flat multi-year W1 plateau"

    if args.live:
        print("\nLive ESA Gaia DR4 TAP check:")
        print(query_gaia_dr4())
    print("Verification PASSED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
