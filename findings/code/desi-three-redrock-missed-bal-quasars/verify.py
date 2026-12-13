#!/usr/bin/env python3
"""Verify the three DESI DR1 BAL quasars (Redrock failures, QuasarNET status, and absorption troughs)."""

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

TROUGH_WINDOWS = {
    39633039935932535: ("Mg II / Fe II curtain", 7090.0, 7145.0, 7400.0, 7800.0),
    39627660283875962: ("C IV black trough core", 5545.0, 5568.0, 6800.0, 7200.0),
    39627987552834929: ("C IV 98%-black trough", 4620.0, 4720.0, 5950.0, 6150.0),
}


def fetch(url: str, timeout: int = 60) -> bytes:
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout, context=SSL_CTX) as resp:
        return resp.read()


def main() -> int:
    cat_path = Path(__file__).resolve().parent / "catalog.csv"
    with cat_path.open("r", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))

    assert len(rows) == 3, f"Expected 3 BAL quasars, found {len(rows)}"
    for r in rows:
        tid = int(r["targetid"])
        surv, prog, hp = r["survey"], r["program"], int(r["healpix"])
        hdir = f"{BASE}/{surv}/{prog}/{hp // 100}/{hp}"

        with fits.open(io.BytesIO(fetch(f"{hdir}/redrock-{surv}-{prog}-{hp}.fits")), memmap=False) as h:
            rr = h["REDSHIFTS"].data
            rrow = rr[rr["TARGETID"] == tid][0]
            rr_type = rrow["SPECTYPE"].strip()
            rr_z = float(rrow["Z"])

        with fits.open(io.BytesIO(fetch(f"{hdir}/qso_qn-{surv}-{prog}-{hp}.fits")), memmap=False) as h:
            qn = h["QN_RR"].data
            qrow = qn[qn["TARGETID"] == tid][0]
            qn_z = float(qrow["Z_NEW"])
            c_civ = float(qrow["C_CIV"])

        with fits.open(io.BytesIO(fetch(f"{hdir}/coadd-{surv}-{prog}-{hp}.fits")), memmap=False) as h:
            idx = int(np.where(h["FIBERMAP"].data["TARGETID"] == tid)[0][0])
            w = np.concatenate([np.asarray(h[f"{a}_WAVELENGTH"].data, float) for a in ("B", "R", "Z")])
            f = np.concatenate([np.asarray(h[f"{a}_FLUX"].data[idx], float) for a in ("B", "R", "Z")])

        label, t0, t1, c0, c1 = TROUGH_WINDOWS[tid]
        f_tr = float(np.nanmedian(f[(w >= t0) & (w <= t1)]))
        f_co = float(np.nanmedian(f[(w >= c0) & (w <= c1)]))
        depth = (1.0 - f_tr / f_co) * 100.0
        print(
            f"{r['jname']} ({tid}): Redrock={rr_type} z={rr_z:.4f} | "
            f"QN Z_NEW={qn_z:.4f} (C_CIV={c_civ:.3f}) | {label}: {depth:.1f}% deep"
        )
        assert rr_type == "GALAXY", f"Expected Redrock GALAXY misclassification on {r['jname']}"
        assert depth > 65.0, f"Expected deep BAL trough on {r['jname']}"

    print("\nAll three DESI DR1 BAL quasars verified from public NERSC spectra.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
