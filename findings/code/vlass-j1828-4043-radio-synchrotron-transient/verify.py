#!/usr/bin/env python3
"""Verify the multi-frequency radio blast-wave evolution and flat optical/mid-IR baselines of VLASS J1828+4043.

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

    vlass = [r for r in lc if r["survey"].startswith("VLASS")]
    racs_mid = next(r for r in lc if r["survey"] == "ASKAP RACS-mid")
    racs_high = next(r for r in lc if r["survey"] == "ASKAP RACS-high")
    nw_w1 = [float(r["value"]) for r in lc if r["survey"] == "NEOWISE" and r["band"] == "W1"]
    nw_w2 = [float(r["value"]) for r in lc if r["survey"] == "NEOWISE" and r["band"] == "W2"]
    ztf_r = [float(r["value"]) for r in lc if r["survey"] == "ZTF" and r["band"] == "zr"]

    e1_ul = float(vlass[0]["value"])
    e2, e3, e4 = [float(vlass[i]["value"]) for i in (1, 2, 3)]
    turn_on = e2 / e1_ul
    rm, rh = float(racs_mid["value"]), float(racs_high["value"])
    d_mpc = 350.0
    lum_3ghz = 4.0 * math.pi * (d_mpc * MPC_CM) ** 2 * (e2 * MJY_CGS)

    w1_med = statistics.median(nw_w1)
    w2_med = statistics.median(nw_w2)
    w1_span = max(nw_w1) - min(nw_w1)

    print(f"Target: {cat['iau_name']} (host {cat['host_name']}, z_phot = {cat['redshift']})")
    print(f"VLASS 3 GHz (E1-E4.1):  <{e1_ul:.2f} -> {e2:.2f} -> {e3:.2f} -> {e4:.2f} mJy (turn-on >{turn_on:.1f}x)")
    print(f"VLASS tile RMS stability: E4/E3 = {cat['vlass_e4_e3_rms_ratio']}x")
    print(f"ASKAP RACS evolution:   {rm:.2f} mJy (1.37 GHz, Dec 2020) -> {rh:.2f} mJy (1.66 GHz, Jan 2022)")
    print(f"Peak 3 GHz luminosity:  ~{lum_3ghz:.2e} erg/s/Hz (assuming D_L = {d_mpc:.0f} Mpc from photo-z)")
    print(f"NEOWISE (n={len(nw_w1)} visits): W1={w1_med:.2f}, W2={w2_med:.2f}, W1-W2={w1_med - w2_med:+.2f}, W1 peak-to-peak={w1_span:.2f} mag")
    if ztf_r:
        print(f"ZTF r-band baseline:    median {statistics.median(ztf_r):.2f} mag, std {statistics.stdev(ztf_r):.3f} mag ({len(ztf_r)} bins)")

    assert turn_on > 11.0, "Expected >11x turn-on above VLASS E1 3-sigma limit"
    assert e2 > e3 > e4 > 1.0, "Expected monotonic 3 GHz decay across E2 -> E3 -> E4.1"
    assert rh > rm, "Expected lower-frequency ASKAP flux to rise between Dec 2020 and Jan 2022"
    assert w1_span < 0.25 and (w1_med - w2_med) < 0.4, "Expected flat, quiescent mid-infrared baseline"
    print("Verification PASSED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
