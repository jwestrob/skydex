#!/usr/bin/env python3
"""Verify the six Gaia DR4 extreme-eccentricity heartbeat and eclipsing binaries.

Reads bundled `catalog.csv` and `phase_curves.csv` by default. Pass `--live` to query
the six orbital solutions directly from the ESA Gaia DR4 TAP archive.
"""
from __future__ import annotations

import argparse
import csv
import io
import math
import ssl
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load_csv(name: str) -> list[dict[str, str]]:
    with (HERE / name).open(newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def query_gaia_dr4(source_ids: list[str]) -> dict[str, dict[str, str]]:
    id_list = ", ".join(source_ids)
    adql = (
        "SELECT source_id, solution_type, period, period_error, eccentricity, significance "
        f"FROM gaiadr4.nss_two_body_orbit WHERE source_id IN ({id_list})"
    )
    url = "https://gea.esac.esa.int/tap-server/tap/sync?" + urllib.parse.urlencode(
        {"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": adql}
    )
    req = urllib.request.Request(url, headers={"User-Agent": "skydex-verify/1.0"})
    ctx = ssl.create_default_context()
    with urllib.request.urlopen(req, timeout=25, context=ctx) as resp:
        txt = resp.read().decode("utf-8", errors="replace")
    out: dict[str, dict[str, str]] = {}
    for row in csv.DictReader(io.StringIO(txt)):
        sid = row["source_id"].strip()
        if sid not in out or row["solution_type"].strip() in ("AstroSpectroSB1", "SB1"):
            out[sid] = row
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--live", action="store_true", help="Also verify orbital periods and eccentricities via ESA Gaia DR4 TAP")
    args = ap.parse_args()

    cat = load_csv("catalog.csv")
    curves = load_csv("phase_curves.csv")
    discoveries = [r for r in cat if r["role"] == "confirmed_discovery"]
    controls = [r for r in cat if r["role"] != "confirmed_discovery"]
    assert len(discoveries) == 6, f"Expected 6 discoveries, found {len(discoveries)}"
    assert len(controls) == 2, f"Expected 2 benchmark controls, found {len(controls)}"

    by_sid: dict[str, list[tuple[float, float]]] = {}
    for row in curves:
        by_sid.setdefault(row["gaia_dr4_source_id"].strip(), []).append(
            (float(row["phase_from_periastron"]), float(row["flux_ppt"]))
        )

    print("Target           | Period (d) |   e    | TESS Peak/Dip (ppt) | Fill r1/RL | Cycles")
    print("-" * 82)
    for r in discoveries:
        sid = r["gaia_dr4_source_id"].strip()
        per = float(r["period_d"])
        ecc = float(r["eccentricity"])
        fill = float(r["r1_over_rl_peri"])
        pts = by_sid.get(sid, [])
        assert len(pts) >= 40, f"Too few phase bins for {r['name']}"
        ys = [y for _, y in pts]
        p_max, p_min = max(ys), min(ys)
        assert ecc >= 0.80, f"Expected e >= 0.80 for {r['name']}"
        assert fill < 0.70, f"Expected detached periastron fill fraction for {r['name']}"
        assert (p_max - p_min) >= 2.0, f"Periastron signal too weak for {r['name']}"
        print(f"{r['name']:<16s} | {per:10.4f} | {ecc:6.4f} | {p_max:+7.2f} / {p_min:+7.2f}   | {fill:10.3f} | {r['covered_cycles']:>6s}")

    # Verify CD-41 6214 candidate 60th-harmonic ratio against Fetherolf et al. (2023) 0.659009 d period
    cd41 = next(r for r in discoveries if r["name"] == "CD-41 6214")
    harmonic = float(cd41["period_d"]) / 0.659009
    assert abs(harmonic - 60.0) < 0.01, f"Unexpected harmonic ratio: {harmonic}"
    print(f"\nCD-41 6214 orbital-to-oscillation period ratio: {harmonic:.4f} (candidate 60th harmonic)")

    if args.live:
        print("\nLive ESA Gaia DR4 TAP verification:")
        live = query_gaia_dr4([r["gaia_dr4_source_id"].strip() for r in discoveries])
        for r in discoveries:
            sid = r["gaia_dr4_source_id"].strip()
            assert sid in live, f"Missing {sid} from Gaia DR4 TAP"
            lr = live[sid]
            dp = abs(float(lr["period"]) - float(r["period_d"]))
            de = abs(float(lr["eccentricity"]) - float(r["eccentricity"]))
            assert dp < 0.05 and de < 0.005, f"TAP mismatch on {r['name']}: dp={dp}, de={de}"
            print(f"  OK {r['name']:<16s} ({sid}): {lr['solution_type']} P={float(lr['period']):.4f} d, e={float(lr['eccentricity']):.4f}")

    print("Verification PASSED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
