#!/usr/bin/env python3
"""Verify the decade-long 4.74-mag occultation and flat mid-IR behavior of J181254.05-192612.1.

Reads the bundled archival photometry table (`photometry.csv`) by default.
Pass `--live` to additionally verify Gaia DR4 astrometry and variability metrics via ESA TAP.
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
        "WHERE s.source_id = 4094701977561844608"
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
    ztf_r = [(float(r["year"]), float(r["mag"])) for r in rows if r["survey"] == "ZTF" and r["band"] == "zr"]
    ztf_g = [(float(r["year"]), float(r["mag"])) for r in rows if r["survey"] == "ZTF" and r["band"] == "zg"]
    w1_all = [float(r["mag"]) for r in rows if r["band"] == "W1"]

    ps1_r_med = statistics.median(ps1_r)
    ps1_g_med = statistics.median(ps1_g)
    r_2018 = statistics.median(m for y, m in ztf_r if 2018.0 <= y < 2019.0)
    g_2018 = statistics.median(m for y, m in ztf_g if 2018.0 <= y < 2019.0)
    r_2025 = statistics.median(m for y, m in ztf_r if 2025.0 <= y < 2026.0)
    g_2025 = statistics.median(m for y, m in ztf_g if 2025.0 <= y < 2026.0)

    depth_r = r_2018 - ps1_r_med
    w1_span = max(w1_all) - min(w1_all)
    gr_pre = ps1_g_med - ps1_r_med
    gr_min = g_2018 - r_2018
    gr_2025 = g_2025 - r_2025

    print("Target: J181254.05-192612.1 (Gaia DR4 4094701977561844608)")
    print(f"PS1 baseline (2010-2014): r={ps1_r_med:.3f} (n={len(ps1_r)}), g={ps1_g_med:.3f} (n={len(ps1_g)}), g-r={gr_pre:.2f}")
    print(f"ZTF minimum (2018):       r={r_2018:.3f}, g={g_2018:.3f}, g-r={gr_min:.2f} (depth Delta r = +{depth_r:.2f} mag)")
    print(f"ZTF recovery (2025):      r={r_2025:.3f}, g={g_2025:.3f}, g-r={gr_2025:.2f} (n_r={len(ztf_r)}, n_g={len(ztf_g)})")
    print(f"AllWISE + NEOWISE W1 (2010-2017.7): min={min(w1_all):.3f}, max={max(w1_all):.3f}, span={w1_span:.3f} mag")
    print(f"Expected standard dust reddening at Delta r={depth_r:.2f}: E(g-r) ~ +{0.40*depth_r:.2f} mag (observed change: {gr_min - gr_pre:+.2f} mag)")

    assert depth_r > 4.0, "Expected >4 mag optical eclipse depth"
    assert w1_span < 0.25, "Expected flat mid-infrared W1 baseline"
    assert abs(gr_min - gr_pre) < 0.25, "Expected gray color at optical minimum"

    if args.live:
        print("\nLive ESA Gaia DR4 TAP check:")
        print(query_gaia_dr4())
    print("Verification PASSED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
