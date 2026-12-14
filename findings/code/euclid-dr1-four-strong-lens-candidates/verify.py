#!/usr/bin/env python3
"""Verify the four Euclid DR1 strong lens candidates and the 59-target calibration set.

Uses only the Python standard library and the bundled catalog.csv and assay_controls.csv tables.
"""
from __future__ import annotations

import csv
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load_csv(name: str) -> list[dict[str, str]]:
    with (HERE / name).open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def q_score_and_gate(row: dict[str, str]) -> tuple[float, bool]:
    star_conc = float(row["star_conc"])
    core_vh = float(row["core_vis_h"])
    tot_blue = float(row["tot_blue_snr"])
    blue_c = float(row["best_blue_contrast"])
    tot_arc = float(row["tot_arc_snr"])
    tang_r = float(row["best_tang_ratio"])
    tang_a = float(row["tang_align"])
    outer_p = float(row["outer_pos_frac"])
    neg_f = float(row["neg_frac_arc"])

    valid_etg = (0.18 <= star_conc <= 0.62) and (core_vh >= 1.15)
    blue = min(max(tot_blue, 0.0), 200.0) * min(max(blue_c, 0.0), 3.5)
    achr = (
        0.35
        * min(max(tot_arc, 0.0), 200.0)
        * min(max(tang_r - 1.5, 0.0), 4.0)
        * (1.0 if outer_p <= 0.06 else 0.0)
    )
    q = (
        (1.0 if valid_etg else 0.0)
        * max(blue, achr)
        * (min(max(tang_a, 0.0), 1.0) ** 2)
        * math.exp(-outer_p / 0.08)
        * math.exp(-neg_f / 0.03)
    )
    gold = (
        valid_etg
        and outer_p <= 0.135
        and neg_f <= 0.045
        and tot_arc >= 25.0
        and tot_blue >= 15.0
        and blue_c >= 0.70
        and tang_r >= 1.65
        and tang_a >= 0.58
    )
    silver = (
        valid_etg
        and outer_p <= 0.05
        and neg_f <= 0.02
        and tot_arc >= 30.0
        and tang_r >= 2.0
        and tang_a >= 0.65
    )
    return q, bool(gold or silver)


def exact_onesided_lower_95(k: int, n: int) -> float:
    """Solve sum_{j=k..n} C(n,j) p^j (1-p)^(n-j) = 0.05 for p in [0, 1]."""
    lo, hi = 0.0, 1.0
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        prob = sum(math.comb(n, j) * (mid**j) * ((1.0 - mid) ** (n - j)) for j in range(k, n + 1))
        if prob < 0.05:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def main() -> int:
    cat = load_csv("catalog.csv")
    controls = load_csv("assay_controls.csv")

    assert len(cat) == 4, f"Expected 4 strong lens candidates, got {len(cat)}"
    assert len(controls) == 59, f"Expected 59 calibration controls, got {len(controls)}"

    print("Four strong lens candidates in Euclid DR1:")
    for r in cat:
        r_arc = float(r["r_arc_arcsec"])
        bc = float(r["blue_contrast_mag"])
        tr = float(r["tang_ratio"])
        ta_str = r["tang_align"].strip()
        ta = float(ta_str) if ta_str else None
        tb = float(r["tot_blue_snr"])
        core_vh = float(r["core_vis_h_mag"])
        w1 = float(r["allwise_w1"])
        w2 = float(r["allwise_w2"])
        w3 = float(r["allwise_w3"])
        w12 = float(r["allwise_w1_w2"])
        w23 = float(r["allwise_w2_w3"])
        assert abs((w1 - w2) - w12) < 0.002, f"W1-W2 mismatch for {r['name']}"
        assert abs((w2 - w3) - w23) < 0.002, f"W2-W3 mismatch for {r['name']}"
        assert 0.8 <= r_arc <= 1.6, f"Unexpected arc radius for {r['name']}: {r_arc}"
        assert bc >= 0.75, f"Blue contrast below threshold for {r['name']}: {bc}"
        assert tr >= 2.5, f"Tangential ratio below threshold for {r['name']}: {tr}"
        if ta is not None:
            assert ta >= 0.58, f"Tangential alignment below threshold for {r['name']}: {ta}"
        assert tb >= 15.0, f"Blue excess SNR below threshold for {r['name']}: {tb}"
        assert core_vh >= 1.15, f"Host core VIS-H below ETG cut for {r['name']}: {core_vh}"
        assert w12 < 0.35, f"Expected non-AGN AllWISE W1-W2 for {r['name']}: {w12}"
        assert int(r["mast_hst_jwst"]) == 0, f"Expected 0 archival HST/JWST frames for {r['name']}"
        assert min(
            float(r["dr10_g_snr"]),
            float(r["dr10_r_snr"]),
            float(r["dr10_i_snr"]),
            float(r["dr10_z_snr"]),
        ) >= 30.0
        ta_disp = f"{ta:4.2f}" if ta is not None else " n/a"
        print(
            f"  - {r['name']:26s} | {r['tier']:6s} | r={r_arc:4.2f}\" | "
            f"blue_contrast=+{bc:4.2f} mag | tang_ratio={tr:4.2f} | align={ta_disp} | blue_SNR={tb:5.1f}"
        )

    lead = cat[0]
    assert lead["name"] == "EUCL J041648.67-453924.5"
    assert int(lead["n_counter"]) == 1 and float(lead["az_cov"]) == 0.61

    pos_q: list[float] = []
    neg_q: list[float] = []
    pos_pass = 0
    neg_pass = 0
    for c in controls:
        q, passed = q_score_and_gate(c)
        if c["label"].startswith("POS"):
            pos_q.append(q)
            pos_pass += int(passed)
        else:
            neg_q.append(q)
            neg_pass += int(passed)

    auc = sum(
        1.0 if p > n else (0.5 if p == n else 0.0)
        for p in pos_q
        for n in neg_q
    ) / (len(pos_q) * len(neg_q))

    recall_lower_95 = exact_onesided_lower_95(pos_pass, len(pos_q))
    fpr_upper_95 = 1.0 - (0.05 ** (1.0 / len(neg_q)))

    print(
        f"\nIn-sample calibration set ({len(controls)} Euclid DR1 controls): "
        f"{pos_pass}/{len(pos_q)} ({100.0 * pos_pass / len(pos_q):.1f}%; one-sided 95% lower bound {100.0 * recall_lower_95:.1f}%) positives recalled, "
        f"{neg_pass}/{len(neg_q)} ({100.0 * neg_pass / len(neg_q):.1f}%; one-sided 95% upper bound {100.0 * fpr_upper_95:.1f}%) "
        f"negative false positives, ROC AUC = {auc:.2f} ({auc:.4f})"
    )
    assert len(pos_q) == 19 and len(neg_q) == 40
    assert pos_pass == 18 and neg_pass == 0
    assert abs(auc - 0.9697) < 0.0002, f"Expected ROC AUC 0.9697, got {auc:.4f}"

    print("Verification PASSED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
