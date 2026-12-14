#!/usr/bin/env python3
"""Verify the three stationary sub-arcsecond Euclid DR1 quasar pair candidates, 11 literature recoveries,
four Gaia DR3 proper-motion rejections, and one star-pair imposter.

Uses only the Python standard library and the bundled catalog.csv and benchmarks.csv tables.
"""
from __future__ import annotations

import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load_csv(name: str) -> list[dict[str, str]]:
    with (HERE / name).open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def main() -> int:
    cat = load_csv("catalog.csv")
    bench = load_csv("benchmarks.csv")

    assert len(cat) == 3, f"Expected 3 stationary sub-arcsecond candidates, got {len(cat)}"

    print("Three stationary sub-arcsecond quasar pair candidates in Euclid DR1:")
    seps: list[float] = []
    w12s: list[float] = []
    for r in cat:
        sep = float(r["sep_arcsec"])
        dyh = float(r["d_yh_mag"])
        dvh = float(r["d_vis_h_mag"])
        w1 = float(r["allwise_w1"])
        w2 = float(r["allwise_w2"])
        w3 = float(r["allwise_w3"])
        w12 = float(r["allwise_w1_w2"])
        w23 = float(r["allwise_w2_w3"])
        pm_a = float(r["gaia_dr3_pm_sig_a"])

        assert abs((w1 - w2) - w12) < 0.002, f"W1-W2 mismatch for {r['name']}"
        assert abs((w2 - w3) - w23) < 0.002, f"W2-W3 mismatch for {r['name']}"
        assert 0.45 <= sep < 1.00, f"Expected sub-arcsecond separation for {r['name']}: {sep}"
        assert 0.0 <= dyh <= 0.55 and 0.0 <= dvh <= 0.50, f"Unexpected color spread for {r['name']}"
        assert w12 >= 0.85, f"Expected blended AGN W1-W2 >= 0.85 for {r['name']}: {w12}"
        assert pm_a <= 3.1, f"Primary PM significance too high for {r['name']}: {pm_a}"
        if r["gaia_dr3_pm_sig_b"]:
            assert float(r["gaia_dr3_pm_sig_b"]) <= 3.1, f"Secondary PM too high for {r['name']}"
        assert int(r["mast_hst_jwst_3arcmin"]) == 0, f"Expected 0 archival HST/JWST coverage for {r['name']}"
        assert r["tier"] == "Tier 2", "All three sub-arcsecond pairs are conservatively capped at Tier 2"

        seps.append(sep)
        w12s.append(w12)
        print(
            f"  - {r['name']:26s} | sep={sep:4.2f}\" | |d(Y-H)|={dyh:4.2f} | "
            f"|d(VIS-H)|={dvh:4.2f} | W1-W2=+{w12:.3f} | Gaia PM={pm_a:.1f}s"
        )

    assert cat[0]["name"] == "2QZ J234351.4-291037" and float(cat[0]["sep_arcsec"]) == 0.99
    assert cat[1]["name"] == "WISE J023955.33-504607.9" and float(cat[1]["defl_peak_excess_snr_h"]) == -6.9
    assert cat[2]["name"] == "WISEA J023237.86-582125.8" and float(cat[2]["vis_flux_ratio"]) == 7.35

    recoveries = [b for b in bench if b["category"] == "BENCHMARK_RECOVERY"]
    pm_rejects = [b for b in bench if b["category"] == "REJECTED_GAIA_PM"]
    imposters = [b for b in bench if b["category"] == "REJECTED_IMPOSTER"]
    assert len(recoveries) == 11, f"Expected 11 literature recoveries, got {len(recoveries)}"
    assert len(pm_rejects) == 4, f"Expected 4 Gaia DR3 PM rejections, got {len(pm_rejects)}"
    assert len(imposters) == 1, f"Expected 1 star-pair imposter, got {len(imposters)}"
    assert sum(1 for b in recoveries if b["subclass"] == "confirmed_lens") == 6
    assert sum(1 for b in recoveries if b["subclass"] == "lens_candidate") == 4
    assert sum(1 for b in recoveries if b["subclass"] == "hst_qso_galaxy") == 1
    assert all(float(b["allwise_w1_w2"]) > 0.80 for b in recoveries)
    assert all(float(b["gaia_dr3_max_pm_sig"]) >= 7.0 for b in pm_rejects)
    assert float(imposters[0]["allwise_w1_w2"]) < 0.50

    print(
        f"\nSurviving stationary pairs: n={len(cat)}, sep = {min(seps):.2f}\" to {max(seps):.2f}\", "
        f"AllWISE W1-W2 = +{min(w12s):.3f} to +{max(w12s):.3f} mag."
    )
    print(
        f"Benchmarks & rejections: 11 literature systems recovered (6 confirmed lenses, 4 lens candidates, "
        f"1 HST QSO-galaxy pair); 4 pairs rejected by Gaia DR3 proper motion (7.1-15.7 sigma); "
        f"1 star-pair color imposter rejected (W1-W2 = +{float(imposters[0]['allwise_w1_w2']):.3f})."
    )
    print("Verification PASSED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
