#!/usr/bin/env python3
"""
Standalone Python 3 standard-library consistency verifier for:
  gaia-dr4-euclid-planet-nine-exclusion

Scope: verifies arithmetic integrity, finite numeric bounds, cross-table identity
and per-tile reconciliation, distinct MPC associations, empirical bright/faint
recovery bins, and archived control ledgers directly from the six attached CSV
tables. This script verifies the published derived tables; it does not re-run the
upstream Gaia scan-law propagation, maximum-likelihood transit fit, or multi-survey
exposure extraction.

Uses explicit runtime checks (never `assert`) so every check remains active under
`python3 -O`.
"""
from __future__ import annotations

import csv
import math
import pathlib
import statistics
import sys

HERE = pathlib.Path(__file__).resolve().parent

TOTAL_POP = 100_000
PRE_EXCLUDED = 78_260
REMAINING = 21_740
VALID_TIERS = {"nat_uncapped", "bulge_rerun_2062", "dense_no_bright_p9", "timeout_zeroed"}
VALID_ZONES = {"EUCLID_WIDE", "NORTH_APHELION", "DEEP_SOUTH_CAP"}
EXPECTED_FIVE_MISSED = {
    "(28978) Ixion",
    "(55636) 2002 TX300",
    "(136108) Haumea",
    "(308193) 2005 CB79",
    "(444030) 2004 NT33",
}


def fail(msg: str) -> None:
    print(f"FAIL: {msg}", file=sys.stderr)
    raise SystemExit(1)


def check(cond: bool, msg: str) -> None:
    if not cond:
        fail(msg)


def parse_finite(val: str, label: str) -> float:
    try:
        x = float(val)
    except ValueError:
        fail(f"{label}: non-numeric value {val!r}")
    if not math.isfinite(x):
        fail(f"{label}: non-finite value {val!r}")
    return x


def parse_prob(val: str, label: str) -> float:
    x = parse_finite(val, label)
    if not (0.0 <= x <= 1.0):
        fail(f"{label}: probability {x} outside [0, 1]")
    return x


def check_close(actual: float, expected: float, tol: float, label: str) -> None:
    if not (math.isfinite(actual) and math.isfinite(expected)):
        fail(f"{label}: non-finite comparison ({actual}, {expected})")
    if abs(actual - expected) > tol:
        fail(f"{label}: got {actual:.6f}, expected {expected:.6f} (tol {tol})")


def wilson_ci(k: int, n: int, z: float = 1.959963984540054) -> tuple[float, float]:
    p = k / n
    denom = 1.0 + z * z / n
    center = (p + z * z / (2.0 * n)) / denom
    half = (z * math.sqrt((p * (1.0 - p) + z * z / (4.0 * n)) / n)) / denom
    return center - half, center + half


def load_csv(name: str) -> list[dict[str, str]]:
    path = HERE / name
    if not path.is_file():
        fail(f"Missing required data file: {name}")
    with path.open("r", encoding="utf-8", newline="") as fh:
        rows = list(csv.DictReader(fh))
    if not rows:
        fail(f"Empty CSV file: {name}")
    return rows


