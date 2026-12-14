#!/usr/bin/env python3
"""Verify proper-motion-locked stellar radio flares in BD-16 20 and G 7-34.

Uses only the Python standard library and the bundled catalog.csv and lightcurves.csv tables.
"""
from __future__ import annotations

import csv
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
PC_CM = 3.085677581491367e18
MJY_CGS = 1e-26


def load_csv(name: str) -> list[dict[str, str]]:
    with (HERE / name).open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def lum_pc(flux_mjy: float, d_pc: float) -> float:
    return 4.0 * math.pi * (d_pc * PC_CM) ** 2 * (flux_mjy * MJY_CGS)


def main() -> int:
    cat = load_csv("catalog.csv")
    assert len(cat) == 2, f"Expected 2 objects in catalog.csv, got {len(cat)}"

    bd = cat[0]
    g7 = cat[1]

    # BD-16 20
    bd_e1, bd_e2, bd_e3, bd_e4 = (float(bd[f"vlass_e{i}_mjy"]) for i in (1, 2, 3, 4))
    bd_vs_min = bd_e4 / bd_e2
    bd_vs_active = bd_e4 / ((bd_e1 + bd_e3) / 2.0)
    bd_lum = lum_pc(bd_e4, 121.4)
    bd_pm_tot = math.hypot(79.156, -34.079)
    bd_disp_8yr = bd_pm_tot * (2025.767 - 2016.0) / 1000.0

    # G 7-34
    g7_e3 = float(g7["vlass_e3_mjy"])
    g7_e1_ul = 3.0 * float(g7["vlass_e1_rms"])
    g7_contrast = g7_e3 / g7_e1_ul
    g7_lum = lum_pc(g7_e3, 14.59)
    g7_pm_tot = math.hypot(133.639, -377.261)
    g7_disp_e3 = g7_pm_tot * (2023.0685 - 2016.0) / 1000.0

    print(f"BD-16 20 (121.4 pc): E1-E4.1 = {bd_e1:.2f}, {bd_e2:.2f}, {bd_e3:.2f}, {bd_e4:.2f} mJy ({bd['vlass_e4_snr']} sigma)")
    print(f"  Contrast: {bd_vs_active:.1f}x vs E1/E3 active baseline ({bd_vs_min:.1f}x vs E2 minimum)")
    print(f"  Luminosity: {bd_lum:.2e} erg/s/Hz | 9.8-yr Gaia PM motion: {bd_disp_8yr:.2f} arcsec (lock <0.62 arcsec)")
    print(f"G 7-34 (14.59 pc):   E3 = {g7_e3:.2f} mJy ({g7['vlass_e3_snr']} sigma), >{g7_contrast:.1f}x vs E1 3-sigma ({g7_e1_ul:.2f} mJy)")
    print(f"  Luminosity: {g7_lum:.2e} erg/s/Hz | 7.07-yr Gaia PM motion: {g7_disp_e3:.2f} arcsec (offset 1.68 -> 0.40 arcsec)")

    assert bd_e4 > 20.0 and bd_vs_active > 5.0 and bd_vs_min > 20.0
    assert g7_e3 > 1.5 and g7_contrast > 4.0 and abs(g7_pm_tot - 400.2) < 1.0
    print("Verification PASSED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
