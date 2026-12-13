#!/usr/bin/env python3
"""Verify DESI DR1 Tier-1 strong lens candidates directly from public NERSC coadd spectra."""

from __future__ import annotations

import csv
import io
import ssl
import urllib.request
from pathlib import Path

import numpy as np
from astropy.io import fits

SSL_CTX = ssl.create_default_context()
UA = {"User-Agent": "skydex-verify/1.0"}
BASE = "https://data.desi.lbl.gov/public/dr1/spectro/redux/iron/healpix"

REST_LINES = [
    ("[O II]", 3728.48),
    ("H-beta", 4862.68),
    ("[O III] 4960", 4960.30),
    ("[O III] 5008", 5008.24),
    ("H-alpha", 6564.61),
]


def fetch_coadd_spectrum(survey: str, program: str, hp: int, targetid: int):
    url = f"{BASE}/{survey}/{program}/{hp // 100}/{hp}/coadd-{survey}-{program}-{hp}.fits"
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=60, context=SSL_CTX) as resp:
        raw = resp.read()
    with fits.open(io.BytesIO(raw), memmap=False) as hdul:
        fm = hdul["FIBERMAP"].data
        idx = int(np.where(fm["TARGETID"] == targetid)[0][0])
        waves, fluxes, ivars = [], [], []
        for arm in ("B", "R", "Z"):
            waves.append(np.asarray(hdul[f"{arm}_WAVELENGTH"].data, dtype=float))
            fluxes.append(np.asarray(hdul[f"{arm}_FLUX"].data[idx], dtype=float))
            ivars.append(np.asarray(hdul[f"{arm}_IVAR"].data[idx], dtype=float))
    w = np.concatenate(waves)
    f = np.concatenate(fluxes)
    iv = np.concatenate(ivars)
    order = np.argsort(w)
    return w[order], f[order], iv[order]


def line_snr(w: np.ndarray, f: np.ndarray, iv: np.ndarray, w0: float) -> float:
    m_line = (w >= w0 - 6.0) & (w <= w0 + 6.0) & (iv > 0)
    m_bg = (((w >= w0 - 40.0) & (w <= w0 - 14.0)) | ((w >= w0 + 14.0) & (w <= w0 + 40.0))) & (iv > 0)
    if m_line.sum() < 3 or m_bg.sum() < 10:
        return float("nan")
    cont = float(np.median(f[m_bg]))
    res = f[m_line] - cont
    sigma = 1.0 / np.sqrt(iv[m_line])
    return float(np.sum(res / (sigma * sigma)) / np.sqrt(np.sum(1.0 / (sigma * sigma))))


def main() -> int:
    cat_path = Path(__file__).resolve().parent / "catalog.csv"
    with cat_path.open("r", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))

    assert len(rows) == 13, f"Expected 13 Tier-1 lens candidates, found {len(rows)}"
    showcase = {"J231637+064334", "J121302-001755", "J095410+382414", "J102852-084612"}

    print(f"Catalog verified: {len(rows)} Tier-1 candidates. Streaming 4 showcase coadds from NERSC:")
    print("J2000 Name     | z_fg -> z_bg      | Detected background lines (coadd SNR)")
    print("-" * 82)
    for r in rows:
        if r["JNAME"] not in showcase:
            continue
        w, f, iv = fetch_coadd_spectrum(r["SURVEY"], r["PROGRAM"], int(r["HEALPIX"]), int(r["TARGETID"]))
        z_bg = float(r["Z_BG"])
        hits = []
        for lname, rest in REST_LINES:
            wobs = rest * (1.0 + z_bg)
            if 3650.0 < wobs < 9750.0:
                s = line_snr(w, f, iv, wobs)
                if np.isfinite(s) and s >= 3.0:
                    hits.append(f"{lname} ({s:.1f}s)")
        print(f"{r['JNAME']:<15s}| {float(r['Z_FG']):.4f} -> {z_bg:.4f} | {', '.join(hits)}")
        assert len(hits) >= 2, f"Expected >=2 background lines on {r['JNAME']}"

    print("\nAll four showcase Tier-1 DESI DR1 lens candidates verified from public NERSC spectra.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
