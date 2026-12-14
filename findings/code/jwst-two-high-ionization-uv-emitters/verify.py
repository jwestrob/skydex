#!/usr/bin/env python3
"""Verify two G140M/F070LP N IV] emitters: nominal-band first-order check on every
individual line wavelength, multi-pixel 2D trace verification, N IV]/O III] ratios and
quadrature errors, Poisson null-rate bound, benchmark table, and 30-exposure MAST receipt."""
import csv
import math
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
NULL_HITS = 1
NULL_TRIALS = 14922
SWEEP_TOTAL = 99478


def main() -> None:
    # 1. Verify exact 30-exposure MAST receipt (J1148 o002 + DIVER o001)
    with open(HERE / "mast_receipt.csv", newline="", encoding="utf-8") as f:
        mrows = list(csv.DictReader(f))
    assert len(mrows) == 30, f"Expected 30 detector exposures, got {len(mrows)}"
    assert all(r["is_restricted"] == "False" for r in mrows)
    assert {"jw03117-o002", "jw08018-o001"} == {r["observation"] for r in mrows}

    with open(HERE / "catalog.csv", newline="", encoding="utf-8") as f:
        cat = list(csv.DictReader(f))
    assert len(cat) == 2

    wave_cols = ["lya_wave_um", "niv1486_wave_um", "civ1549_wave_um", "heii1640_wave_um", "oiii1666_wave_um", "niii1750_wave_um", "ciii1909_wave_um"]
    for row in cat:
        name = row["object_id"]
        assert row["mast_is_restricted"] == "False"
        assert row["grating"] == "G140M" and row["filter"] == "F070LP"
        band_max = float(row["f070lp_nominal_max_um"])
        # Check EVERY individual line wavelength directly (fails if NIV] moved to 1.75 um!)
        for wc in wave_cols:
            if row[wc]:
                wv = float(row[wc])
                assert wv <= band_max, f"{name} {wc}={wv} exceeds nominal G140M/F070LP science band ({band_max} um)"

        # Check 1D + 2D optimal + 2D peak + multi-pixel trace (non-hot-pixel)
        assert float(row["niv1486_snr_1d"]) >= 6.0 and float(row["niv1486_snr_2d_opt"]) >= 4.0 and float(row["niv1486_snr_2d_peak"]) >= 4.5
        assert float(row["oiii1666_snr_1d"]) >= 6.0 and float(row["oiii1666_snr_2d_opt"]) >= 3.5 and float(row["oiii1666_snr_2d_peak"]) >= 5.0
        assert int(row["niv1486_2d_px_gt2s"]) >= 3 and float(row["niv1486_2d_top1_frac"]) < 0.35
        assert int(row["oiii1666_2d_px_gt2s"]) >= 5 and float(row["oiii1666_2d_top1_frac"]) < 0.35

        # Recompute N IV]/O III] flux ratio and quadrature error
        f_n, e_n = float(row["niv1486_flux_1e18"]), float(row["niv1486_err_1e18"])
        f_o, e_o = float(row["oiii1666_flux_1e18"]), float(row["oiii1666_err_1e18"])
        ratio = f_n / f_o
        err = ratio * math.hypot(e_n / f_n, e_o / f_o)
        assert abs(ratio - float(row["niv_over_oiii"])) <= 0.015
        assert abs(err - float(row["niv_over_oiii_err"])) <= 0.015

    with open(HERE / "benchmarks.csv", newline="", encoding="utf-8") as f:
        bm = list(csv.DictReader(f))
    pub = [r for r in bm if r["disposition"] == "Published_Literature_Control"]
    rej = [r for r in bm if r["disposition"] in ("Rejected_Flat_UV_Noise", "Rejected_LowSNR_UV")]
    prov = [r for r in bm if r["disposition"] == "Downgraded_Provisional"]
    assert len(pub) == 10 and len(rej) == 4 and len(prov) == 1
    assert all(float(r["niv1486_snr_1d"]) >= 5.0 for r in pub)
    assert max(float(r["niv1486_snr_1d"]) for r in rej) <= 4.21

    # One-sided 95% Poisson upper bound for k=1 in 14,922 sign-reversed spectra
    lo, hi = 1.0, 10.0
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        if (1.0 + mid) * math.exp(-mid) > 0.05:
            lo = mid
        else:
            hi = mid
    lam_ub95 = 0.5 * (lo + hi)
    exp_full = NULL_HITS * (SWEEP_TOTAL / NULL_TRIALS)
    ub_full = lam_ub95 * (SWEEP_TOTAL / NULL_TRIALS)

    print("PASS: Two N IV] emitters (jwst-two-high-ionization-uv-emitters)")
    print(f"  MAST receipt: {len(mrows)}/30 detector exposures non-restricted (jw03117-o002, jw08018-o001)")
    for row in cat:
        print(
            f"  {row['object_id']}: z={row['z_uv']}±{row['z_uv_err']}, NIV]1486={row['niv1486_snr_1d']}s "
            f"(2D opt {row['niv1486_snr_2d_opt']}s, pk {row['niv1486_snr_2d_peak']}s, top1={row['niv1486_2d_top1_frac']}), "
            f"OIII]1666={row['oiii1666_snr_1d']}s (2D opt {row['oiii1666_snr_2d_opt']}s, top1={row['oiii1666_2d_top1_frac']}), "
            f"NIV]/OIII]={row['niv_over_oiii']}±{row['niv_over_oiii_err']}"
        )
    print(f"  Sign-reversed subset: {NULL_HITS}/{NULL_TRIALS} ({NULL_HITS/NULL_TRIALS*100:.4f}%, Poisson 95% UB {lam_ub95/NULL_TRIALS*100:.4f}%) -> ~{exp_full:.1f} expected (95% UB {ub_full:.1f}) over {SWEEP_TOTAL} spectra before 2D vetting")
    print(f"  Benchmarks verified: {len(pub)} published emitters recovered; {len(rej)} rejected (max 4.2s) + {len(prov)} provisional")


if __name__ == "__main__":
    main()
