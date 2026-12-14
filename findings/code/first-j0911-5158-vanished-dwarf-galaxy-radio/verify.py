#!/usr/bin/env python3
"""Verify the >15x radio fade and luminosity of dwarf-galaxy transient FIRST J0911+5158.

Uses only the Python standard library and the bundled catalog.csv and lightcurves.csv tables.
"""
from __future__ import annotations

import csv
import math
import statistics
from pathlib import Path

HERE = Path(__file__).resolve().parent
MPC_CM = 3.085677581491367e24
MJY_CGS = 1e-26


def load_csv(name: str) -> list[dict[str, str]]:
    with (HERE / name).open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def main() -> int:
    cat = load_csv("catalog.csv")[0]
    lc = load_csv("lightcurves.csv")

    first_row = next(r for r in lc if r["survey"] == "FIRST")
    nvss_row = next(r for r in lc if r["survey"] == "NVSS")
    lotss_row = next(r for r in lc if r["survey"] == "LOFAR LoTSS DR2")
    vlass_rows = [r for r in lc if r["survey"].startswith("VLASS")]
    ztf_g = [float(r["value"]) for r in lc if r["survey"] == "ZTF" and r["band"] == "zg"]

    s_first = float(first_row["value"])
    s_nvss = float(nvss_row["value"])
    s_lotss = float(lotss_row["value"])
    vlass_ul_3sig = [float(r["value"]) for r in vlass_rows]
    med_vlass_ul = statistics.median(vlass_ul_3sig)

    fade_flat = s_first / med_vlass_ul
    vlass_at_1p4_thin = med_vlass_ul * (1.40 / 3.00) ** (-0.7)
    fade_thin = s_first / vlass_at_1p4_thin
    alpha_steady_max = math.log(med_vlass_ul / s_first) / math.log(3.00 / 1.40)

    d_mpc = 259.0
    lum_1p4 = 4.0 * math.pi * (d_mpc * MPC_CM) ** 2 * (s_first * MJY_CGS)
    lotss_pred_3ghz = s_lotss * (3.00 / 0.144) ** (-0.7)

    print(f"Target: {cat['iau_name']} (host {cat['host_name']}, z = {cat['redshift']})")
    print(f"FIRST (1997.33, 1.4 GHz):   {s_first:.2f} mJy (SNR {first_row['snr']})")
    print(f"NVSS (mid-1990s, 1.4 GHz):  {s_nvss:.2f} +/- {nvss_row['err']} mJy")
    print(f"VLASS E1-E3 3-sigma limits: {', '.join(f'{x:.3f}' for x in vlass_ul_3sig)} mJy (median {med_vlass_ul:.3f} mJy)")
    print(f"Fade factor (alpha = -0.7): >{fade_thin:.1f}x at 1.4 GHz (>{fade_flat:.1f}x assuming flat spectrum)")
    print(f"Steady-source limit:        requires alpha < {alpha_steady_max:.2f}")
    print(f"LOFAR LoTSS (144 MHz):      {s_lotss:.2f} mJy (predicts ~{lotss_pred_3ghz:.2f} mJy at 3 GHz for alpha = -0.7)")
    print(f"1997 radio luminosity:      {lum_1p4:.2e} erg/s/Hz (D_L = {d_mpc:.0f} Mpc)")
    if ztf_g:
        print(f"ZTF g-band baseline:        median {statistics.median(ztf_g):.2f} mag, std {statistics.stdev(ztf_g):.3f} mag ({len(ztf_g)} bins)")

    assert s_first > 10.0 and len(vlass_rows) == 3, "Expected >10 mJy FIRST peak and 3 VLASS epochs"
    assert fade_thin > 15.0 and fade_flat > 25.0, "Expected >15x (thin) and >25x (flat) fade"
    assert alpha_steady_max < -4.0, "Steady source must require unphysical alpha < -4"
    print("Verification PASSED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
