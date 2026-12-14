#!/usr/bin/env python3
"""Verify CAPERS COSMOS 8201 mid-T classification against published Burgasser et al. (2006)
Table 5 intervals, Juric et al. (2008) disk/halo priors, signed Galactic height across all
benchmark rows, and 24-exposure MAST public release receipt (Python standard library only)."""
import csv
import math
import pathlib

HERE = pathlib.Path(__file__).resolve().parent

# Exact published Burgasser et al. (2006, ApJ, 637, 1067) Table 5 intervals (F_lambda)
# CH4-K has no T8 entry in Table 5 (T7 is < 0.13)
B06_TABLE5 = {
    "h2o_j": {"T4": (0.32, 0.38), "T5": (0.18, 0.32), "T6": (0.13, 0.18), "T7": (0.07, 0.13), "T8": (0.02, 0.07)},
    "ch4_j": {"T4": (0.45, 0.52), "T5": (0.36, 0.45), "T6": (0.28, 0.36), "T7": (0.21, 0.28), "T8": (0.15, 0.21)},
    "h2o_h": {"T4": (0.37, 0.43), "T5": (0.32, 0.37), "T6": (0.26, 0.32), "T7": (0.20, 0.26), "T8": (0.14, 0.20)},
    "ch4_h": {"T4": (0.48, 0.60), "T5": (0.36, 0.48), "T6": (0.25, 0.36), "T7": (0.15, 0.25), "T8": (0.07, 0.15)},
    "ch4_k": {"T4": (0.24, 0.35), "T5": (0.18, 0.24), "T6": (0.13, 0.18), "T7": (0.00, 0.13)},
}
SPT_NUM = {"T4": 4, "T5": 5, "T6": 6, "T7": 7, "T8": 8}


def assign_b06_bin(index_name: str, val: float) -> str:
    for spt, (lo, hi) in B06_TABLE5[index_name].items():
        if lo <= val <= hi:
            return spt
    raise AssertionError(f"{index_name}={val} falls outside T4-T8 Table 5 bounds")


def main() -> None:
    with open(HERE / "catalog.csv", newline="", encoding="utf-8") as f:
        cat = list(csv.DictReader(f))
    assert len(cat) == 1
    row = cat[0]

    # 1. Verify MAST exact detector-exposure receipt (24/24 non-restricted)
    with open(HERE / "mast_receipt.csv", newline="", encoding="utf-8") as f:
        mrows = list(csv.DictReader(f))
    assert len(mrows) == int(row["n_detector_records"]) == 24
    assert all(r["is_restricted"] == "False" for r in mrows)
    assert {r["observation"] for r in mrows} == {row["mast_observation"]}
    assert abs(sum(float(r["exptime_per_exp_s"]) for r in mrows if r["detector"] == "NRS1") - float(row["total_exptime_s"])) < 0.5

    # 2. Verify all five Burgasser+2006 Table 5 bins AND verify adopted subtype matches median (catches T8 corruption!)
    assigned = {}
    nums = []
    for key in ("h2o_j", "ch4_j", "h2o_h", "ch4_h", "ch4_k"):
        val = float(row[key])
        spt_bin = assign_b06_bin(key, val)
        assert spt_bin == row[f"{key}_bin_b06"], f"{key} bin mismatch: computed {spt_bin} vs table {row[f'{key}_bin_b06']}"
        assigned[key] = spt_bin
        nums.append(SPT_NUM[spt_bin])
    nums_sorted = sorted(nums)
    median_spt = nums_sorted[len(nums_sorted) // 2]
    adopted_str = row["spt_adopted"].strip()
    assert adopted_str in SPT_NUM, f"Unexpected spt_adopted {adopted_str}"
    adopted_num = SPT_NUM[adopted_str]
    assert abs(adopted_num - median_spt) <= 0.5, f"Adopted subtype {adopted_str} disagrees with Table 5 median T{median_spt}"
    assert adopted_num <= 6, f"Adopted subtype {adopted_str} fails mid-T check (T8 ruled out)"

    # Verify T8 upper bounds on the 4 indices that have Table 5 T8 bounds
    t8_z = {}
    for key in ("h2o_j", "ch4_j", "h2o_h", "ch4_h"):
        t8_hi = B06_TABLE5[key]["T8"][1]
        t8_z[key] = (float(row[key]) - t8_hi) / float(row[f"{key}_err"])
    assert t8_z["h2o_j"] > 9.0 and t8_z["ch4_j"] > 20.0 and t8_z["ch4_h"] > 20.0

    # 3. Verify signed Galactic height and Juric+2008 thin/thick/halo priors
    d_kpc = float(row["d_model_pc"]) / 1000.0
    b_deg = float(row["gal_b_deg"])
    z_calc = d_kpc * math.sin(math.radians(b_deg)) + 0.020
    assert abs(z_calc - float(row["z_kpc"])) <= 0.005
    z_pc = abs(z_calc) * 1000.0
    n_thin = math.exp(-z_pc / 300.0)
    n_thick = 0.12 * math.exp(-z_pc / 900.0)
    n_halo = 0.0051 * ((8.2 ** 2 + (abs(z_calc) / 0.64) ** 2) ** (-2.77 / 2.0)) / (8.2 ** (-2.77))
    tot = n_thin + n_thick + n_halo
    p_thin, p_thick, p_halo = n_thin / tot, n_thick / tot, n_halo / tot
    assert p_thin > p_thick > p_halo
    assert abs(p_thin - float(row["p_thin_disk"])) < 0.02
    assert abs(p_thick - float(row["p_thick_disk"])) < 0.02
    assert abs(p_halo - float(row["p_halo"])) < 0.005

    # 4. Verify all 19 benchmark/provisional rows' signed Galactic geometry and loose vs strict counts
    with open(HERE / "benchmarks.csv", newline="", encoding="utf-8") as f:
        bm = list(csv.DictReader(f))
    recovered = [r for r in bm if r["disposition"] != "Downgraded_Provisional"]
    provisional = [r for r in bm if r["disposition"] == "Downgraded_Provisional"]
    for r in bm:
        du = float(r["d_used_pc"]) / 1000.0
        zc = du * math.sin(math.radians(float(r["gal_b_deg"]))) + 0.020
        assert abs(zc - float(r["z_signed_kpc"])) <= 0.005, f"Geometry mismatch in {r['dja_file']}"
    uniq_loose = {r["unique_object_group"] for r in recovered}
    uniq_strict = {r["unique_object_group"] for r in recovered if r["strict_cut_pass"] == "true"}
    assert len(recovered) == 18 and len(uniq_loose) == 17 and len(provisional) == 1

    print("PASS: CAPERS COSMOS 8201 (jwst-capers-cosmos-8201-brown-dwarf)")
    print(f"  MAST receipt: {len(mrows)}/24 detector exposures non-restricted ({row['mast_observation']}, {row['mast_release_utc']})")
    print("  Burgasser+2006 Table 5 bins: " + ", ".join(f"{k}={v}" for k, v in assigned.items()) + f" -> median T{median_spt}, adopted {adopted_str}")
    print("  Sigma above Table 5 T8 ceiling: " + ", ".join(f"{k}={v:.1f}s" for k, v in t8_z.items()))
    print(f"  Juric+2008 prior at Z={z_calc:+.3f} kpc: thin={p_thin:.3f}, thick={p_thick:.3f}, halo={p_halo:.3f}")
    print(f"  Known benchmarks in sweep: {len(uniq_loose)} unique at loose cut ({len(uniq_strict)} passing strict quality cut); 1 provisional excluded")


if __name__ == "__main__":
    main()
