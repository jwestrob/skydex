#!/usr/bin/env python3
"""Verify the four Euclid DR1 ring and shell galaxy candidates plus azimuthal and radial Euclid profiles.

Uses only the Python standard library and the bundled catalog.csv and profiles.csv tables.
"""
from __future__ import annotations

import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load_csv(name: str) -> list[dict[str, str]]:
    with (HERE / name).open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def main() -> int:
    cat = load_csv("catalog.csv")
    profs = load_csv("profiles.csv")

    assert len(cat) == 4, f"Expected 4 ring/shell galaxy candidates, got {len(cat)}"

    print("Four ring and shell galaxy candidates in Euclid DR1:")
    for r in cat:
        w1 = float(r["allwise_w1"])
        w2 = float(r["allwise_w2"])
        w3 = float(r["allwise_w3"])
        w12 = float(r["allwise_w1_w2"])
        w23 = float(r["allwise_w2_w3"])
        q = float(r["q_core"])
        assert abs((w1 - w2) - w12) < 0.002, f"W1-W2 mismatch for {r['name']}"
        assert abs((w2 - w3) - w23) < 0.002, f"W2-W3 mismatch for {r['name']}"
        assert r["tier"] == "Tier 2", "All four morphological candidates must be capped at Tier 2"
        assert r["dr10_confirmed"] == "True" and int(r["mast_hst_jwst"]) == 0
        assert 0.65 <= q <= 0.98
        print(
            f"  - {r['name']:24s} | {r['morphology_class']:46s} | "
            f"q_core={q:.2f} | W1-W2=+{w12:.3f}, W2-W3=+{w23:.3f}"
        )

    # 1. Verify LEDA 523793 binned azimuthal peaks (85 deg inner H vs 165 deg outer VIS, 80 deg offset)
    az = [p for p in profs if p["profile"] == "LEDA_523793_azimuthal"]
    assert len(az) == 18
    in_peak_pa = float(max(az, key=lambda p: float(p["value_a"]))["coord_val"])
    out_peak_pa = float(max(az, key=lambda p: float(p["value_b"]))["coord_val"])
    dpa = abs(out_peak_pa - in_peak_pa)
    dpa = min(dpa, 180.0 - dpa)
    assert in_peak_pa == 85.0 and out_peak_pa == 165.0 and dpa == 80.0, (
        f"Unexpected azimuthal peak angles: inner={in_peak_pa}, outer={out_peak_pa}, delta={dpa}"
    )
    print(f"\nLEDA 523793 binned azimuthal peaks: inner H PA={in_peak_pa:.0f} deg, outer VIS PA={out_peak_pa:.0f} deg (delta={dpa:.0f} deg)")

    # 2. Verify LEDA 741151 raw 0.2"-binned radial VIS profile dip (2.7") and outer ring peak (3.5", 1.20x)
    rad = [p for p in profs if p["profile"] == "LEDA_741151_radial"]
    assert len(rad) == 26
    gap_pts = [p for p in rad if 2.3 <= float(p["coord_val"]) <= 3.1]
    ring_pts = [p for p in rad if 3.1 <= float(p["coord_val"]) <= 4.3]
    gap_min = min(gap_pts, key=lambda p: float(p["value_a"]))
    ring_max = max(ring_pts, key=lambda p: float(p["value_a"]))
    ring_contrast = float(ring_max["value_a"]) / float(gap_min["value_a"])
    assert abs(float(gap_min["coord_val"]) - 2.7) < 0.05
    assert abs(float(ring_max["coord_val"]) - 3.5) < 0.05
    assert abs(ring_contrast - 1.20) < 0.02
    print(
        f"LEDA 741151 binned radial VIS profile: local dip {float(gap_min['value_a']):.5f} uJy/px at r={float(gap_min['coord_val']):.1f}\", "
        f"outer ring peak {float(ring_max['value_a']):.5f} uJy/px at r={float(ring_max['coord_val']):.1f}\" ({ring_contrast:.2f}x dip)"
    )

    # 3. Verify EUCL J1300+7553 residual shell vs core VIS-H color difference (-1.03 mag)
    j1300 = cat[3]
    assert j1300["name"] == "EUCL J130041.66+755317.3"
    shell_vh = float(j1300["shell_vis_h_mag"])
    core_vh = float(j1300["core_vis_h_mag"])
    assert abs((shell_vh - core_vh) - (-1.03)) < 0.01
    print(f"EUCL J1300+7553 host-subtracted residual shell VIS-H = +{shell_vh:.2f} vs core +{core_vh:.2f} (delta = {shell_vh - core_vh:+.2f} mag)")

    print("Verification PASSED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
