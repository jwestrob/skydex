#!/usr/bin/env python3
"""Stdlib-only, python3 -O immune verification for ztf-three-ellipsoidal-compact-binaries.

Independently checks:
1. Unique expected candidate IDs, positive errors, finite astrometry, and single-star RUWE.
2. Iterative Babusiaux et al. (2018) color-dependent extinction, M_G0, (BP-RP)_0, Teff,
   exact quartic Andrae et al. (2018) BC_G (<= 8000 K) + hot branch (> 8000 K),
   surface brightness radius R_SB with parallax 1-sigma bounds, Eggleton Roche lobe R_L1,
   fill factor with parallax 1-sigma bounds, and period-density implied donor mass M_donor.
3. McNamara (2011) SX Phe period-luminosity parallax tension.
4. Robson, Cornish & Liu (2019) 4-yr LISA GW frequency and SNR (to 2% relative tolerance).
5. Doubled orbital periods vs Gaia DR4 VariShortTimescale half periods, phase-matched ZTF/Gaia
   subharmonics within propagated errors, null 4*P_dom checks, Ag/Ar ratios, and TESS FFI half-period recovery.
6. 24-bin ZTF phase_curves.csv uniqueness, monotonicity, finite positive errors, peak-to-peak range,
   and alternating deep-vs-shallow minima depth difference.
7. Companion finding Markdown viewer_data.plot series exact agreement with phase_curves.csv and attribution frontmatter.
8. Exact 15-record benchmarks.csv inventory (7 benchmarks, 1 extra known binary, 4 Gaia DR3 neighbor null checks, 3 rejected controls).
"""
from __future__ import annotations

import csv
import math
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
FINDING_MD = HERE.parent.parent / "ztf-three-ellipsoidal-compact-binaries.md"

G_SI = 6.67430e-11
M_SUN = 1.98847e30
R_SUN = 6.957e8
PC_M = 3.085677581491367e16
C_SI = 2.99792458e8
YR_S = 365.25 * 86400.0
RHO_SUN_CGS = 1.408


def check(cond: bool, msg: str) -> None:
    if not cond:
        raise ValueError(f"VERIFICATION FAILED: {msg}")


def babusiaux2018_k(bprp0: float, A0: float) -> tuple[float, float]:
    cG = (0.9761, -0.1704, 0.0086, 0.0011, -0.0438, 0.0013, 0.0099)
    cBP = (1.1517, -0.0871, -0.0333, 0.0173, -0.0230, 0.0006, 0.0043)
    cRP = (0.6104, -0.0170, -0.0026, -0.0017, -0.0078, 0.00005, 0.0006)
    x = max(min(bprp0, 3.5), -0.5)
    ev = lambda c: c[0] + c[1]*x + c[2]*x**2 + c[3]*x**3 + c[4]*A0 + c[5]*A0**2 + c[6]*x*A0
    return ev(cG), ev(cBP) - ev(cRP)


def solve_dered(bprp: float, A0: float) -> tuple[float, float, float]:
    b0 = bprp - 0.45 * A0
    for _ in range(12):
        kG, kE = babusiaux2018_k(b0, A0)
        b0 = bprp - kE * A0
    kG, kE = babusiaux2018_k(b0, A0)
    return b0, kG, kE


def teff_from_bprp0(bprp0: float) -> float:
    if bprp0 <= -0.35:
        return 30000.0
    if bprp0 <= -0.10:
        frac = (bprp0 + 0.35) / 0.25
        return 10.0 ** (math.log10(30000.0)*(1.0 - frac) + math.log10(16500.0)*frac)
    if bprp0 <= 0.20:
        frac = (bprp0 + 0.10) / 0.30
        return 10.0 ** (math.log10(16500.0)*(1.0 - frac) + math.log10(8800.0)*frac)
    return 5040.0 / (0.4929 + 0.5092*bprp0 - 0.0353*bprp0*bprp0)


