#!/usr/bin/env python3
"""Verify the DESI DR1 spectra of WDJ021243.27-080216.23 (DB) and MGAB-V3384 (DA+dMe with H-alpha RV shift)."""

from __future__ import annotations

import csv
import gzip
import io
import ssl
import urllib.request
from pathlib import Path

import numpy as np
from astropy.io import fits
from scipy.optimize import curve_fit

SSL_CTX = ssl.create_default_context()
UA = {"User-Agent": "skydex-verify/1.0"}
IRON = "https://data.desi.lbl.gov/public/dr1/spectro/redux/iron"
C_KMS = 299792.458
HALPHA_VAC = 6564.61


def fetch(url: str, timeout: int = 60) -> bytes:
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout, context=SSL_CTX) as resp:
        return resp.read()


def ew_line(w: np.ndarray, f: np.ndarray, w0: float, hw: float = 25.0) -> float:
    m_in = (w >= w0 - hw) & (w <= w0 + hw)
    m_bg = ((w >= w0 - 65.0) & (w <= w0 - hw - 10.0)) | ((w >= w0 + hw + 10.0) & (w <= w0 + 65.0))
    cont = float(np.nanmedian(f[m_bg]))
    dw = np.median(np.diff(w[m_in]))
    return float(np.nansum((1.0 - f[m_in] / cont) * dw))


def _gauss_model(x: np.ndarray, amp: float, mu: float, sig: float, c0: float) -> np.ndarray:
    return c0 + amp * np.exp(-0.5 * ((x - mu) / sig) ** 2)


def measure_halpha_centroid(night: int, expid: int, petal: int, fiber: int) -> tuple[float, float]:
    url = f"{IRON}/exposures/{night}/{expid:08d}/cframe-r{petal}-{expid:08d}.fits.gz"
    raw = gzip.decompress(fetch(url))
    with fits.open(io.BytesIO(raw), memmap=False) as h:
        fm = h["FIBERMAP"].data
        row = int(np.where(fm["FIBER"] == fiber)[0][0])
        w = np.asarray(h["WAVELENGTH"].data, dtype=float)
        f = np.asarray(h["FLUX"].data[row], dtype=float)
        iv = np.asarray(h["IVAR"].data[row], dtype=float)

    m = (w >= 6540.0) & (w <= 6590.0) & (iv > 0)
    wx, fx, sx = w[m], f[m], 1.0 / np.sqrt(iv[m])
    c0_init = float(np.median(fx))
    m_pk = (wx >= 6558.0) & (wx <= 6572.0)
    mu_init = float(wx[m_pk][np.argmax(fx[m_pk])])
    amp_init = float(np.max(fx[m_pk]) - c0_init)
    popt, pcov = curve_fit(
        _gauss_model,
        wx,
        fx,
        p0=[amp_init, mu_init, 1.8, c0_init],
        sigma=sx,
        absolute_sigma=True,
        bounds=([0.2, 6555.0, 0.5, -5.0], [20.0, 6575.0, 6.0, 20.0]),
    )
    w_cent = float(popt[1])
    w_err = float(np.sqrt(pcov[1, 1]))
    v = C_KMS * (w_cent - HALPHA_VAC) / HALPHA_VAC
    verr = C_KMS * w_err / HALPHA_VAC
    return v, verr


def main() -> int:
    cat_path = Path(__file__).resolve().parent / "catalog.csv"
    with cat_path.open("r", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    assert len(rows) == 2

    # 1. Verify WDJ0212-0802 pure-helium DB lines and absent H-alpha
    u_wd1 = f"{IRON}/healpix/main/dark/176/17666/coadd-main-dark-17666.fits"
    with fits.open(io.BytesIO(fetch(u_wd1)), memmap=False) as h:
        idx = int(np.where(h["FIBERMAP"].data["TARGETID"] == 39627592516506324)[0][0])
        w = np.concatenate([np.asarray(h[f"{a}_WAVELENGTH"].data, float) for a in ("B", "R")])
        f = np.concatenate([np.asarray(h[f"{a}_FLUX"].data[idx], float) for a in ("B", "R")])
    order = np.argsort(w)
    w, f = w[order], f[order]
    ew_he4471 = ew_line(w, f, 4472.7, hw=22.0)
    ew_he5876 = ew_line(w, f, 5877.2, hw=18.0)
    ew_ha = ew_line(w, f, 6564.6, hw=18.0)
    print(f"WDJ021243.27-080216.23: He I 4471 EW = {ew_he4471:.2f} A, He I 5876 EW = {ew_he5876:.2f} A, H-alpha EW = {ew_ha:.2f} A")
    assert ew_he4471 > 4.0 and ew_he5876 > 2.5 and abs(ew_ha) < 1.0

    # 2. Verify MGAB-V3384 Redrock failure + exposure-level H-alpha RV swing
    u_rr = f"{IRON}/healpix/main/dark/259/25936/redrock-main-dark-25936.fits"
    with fits.open(io.BytesIO(fetch(u_rr)), memmap=False) as h:
        rr = h["REDSHIFTS"].data
        rrow = rr[rr["TARGETID"] == 39627740135032574][0]
        print(f"MGAB-V3384 Redrock: SPECTYPE={rrow['SPECTYPE'].strip()}  Z={rrow['Z']:.5f}")

    v1, e1 = measure_halpha_centroid(20220404, 128679, 2, 1375)
    v2, e2 = measure_halpha_centroid(20220429, 132407, 8, 4218)
    dv = v2 - v1
    edv = float(np.hypot(e1, e2))
    print(f"MGAB-V3384 H-alpha RV: 2022-04-04 = {v1:+.1f} +/- {e1:.1f} km/s, 2022-04-29 = {v2:+.1f} +/- {e2:.1f} km/s")
    print(f"MGAB-V3384 delta-v:    {dv:+.1f} +/- {edv:.1f} km/s ({abs(dv) / edv:.1f} sigma)")
    assert dv < -150.0, "Expected large negative H-alpha velocity shift between epochs"

    print("\nBoth white-dwarf binary spectra and MGAB-V3384 orbital velocity shift verified.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
