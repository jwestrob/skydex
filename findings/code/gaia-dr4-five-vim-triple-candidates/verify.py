#!/usr/bin/env python3
"""Verify the five isolated Gaia DR4 variability-induced mover (VIM) triple candidates.

Reads bundled `catalog.csv` by default. Pass `--live` to verify `vim_d` vectors and
parallaxes directly against `gaiadr4.nss_vim_fl` via ESA TAP.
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


def query_gaia_vim(source_ids: list[str]) -> dict[str, dict[str, str]]:
    id_list = ", ".join(source_ids)
    adql = (
        "SELECT v.source_id, v.vim_d_ra, v.vim_d_dec, v.gof, g.parallax, g.ipd_frac_multi_peak "
        "FROM gaiadr4.nss_vim_fl AS v "
        "JOIN gaiadr4.gaia_source AS g ON v.source_id = g.source_id "
        f"WHERE v.source_id IN ({id_list})"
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
    ap.add_argument("--live", action="store_true", help="Also verify VIM displacements and parallaxes via ESA Gaia DR4 TAP")
    args = ap.parse_args()

    rows = load_csv("catalog.csv")
    cands = [r for r in rows if r["role"] == "candidate"]
    bench = [r for r in rows if r["role"] == "vlti_benchmark"]
    assert len(cands) == 5, f"Expected 5 VIM candidates, got {len(cands)}"
    assert len(bench) == 1, f"Expected 1 VLTI benchmark (HD 167971), got {len(bench)}"

    print("Target                        | vim_d (mas) |  SNR  | D_proj (AU) | Nb < 5\" | ZTF epochs")
    print("-" * 92)
    for r in rows:
        vd = float(r["vim_d_mas"])
        vsig = float(r["vim_d_sigma_mas"])
        plx = float(r["parallax_mas"])
        d_proj = vd / plx
        snr = vd / vsig
        assert abs(d_proj - float(r["d_proj_au"])) < 0.05, f"D_proj mismatch on {r['name']}"
        assert abs(snr - float(r["snr_vim"])) < 0.2, f"SNR mismatch on {r['name']}"
        if r["role"] == "candidate":
            assert int(r["neighbors_5arcsec"]) == 0, f"Candidate {r['name']} has neighbor within 5 arcsec"
            assert int(r["ipd_frac_multi_peak"]) == 0, f"Candidate {r['name']} has multi-peak IPD"
            assert d_proj > 20.0 and snr > 30.0
        print(
            f"{r['name']:<29s} | {vd:11.2f} | {snr:5.1f} | {d_proj:11.2f} | {int(r['neighbors_5arcsec']):>7d} | {int(r['ztf_n_epochs']):>10d}"
        )

    if args.live:
        print("\nLive ESA Gaia DR4 TAP verification:")
        live = query_gaia_vim([r["gaia_dr4_source_id"] for r in rows])
        for r in rows:
            sid = r["gaia_dr4_source_id"]
            assert sid in live, f"Missing {sid} from gaiadr4.nss_vim_fl"
            lr = live[sid]
            vd_live = math.hypot(float(lr["vim_d_ra"]), float(lr["vim_d_dec"]))
            d_live = vd_live / float(lr["parallax"])
            assert abs(vd_live - float(r["vim_d_mas"])) < 0.05
            print(f"  OK {r['name']:<29s} ({sid}): vim_d={vd_live:.2f} mas, D_proj={d_live:.2f} AU")

    print("Verification PASSED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
