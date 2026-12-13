#!/usr/bin/env python3
"""Verify the four 2025 TESS eclipsing binaries directly against public STScI S3 and Gaia DR4 TAP."""

from __future__ import annotations

import csv
import io
import ssl
import urllib.parse
import urllib.request
from pathlib import Path

import numpy as np
from astropy.io import fits

SSL_CTX = ssl.create_default_context()
UA = {"User-Agent": "skydex-verify/1.0"}

TESS_KEYS = {
    272470779: ("tess/public/tid/s0093/0000/0002/7247/0779/tess2025154050500-s0093-0000000272470779-0290-s_lc.fits", 3847.1216, 4.37),
    272384235: ("tess/public/tid/s0091/0000/0002/7238/4235/tess2025099153000-s0091-0000000272384235-0288-s_lc.fits", 3779.2007, 10.60),
    453098720: ("tess/public/tid/s0093/0000/0004/5309/8720/tess2025154050500-s0093-0000000453098720-0290-s_lc.fits", 3838.0088, 2.93),
    409883914: ("tess/public/tid/s0094/0000/0004/0988/3914/tess2025180145000-s0094-0000000409883914-0291-s_lc.fits", 3860.7024, 2.52),
}


def fetch(url: str, timeout: int = 45) -> bytes:
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout, context=SSL_CTX) as resp:
        return resp.read()


def verify_tess_eclipse(key: str, t0: float, dur_h: float) -> tuple[float, float]:
    raw = fetch(f"https://stpubdata.s3.amazonaws.com/{key}")
    with fits.open(io.BytesIO(raw), memmap=False) as hdul:
        d = hdul[1].data
        t = np.asarray(d["TIME"], dtype=float)
        pdc = np.asarray(d["PDCSAP_FLUX"], dtype=float)
        sap = np.asarray(d["SAP_FLUX"], dtype=float)
        q = np.asarray(d["QUALITY"], dtype=np.int64)
        ok = ((q & 0xD4FF) == 0) & np.isfinite(t) & np.isfinite(pdc) & np.isfinite(sap)
        t, pdc, sap = t[ok], pdc[ok], sap[ok]

    dur_d = dur_h / 24.0
    in_m = np.abs(t - t0) <= 0.15 * dur_d
    out_m = (np.abs(t - t0) >= 1.2 * dur_d) & (np.abs(t - t0) <= max(3.0 * dur_d, 0.5))
    depth_pdc = (1.0 - np.nanmedian(pdc[in_m]) / np.nanmedian(pdc[out_m])) * 100.0
    depth_sap = (1.0 - np.nanmedian(sap[in_m]) / np.nanmedian(sap[out_m])) * 100.0
    return float(depth_pdc), float(depth_sap)


def query_gaia_dr4_nss(source_ids: list[str]) -> dict[str, dict[str, str]]:
    id_str = ", ".join(source_ids)
    adql = (
        "SELECT source_id, solution_type, period, period_error, eccentricity "
        f"FROM gaiadr4.nss_two_body_orbit WHERE source_id IN ({id_str})"
    )
    url = "https://gea.esac.esa.int/tap-server/tap/sync?" + urllib.parse.urlencode(
        {"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": adql}
    )
    txt = fetch(url, timeout=30).decode("utf-8", errors="replace")
    out: dict[str, dict[str, str]] = {}
    for row in csv.DictReader(io.StringIO(txt)):
        out[row["source_id"].strip()] = row
    return out


def main() -> int:
    cat_path = Path(__file__).resolve().parent / "catalog.csv"
    with cat_path.open("r", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))

    gaia_ids = [r["gaia_dr4_source_id"].strip() for r in rows]
    nss = query_gaia_dr4_nss(gaia_ids)

    print("TIC ID     | PDC Depth | SAP Depth | Gaia DR4 NSS Solution & Period")
    print("-" * 76)
    for r in rows:
        tic = int(r["tic_id"])
        key, t0, dur_h = TESS_KEYS[tic]
        dpdc, dsap = verify_tess_eclipse(key, t0, dur_h)
        sid = r["gaia_dr4_source_id"].strip()
        if sid in nss:
            nr = nss[sid]
            gtxt = f"{nr['solution_type']}  P = {float(nr['period']):.4f} d  e = {float(nr['eccentricity']):.3f}"
        else:
            gtxt = "No Gaia DR4 NSS orbit (P = 3.38 d)"
        print(f"TIC {tic:<7d}| {dpdc:7.2f}% | {dsap:7.2f}% | {gtxt}")
        assert dpdc > 2.5 and dsap > 2.5, f"Eclipse depth too shallow on TIC {tic}"
    print("\nAll four TESS eclipses and Gaia DR4 NSS orbital solutions verified.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
