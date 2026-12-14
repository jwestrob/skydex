#!/usr/bin/env python3
"""Verify late-time VLASS Epoch 3 and 4.1 radio rebrightenings in AT 2019eve, SN 2015bi, and AT 2018cqh.

Uses only the Python standard library and the bundled catalog.csv and lightcurves.csv tables.
"""
from __future__ import annotations

import csv
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
MPC_CM = 3.085677581491367e24
MJY_CGS = 1e-26


def load_csv(name: str) -> list[dict[str, str]]:
    with (HERE / name).open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def lum_erg_s_hz(flux_mjy: float, d_mpc: float) -> float:
    return 4.0 * math.pi * (d_mpc * MPC_CM) ** 2 * (flux_mjy * MJY_CGS)


def main() -> int:
    cat = load_csv("catalog.csv")
    assert len(cat) == 3, f"Expected 3 objects in catalog.csv, got {len(cat)}"

    by_name = {r["iau_name"]: r for r in cat}
    eve = by_name["AT 2019eve (Gaia19bti)"]
    sn = by_name["SN 2015bi (Gaia16abm)"]
    cqh = by_name["AT 2018cqh (Gaia18bod)"]

    eve_e4 = float(eve["vlass_e4_mjy"])
    eve_e1_ul = 3.0 * float(eve["vlass_e1_rms"])
    eve_ratio = eve_e4 / eve_e1_ul
    eve_lum = lum_erg_s_hz(eve_e4, 369.0)

    sn_e3 = float(sn["vlass_e3_mjy"])
    sn_e4 = float(sn["vlass_e4_mjy"])
    sn_e1_ul = 3.0 * float(sn["vlass_e1_rms"])
    sn_ratio = sn_e3 / sn_e1_ul
    sn_lum = lum_erg_s_hz(sn_e3, 70.0)

    cqh_e3 = float(cqh["vlass_e3_mjy"])
    cqh_e4 = float(cqh["vlass_e4_mjy"])
    cqh_surge = cqh_e4 / cqh_e3
    cqh_lum = lum_erg_s_hz(cqh_e4, 217.0)

    print(f"AT 2019eve: E4.1 = {eve_e4:.2f} mJy ({eve['vlass_e4_snr']} sigma), >{eve_ratio:.1f}x vs E1 3-sigma ({eve_e1_ul:.2f} mJy), L = {eve_lum:.2e} erg/s/Hz")
    print(f"SN 2015bi:  E3 = {sn_e3:.2f} mJy ({sn['vlass_e3_snr']} sigma), E4.1 = {sn_e4:.2f} mJy ({sn['vlass_e4_snr']} sigma), >{sn_ratio:.1f}x vs E1 3-sigma, L = {sn_lum:.2e} erg/s/Hz")
    print(f"AT 2018cqh: E3 = {cqh_e3:.2f} -> E4.1 = {cqh_e4:.2f} mJy ({cqh['vlass_e4_snr']} sigma), {cqh_surge:.2f}x surge, L = {cqh_lum:.2e} erg/s/Hz")

    for r in cat:
        rms_ratio = float(r["vlass_e4_e3_rms_ratio"])
        assert 0.80 <= rms_ratio <= 1.30, f"Unexpected E4/E3 RMS ratio for {r['iau_name']}: {rms_ratio}"

    assert eve_e4 > 1.4 and float(eve["vlass_e4_snr"]) > 11.0
    assert sn_e3 > 1.3 and sn_e4 > 1.3 and float(sn["vlass_e3_snr"]) > 11.0
    assert cqh_surge > 2.5 and cqh_e4 > 25.0
    print("Verification PASSED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
