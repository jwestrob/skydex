#!/usr/bin/env python3
"""Stdlib-only, python3 -O immune verification for two-short-period-compact-binary-candidates.

Independently checks:
1. Exact 2 retained candidate IDs, unique positive errors, finite astrometry, and single-star RUWE.
2. Iterative Babusiaux et al. (2018) color-dependent extinction, M_G0, (BP-RP)_0, Teff, BC_G,
   compact surface brightness radii R_SB with parallax 1-sigma bounds, and detached Roche fill (< 0.25).
3. Unblended color-amplitude growth: ZTF Ag/Ar (with propagated error) and Gaia DR4 RP/G + RP/BP
   for GALEX J074540.2+000313; unblended Gaia DR4 RP/G and RP/BP for GALEX J054714.2-392253.
4. Multi-instrument detection SNRs, null f/2 subharmonics, phase locks within propagated errors,
   Gaia-only forward phase prediction for GALEX J054714.2-392253, TESS subpixel localization, and eRASS1 L_X upper limits.
5. 48-row phase_curves.csv uniqueness, monotonic phase grids, positive errors, and peak-to-peak ranges.
6. Companion finding Markdown viewer_data.plot series exact agreement with phase_curves.csv and attribution frontmatter.
7. Exact 13-record controls.csv inventory including both excluded Gaia DR4 prior-period targets absent from catalog.csv.
"""
from __future__ import annotations

import csv
import math
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
FINDING_MD = HERE.parent.parent / "two-short-period-compact-binary-candidates.md"

G_SI = 6.67430e-11
M_SUN = 1.98847e30
R_SUN = 6.957e8
PC_CM = 3.085677581491367e18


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


