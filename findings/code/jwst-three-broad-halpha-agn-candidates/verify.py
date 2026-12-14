#!/usr/bin/env python3
"""Verify three broad H-alpha AGN candidates: Planck18 luminosity distance, Reines+2013
M_BH (with epsilon=1.075), measured 3-sigma broad [O III] flux limits, [O III]-tied narrow
refits, exponential-vs-Gaussian wing comparison, conditional H-beta detections, anonymized
proprietary policy compliance, and 37-exposure MAST receipt (stdlib only)."""
import csv
import math
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
C_KMS = 299792.458
H0 = 67.4
OM = 0.315
OL = 0.685
MPC_CM = 3.085677581491367e24
EPS_REINES13 = 1.075


def luminosity_distance_cm(z: float, n: int = 2000) -> float:
    h = z / n
    acc = 0.0
    for i in range(n + 1):
        zi = i * h
        e_inv = 1.0 / math.sqrt(OM * (1.0 + zi) ** 3 + OL)
        w = 1.0 if (i == 0 or i == n) else (4.0 if i % 2 == 1 else 2.0)
        acc += w * e_inv
    return (1.0 + z) * (C_KMS / H0) * (h / 3.0) * acc * MPC_CM


def main() -> None:
    # 1. Verify exact 37-exposure MAST receipt across all 5 grating+PRISM input files
    with open(HERE / "mast_receipt.csv", newline="", encoding="utf-8") as f:
        mrows = list(csv.DictReader(f))
    assert len(mrows) == 37, f"Expected 37 detector exposure records, got {len(mrows)}"
    assert all(r["is_restricted"] == "False" for r in mrows)

    with open(HERE / "catalog.csv", newline="", encoding="utf-8") as f:
        cat = list(csv.DictReader(f))
    assert len(cat) == 3

    hb_detected_count = 0
    for row in cat:
        name = row["object_id"]
        assert row["mast_is_restricted"] == "False"
        assert int(row["n_exposures"]) >= 3
        z = float(row["z_ha"])
        fwhm = float(row["fwhm_broad_int_kms"])
        f_b = float(row["F_broad_1e18"]) * 1e-18
        snr = float(row["snr_broad_with_nii"])
        dbic = float(row["dbic_broad_with_nii"])
        bfrac = float(row["broad_frac"])
        nii_ub = float(row["nii_over_ha_3sig_upper"])
        o3_pct = float(row["oiii_broad_3sig_pct_ha_b"])
        dy = abs(float(row["dy_wing_arcsec"]))
        dy_err = float(row["dy_wing_err_arcsec"])
        dchi2_e = float(row["dchi2_exp_minus_gauss"])
        hb_snr = float(row["hb_broad_cond_snr"])

        assert fwhm >= 1200.0 and snr >= 20.0 and dbic >= 200.0 and bfrac >= 0.50
        assert nii_ub <= 0.10, f"{name} [N II] upper limit too high"
        assert o3_pct < 15.0, f"{name} broad [O III] limit exceeds 15% of broad Ha"
        assert float(row["fwhm_broad_o3tied_kms"]) >= 1700.0 and float(row["snr_broad_o3tied"]) >= 20.0
        assert dchi2_e < -20.0, f"{name} exponential wing improvement missing"
        assert dy < 0.02 and (dy / dy_err) < 1.0

        # Check conditional H-beta detections (fails if H-beta SNRs are zeroed!)
        if name in ("COSMOS2020 707998", "EMBER UDS 5845"):
            assert hb_snr >= 5.0, f"{name} claimed broad H-beta detection failed SNR check ({hb_snr})"
            hb_detected_count += 1
            rat = float(row["F_broad_1e18"]) / float(row["hb_broad_flux_1e18"])
            assert abs(rat - float(row["ha_b_over_hb_b"])) <= 0.2
        else:
            assert hb_snr > 2.0

        # Recompute Planck18 L_Ha and Reines+2013 Eq. 5 with epsilon=1.075
        dl = luminosity_distance_cm(z)
        l_ha = 4.0 * math.pi * (dl ** 2) * f_b
        log_l = math.log10(l_ha)
        assert abs(log_l - float(row["log10_L_Ha_broad_erg_s"])) <= 0.015
        log_mbh = math.log10(EPS_REINES13) + 6.57 + 0.47 * math.log10(l_ha / 1e42) + 2.06 * math.log10(fwhm / 1000.0)
        assert abs(log_mbh - float(row["log10_M_BH_Reines13_eps1075_Msun"])) <= 0.02

    assert hb_detected_count == 2

    with open(HERE / "controls.csv", newline="", encoding="utf-8") as f:
        ctrl = list(csv.DictReader(f))
    pub = [r for r in ctrl if "Published" in r["disposition"]]
    prop = [r for r in ctrl if "Proprietary" in r["disposition"]]
    assert len(pub) == 4 and any("RUBIES-EGS-24210" in r["object_label"] for r in pub)
    assert len(prop) == 1
    # Enforce zero proprietary measurements/coordinates leaked!
    for fld in ("ra_deg", "dec_deg", "z_ha", "fwhm_broad_kms", "snr_broad", "dbic", "broad_frac"):
        assert prop[0][fld] == "", f"Proprietary field {fld} not blanked!"

    print("PASS: Three broad H-alpha AGN candidates (jwst-three-broad-halpha-agn-candidates)")
    print(f"  MAST receipt: {len(mrows)}/37 detector exposures non-restricted across PID 01635 and PID 07076")
    for row in cat:
        print(
            f"  {row['object_id']}: z={row['z_ha']}, FWHM={row['fwhm_broad_int_kms']}±{row['fwhm_broad_err_kms']} km/s "
            f"(OIII-tied {row['fwhm_broad_o3tied_kms']} km/s), dchi2(exp-gauss)={row['dchi2_exp_minus_gauss']}, "
            f"logM_BH(eps=1.075)={row['log10_M_BH_Reines13_eps1075_Msun']}, broad [O III] 3s<{row['oiii_broad_3sig_pct_ha_b']}% Ha_b, "
            f"Hb_cond={row['hb_broad_cond_snr']}s"
        )
    print(f"  Controls verified: {len(pub)} published benchmarks (incl. culled RUBIES-EGS-24210); proprietary row anonymized")


if __name__ == "__main__":
    main()