def bc_g_exact(teff: float) -> float:
    if teff <= 8000.0:
        dt = teff - 5772.0
        return 0.060 + 6.731e-5*dt - 6.647e-8*dt**2 + 2.859e-11*dt**3 - 7.197e-15*dt**4
    x = math.log10(teff / 10000.0)
    return -0.25 - 4.7*x - 1.8*x*x


def eggleton_roche(p_min: float, m1: float, m2: float) -> tuple[float, float, float]:
    p_s = p_min * 60.0
    a_rsun = ((G_SI * (m1 + m2) * M_SUN * (p_s / (2.0 * math.pi))**2) ** (1.0/3.0)) / R_SUN
    q = m1 / m2
    q13 = q ** (1.0/3.0)
    q23 = q13 * q13
    rl1 = a_rsun * (0.49 * q23 / (0.6 * q23 + math.log(1.0 + q13)))
    rho = (m1 * M_SUN * 1e3) / ((4.0/3.0) * math.pi * (rl1 * R_SUN * 1e2)**3)
    return a_rsun, rl1, rho


def lisa_snr_4yr(p_min: float, dist_pc: float, m1: float, m2: float) -> tuple[float, float, float]:
    f_gw = 2.0 / (p_min * 60.0)
    mc = ((m1 * m2)**0.6) / ((m1 + m2)**0.2) * M_SUN
    amp = (2.0 * (G_SI * mc)**(5.0/3.0) * (math.pi * f_gw)**(2.0/3.0)) / (C_SI**4 * dist_pc * PC_M)
    L, f_star = 2.5e9, 19.09e-3
    P_oms = (1.5e-11)**2 * (1.0 + (2.0e-3 / f_gw)**4)
    P_acc = (3.0e-15)**2 * (1.0 + (0.4e-3 / f_gw)**2) * (1.0 + (f_gw / 8.0e-3)**4)
    S_inst = (10.0/(3.0*L**2)) * (P_oms + 2.0*(1.0 + math.cos(f_gw/f_star)**2)*P_acc/(2.0*math.pi*f_gw)**4) * (1.0 + 0.6*(f_gw/f_star)**2)
    S_c = 9.0e-45 * (f_gw**(-7.0/3.0)) * math.exp(-(f_gw**0.138) - 221.0*f_gw*math.sin(521.0*f_gw)) * (1.0 + math.tanh(1680.0*(0.00113 - f_gw)))
    T = 4.0 * YR_S
    S_n = S_inst + S_c
    return f_gw * 1e3, amp * math.sqrt((16.0/5.0) * T / S_n), amp * math.sqrt(T / S_n)


def parse_viewer_series(md_path: pathlib.Path) -> list[list[tuple[float, float]]]:
    txt = md_path.read_text(encoding="utf-8")
    check('discoverer: "Jacob West-Roberts (@jwestrob)"' in txt, "Missing exact discoverer attribution")
    check('discovered_by: "Jacob West-Roberts (@jwestrob)"' in txt, "Missing exact discovered_by attribution")
    check('measured_by: "Jacob West-Roberts (@jwestrob), with AI agents (Antigravity / Gemini, Claude, Codex)"' in txt, "Missing exact measured_by attribution")
    fm = txt.split("---", 2)[1]
    series_list: list[list[tuple[float, float]]] = []
    cur: list[tuple[float, float]] | None = None
    in_series = False
    for ln in fm.splitlines():
        if re.match(r"^\s+series:\s*$", ln):
            in_series = True
            continue
        if in_series and re.match(r"^[a-zA-Z_]+:", ln):
            break
        if not in_series:
            continue
        if re.match(r"^\s+- label:", ln):
            cur = []
            series_list.append(cur)
        m = re.match(r"^\s+- \[([0-9.eE+-]+),\s*([0-9.eE+-]+)\]\s*$", ln)
        if m and cur is not None:
            cur.append((float(m.group(1)), float(m.group(2))))
    return series_list


