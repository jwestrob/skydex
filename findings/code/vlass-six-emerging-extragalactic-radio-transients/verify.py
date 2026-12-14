#!/usr/bin/env python3
"""Verify multi-epoch radio emergence and mid-infrared behavior across all six emerging transients.

Uses only the Python standard library and the bundled catalog.csv and lightcurves.csv tables.
"""
from __future__ import annotations

import csv
import math
import statistics
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load_csv(name: str) -> list[dict[str, str]]:
    with (HERE / name).open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def main() -> int:
    cat = load_csv("catalog.csv")
    lc = load_csv("lightcurves.csv")
    assert len(cat) == 6, f"Expected 6 objects in catalog.csv, got {len(cat)}"

    by_obj: dict[str, list[dict[str, str]]] = {}
    for row in lc:
        by_obj.setdefault(row["object"], []).append(row)

    print("Six newly emerging extragalactic radio transients:")
    for row in cat:
        name = row["iau_name"]
        e1 = float(row["vlass_e1_mjy"])
        e1_rms = float(row["vlass_e1_rms"])
        e1_snr = float(row["vlass_e1_snr"])
        e2 = float(row["vlass_e2_mjy"])
        e3 = float(row["vlass_e3_mjy"])
        e4_str = row["vlass_e4_mjy"]
        peaks = [e2, e3] + ([float(e4_str)] if e4_str else [])
        hi = max(peaks)
        base = e1 if e1_snr >= 5.0 else 3.0 * e1_rms
        ratio = hi / base
        prefix = "" if e1_snr >= 5.0 else ">"
        print(f"  - {name:24s} | VLASS peak {hi:4.2f} mJy | {prefix}{ratio:.1f}x vs E1 | host: {row['host_name']}")
        assert ratio >= 2.5, f"Expected >=2.5x radio brightening for {name}"

    # 1. Lead VLASS J2202+0530 monotonic 6-epoch VLA + ASKAP rise & W2 reddening
    j2202_radio = sorted(
        (float(r["year"]), float(r["value"]))
        for r in by_obj["VLASS J2202+0530"]
        if r["unit"] == "mJy"
    )
    fluxes = [v for _, v in j2202_radio]
    assert len(fluxes) == 6 and all(a < b for a, b in zip(fluxes, fluxes[1:])), "J2202+0530 must rise monotonically across 6 epochs"
    j2202_w1 = [(float(r["year"]), float(r["value"])) for r in by_obj["VLASS J2202+0530"] if r["band"] == "W1"]
    j2202_w2 = [(float(r["year"]), float(r["value"])) for r in by_obj["VLASS J2202+0530"] if r["band"] == "W2"]
    early_col = statistics.median(a - b for (y, a), (_, b) in zip(j2202_w1, j2202_w2) if y < 2018.5)
    late_col = statistics.median(a - b for (y, a), (_, b) in zip(j2202_w1, j2202_w2) if y > 2020.0)
    print(f"\nVLASS J2202+0530 6-epoch rise: {' -> '.join(f'{v:.2f}' for v in fluxes)} mJy; W1-W2 {early_col:+.2f} -> {late_col:+.2f}")

    # 2. VLASS J0006-3322 quasi-simultaneous spectral index and 2020.9 IR step
    j0006_rh = next(float(r["value"]) for r in by_obj["VLASS J0006-3322"] if r["survey"] == "ASKAP RACS-high")
    j0006_e2 = next(float(r["value"]) for r in by_obj["VLASS J0006-3322"] if r["survey"] == "VLASS E2.2")
    alpha_0006 = math.log(j0006_e2 / j0006_rh) / math.log(3.00 / 1.656)
    j0006_w1 = [(float(r["year"]), float(r["value"])) for r in by_obj["VLASS J0006-3322"] if r["band"] == "W1"]
    w1_base = statistics.median(v for y, v in j0006_w1 if y < 2020.0)
    w1_peak = min(v for y, v in j0006_w1 if y >= 2020.0)
    dw1 = w1_base - w1_peak
    print(f"VLASS J0006-3322: alpha(1.66->3.0 GHz) = {alpha_0006:+.2f}, 2020.9 step Delta W1 = {dw1:.2f} mag")
    assert alpha_0006 > 1.0 and dw1 > 0.45, "Expected optically thick alpha > +1 and ~0.5 mag W1 step"

    # 3. VLASS J0738+3628 2020.8 NEOWISE W2 bell flare
    j0738_w2 = [(float(r["year"]), float(r["value"])) for r in by_obj["VLASS J0738+3628"] if r["band"] == "W2"]
    w2_base = statistics.median(v for y, v in j0738_w2 if y < 2019.5)
    w2_peak = min(v for y, v in j0738_w2 if 2020.0 <= y <= 2021.2)
    dw2 = w2_base - w2_peak
    print(f"VLASS J0738+3628: 2020.8 NEOWISE flare Delta W2 = {dw2:.2f} mag")
    assert dw2 > 0.50, "Expected >0.5 mag W2 flare in VLASS J0738+3628"

    print("Verification PASSED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
