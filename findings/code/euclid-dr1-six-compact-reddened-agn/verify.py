#!/usr/bin/env python3
"""Verify PSF-matched Euclid MER photometry, VIS compactness, AllWISE colors, NISP line solutions,
WISE beam isolation, and reference ellipticals for six red WISE-bright AGN candidates.

Uses only the Python standard library and the bundled catalog.csv and controls.csv tables.
"""
from __future__ import annotations

import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent

H_ALPHA_A = 6564.61  # vacuum Angstrom
OIII_5007_A = 5008.24  # vacuum Angstrom


def load_csv(name: str) -> list[dict[str, str]]:
    with (HERE / name).open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def main() -> int:
    cat = load_csv("catalog.csv")
    ctrl = load_csv("controls.csv")
    assert len(cat) == 6, f"Expected 6 red AGN candidates, got {len(cat)}"
    assert len(ctrl) == 7, f"Expected 7 reference/rejected comparison rows, got {len(ctrl)}"

    print("Six red WISE-bright AGN candidates in Euclid DR1:")
    isolated_count = 0
    flat_opt_count = 0
    line_solutions: dict[str, tuple[float, float]] = {}
    for r in cat:
        vis = float(r["mer_vis_ab"])
        y = float(r["mer_y_ab"])
        h = float(r["mer_h_ab"])
        vy = float(r["vis_minus_y"])
        yh = float(r["y_minus_h"])
        vh = float(r["vis_minus_h"])
        w1 = float(r["allwise_w1"])
        w2 = float(r["allwise_w2"])
        w3 = float(r["allwise_w3"])
        w12 = float(r["allwise_w1_w2"])
        w23 = float(r["allwise_w2_w3"])
        w3snr = float(r["allwise_w3_snr"])
        neigh = float(r["wise_max_neigh_peak_ratio"])
        vfwhm = float(r["vis_fwhm_arcsec"])
        vhoff = float(r["vis_h_offset_arcsec"])

        assert abs((vis - y) - vy) < 0.003, f"VIS-Y mismatch for {r['name']}"
        assert abs((y - h) - yh) < 0.003, f"Y-H mismatch for {r['name']}"
        assert abs((vis - h) - vh) < 0.003, f"VIS-H mismatch for {r['name']}"
        assert abs((w1 - w2) - w12) < 0.002, f"W1-W2 mismatch for {r['name']}"
        assert abs((w2 - w3) - w23) < 0.002, f"W2-W3 mismatch for {r['name']}"
        assert r["tier"] == "Tier 2", "All six candidates must be capped at Tier 2"
        assert yh >= 1.55, f"Expected steep NIR Y-H >= 1.55 for {r['name']}: {yh}"
        assert w12 >= 0.85 and w23 >= 3.55 and w3snr >= 9.0, f"Unexpected AllWISE metrics for {r['name']}"
        assert r["allwise_cc_flags"] == "0000"
        assert 0.13 <= vfwhm <= 0.18, f"Expected point-like VIS FWHM for {r['name']}: {vfwhm}"
        assert vhoff < 0.04, f"Expected sub-pixel VIS-H centroid alignment for {r['name']}: {vhoff}"

        if neigh < 0.10:
            isolated_count += 1
        if vy <= 0.15 and yh >= 1.90:
            flat_opt_count += 1

        line_note = ""
        if r["nisp_line_angstrom"]:
            wl = float(r["nisp_line_angstrom"])
            z_ha = wl / H_ALPHA_A - 1.0
            z_o3 = wl / OIII_5007_A - 1.0
            line_solutions[r["name"]] = (z_ha, z_o3)
            line_note = f" | line={wl:.1f} A (z_Ha={z_ha:.3f}, z_OIII={z_o3:.3f})"

        print(
            f"  - {r['name']:26s} | VIS-Y={vy:+.3f}, Y-H=+{yh:.3f} | "
            f"W1-W2=+{w12:.3f}, W2-W3=+{w23:.3f} (W3 {w3snr:.1f}s) | VIS_FWHM={vfwhm:.3f}\" | neigh={neigh:.3f}{line_note}"
        )

    assert isolated_count == 5, f"Expected 5 isolated sources and 1 WISE-blend flag, got {isolated_count}"
    assert flat_opt_count == 2, f"Expected 2 flat-optical steep-NIR sources, got {flat_opt_count}"
    assert len(line_solutions) == 2
    assert abs(line_solutions["EUCL J052228.28-345118.5"][0] - 1.776) < 0.002
    assert abs(line_solutions["EUCL J052228.28-345118.5"][1] - 2.639) < 0.002
    assert abs(line_solutions["EUCL J032807.51-380333.8"][0] - 1.575) < 0.002
    assert abs(line_solutions["EUCL J032807.51-380333.8"][1] - 2.376) < 0.002
    assert float(cat[3]["racs_888mhz_mjy"]) == 5.70
    assert cat[4]["name"] == "EUCL J060225.21-450701.4" and float(cat[4]["wise_max_neigh_peak_ratio"]) > 0.40
    assert cat[5]["name"] == "EUCL J050210.28-300629.7" and float(cat[5]["vis_minus_h"]) > 4.50

    ref_etgs = [c for c in ctrl if c["group"] == "reference_elliptical_9a2"]
    no_agn = [c for c in ctrl if c["group"] == "no_midir_agn_signature"]
    assert len(ref_etgs) == 6 and all(float(c["allwise_w1_w2"]) < 0.40 for c in ref_etgs)
    assert len(no_agn) == 1 and abs(float(no_agn[0]["allwise_w1_w2"]) - 0.614) < 0.002

    print(
        f"\nSummary: {flat_opt_count} flat-optical steep-NIR sources, {len(line_solutions)} single-line NISP "
        f"redshift pairs verified, {isolated_count}/6 isolated in the 6.5\" WISE beam, "
        f"1 RACS-DR1 radio match (5.70 mJy on EUCL J0328-3803), and {len(ref_etgs)} reference ellipticals."
    )
    print("Verification PASSED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