def main() -> int:
    tiles = load_csv("gaia_dr4_tiles_3072.csv")
    gaia_orbs = load_csv("gaia_dr4_active_orbits.csv")
    multi_orbs = load_csv("euclid_multisurvey_orbits_1106.csv")
    rec23 = load_csv("recovered_outer_ss_23.csv")
    cal70 = load_csv("real_tno_calibration_70.csv")
    ctrls = load_csv("null_and_injection_controls.csv")

    # 1. Tile table integrity, 4-way tier partition, and exact sky area
    check(len(tiles) == 3072, f"Expected 3,072 tiles, got {len(tiles)}")
    tier_counts: dict[str, int] = {k: 0 for k in VALID_TIERS}
    tile_info: dict[int, dict[str, float | int | str]] = {}
    area_tot = 0.0
    n_rem_total = n_rem_v204 = n_rem_v210 = n_rem_south = n_rem_gal20 = 0
    n_orph_tot = n_paired_tot = n_links_raw = 0
    zeroed_orbits_tot = zeroed_orbits_v204 = 0

    for r in tiles:
        tid = int(r["tile_id"])
        check(0 <= tid < 3072 and tid not in tile_info, f"Invalid/duplicate tile_id {tid}")
        tier = r["tile_tier"]
        check(tier in VALID_TIERS, f"Invalid tile_tier {tier!r} on tile {tid}")
        tier_counts[tier] += 1

        ra_t = parse_finite(r["ra_deg"], f"tile {tid} ra")
        dec_t = parse_finite(r["dec_deg"], f"tile {tid} dec")
        check(0.0 <= ra_t <= 360.0 and -90.0 <= dec_t <= 90.0, f"Tile {tid} coords out of range")
        area_t = parse_finite(r["area_deg2"], f"tile {tid} area")
        check(area_t > 0.0, f"Non-positive area on tile {tid}")
        area_tot += area_t

        rem_t = int(r["n_rem_total"])
        rem_v204 = int(r["n_rem_v204"])
        rem_v210 = int(r["n_rem_v210"])
        rem_s = int(r["n_rem_south"])
        rem_g = int(r["n_rem_gal20"])
        n_rem_total += rem_t
        n_rem_v204 += rem_v204
        n_rem_v210 += rem_v210
        n_rem_south += rem_s
        n_rem_gal20 += rem_g
        n_orph_tot += int(r["n_orph"])
        n_paired_tot += int(r["n_paired"])
        n_links_raw += int(r["n_links"])

        if tier == "timeout_zeroed":
            zeroed_orbits_tot += rem_t
            zeroed_orbits_v204 += rem_v204

        tile_info[tid] = {
            "tier": tier,
            "p_emp80_2062_nom": parse_finite(r["p_emp80_2062_nom"], f"tile {tid} p_emp80_nom"),
            "p_emp80_2062_blue": parse_finite(r["p_emp80_2062_blue"], f"tile {tid} p_emp80_blue"),
            "p_syn_2062_nom": parse_finite(r["p_syn_2062_nom"], f"tile {tid} p_syn_nom"),
            "p_syn_2062_blue": parse_finite(r["p_syn_2062_blue"], f"tile {tid} p_syn_blue"),
            "p_full_syn_nom": parse_finite(r["p_full_syn_nom"], f"tile {tid} p_full_syn_nom"),
        }

    check(tier_counts["nat_uncapped"] == 2010, f"Expected 2,010 nat_uncapped tiles, got {tier_counts['nat_uncapped']}")
    check(tier_counts["bulge_rerun_2062"] == 140, f"Expected 140 bulge_rerun tiles, got {tier_counts['bulge_rerun_2062']}")
    check(tier_counts["dense_no_bright_p9"] == 911, f"Expected 911 dense_no_bright_p9 tiles, got {tier_counts['dense_no_bright_p9']}")
    check(tier_counts["timeout_zeroed"] == 11, f"Expected 11 timeout_zeroed tiles, got {tier_counts['timeout_zeroed']}")
    check_close(area_tot, 41252.96, 0.01, "Full-sky exact area (deg2)")
    check(n_rem_total == REMAINING, f"Remaining total {n_rem_total} != {REMAINING}")
    check(n_rem_v204 == 3108, f"Remaining V<=20.4 {n_rem_v204} != 3108")
    check(n_rem_v210 == 4492, f"Remaining V<=21.0 {n_rem_v210} != 4492")
    check(n_rem_south == 1976, f"Remaining Dec<-30 {n_rem_south} != 1976")
    check(n_rem_gal20 == 8791, f"Remaining |b|<=20 {n_rem_gal20} != 8791")
    check(zeroed_orbits_tot == 561 and zeroed_orbits_v204 == 436, f"11 zeroed tiles orbits: {zeroed_orbits_tot}/{zeroed_orbits_v204}")
    check(n_orph_tot == 2_045_850_690 and n_paired_tot == 42_306_457 and n_links_raw == 29, "Tile telemetry workload mismatch")

    # 2. Calibration table (70 MPC bodies at r >= 38 au, V <= 21.2 on 2017-01-01)
    check(len(cal70) == 70, f"Expected 70 calibration rows, got {len(cal70)}")
    cal_names: set[str] = set()
    missed_bright_names: set[str] = set()
    b1_rec = b1_tot = b2_rec = b2_tot = b3_rec = b3_tot = 0
    bright_tr: list[float] = []
    for r in cal70:
        nm = r["name"].strip()
        check(bool(nm) and nm not in cal_names, f"Blank or duplicate calibration name {nm!r}")
        cal_names.add(nm)
        v = parse_finite(r["V_2017"], f"cal {nm} V_2017")
        dist = parse_finite(r["r_2017"], f"cal {nm} r_2017")
        check(10.0 <= v <= 21.2, f"Calibration {nm} V_2017={v} outside [10, 21.2]")
        check(dist >= 38.0, f"Calibration {nm} r_2017={dist} < 38.0 au")
        rec = int(r["recovered"])
        check(rec in (0, 1), f"Invalid recovered flag {rec}")
        if v <= 20.5:
            b1_tot += 1
            if rec:
                b1_rec += 1
                bright_tr.append(parse_prob(r["emp_transit_frac"], f"cal {nm} emp_transit_frac"))
            else:
                missed_bright_names.add(nm)
        elif v <= 20.8:
            b2_tot += 1
            b2_rec += rec
        else:
            b3_tot += 1
            b3_rec += rec

    check((b1_rec, b1_tot) == (20, 25), f"V<=20.5 bin {b1_rec}/{b1_tot} != 20/25")
    check((b2_rec, b2_tot) == (1, 18), f"20.5<V<=20.8 bin {b2_rec}/{b2_tot} != 1/18")
    check((b3_rec, b3_tot) == (1, 27), f"20.8<V<=21.2 bin {b3_rec}/{b3_tot} != 1/27")
    check(missed_bright_names == EXPECTED_FIVE_MISSED, f"Unexpected missed bright set: {missed_bright_names}")
    check_close(statistics.median(bright_tr), 0.938, 0.002, "Median bright recovered transit fraction")

    emp_bright_rate = b1_rec / b1_tot
    w_lo, w_hi = wilson_ci(b1_rec, b1_tot)
    scale_emp = emp_bright_rate / 0.995
    scale_lo = w_lo / 0.995
    scale_hi = w_hi / 0.995

    # 3. Active Gaia DR4 orbits: range, monotonicity, per-tile reconciliation, and tier totals
    check(len(gaia_orbs) == 3976, f"Expected 3,976 active Gaia orbits, got {len(gaia_orbs)}")
    gaia_by_id: dict[int, dict[str, float | int | str]] = {}
    per_tile_acc: dict[int, list[float]] = {tid: [0.0, 0.0, 0.0, 0.0, 0.0] for tid in range(3072)}

    tot_emp80_2062_nom = tot_emp80_2062_blue = 0.0
    tot_syn_2062_nom = tot_syn_2062_blue = 0.0
    tot_nat_emp80_nom = tot_nat_emp80_blue = 0.0
    tot_nat_syn_nom = tot_nat_syn_blue = 0.0
    tot_bulge140_emp80 = tot_bulge140_syn = 0.0
    tot_bulge140_gt2062_syn = tot_bulge140_edge_syn = tot_bulge140_edge_emp = 0.0
    tot_unclip_syn_nom = tot_unclip_syn_blue = tot_full_syn_nom = 0.0

    reg_v204_emp = reg_v204_syn = reg_v204_full = reg_v204_emp_b = reg_v204_nat_emp = 0.0
    reg_south_emp = reg_south_syn = reg_south_full = reg_south_emp_b = reg_south_nat_emp = 0.0
    reg_gal20_emp = reg_gal20_syn = reg_gal20_full = reg_gal20_emp_b = reg_gal20_nat_emp = 0.0

    for r in gaia_orbs:
        oid = int(r["orbit_index"])
        tid = int(r["tile_id"])
        tier = r["tile_tier"]
        check(oid not in gaia_by_id, f"Duplicate orbit_index {oid}")
        check(tid in tile_info and tile_info[tid]["tier"] == tier, f"Tile tier mismatch for orbit {oid}")
        ra = parse_finite(r["ra"], f"orbit {oid} ra")
        dec = parse_finite(r["dec"], f"orbit {oid} dec")
        v = parse_finite(r["V"], f"orbit {oid} V")
        r_au = parse_finite(r["R_au"], f"orbit {oid} R_au")
        abs_b = parse_finite(r["abs_b"], f"orbit {oid} abs_b")
        check(0.0 <= ra <= 360.0 and -90.0 <= dec <= 90.0 and 0.0 <= abs_b <= 90.0, f"Orbit {oid} coords invalid")
        check(10.0 <= v <= 30.0 and r_au >= 150.0, f"Orbit {oid} V={v}, R={r_au} out of valid P9 range")

        pf_n = parse_prob(r["p_full_syn_nom"], f"orbit {oid} p_full_syn_nom")
        pf_b = parse_prob(r["p_full_syn_blue"], f"orbit {oid} p_full_syn_blue")
        ps_n = parse_prob(r["p_syn_2062_nom"], f"orbit {oid} p_syn_2062_nom")
        ps_b = parse_prob(r["p_syn_2062_blue"], f"orbit {oid} p_syn_2062_blue")
        pe_n = parse_prob(r["p_emp80_2062_nom"], f"orbit {oid} p_emp80_2062_nom")
        pe_b = parse_prob(r["p_emp80_2062_blue"], f"orbit {oid} p_emp80_2062_blue")
        check(pf_n > 0.0 or pf_b > 0.0, f"Zero-weight row {oid} in gaia_dr4_active_orbits.csv")
        check(pf_b <= pf_n + 1e-4 and ps_b <= ps_n + 1e-4 and pe_b <= pe_n + 1e-4, f"Color monotonicity failed on orbit {oid}")
        check_close(pe_n, ps_n * scale_emp, 2e-5, f"Empirical 80% scaling mismatch on orbit {oid}")
        check_close(pe_b, ps_b * scale_emp, 2e-5, f"Empirical 80% blue scaling mismatch on orbit {oid}")

        if tier == "timeout_zeroed":
            check(ps_n == 0.0 and pe_n == 0.0, f"Nonzero adopted prob in timed-out tile {tid}")
        elif tier == "bulge_rerun_2062" and v > 20.62:
            check(ps_n == 0.0 and pe_n == 0.0, f"Uncut V>20.62 orbit {oid} in bulge rerun tile {tid}")
            tot_bulge140_gt2062_syn += pf_n
        elif tier == "bulge_rerun_2062" and 20.50 < v <= 20.62:
            tot_bulge140_edge_syn += ps_n
            tot_bulge140_edge_emp += pe_n

        per_tile_acc[tid][0] += pe_n
        per_tile_acc[tid][1] += pe_b
        per_tile_acc[tid][2] += ps_n
        per_tile_acc[tid][3] += ps_b
        per_tile_acc[tid][4] += pf_n

        tot_emp80_2062_nom += pe_n
        tot_emp80_2062_blue += pe_b
        tot_syn_2062_nom += ps_n
        tot_syn_2062_blue += ps_b
        tot_full_syn_nom += pf_n
        if tier in ("nat_uncapped", "bulge_rerun_2062"):
            tot_unclip_syn_nom += pf_n
            tot_unclip_syn_blue += pf_b
        if tier == "nat_uncapped":
            tot_nat_emp80_nom += pe_n
            tot_nat_emp80_blue += pe_b
            tot_nat_syn_nom += ps_n
            tot_nat_syn_blue += ps_b
        elif tier == "bulge_rerun_2062":
            tot_bulge140_emp80 += pe_n
            tot_bulge140_syn += ps_n

        if v <= 20.4:
            reg_v204_emp += pe_n; reg_v204_syn += ps_n; reg_v204_full += pf_n; reg_v204_emp_b += pe_b
            if tier == "nat_uncapped": reg_v204_nat_emp += pe_n
        if dec < -30.0:
            reg_south_emp += pe_n; reg_south_syn += ps_n; reg_south_full += pf_n; reg_south_emp_b += pe_b
            if tier == "nat_uncapped": reg_south_nat_emp += pe_n
        if abs_b <= 20.0:
            reg_gal20_emp += pe_n; reg_gal20_syn += ps_n; reg_gal20_full += pf_n; reg_gal20_emp_b += pe_b
            if tier == "nat_uncapped": reg_gal20_nat_emp += pe_n

        gaia_by_id[oid] = {
            "tile_id": tid, "tier": tier, "ra": ra, "dec": dec, "V": v, "R_au": r_au,
            "p_syn_2062": ps_n, "p_emp80_2062": pe_n, "p_unclip_nom": pf_n if tier in ("nat_uncapped", "bulge_rerun_2062") else 0.0,
        }

    # Per-tile exact reconciliation (prevents equal-and-opposite errors across tiles)
    for tid in range(3072):
        ti = tile_info[tid]
        acc = per_tile_acc[tid]
        check_close(acc[0], float(ti["p_emp80_2062_nom"]), 2e-3, f"Per-tile emp80_nom mismatch on tile {tid}")
        check_close(acc[1], float(ti["p_emp80_2062_blue"]), 2e-3, f"Per-tile emp80_blue mismatch on tile {tid}")
        check_close(acc[2], float(ti["p_syn_2062_nom"]), 2e-3, f"Per-tile syn_nom mismatch on tile {tid}")
        check_close(acc[3], float(ti["p_syn_2062_blue"]), 2e-3, f"Per-tile syn_blue mismatch on tile {tid}")
        check_close(acc[4], float(ti["p_full_syn_nom"]), 2e-3, f"Per-tile full_syn_nom mismatch on tile {tid}")

    # Verify Gaia DR4 model hierarchy (tight tolerances matching published precision)
    check_close(tot_emp80_2062_nom, 2369.81, 0.05, "Adopted emp80 G<=20.62 nominal orbits")
    check_close(100.0 * tot_emp80_2062_nom / REMAINING, 10.90, 0.01, "Adopted emp80 nominal pct")
    check_close(100.0 * (tot_syn_2062_nom * scale_lo) / REMAINING, 8.29, 0.01, "Adopted emp80 Wilson 95% low")
    check_close(100.0 * (tot_syn_2062_nom * scale_hi) / REMAINING, 12.42, 0.01, "Adopted emp80 Wilson 95% high")
    check_close(100.0 * (PRE_EXCLUDED + tot_emp80_2062_nom) / TOTAL_POP, 80.63, 0.01, "Adopted emp80 cumulative pct")
    check_close(tot_emp80_2062_blue, 1963.43, 0.05, "Adopted emp80 methane-blue orbits")
    check_close(100.0 * tot_emp80_2062_blue / REMAINING, 9.03, 0.01, "Adopted emp80 methane-blue pct")

    check_close(tot_nat_emp80_nom, 984.91, 0.05, "Primary 2,010 tiles emp80 orbits")
    check_close(100.0 * tot_nat_emp80_nom / REMAINING, 4.53, 0.01, "Primary 2,010 tiles emp80 pct")
    check_close(100.0 * (tot_nat_syn_nom * scale_lo) / REMAINING, 3.45, 0.01, "Primary 2,010 tiles Wilson 95% low")
    check_close(100.0 * (tot_nat_syn_nom * scale_hi) / REMAINING, 5.16, 0.01, "Primary 2,010 tiles Wilson 95% high")
    check_close(tot_nat_emp80_blue, 800.08, 0.05, "Primary 2,010 tiles emp80 blue orbits")
    check_close(100.0 * tot_nat_emp80_blue / REMAINING, 3.68, 0.01, "Primary 2,010 tiles emp80 blue pct")
    check_close(tot_nat_syn_nom, 1224.98, 0.05, "Primary 2,010 tiles synth99.5 orbits")
    check_close(100.0 * tot_nat_syn_nom / REMAINING, 5.63, 0.01, "Primary 2,010 tiles synth99.5 pct")
    check_close(100.0 * tot_nat_syn_blue / REMAINING, 4.58, 0.01, "Primary 2,010 tiles synth99.5 blue pct")
    check_close(tot_bulge140_emp80, 1384.90, 0.05, "140 bulge reruns emp80 orbits")
    check_close(tot_bulge140_syn, 1722.47, 0.05, "140 bulge reruns synth99.5 orbits")
    check_close(tot_bulge140_gt2062_syn, 10.77, 0.05, "140 bulge reruns excluded V>20.62 orbits")
    check_close(tot_bulge140_edge_syn, 69.14, 0.05, "140 bulge reruns V=20.50-20.62 synth orbits")
    check_close(tot_bulge140_edge_emp, 55.59, 0.05, "140 bulge reruns V=20.50-20.62 emp80 orbits")

    check_close(tot_syn_2062_nom, 2947.46, 0.05, "Synth99.5 G<=20.62 nominal orbits")
    check_close(100.0 * tot_syn_2062_nom / REMAINING, 13.56, 0.01, "Synth99.5 G<=20.62 nominal pct")
    check_close(tot_syn_2062_blue, 2442.01, 0.05, "Synth99.5 G<=20.62 blue orbits")
    check_close(100.0 * tot_syn_2062_blue / REMAINING, 11.23, 0.01, "Synth99.5 G<=20.62 blue pct")
    check_close(tot_unclip_syn_nom, 2958.23, 0.05, "Synth99.5 unclipped nominal orbits")
    check_close(tot_full_syn_nom, 3413.95, 0.05, "Full-sky synth99.5 scenario orbits")
    check_close(100.0 * tot_full_syn_nom / REMAINING, 15.70, 0.01, "Full-sky synth99.5 scenario pct")
    check_close(100.0 * (tot_full_syn_nom * scale_emp) / REMAINING, 12.63, 0.01, "Full-sky emp80 scenario pct")

    # Regional percentages (tight 0.01 tolerance matching published precision)
    check_close(100.0 * reg_v204_emp / n_rem_v204, 68.78, 0.01, "Bright V<=20.4 emp80 pct")
    check_close(100.0 * reg_v204_emp_b / n_rem_v204, 63.16, 0.01, "Bright V<=20.4 emp80 methane pct")
    check_close(100.0 * reg_v204_syn / n_rem_v204, 85.54, 0.01, "Bright V<=20.4 synth99.5 pct")
    check_close(100.0 * reg_v204_nat_emp / n_rem_v204, 27.95, 0.01, "Bright V<=20.4 2010-tile emp80 pct")
    check_close(100.0 * reg_v204_full / n_rem_v204, 99.50, 0.01, "Bright V<=20.4 full-sky synth pct")
    check_close(100.0 * reg_south_emp / n_rem_south, 51.63, 0.01, "Deep South emp80 pct")
    check_close(100.0 * reg_south_emp_b / n_rem_south, 44.59, 0.01, "Deep South emp80 methane pct")
    check_close(100.0 * reg_south_syn / n_rem_south, 64.21, 0.01, "Deep South synth99.5 pct")
    check_close(100.0 * reg_south_nat_emp / n_rem_south, 36.82, 0.01, "Deep South 2010-tile emp80 pct")
    check_close(100.0 * reg_gal20_emp / n_rem_gal20, 14.19, 0.01, "Galactic plane emp80 pct")
    check_close(100.0 * reg_gal20_emp_b / n_rem_gal20, 11.86, 0.01, "Galactic plane emp80 methane pct")
    check_close(100.0 * reg_gal20_syn / n_rem_gal20, 17.65, 0.01, "Galactic plane synth99.5 pct")
    check_close(100.0 * reg_gal20_nat_emp / n_rem_gal20, 0.17, 0.01, "Galactic plane 2010-tile emp80 pct")

    # 4. Deeper 1,106-orbit Euclid DR1-Foundation + multi-survey union (exact identity + true PS1/Gaia ablations)
    check(len(multi_orbs) == 1106, f"Expected 1,106 deep-search orbits, got {len(multi_orbs)}")
    seen_b: set[int] = set()
    zone_counts: dict[str, int] = {z: 0 for z in VALID_ZONES}
    inc_emp_nops1_ng = inc_emp_nops1_wg = inc_emp_full = 0.0
    inc_syn_nops1_ng = inc_syn_nops1_wg = inc_syn_nogaia = inc_syn_full = 0.0
    inc_unclip_harm_nom = inc_unclip_harm_blue = inc_unclip_asrun_cons = inc_unclip_asrun_g2 = 0.0
    ovl_unclip_harm = ovl_unclip_asrun_cons = ovl_unclip_asrun_g2 = ovl_emp_harm = 0.0
    inc_deep_v_gt_22 = 0.0
    b_standalone_harm = b_standalone_cons = b_standalone_g2 = 0.0

    for r in multi_orbs:
        oid = int(r["orbit_index"])
        tid = int(r["tile_id"])
        tier = r["tile_tier"]
        zone = r["zone"]
        check(oid not in seen_b, f"Duplicate orbit_index {oid} in deep table")
        seen_b.add(oid)
        check(zone in VALID_ZONES and tier in VALID_TIERS and tier != "timeout_zeroed", f"Invalid zone/tier on orbit {oid}")
        check(tile_info[tid]["tier"] == tier, f"Deep tile_tier mismatch on orbit {oid}")
        zone_counts[zone] += 1

        ra = parse_finite(r["ra"], f"deep {oid} ra")
        dec = parse_finite(r["dec"], f"deep {oid} dec")
        v = parse_finite(r["V"], f"deep {oid} V")
        r_au = parse_finite(r["R_au"], f"deep {oid} R_au")
        abs_b = parse_finite(r["abs_b"], f"deep {oid} abs_b")
        check(0.0 <= ra <= 360.0 and -90.0 <= dec <= 90.0 and 0.0 <= abs_b <= 90.0, f"Deep orbit {oid} coords invalid")
        check(10.0 <= v <= 30.0 and r_au >= 150.0, f"Deep orbit {oid} V={v}, R={r_au} out of range")

        pa_syn = parse_prob(r["p_a_syn_2062"], f"deep {oid} p_a_syn_2062")
        pa_emp = parse_prob(r["p_a_emp80_2062"], f"deep {oid} p_a_emp80_2062")
        pa_unc = parse_prob(r["p_a_unclip_nom"], f"deep {oid} p_a_unclip_nom")
        pa_unc_b = parse_prob(r["p_a_unclip_blue"], f"deep {oid} p_a_unclip_blue")
        if oid in gaia_by_id:
            g = gaia_by_id[oid]
            check(int(g["tile_id"]) == tid, f"Cross-table tile_id mismatch on orbit {oid}")
            check_close(ra, float(g["ra"]), 1e-2, f"Cross-table ra mismatch on orbit {oid}")
            check_close(dec, float(g["dec"]), 1e-2, f"Cross-table dec mismatch on orbit {oid}")
            check_close(v, float(g["V"]), 1e-2, f"Cross-table V mismatch on orbit {oid}")
            check_close(r_au, float(g["R_au"]), 0.2, f"Cross-table R_au mismatch on orbit {oid}")
            check_close(pa_syn, float(g["p_syn_2062"]), 2e-5, f"Cross-table p_a_syn mismatch on orbit {oid}")
            check_close(pa_emp, float(g["p_emp80_2062"]), 2e-5, f"Cross-table p_a_emp mismatch on orbit {oid}")
        else:
            check(pa_syn == 0.0 and pa_emp == 0.0 and pa_unc == 0.0, f"Nonzero Gaia prob on deep orbit {oid} absent from active table")

        pb_n1_ng = parse_prob(r["p_b_nops1_nogaia"], f"deep {oid} p_b_nops1_nogaia")
        pb_n1_wg = parse_prob(r["p_b_nops1_withgaia"], f"deep {oid} p_b_nops1_withgaia")
        pb_ng = parse_prob(r["p_b_nogaia"], f"deep {oid} p_b_nogaia")
        pb_hn = parse_prob(r["p_b_harm_nom"], f"deep {oid} p_b_harm_nom")
        pb_hb = parse_prob(r["p_b_harm_blue"], f"deep {oid} p_b_harm_blue")
        pb_ac = parse_prob(r["p_b_asrun_cons"], f"deep {oid} p_b_asrun_cons")
        pb_ag = parse_prob(r["p_b_asrun_g2"], f"deep {oid} p_b_asrun_g2")

        b_standalone_harm += pb_hn
        b_standalone_cons += pb_ac
        b_standalone_g2 += pb_ag
        ovl_unclip_harm += min(pa_unc, pb_hn)
        ovl_emp_harm += min(pa_emp, pb_hn)
        ovl_unclip_asrun_cons += min(pa_unc, pb_ac)
        ovl_unclip_asrun_g2 += min(pa_unc, pb_ag)
        if v > 22.0:
            inc_deep_v_gt_22 += max(pa_emp, pb_hn) - pa_emp

        inc_emp_nops1_ng += max(pa_emp, pb_n1_ng) - pa_emp
        inc_emp_nops1_wg += max(pa_emp, pb_n1_wg) - pa_emp
        inc_emp_full += max(pa_emp, pb_hn) - pa_emp
        inc_syn_nops1_ng += max(pa_syn, pb_n1_ng) - pa_syn
        inc_syn_nops1_wg += max(pa_syn, pb_n1_wg) - pa_syn
        inc_syn_nogaia += max(pa_syn, pb_ng) - pa_syn
        inc_syn_full += max(pa_syn, pb_hn) - pa_syn
        inc_unclip_harm_nom += max(pa_unc, pb_hn) - pa_unc
        inc_unclip_harm_blue += max(pa_unc_b, pb_hb) - pa_unc_b
        inc_unclip_asrun_cons += max(pa_unc, pb_ac) - pa_unc
        inc_unclip_asrun_g2 += max(pa_unc, pb_ag) - pa_unc

    check(zone_counts == {"EUCLID_WIDE": 84, "NORTH_APHELION": 798, "DEEP_SOUTH_CAP": 224}, f"Zone counts mismatch: {zone_counts}")
    check_close(inc_emp_nops1_ng, 6.31, 0.05, "Emp80 + PS1-free & Gaia-free increment")
    check_close(inc_emp_nops1_wg, 14.83, 0.05, "Emp80 + PS1-free (with Gaia) increment")
    check_close(inc_emp_full, 71.43, 0.05, "Emp80 + full harmonized increment")
    check_close(inc_syn_nops1_ng, 6.26, 0.05, "Synth99.5 + PS1-free & Gaia-free increment")
    check_close(inc_syn_nops1_wg, 14.23, 0.05, "Synth99.5 + PS1-free (with Gaia) increment")
    check_close(inc_syn_nogaia, 63.61, 0.05, "Synth99.5 + Gaia-free increment")
    check_close(inc_syn_full, 70.83, 0.05, "Synth99.5 G<=20.62 + full harmonized increment")
    check_close(tot_syn_2062_nom + inc_syn_full, 3018.28, 0.05, "Synth99.5 G<=20.62 + full harmonized total")
    check_close(tot_unclip_syn_nom + inc_unclip_harm_nom, 3028.69, 0.05, "Unclipped harmonized total")
    check_close(100.0 * (tot_unclip_syn_blue + inc_unclip_harm_blue) / REMAINING, 11.60, 0.01, "Unclipped blue harmonized pct (exact 11.60%)")
    check_close(b_standalone_cons, 215.82, 0.05, "Deep standalone conservative")
    check_close(b_standalone_g2, 323.33, 0.05, "Deep standalone G2")
    check_close(100.0 * ovl_unclip_asrun_cons / b_standalone_cons, 58.84, 0.05, "As-run conservative max-overlap share")
    check_close(100.0 * ovl_unclip_harm / b_standalone_harm, 64.35, 0.05, "Harmonized unclipped max-overlap share")
    check_close(100.0 * ovl_emp_harm / b_standalone_harm, 63.86, 0.05, "Harmonized adopted-emp max-overlap share")
    check_close(inc_deep_v_gt_22, 1.25, 0.05, "Full simplified deep increment at V > 22")

    # 5. All 23 MPC-associated Gaia DR4 tracks (distinct names, MPC separations, XC26 chronology)
    check(len(rec23) == 23, f"Expected 23 recovered bodies, got {len(rec23)}")
    rec_names: set[str] = set()
    r_vals: list[float] = []
    g_vals: list[float] = []
    rms_vals: list[float] = []
    sep_vals: list[float] = []
    dg_vals: list[float] = []
    in_cal_cnt = 0
    saw_xc26 = False

    for r in rec23:
        nm = r["name"].strip()
        check(bool(nm) and nm not in rec_names, f"Blank or duplicate recovered name {nm!r}")
        rec_names.add(nm)
        check(r["match_source"] == "MPC_Distant", f"Unexpected match_source {r['match_source']!r} on {nm}")
        sep = parse_finite(r["match_sep_arcsec"], f"rec {nm} match_sep")
        ep = parse_finite(r["fit_epoch_yr"], f"rec {nm} fit_epoch_yr")
        rf = parse_finite(r["r_fit_au"], f"rec {nm} r_fit_au")
        gm = parse_finite(r["G_med"], f"rec {nm} G_med")
        mv = parse_finite(r["mpc_V_2017"], f"rec {nm} mpc_V_2017")
        mr = parse_finite(r["mpc_r_2017"], f"rec {nm} mpc_r_2017")
        rms = parse_finite(r["rms_2d_mas"], f"rec {nm} rms_2d_mas")
        check(0.0 <= sep <= 600.0 and rf >= 38.0 and rms > 0.0, f"Invalid values on {nm}")
        in_cal = int(r["in_70_cal_sample"])
        check((nm in cal_names) == (in_cal == 1), f"Calibration membership flag mismatch on {nm}")
        in_cal_cnt += in_cal
        if nm == "(482824) 2013 XC26":
            saw_xc26 = True
            check(ep < 2017.0 and rf > 38.0 and mr < 38.0, f"2013 XC26 chronology check failed: epoch={ep}, r_fit={rf}, r_2017={mr}")
        r_vals.append(rf); g_vals.append(gm); rms_vals.append(rms); sep_vals.append(sep); dg_vals.append(gm - mv)

    check(saw_xc26 and in_cal_cnt == 22, f"Expected 22 in 70-TNO calibration + 2013 XC26, got {in_cal_cnt}")
    check_close(min(r_vals), 38.02, 0.01, "Min r_fit (au)")
    check_close(max(r_vals), 96.23, 0.01, "Max r_fit (au)")
    check_close(min(g_vals), 17.23, 0.01, "Min G_med")
    check_close(max(g_vals), 20.63, 0.01, "Max G_med")
    check_close(min(rms_vals), 61.1, 0.1, "Min 2D RMS (mas)")
    check_close(statistics.median(rms_vals), 72.5, 0.1, "Median 2D RMS (mas)")
    check_close(max(rms_vals), 118.2, 0.1, "Max 2D RMS (mas)")
    check_close(min(sep_vals), 7.54, 0.05, "Min MPC sep (arcsec)")
    check_close(statistics.median(sep_vals), 83.58, 0.05, "Median MPC sep (arcsec)")
    check_close(max(sep_vals), 210.75, 0.05, "Max MPC sep (arcsec)")
    check_close(statistics.median(dg_vals), 0.004, 0.002, "Median G - V_2017")
    check_close(statistics.mean(dg_vals), 0.043, 0.002, "Mean G - V_2017")

    # 6. Archived null, synthetic injection, and alert controls
    gaia_null_rows = [r for r in ctrls if r["campaign"] in ("gaia_dr4_prescale_null", "gaia_dr4_allsky_null")]
    gaia_null_n = sum(int(r["n_tested"]) for r in gaia_null_rows)
    gaia_null_f = sum(int(r["n_passed_or_false"]) for r in gaia_null_rows)
    gaia_null_regions = len({r["unit_or_field"] for r in gaia_null_rows})
    check(gaia_null_n == 65 and gaia_null_f == 0 and gaia_null_regions == 25,
          f"Gaia archived nulls mismatch: {gaia_null_f}/{gaia_null_n} across {gaia_null_regions} regions")

    multi_null_rows = [r for r in ctrls if r["campaign"] in ("euclid_wide_null", "euclid_deep_null", "multisurvey_b2_null", "multisurvey_prescale_null")]
    multi_null_n = sum(int(r["n_tested"]) for r in multi_null_rows)
    multi_null_f = sum(int(r["n_passed_or_false"]) for r in multi_null_rows)
    check(multi_null_n == 287 and multi_null_f == 0, f"Deep nulls mismatch: {multi_null_f}/{multi_null_n}")

    ctrl_map = {(r["campaign"], r["unit_or_field"]): (int(r["n_passed_or_false"]), int(r["n_tested"])) for r in ctrls}
    check(ctrl_map[("gaia_dr4_synthetic_inj", "V_lt_20p5_ge5vis")] == (376, 376), "Gaia G2 V<20.5 mismatch")
    check(ctrl_map[("gaia_dr4_synthetic_inj", "V_20p5_20p8_ge5vis")] == (47, 73), "Gaia G2 V=20.5-20.8 mismatch")
    check(ctrl_map[("gaia_dr4_synthetic_inj", "V_ge_20p8_ge5vis")] == (0, 44), "Gaia G2 V>=20.8 mismatch")
    check(ctrl_map[("gaia_dr4_synthetic_inj", "all_ge5_visits")] == (423, 493), "Gaia G2 >=5-visit mismatch")
    check(ctrl_map[("gaia_dr4_synthetic_inj", "all_500_orbits")] == (423, 500), "Gaia G2 all-500 mismatch")
    check(ctrl_map[("gaia_dr4_sso_alerts", "archived_multiday_ge_7p13_arcsec_hr")] == (0, 298), "Archived multi-day SSO alerts mismatch")
    check(ctrl_map[("multisurvey_in_unit_inj", "120_sky_units_2_each")] == (155, 240), "Multi-survey in-unit recall mismatch")
    check(ctrl_map[("multisurvey_prescale_inj", "335_ge5_night_orbits")] == (299, 335), "Multi-survey pre-scale recall mismatch")

    print("ALL TABLE CONSISTENCY CHECKS PASSED (python3 -O safe)")
    print(f"  Full sky area verified: {area_tot:.2f} deg2 ({tier_counts['nat_uncapped']} primary uncapped + {tier_counts['bulge_rerun_2062']} reprocessed crowded + {tier_counts['dense_no_bright_p9']} dense zero-P9 + {tier_counts['timeout_zeroed']} timed-out)")
    print(f"  Empirical-ceiling Gaia DR4 (2,010+140 tiles, G<=20.62, {b1_rec}/{b1_tot}={100*emp_bright_rate:.1f}% bright ceiling):")
    print(f"    Nominal (G=V)         : {tot_emp80_2062_nom:7.2f} ({100*tot_emp80_2062_nom/REMAINING:5.2f}%, 95% Wilson {100*tot_syn_2062_nom*scale_lo/REMAINING:.2f}%-{100*tot_syn_2062_nom*scale_hi/REMAINING:.2f}%, cum {100*(PRE_EXCLUDED+tot_emp80_2062_nom)/TOTAL_POP:.2f}%)")
    print(f"    Methane-blue (G=V+0.3): {tot_emp80_2062_blue:7.2f} ({100*tot_emp80_2062_blue/REMAINING:5.2f}%, cum {100*(PRE_EXCLUDED+tot_emp80_2062_blue)/TOTAL_POP:.2f}%)")
    print(f"    Primary 2,010 only    : {tot_nat_emp80_nom:7.2f} ({100*tot_nat_emp80_nom/REMAINING:5.2f}% emp80; {tot_nat_syn_nom:7.2f} = {100*tot_nat_syn_nom/REMAINING:5.2f}% synth99.5)")
    print(f"  Synthetic-ceiling Gaia DR4 (99.5% bright ceiling, G<=20.62): {tot_syn_2062_nom:7.2f} ({100*tot_syn_2062_nom/REMAINING:5.2f}%; blue {100*tot_syn_2062_blue/REMAINING:5.2f}%; full-sky {100*tot_full_syn_nom/REMAINING:5.2f}%)")
    print(f"  Deep search non-overlapping increments (max rule on 1,106 orbits):")
    print(f"    PS1-free & Gaia-free  : +{inc_emp_nops1_ng:.2f} ({100*inc_emp_nops1_ng/REMAINING:.3f} pp vs emp80; +{inc_syn_nops1_ng:.2f} vs synth99.5)")
    print(f"    PS1-free (with Gaia)  : +{inc_emp_nops1_wg:.2f} ({100*inc_emp_nops1_wg/REMAINING:.3f} pp vs emp80; +{inc_syn_nops1_wg:.2f} vs synth99.5)")
    print(f"    Full simplified model : +{inc_emp_full:.2f} ({100*inc_emp_full/REMAINING:.3f} pp vs emp80; +{inc_syn_full:.2f} -> {tot_syn_2062_nom+inc_syn_full:.2f} = {100*(tot_syn_2062_nom+inc_syn_full)/REMAINING:.2f}% vs synth99.5)")
    print(f"  Observed controls: {len(rec23)}/{len(rec23)} MPC-associated ({min(rms_vals):.1f}-{max(rms_vals):.1f} mas RMS, med {statistics.median(rms_vals):.1f} mas), {b1_rec}/{b1_tot} bright MPC bodies, {gaia_null_f}/{gaia_null_n} Gaia nulls ({gaia_null_regions} regions), {multi_null_f}/{multi_null_n} deep nulls")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