def main() -> int:
    cat = list(csv.DictReader((HERE / "catalog.csv").open()))
    expected_sids = ["2005492067877090432", "1462985329828028288", "4231611718022614784"]
    sids = [r["source_id"] for r in cat]
    check(len(cat) == 3 and len(set(sids)) == 3 and sids == expected_sids, f"Unexpected catalog IDs: {sids}")

    # Verify catalog physics and internal consistency
    for r in cat:
        sid = r["source_id"]
        ra, dec = float(r["ra_deg"]), float(r["dec_deg"])
        check(0.0 <= ra <= 360.0 and -90.0 <= dec <= 90.0, f"{sid}: coords out of range")
        G, bprp = float(r["G_mag"]), float(r["bp_rp"])
        plx, plxe = float(r["parallax_mas"]), float(r["parallax_err_mas"])
        check(plx > 0 and plxe > 0, f"{sid}: non-positive parallax or error")
        check(abs(plx / plxe - float(r["parallax_snr"])) < 0.02, f"{sid}: plx SNR mismatch")
        dist_pc = 1000.0 / plx
        check(abs(dist_pc - float(r["dist_pc"])) < 0.5, f"{sid}: dist_pc mismatch")
        ruwe = float(r["ruwe"])
        check(0.5 < ruwe < 1.4, f"{sid}: unexpected RUWE {ruwe}")
        M_G = G - 5.0 * math.log10(dist_pc / 10.0)
        check(abs(M_G - float(r["M_G"])) < 0.005, f"{sid}: M_G mismatch")

        A0, A0e = float(r["A_V_mag"]), float(r["A_V_err_mag"])
        check(0.0 <= A0 <= 3.0 and A0e > 0, f"{sid}: A_V out of bounds")
        bprp0, kG, kE = solve_dered(bprp, A0)
        check(abs(kG - float(r["k_G_babusiaux"])) < 0.001, f"{sid}: k_G mismatch")
        check(abs(kE - float(r["k_BPRP_babusiaux"])) < 0.001, f"{sid}: k_BPRP mismatch")
        check(abs(bprp0 - float(r["bp_rp0"])) < 0.002, f"{sid}: bp_rp0 mismatch")
        M_G0 = M_G - kG * A0
        check(abs(M_G0 - float(r["M_G0"])) < 0.005, f"{sid}: M_G0 mismatch")
        teff = teff_from_bprp0(bprp0)
        check(abs(teff - float(r["teff_est_K"])) <= 10.0, f"{sid}: teff mismatch")
        bc = bc_g_exact(teff)
        check(abs(bc - float(r["bc_g_mag"])) < 0.002, f"{sid}: BC_G mismatch")

        p_orb, p_err, p_dom = float(r["P_orb_min"]), float(r["P_orb_err_min"]), float(r["P_dom_min"])
        check(60.0 < p_orb < 120.0 and 0.0 < p_err < 0.01, f"{sid}: P_orb/err out of range")
        check(abs(p_orb - 2.0 * p_dom) < 1e-5, f"{sid}: P_orb != 2*P_dom")
        vst_f, vst_p = float(r["gaia_dr4_vst_freq_d1"]), float(r["gaia_dr4_vst_P_min"])
        check(abs(1440.0 / vst_f - vst_p) < 0.001 and abs(vst_p - p_dom) < 0.002, f"{sid}: Gaia VST half-period mismatch")
        check(r["gaia_dr4_source_var_class"] == "S" and r["gaia_dr4_vcr_class"] == "None", f"{sid}: Gaia class mismatch")

        m1, m2 = float(r["m1_fid_msun"]), float(r["m2_fid_msun"])
        a_rsun, rl1, rho_cgs = eggleton_roche(p_orb, m1, m2)
        check(abs(a_rsun - float(r["a_rsun"])) < 0.002, f"{sid}: a_rsun mismatch")
        check(abs(rl1 - float(r["R_L1_rsun"])) < 0.002, f"{sid}: R_L1 mismatch")
        check(abs(rho_cgs - float(r["rho_roche_cgs"])) < 0.1, f"{sid}: rho_roche mismatch")

        eval_r = lambda pv: math.sqrt(10.0 ** ((4.74 - (G - 5*math.log10(1000/pv/10) - kG*A0 + bc)) / 2.5)) * ((5772.0 / teff)**2)
        r_sb, r_lo, r_hi = eval_r(plx), eval_r(plx + plxe), eval_r(plx - plxe)
        check(abs(r_sb - float(r["R_SB_rsun"])) < 0.002, f"{sid}: R_SB mismatch")
        check(abs(r_lo - float(r["R_SB_plx_1sig_lo"])) < 0.002 and abs(r_hi - float(r["R_SB_plx_1sig_hi"])) < 0.002, f"{sid}: R_SB 1-sigma bounds mismatch")
        fill = r_sb / rl1
        check(abs(fill - float(r["roche_fill"])) < 0.003, f"{sid}: roche_fill mismatch")
        check(abs(r_lo/rl1 - float(r["roche_fill_plx_1sig_lo"])) < 0.003 and abs(r_hi/rl1 - float(r["roche_fill_plx_1sig_hi"])) < 0.003, f"{sid}: fill 1-sigma mismatch")
        m_don = (rho_cgs / RHO_SUN_CGS) * (r_sb ** 3)
        check(abs(m_don - float(r["M_donor_if_fill_msun"])) < 0.005, f"{sid}: M_donor mismatch")

        # McNamara (2011) SX Phe parallax tension
        mv_sx = -3.725 * math.log10(p_dom / 1440.0) - 1.933
        plx_sx = 1000.0 / (10.0 ** ((G - kG * A0 - (mv_sx - 0.05) + 5.0) / 5.0))
        z_sx = (plx - plx_sx) / plxe
        check(abs(plx_sx - float(r["sxphe_mcnamara2011_plx_mas"])) < 0.001, f"{sid}: SX Phe plx mismatch")
        check(abs(z_sx - float(r["sxphe_mcnamara2011_tension_sigma"])) < 0.05, f"{sid}: SX Phe z mismatch")

        # LISA 4-yr SNR (strict 2% relative tolerance!)
        fgw, savg, sedge = lisa_snr_4yr(p_orb, dist_pc, m1, m2)
        check(abs(fgw - float(r["lisa_f_gw_mHz"])) / fgw < 0.005, f"{sid}: LISA f_gw mismatch")
        check(abs(savg - float(r["lisa_snr_4yr_avg"])) / savg < 0.02, f"{sid}: LISA avg SNR mismatch")
        check(abs(sedge - float(r["lisa_snr_4yr_edge"])) / sedge < 0.02, f"{sid}: LISA edge SNR mismatch")
        check(savg < 1.0 and sedge < 1.0, f"{sid}: LISA SNR unexpectedly >= 1")

        # Photometric detection and consistency gates
        check(int(r["n_ztf_epochs"]) > 1000 and float(r["ztf_baseline_yr"]) > 7.0, f"{sid}: ZTF baseline too short")
        check(float(r["ztf_mjd_max"]) > 60800.0, f"{sid}: ZTF DR24 epoch range mismatch")
        for col_a, col_e, col_s in [
            ("ztf_amp_fdom_mag", "ztf_err_fdom_mag", "ztf_snr_fdom"),
            ("ztf_amp_forb_mag", "ztf_err_forb_mag", "ztf_snr_forb"),
            ("ztf_oe_diff_mag", "ztf_oe_err_mag", "ztf_oe_sigma"),
            ("gaia_dr4_amp_forb_mag", "gaia_dr4_err_forb_mag", "gaia_dr4_snr_forb_sc"),
            ("gaia_dr4_oe_diff_mag", "gaia_dr4_oe_err_mag", "gaia_dr4_oe_sigma"),
        ]:
            a, e, s = float(r[col_a]), float(r[col_e]), float(r[col_s])
            check(a > 0 and e > 0 and abs(a / e - s) < 0.15, f"{sid}: {col_a}/{col_e} != {col_s}")

        check(float(r["ztf_snr_forb"]) >= 5.0 and float(r["gaia_dr4_snr_forb_sc"]) >= 5.0, f"{sid}: subharmonic below 5σ")
        check(float(r["ztf_oe_sigma"]) >= 5.0 and float(r["gaia_dr4_oe_sigma"]) >= 5.0, f"{sid}: OE window diff below 5σ")
        check(float(r["ztf_split_half1_snr_forb"]) >= 5.0 and float(r["ztf_split_half2_snr_forb"]) >= 5.0, f"{sid}: split-half subharmonic weak")
        check(0.0 <= float(r["ztf_snr_4P"]) < 3.0 and abs(float(r["ztf_oe_sigma_4P"])) < 3.0, f"{sid}: 4P check failed")

        # Homologous Gaia-ZTF phase compatibility within 3 sigma
        dphi, dphie = float(r["gaia_minus_ztf_dphi_k1_cyc"]), float(r["gaia_minus_ztf_dphi_k1_err_cyc"])
        check(dphie > 0 and abs(dphi) / dphie < 3.0, f"{sid}: Gaia-ZTF phase mismatch > 3σ")

        # ZTF Ag/Ar ratio & error propagation
        ag, age, ar, are = float(r["ztf_amp_g_fdom"]), float(r["ztf_err_g_fdom"]), float(r["ztf_amp_r_fdom"]), float(r["ztf_err_r_fdom"])
        check(ag > 0 and age > 0 and ar > 0 and are > 0, f"{sid}: non-positive band amplitudes/errors")
        ratio = ag / ar
        ratio_e = ratio * math.hypot(age / ag, are / ar)
        check(abs(ratio - float(r["ztf_ag_over_ar"])) < 0.002 and abs(ratio_e - float(r["ztf_ag_over_ar_err"])) < 0.002, f"{sid}: Ag/Ar mismatch")
        check(0.90 <= ratio <= 1.25, f"{sid}: Ag/Ar outside achromatic ellipsoidal range")
        check(abs(float(r["ztf_band_dphi_cyc"])) < 0.05 and float(r["ztf_band_dphi_err_cyc"]) > 0, f"{sid}: band phase lag")
        check(0.0 <= float(r["ztf_A2fdom_over_Afdom"]) < 0.10, f"{sid}: sawtooth harmonic too large")

        # TESS FFI half-period recovery (must be positive and localized; doubled period is NOT required in TESS)
        check(float(r["tess_ffi_fdom_peak_px_snr"]) >= 5.0 and 0.0 <= float(r["tess_ffi_centroid_offset_px"]) <= 0.5, f"{sid}: TESS FFI check failed")

    # Verify phase_curves.csv + viewer_data exact match!
    pc = list(csv.DictReader((HERE / "phase_curves.csv").open()))
    check(len(pc) == 72, f"Expected 72 phase curve rows, got {len(pc)}")
    by_sid: dict[str, list[dict]] = {}
    for row in pc:
        by_sid.setdefault(row["source_id"], []).append(row)
    check(list(by_sid.keys()) == expected_sids, f"Phase curve source IDs mismatch: {list(by_sid.keys())}")

    viewer_series = parse_viewer_series(FINDING_MD)
    check(len(viewer_series) == 3, f"Expected 3 viewer series, got {len(viewer_series)}")

    for idx, r in enumerate(cat):
        sid = r["source_id"]
        rows = by_sid[sid]
        check(len(rows) == 24, f"{sid}: expected 24 bins")
        phases = [float(x["phase"]) for x in rows]
        check(all(phases[i] < phases[i+1] for i in range(23)) and 0.0 < phases[0] < 0.05 and 0.95 < phases[-1] < 1.0, f"{sid}: non-monotonic phase grid")
        mags = [float(x["dmag_comb"]) for x in rows]
        errs = [float(x["err_comb"]) for x in rows]
        check(all(e > 0 for e in errs) and all(int(x["n_comb"]) > 0 for x in rows), f"{sid}: invalid bin errors or counts")
        # Check zg and zr columns are populated and positive-error
        for band in ("g", "r"):
            bm = [float(x[f"dmag_{band}"]) for x in rows]
            be = [float(x[f"err_{band}"]) for x in rows]
            check(all(e > 0 for e in be) and (max(bm) - min(bm)) > 0.10, f"{sid}: flat or invalid ZTF {band} curve")
        ptp = max(mags) - min(mags)
        check(abs(ptp - float(r["ztf_ptp_24bin_mag"])) < 0.001, f"{sid}: ptp mismatch")
        # Deep minimum around phase 0/1 must be fainter (larger mag) than shallow minimum around phase 0.5
        deep = max(m for p, m in zip(phases, mags) if p < 0.10 or p > 0.90)
        shallow = max(m for p, m in zip(phases, mags) if 0.40 < p < 0.60)
        check(deep - shallow > 0.015, f"{sid}: phase curve missing deeper minimum at phase 0")
        # Reconcile every viewer_data point against phase_curves.csv!
        vs = viewer_series[idx]
        check(len(vs) == 24, f"{sid}: viewer series length != 24")
        for (vx, vy), p, m in zip(vs, phases, mags):
            check(abs(vx - p) < 0.0002 and abs(vy - m) < 0.0002, f"{sid}: viewer_data mismatch at phase {p}: ({vx},{vy}) vs ({p},{m})")

    # Verify benchmarks.csv exact inventory and uniqueness
    bm = list(csv.DictReader((HERE / "benchmarks.csv").open()))
    check(len(bm) == 15, f"Expected 15 benchmark/control rows, got {len(bm)}")
    bm_ids = [r["gaia_source_id"] for r in bm]
    check(len(set(bm_ids)) == 15 and set(bm_ids).isdisjoint(expected_sids), "Duplicate or candidate-overlapping ID in benchmarks.csv")
    counts: dict[str, int] = {}
    for r in bm:
        counts[r["category"]] = counts.get(r["category"], 0) + 1
        ra, dec, per = float(r["ra_deg"]), float(r["dec_deg"]), float(r["period_min"])
        check(0.0 <= ra <= 360.0 and -90.0 <= dec <= 90.0 and per > 0.0, f"Invalid benchmark coords/period: {r['record_id']}")
        if r["category"] == "NEIGHBOR_BLEND_NULL":
            # Ensure neighbor notes document null SNR < 3 sigma (prevent 200 sigma slip!)
            snrs = [float(x) for x in re.findall(r"([0-9.]+)\s*sigma", r["notes"])]
            check(len(snrs) == 2 and all(0.0 <= s < 3.0 for s in snrs), f"Neighbor null check failed: {r['notes']}")
    check(counts.get("BLIND_RECOVERY_BENCHMARK", 0) == 7, f"Expected 7 benchmarks, got {counts}")
    check(counts.get("BLIND_RECOVERY_KNOWN_EXTRA", 0) == 1, f"Expected 1 extra known binary, got {counts}")
    check(counts.get("NEIGHBOR_BLEND_NULL", 0) == 4, f"Expected 4 neighbor checks, got {counts}")

    print("ALL CHECKS PASSED: 3 ellipsoidal candidates, Babusiaux dust, Roche/donor masses, LISA SNRs, 72 phase bins, viewer sync, and 15 unique controls verified.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