def eggleton_roche(p_min: float, m1: float, m2: float) -> tuple[float, float]:
    p_s = p_min * 60.0
    a_rsun = ((G_SI * (m1 + m2) * M_SUN * (p_s / (2.0 * math.pi))**2) ** (1.0/3.0)) / R_SUN
    q = m1 / m2
    q13 = q ** (1.0/3.0)
    q23 = q13 * q13
    return a_rsun, a_rsun * (0.49 * q23 / (0.6 * q23 + math.log(1.0 + q13)))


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
    expected_sids = ["3085872326447049344", "4805297955811200384"]
    excluded_prior_sids = {"4996506979251027584", "4765533842915331072"}
    sids = [r["source_id"] for r in cat]
    check(len(cat) == 2 and len(set(sids)) == 2 and sids == expected_sids, f"Unexpected catalog IDs: {sids}")
    check(set(sids).isdisjoint(excluded_prior_sids), "Prior-period Gaia DR4 target leaked into catalog.csv")

    for r in cat:
        sid = r["source_id"]
        ra, dec = float(r["ra_deg"]), float(r["dec_deg"])
        check(0.0 <= ra <= 360.0 and -90.0 <= dec <= 90.0, f"{sid}: coords out of range")
        G, bprp = float(r["G_mag"]), float(r["bp_rp"])
        plx, plxe = float(r["parallax_mas"]), float(r["parallax_err_mas"])
        check(plx > 0 and plxe > 0, f"{sid}: non-positive parallax/err")
        check(abs(plx / plxe - float(r["parallax_snr"])) < 0.02, f"{sid}: plx SNR mismatch")
        dist_pc = 1000.0 / plx
        check(abs(dist_pc - float(r["dist_pc"])) < 0.5, f"{sid}: dist_pc mismatch")
        check(0.5 < float(r["ruwe"]) < 1.4, f"{sid}: RUWE out of range")
        M_G = G - 5.0 * math.log10(dist_pc / 10.0)
        check(abs(M_G - float(r["M_G"])) < 0.005, f"{sid}: M_G mismatch")

        A0 = float(r["A_V_sfd_mag"])
        check(0.0 <= A0 <= 1.0, f"{sid}: A_V out of range")
        bprp0, kG, kE = solve_dered(bprp, A0)
        check(abs(kG - float(r["k_G_babusiaux"])) < 0.001 and abs(kE - float(r["k_BPRP_babusiaux"])) < 0.001, f"{sid}: Babusiaux k mismatch")
        check(abs(bprp0 - float(r["bp_rp0"])) < 0.002 and bprp0 < 0.0, f"{sid}: bp_rp0 mismatch or not blue")
        M_G0 = M_G - kG * A0
        check(abs(M_G0 - float(r["M_G0"])) < 0.005, f"{sid}: M_G0 mismatch")
        teff = teff_from_bprp0(bprp0)
        check(abs(teff - float(r["teff_est_K"])) <= 15.0, f"{sid}: Teff mismatch")
        bc = bc_g_exact(teff)
        check(abs(bc - float(r["bc_g_mag"])) < 0.002, f"{sid}: BC_G mismatch")

        p_orb, p_err = float(r["P_orb_min"]), float(r["P_orb_err_min"])
        check(90.0 < p_orb < 115.0 and 0.0 < p_err < 0.001, f"{sid}: P_orb/err out of range")
        a_rsun, rl1 = eggleton_roche(p_orb, float(r["m1_fid_msun"]), float(r["m2_fid_msun"]))
        check(abs(a_rsun - float(r["a_rsun"])) < 0.002 and abs(rl1 - float(r["R_L1_rsun"])) < 0.002, f"{sid}: Roche geometry mismatch")

        eval_r = lambda pv: math.sqrt(10.0 ** ((4.74 - (G - 5*math.log10(1000/pv/10) - kG*A0 + bc)) / 2.5)) * ((5772.0 / teff)**2)
        r_sb, r_lo, r_hi = eval_r(plx), eval_r(plx + plxe), eval_r(plx - plxe)
        check(abs(r_sb - float(r["R_SB_rsun"])) < 0.001, f"{sid}: R_SB mismatch")
        check(abs(r_lo - float(r["R_SB_plx_1sig_lo"])) < 0.001 and abs(r_hi - float(r["R_SB_plx_1sig_hi"])) < 0.001, f"{sid}: R_SB 1-sigma mismatch")
        fill = r_sb / rl1
        check(abs(fill - float(r["roche_fill"])) < 0.003 and fill < 0.25, f"{sid}: fill mismatch or not detached")
        check(abs(r_lo/rl1 - float(r["roche_fill_plx_1sig_lo"])) < 0.003 and abs(r_hi/rl1 - float(r["roche_fill_plx_1sig_hi"])) < 0.003, f"{sid}: fill 1-sigma mismatch")

        # Primary and Gaia DR4 G/BP/RP photometric checks
        pa, pe, ps = float(r["primary_amp_mag"]), float(r["primary_err_mag"]), float(r["primary_snr_sc"])
        check(pa > 0 and pe > 0 and abs(pa / pe - ps) < 0.15 and ps >= 15.0, f"{sid}: primary amplitude/SNR mismatch")
        ga, ge, gs = float(r["gaia_dr4_amp_g_mag"]), float(r["gaia_dr4_err_g_mag"]), float(r["gaia_dr4_snr_g_sc"])
        check(ga > 0 and ge > 0 and abs(ga / ge - gs) < 0.20 and gs >= 20.0, f"{sid}: Gaia G amplitude/SNR mismatch")
        check(int(r["gaia_dr4_n_g"]) >= 50 and float(r["gaia_dr4_blind_fap_60"]) < 1e-20, f"{sid}: Gaia blind FAP check failed")

        # Unblended Gaia DR4 RP/G and RP/BP redward growth!
        abp, abpe = float(r["gaia_dr4_amp_bp_mag"]), float(r["gaia_dr4_err_bp_mag"])
        arp, arpe = float(r["gaia_dr4_amp_rp_mag"]), float(r["gaia_dr4_err_rp_mag"])
        check(abp > 0 and abpe > 0 and arp > 0 and arpe > 0, f"{sid}: invalid Gaia BP/RP amplitudes")
        rpg = arp / ga
        rpge = rpg * math.hypot(arpe / arp, ge / ga)
        check(abs(rpg - float(r["gaia_dr4_arp_over_ag"])) < 0.005 and abs(rpge - float(r["gaia_dr4_arp_over_ag_err"])) < 0.005, f"{sid}: Gaia RP/G mismatch")
        check(rpg > 1.5 and (arp - ga) / math.hypot(arpe, ge) > 2.5, f"{sid}: Gaia RP not significantly redder than G")
        rpbp = arp / abp
        rpbpe = rpbp * math.hypot(arpe / arp, abpe / abp)
        check(abs(rpbp - float(r["gaia_dr4_arp_over_abp"])) < 0.03 and abs(rpbpe - float(r["gaia_dr4_arp_over_abp_err"])) < 0.03, f"{sid}: Gaia RP/BP mismatch")

        # Null f/2 subharmonic & cross-survey phase lock
        check(0.0 <= float(r["snr_f_half_primary_sc"]) < 2.5 and 0.0 <= float(r["gaia_dr4_snr_f_half"]) < 2.5, f"{sid}: f/2 not null")
        dphi, dphie = float(r["cross_survey_dphi_cyc"]), float(r["cross_survey_dphi_err_cyc"])
        check(dphie > 0 and abs(dphi) / dphie < 2.0, f"{sid}: cross-survey phase mismatch")

        # TESS localization & Western eRASS1 luminosity upper limit
        check(float(r["tess_primary_peak_px_snr"]) >= 15.0 and 0.0 <= float(r["tess_primary_offset_px"]) <= 0.25, f"{sid}: TESS primary localization failed")
        check(int(r["erass1_30as_hits"]) == 0 and int(r["erass1_0p5deg_sources"]) >= 20, f"{sid}: eRASS1 coverage/null check failed")
        fx10 = float(r["erass1_local_flux_p10_cgs"])
        lx10 = 4.0 * math.pi * ((dist_pc * PC_CM) ** 2) * fx10
        check(fx10 > 0 and abs(lx10 - float(r["erass1_Lx_p10_limit_erg_s"])) / lx10 < 0.03, f"{sid}: eRASS1 L_X mismatch")

        if sid == "3085872326447049344":
            ag, age = float(r["ztf_amp_g_mag"]), float(r["ztf_err_g_mag"])
            check(ag > 0 and age > 0, "GALEX J0745 non-positive ZTF g amplitude")
            agar = ag / pa
            agare = agar * math.hypot(age / ag, pe / pa)
            check(abs(agar - float(r["ztf_ag_over_ar"])) < 0.002 and abs(agare - float(r["ztf_ag_over_ar_err"])) < 0.002, "GALEX J0745 Ag/Ar mismatch")
            check(0.35 < agar < 0.60, "GALEX J0745 Ag/Ar outside reflection range")
            vst_p = float(r["gaia_dr4_vst_P_min"])
            check(500.0 < vst_p < 650.0, f"GALEX J0745 Gaia alias period unexpected: {vst_p}")
            check(abs(float(r["oe_sigma_2P_primary"])) < 2.0, "GALEX J0745 2P OE check failed")
            check(0.0 <= float(r["nearest_gaia_ztf_snr_sc"]) < 3.0, "GALEX J0745 neighbor ZTF null check failed")
        else:
            # GALEX J054714.2-392253 checks
            check(r["gaia_dr4_vst_P_min"] == "", "GALEX J0547 should have empty Gaia VST period")
            check(float(r["tess_second_peak_px_snr"]) >= 10.0 and 0.0 <= float(r["tess_second_offset_px"]) <= 0.25, "GALEX J0547 S87 check failed")
            check(0.05 < float(r["tess_crowdsap"]) < 0.15, "GALEX J0547 CROWDSAP mismatch")
            f_frac = float(r["tess_flux_semiampl_frac"])
            check(abs(f_frac * (2.5 / math.log(10.0)) - pa) < 0.002, "GALEX J0547 linear flux vs mag mismatch")
            pdphi, pdphie = float(r["gaia_only_pred_tess_dphi_cyc"]), float(r["gaia_only_pred_tess_err_cyc"])
            check(pdphie > 0 and abs(pdphi) / pdphie < 2.0, "GALEX J0547 Gaia-only forward prediction mismatch")

    # Verify phase_curves.csv & exact viewer_data reconciliation!
    pc = list(csv.DictReader((HERE / "phase_curves.csv").open()))
    check(len(pc) == 48, f"Expected 48 phase curve rows, got {len(pc)}")
    r745 = [x for x in pc if x["source_id"] == "3085872326447049344"]
    r547 = [x for x in pc if x["source_id"] == "4805297955811200384"]
    check(len(r745) == 24 and len(r547) == 24, "Expected 24 bins per candidate")

    for label, rows, ptp_expected, has_blue in [
        ("3085872326447049344", r745, float(cat[0]["primary_ptp_24bin_mag"]), True),
        ("4805297955811200384", r547, float(cat[1]["primary_ptp_24bin_mag"]), False),
    ]:
        ph = [float(x["phase"]) for x in rows]
        check(all(ph[i] < ph[i+1] for i in range(23)) and 0.0 < ph[0] < 0.05 and 0.95 < ph[-1] < 1.0, f"{label}: non-monotonic phase")
        mp = [float(x["dmag_primary"]) for x in rows]
        ep = [float(x["err_primary"]) for x in rows]
        check(all(e > 0 for e in ep), f"{label}: non-positive primary bin errors")
        check(abs((max(mp) - min(mp)) - ptp_expected) < 0.001, f"{label}: primary ptp mismatch")
        # Minimum light near phase 0/1 (larger mag) vs maximum light near phase 0.5 (smaller mag)
        min_light = max(m for p, m in zip(ph, mp) if p < 0.15 or p > 0.85)
        max_light = min(m for p, m in zip(ph, mp) if 0.35 < p < 0.65)
        check(min_light - max_light > 0.15, f"{label}: inverted or flat primary phase curve")
        if has_blue:
            mb = [float(x["dmag_blue"]) for x in rows]
            eb = [float(x["err_blue"]) for x in rows]
            check(all(e > 0 for e in eb), f"{label}: non-positive blue bin errors")
            check(abs((max(mb) - min(mb)) - float(cat[0]["ztf_ptp_g_24bin_mag"])) < 0.001, f"{label}: blue ptp mismatch")
            check((max(mp) - min(mp)) > 1.5 * (max(mb) - min(mb)), f"{label}: red curve not larger than blue curve")

    vs = parse_viewer_series(FINDING_MD)
    check(len(vs) == 3 and all(len(s) == 24 for s in vs), "Expected 3 viewer series of 24 points")
    for (vx, vy), row in zip(vs[0], r745):
        check(abs(vx - float(row["phase"])) < 0.0002 and abs(vy - float(row["dmag_primary"])) < 0.0002, "Viewer ZTF r mismatch")
    for (vx, vy), row in zip(vs[1], r745):
        check(abs(vx - float(row["phase"])) < 0.0002 and abs(vy - float(row["dmag_blue"])) < 0.0002, "Viewer ZTF g mismatch")
    for (vx, vy), row in zip(vs[2], r547):
        check(abs(vx - float(row["phase"])) < 0.0002 and abs(vy - float(row["dmag_primary"])) < 0.0002, "Viewer TESS S98 mismatch")

    # Verify controls.csv exact 13 unique rows & excluded Gaia DR4 targets
    ctrl = list(csv.DictReader((HERE / "controls.csv").open()))
    check(len(ctrl) == 13, f"Expected 13 controls, got {len(ctrl)}")
    c_ids = [r["gaia_source_id"] for r in ctrl]
    check(len(set(c_ids)) == 13 and set(c_ids).isdisjoint(expected_sids), "Duplicate or candidate-overlapping ID in controls.csv")
    excl_found = {r["gaia_source_id"] for r in ctrl if r["category"] == "EXCLUDED_PRIOR_GAIA_DR4_PERIOD"}
    check(excl_found == excluded_prior_sids, f"Excluded Gaia DR4 prior-period IDs mismatch: {excl_found}")
    cat_counts: dict[str, int] = {}
    for r in ctrl:
        cat_counts[r["category"]] = cat_counts.get(r["category"], 0) + 1
        ra, dec, per = float(r["ra_deg"]), float(r["dec_deg"]), float(r["period_min"])
        check(0.0 <= ra <= 360.0 and -90.0 <= dec <= 90.0 and per > 0.0, f"Invalid control row {r['record_id']}")
    check(cat_counts.get("BLIND_RECOVERY_KNOWN_REFLECTION", 0) == 3, f"Expected 3 known reflection binaries, got {cat_counts}")
    check(cat_counts.get("PROPOSED_RECLASSIFICATION", 0) == 1, f"Expected 1 proposed reclassification, got {cat_counts}")
    check(cat_counts.get("NEIGHBOR_BLEND_NULL", 0) == 2, f"Expected 2 neighbor null checks, got {cat_counts}")

    print("ALL CHECKS PASSED: 2 short-period compact binary candidates, Babusiaux dust, unblended Gaia RP/G & ZTF Ag/Ar, eRASS1 L_X limits, 48 phase bins, viewer sync, and 13 unique controls verified.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
