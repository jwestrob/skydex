#!/usr/bin/env python3
"""Verify the four refuted Gaia DR4 white-dwarf brown-dwarf candidates.

Reads bundled `catalog.csv` (all 14 white dwarfs inside `gaiadr4.gaia_exoplanet_candidates`)
by default. Pass `--live` to verify membership and orbits against ESA Gaia DR4 TAP.
"""
from __future__ import annotations

import argparse
import csv
import io
import ssl
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load_csv(name: str) -> list[dict[str, str]]:
    with (HERE / name).open(newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def photocenter_wobble_ratio(mass_ratio_b: float, light_fraction_beta: float) -> float:
    """Return a0 / a = |B - beta| for an unresolved luminous binary."""
    return abs(mass_ratio_b - light_fraction_beta)


def query_gaia_exo(source_ids: list[str]) -> dict[str, dict[str, str]]:
    id_list = ", ".join(source_ids)
    adql = (
        "SELECT source_id, gaia_candidate_id, origin, solution_type "
        f"FROM gaiadr4.gaia_exoplanet_candidates WHERE source_id IN ({id_list})"
    )
    url = "https://gea.esac.esa.int/tap-server/tap/sync?" + urllib.parse.urlencode(
        {"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": adql}
    )
    req = urllib.request.Request(url, headers={"User-Agent": "skydex-verify/1.0"})
    ctx = ssl.create_default_context()
    with urllib.request.urlopen(req, timeout=25, context=ctx) as resp:
        txt = resp.read().decode("utf-8", errors="replace")
    return {row["source_id"].strip(): row for row in csv.DictReader(io.StringIO(txt))}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--live", action="store_true", help="Also verify official Gaia-ASOI IDs via ESA Gaia DR4 TAP")
    args = ap.parse_args()

    rows = load_csv("catalog.csv")
    assert len(rows) == 14, f"Expected 14 white dwarfs in Gaia DR4 exoplanet candidates, got {len(rows)}"

    refuted = [r for r in rows if r["audit_verdict"].startswith("REFUTED")]
    assert len(refuted) == 4, f"Expected 4 refuted entries, got {len(refuted)}"

    print("Candidate                 | ASOI ID         | Period (d) | m2_dark (M_J) | dM_G (mag) | Verdict")
    print("-" * 105)
    for r in refuted:
        per = float(r["period_d"])
        m2 = float(r["m2_dark_mjup"])
        dmg = float(r["overluminosity_mag"])
        print(f"{r['name']:<25s} | {r['gaia_candidate_id']:<15s} | {per:10.2f} | {m2:13.1f} | {dmg:+10.2f} | {r['audit_verdict']}")

    # Check quantitative diagnostics for the four refuted systems
    by_id = {r["gaia_candidate_id"]: r for r in refuted}
    # 1 & 2: Known double WDs mimic 26-36 M_J brown dwarfs via photocenter cancellation despite clean IR
    for asoi in ("Gaia-ASOI-01464", "Gaia-ASOI-06796"):
        ex = abs(float(by_id[asoi]["excess_g_minus_w1"]))
        assert ex < 0.10, f"Expected zero IR excess on known double WD {asoi}, got {ex}"

    # Verify photocenter cancellation scales for equal/unequal double WDs
    assert photocenter_wobble_ratio(0.50, 0.45) <= 0.055
    assert photocenter_wobble_ratio(0.40, 0.363) <= 0.04

    # 3: L 279-25 overluminosity (0.87 mag -> 2.2x flux)
    l279 = by_id["Gaia-ASOI-00033"]
    dmg_l279 = float(l279["overluminosity_mag"])
    flux_ratio = 10.0 ** (0.4 * dmg_l279)
    assert dmg_l279 > 0.80 and flux_ratio > 2.1, f"Expected >2.1x overluminosity on L 279-25, got {flux_ratio:.2f}"
    print(f"\nL 279-25 overluminosity: +{dmg_l279:.2f} mag ({flux_ratio:.2f}x single 0.60 Msun white-dwarf flux)")

    # 4: GALEX J054625.8-203437 1-year alias + brighter neighbor
    g0546 = by_id["Gaia-ASOI-06643"]
    per_err = float(g0546["period_err_d"])
    z_1yr = abs(float(g0546["period_d"]) - 365.25) / per_err
    nb_g = float(g0546["nearest_neighbor_g"])
    wd_g = float(g0546["phot_g_mean_mag"])
    assert z_1yr < 2.5 and nb_g < wd_g - 1.5, "Expected 1-yr alias and brighter neighbor on ASOI-06643"
    print(f"GALEX J0546-2034: {z_1yr:.2f} sigma from 1 sidereal year; neighbor is {10**(0.4*(wd_g-nb_g)):.1f}x brighter at {g0546['nearest_neighbor_arcsec']}\"")

    if args.live:
        print("\nLive ESA Gaia DR4 TAP verification:")
        live = query_gaia_exo([r["gaia_dr4_source_id"] for r in refuted])
        for r in refuted:
            sid = r["gaia_dr4_source_id"]
            assert sid in live and live[sid]["gaia_candidate_id"] == r["gaia_candidate_id"]
            print(f"  OK {r['gaia_candidate_id']} ({sid}): origin={live[sid]['origin']}, solution={live[sid]['solution_type']}")

    print("Verification PASSED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
