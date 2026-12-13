#!/usr/bin/env python3
"""Verify J105405+005105 (DESI 39627805591339539) from public NERSC DESI DR1 coadd and redshift tables."""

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
TID = 39627805591339539
BASE = "https://data.desi.lbl.gov/public/dr1/spectro/redux/iron/healpix/main/dark/270/27056"


def fetch(url: str, timeout: int = 60) -> bytes:
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout, context=SSL_CTX) as resp:
        return resp.read()


def main() -> int:
    # 1. Verify Redrock and QuasarNET outputs
    with fits.open(io.BytesIO(fetch(f"{BASE}/redrock-main-dark-27056.fits")), memmap=False) as h:
        rr = h["REDSHIFTS"].data
        row = rr[rr["TARGETID"] == TID][0]
        print(f"Redrock:   SPECTYPE={row['SPECTYPE'].strip()}  Z={row['Z']:.5f}  ZWARN={row['ZWARN']}")

    with fits.open(io.BytesIO(fetch(f"{BASE}/qso_qn-main-dark-27056.fits")), memmap=False) as h:
        qn = h["QN_RR"].data
        qrow = qn[qn["TARGETID"] == TID][0]
        print(
            f"QuasarNET: Z_QN={qrow['Z_QN']:.4f}  Z_NEW={qrow['Z_NEW']:.4f}  "
            f"C_LYA={qrow['C_LYA']:.3f}  C_CIV={qrow['C_CIV']:.3f}  C_CIII={qrow['C_CIII']:.3f}"
        )

    # 2. Verify Lyman-limit blackout and locked metal lines in public DESI coadd
    with fits.open(io.BytesIO(fetch(f"{BASE}/coadd-main-dark-27056.fits")), memmap=False) as h:
        idx = int(np.where(h["FIBERMAP"].data["TARGETID"] == TID)[0][0])
        w = np.concatenate([np.asarray(h[f"{a}_WAVELENGTH"].data, float) for a in ("B", "R", "Z")])
        f = np.concatenate([np.asarray(h[f"{a}_FLUX"].data[idx], float) for a in ("B", "R", "Z")])
    order = np.argsort(w)
    w, f = w[order], f[order]

    f_lls = float(np.nanmedian(f[(w >= 3650) & (w <= 4250)]))
    f_cont = float(np.nanmedian(f[(w >= 6000) & (w <= 7500)]))
    print(f"Lyman-limit (<4250 A) median flux: {f_lls:.3f} vs red continuum: {f_cont:.3f} (1e-17)")
    assert f_lls < 0.2 and f_cont > 4.0, "Lyman-limit blackout check failed"

    cat_path = Path(__file__).resolve().parent / "catalog.csv"
    with cat_path.open("r", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))

    n_confirmed = 0
    for r in rows:
        wpred = float(r["pred_wave_a"])
        m = (w >= wpred - 8.0) & (w <= wpred + 8.0)
        mb = ((w >= wpred - 35.0) & (w <= wpred - 12.0)) | ((w >= wpred + 12.0) & (w <= wpred + 35.0))
        cont = float(np.nanmedian(f[mb]))
        depth = (1.0 - float(np.nanmin(f[m])) / cont) * 100.0
        if depth > 20.0:
            n_confirmed += 1
        print(f"  {r['line_name']:<15s} pred={wpred:7.2f} A  measured peak depth={depth:5.1f}%")

    assert n_confirmed >= 12, f"Expected >= 12 confirmed absorption lines, got {n_confirmed}"
    print(f"\nVerified J105405+005105 Lyman-limit blackout and {n_confirmed}/{len(rows)} locked z_abs = 3.6636 lines.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
