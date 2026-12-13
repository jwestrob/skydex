#!/usr/bin/env python3
"""Verify the three multi-year optical and mid-infrared transients in catalog.csv and photometry.csv.

Reads the bundled tables by default. Pass `--live` to additionally query ESA Gaia DR4 TAP.
"""
from __future__ import annotations

import argparse
import csv
import statistics
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load_csv(name: str) -> list[dict[str, str]]:
    with (HERE / name).open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def query_gaia_dr4() -> str:
    adql = (
        "SELECT s.source_id, s.b, s.parallax, s.parallax_error, s.pm, s.ruwe, "
        "v.min_mag_g_fov, v.max_mag_g_fov, v.range_mag_g_fov, v.abbe_mag_g_fov "
        "FROM gaiadr4.gaia_source s JOIN gaiadr4.vari_summary v ON s.source_id = v.source_id "
        "WHERE s.source_id IN (4085410790748470272, 4091523186338923264, 1554148553306326656)"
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

    cat = load_csv("catalog.csv")
    phot = load_csv("photometry.csv")
    print(f"Loaded {len(cat)} targets and {len(phot)} archival photometry rows.")

    # 1. J1901-2005: synchronous 4.81-mag optical + 1.70-mag W1 plunge
    p1 = [r for r in phot if r["target"] == "J1901-2005"]
    zr1 = [float(r["mag"]) for r in p1 if r["band"] == "zr"]
    nw1 = [float(r["mag"]) for r in p1 if r["survey"] == "NEOWISE" and r["band"] == "W1"]
    amp_r1 = max(zr1) - min(zr1)
    amp_w1 = max(nw1) - min(nw1)
    print(f"1. J1901-2005: ZTF r range {min(zr1):.2f}..{max(zr1):.2f} (Delta r={amp_r1:.2f}), NEOWISE W1 {min(nw1):.2f}..{max(nw1):.2f} (Delta W1={amp_w1:.2f})")
    assert amp_r1 > 4.5 and amp_w1 > 1.5

    # 2. J1834-2151: -2.77-mag dust clearing at flat W1
    p2 = [r for r in phot if r["target"] == "J1834-2151"]
    ps2_r = statistics.median(float(r["mag"]) for r in p2 if r["band"] == "ps1_r")
    ztf2_r25 = statistics.median(float(r["mag"]) for r in p2 if r["band"] == "zr" and float(r["year"]) >= 2025.0)
    nw2 = [float(r["mag"]) for r in p2 if r["survey"] == "NEOWISE" and r["band"] == "W1"]
    delta_r2 = ztf2_r25 - ps2_r
    print(f"2. J1834-2151: PS1 r={ps2_r:.2f} -> 2025 ZTF r={ztf2_r25:.2f} (Delta r={delta_r2:+.2f}), NEOWISE W1 range {min(nw2):.2f}..{max(nw2):.2f}")
    assert delta_r2 < -2.4 and (max(nw2) - min(nw2)) < 0.65

    # 3. J1303+4655: 4.5-yr cooling nuclear mid-IR flare
    p3 = [r for r in phot if r["target"] == "J1303+4655"]
    nw3_w1 = sorted((float(r["year"]), float(r["mag"])) for r in p3 if r["survey"] == "NEOWISE" and r["band"] == "W1")
    nw3_w2 = sorted((float(r["year"]), float(r["mag"])) for r in p3 if r["survey"] == "NEOWISE" and r["band"] == "W2")
    base_w1 = statistics.median(m for y, m in nw3_w1 if y < 2015.5)
    peak_w1 = min(m for _, m in nw3_w1)
    base_w2 = statistics.median(m for y, m in nw3_w2 if y < 2015.5)
    peak_w2 = min(m for _, m in nw3_w2)
    flare_w1 = base_w1 - peak_w1
    flare_w2 = base_w2 - peak_w2
    print(f"3. J1303+4655: NEOWISE W1 {base_w1:.2f} -> {peak_w1:.2f} (-{flare_w1:.2f} mag), W2 {base_w2:.2f} -> {peak_w2:.2f} (-{flare_w2:.2f} mag)")
    assert flare_w1 > 1.3 and flare_w2 > 1.5

    if args.live:
        print("\nLive ESA Gaia DR4 TAP check:")
        print(query_gaia_dr4())
    print("Verification PASSED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
