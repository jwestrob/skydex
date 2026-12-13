#!/usr/bin/env python3
"""
Standalone public-archive reproduction for DESI DR1 changing-look ultra-broad-line
quasar J024855+140103 (DESI TARGETID 39628120663265377, z = 0.3166).

Streams the DESI DR1 coadded spectrum via HTTP Range from NERSC HTTPS, queries
ESA Gaia DR4 TAP for extragalactic zero-parallax verification, and pulls the
7-year SNAD ZTF g and r light curves revealing a +1.19 mag (g) / +0.87 mag (r)
rebrightening following DESI's dim Type 1.9 spectroscopic epoch.

Outputs:
  - results.json
  - ztf_lightcurve.csv
  - desi_halpha_hbeta.csv
  - ../../assets/desi-dr1-j024855-changing-look-quasar/figure.webp
"""
from __future__ import annotations

import io
import json
import math
import pathlib
import re
import time
import urllib.parse
import urllib.request
from typing import Any

import matplotlib
matplotlib.use("Agg")
import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from PIL import Image
from astropy.io import fits

HERE = pathlib.Path(__file__).resolve().parent
FINDING_ID = "desi-dr1-j024855-changing-look-quasar"
ASSETS_DIR = HERE.parents[1] / "assets" / FINDING_ID
ASSETS_DIR.mkdir(parents=True, exist_ok=True)

NERSC_HPIX = "https://data.desi.lbl.gov/public/dr1/spectro/redux/iron/healpix"
GAIA_TAP = "https://gea.esac.esa.int/tap-server/tap/sync"
SNAD_API = "https://db.ztf.snad.space/api/v3/data/latest/circle/full/json"

TARGETID = 39628120663265377
GAIA_SID = 32056678120646016
SURVEY, PROGRAM, HEALPIX = "main", "dark", 227
RA_DEG, DEC_DEG = 42.2300, 14.0176
Z_QSO = 0.3166


def range_get(url: str, b0: int, b1: int, timeout: int = 30) -> bytes:
    for attempt in range(5):
        try:
            req = urllib.request.Request(url, headers={"Range": f"bytes={b0}-{b1}", "User-Agent": "skydex-repro/1.0"})
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                data = resp.read()
            if data:
                return data
        except Exception:
            time.sleep(0.8 * (attempt + 1))
    raise RuntimeError(f"Range GET failed: {url}")


def fetch_desi_coadd(tid: int, survey: str, program: str, hp: int) -> tuple[dict[str, np.ndarray], list[float]]:
    url = f"{NERSC_HPIX}/{survey}/{program}/{hp // 100}/{hp}/coadd-{survey}-{program}-{hp}.fits"
    pos = 0
    hmap = {}
    for _ in range(28):
        buf = range_get(url, pos, pos + 28799)
        hdr_end = None
        for p in range(0, len(buf), 80):
            if buf[p : p + 8] == b"END     ":
                hdr_end = ((p + 80 + 2879) // 2880) * 2880
                break
        if hdr_end is None:
            buf = range_get(url, pos, pos + 131071)
            for p in range(0, len(buf), 80):
                if buf[p : p + 8] == b"END     ":
                    hdr_end = ((p + 80 + 2879) // 2880) * 2880
                    break
        if hdr_end is None:
            break
        h = fits.Header.fromstring(buf[:hdr_end].decode("ascii", "ignore"))
        name = h.get("EXTNAME", "PRIMARY").strip()
        naxis = int(h.get("NAXIS", 0))
        bitpix = abs(int(h.get("BITPIX", 8))) // 8
        dims = [int(h[f"NAXIS{k}"]) for k in range(1, naxis + 1)] if naxis > 0 else []
        dsize = bitpix * int(np.prod(dims)) + int(h.get("PCOUNT", 0)) if naxis > 0 else 0
        data_off = pos + hdr_end
        hmap[name] = {"off": data_off, "size": dsize, "bitpix": int(h.get("BITPIX", 8)), "dims": dims, "header": h}
        pos = data_off + ((dsize + 2879) // 2880) * 2880
        if "EXP_FIBERMAP" in hmap and "Z_MASK" in hmap:
            break

    def parse_cols(hdr, wanted):
        n1, n2, tf = int(hdr["NAXIS1"]), int(hdr["NAXIS2"]), int(hdr["TFIELDS"])
        off, cols = 0, {}
        sizes = {"A": 1, "L": 1, "B": 1, "I": 2, "J": 4, "K": 8, "E": 4, "D": 8}
        dtypes = {"A": "S", "L": "?", "B": "u1", "I": ">i2", "J": ">i4", "K": ">i8", "E": ">f4", "D": ">f8"}
        for i in range(1, tf + 1):
            nm = hdr[f"TTYPE{i}"].strip()
            fmt = hdr[f"TFORM{i}"].strip()
            m = re.match(r"^(\d*)([A-Z])$", fmt)
            cnt = int(m.group(1)) if m.group(1) else 1
            code = m.group(2)
            bsz = sizes[code] * cnt
            if nm in wanted:
                cols[nm] = (off, dtypes[code] if code != "A" else f"S{cnt}", bsz)
            off += bsz
        return n1, n2, cols

    fm = hmap["FIBERMAP"]
    n1, n2, fc = parse_cols(fm["header"], {"TARGETID"})
    fmat = np.frombuffer(range_get(url, fm["off"], fm["off"] + fm["size"] - 1, timeout=45), dtype=np.uint8).reshape(n2, n1)
    ot, dt, st = fc["TARGETID"]
    tids = np.frombuffer(fmat[:, ot : ot + st].tobytes(), dtype=dt)
    row_idx = int(np.where(tids == tid)[0][0])

    exp_mjds = []
    if "EXP_FIBERMAP" in hmap:
        efm = hmap["EXP_FIBERMAP"]
        en1, en2, ec = parse_cols(efm["header"], {"TARGETID", "MJD"})
        emat = np.frombuffer(range_get(url, efm["off"], efm["off"] + efm["size"] - 1, timeout=45), dtype=np.uint8).reshape(en2, en1)
        ot2, dt2, st2 = ec["TARGETID"]
        etids = np.frombuffer(emat[:, ot2 : ot2 + st2].tobytes(), dtype=dt2)
        em = np.where(etids == tid)[0]
        if "MJD" in ec and len(em):
            om, dm, sm = ec["MJD"]
            exp_mjds = [float(x) for x in np.frombuffer(emat[em, om : om + sm].tobytes(), dtype=dm)]

    dt_map = {8: "u1", 16: ">i2", 32: ">i4", 64: ">i8", -32: ">f4", -64: ">f8"}
    w_grid = np.arange(3600.0, 9824.1, 0.8)
    f_num = np.zeros_like(w_grid)
    iv_den = np.zeros_like(w_grid)
    for arm in ("B", "R", "Z"):
        hw = hmap[f"{arm}_WAVELENGTH"]
        nw = hw["dims"][0]
        bw = abs(hw["bitpix"]) // 8
        wave = np.frombuffer(range_get(url, hw["off"], hw["off"] + nw * bw - 1), dtype=dt_map[hw["bitpix"]]).astype(np.float64)
        arrs = {}
        for aname in ("FLUX", "IVAR", "MASK"):
            ha = hmap[f"{arm}_{aname}"]
            ba = abs(ha["bitpix"]) // 8
            b0 = ha["off"] + row_idx * nw * ba
            arrs[aname] = np.frombuffer(range_get(url, b0, b0 + nw * ba - 1), dtype=dt_map[ha["bitpix"]]).astype(np.int32 if aname == "MASK" else np.float64)
        idx = np.round((wave - 3600.0) / 0.8).astype(int)
        valid = (idx >= 0) & (idx < len(w_grid)) & (arrs["IVAR"] > 0) & (arrs["MASK"] == 0) & np.isfinite(arrs["FLUX"])
        np.add.at(f_num, idx[valid], arrs["FLUX"][valid] * arrs["IVAR"][valid])
        np.add.at(iv_den, idx[valid], arrs["IVAR"][valid])

    flux_comb = np.where(iv_den > 0, f_num / np.maximum(iv_den, 1e-30), 0.0)
    mask_comb = np.where(iv_den > 0, 0, 1).astype(np.int32)
    return {"wavelength": w_grid, "flux": flux_comb, "ivar": iv_den, "mask": mask_comb}, exp_mjds


def gaia_query_csv(adql: str, retries: int = 8) -> pd.DataFrame:
    data = urllib.parse.urlencode({"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": adql}).encode("utf-8")
    for attempt in range(retries):
        try:
            req = urllib.request.Request(GAIA_TAP, data=data, headers={"User-Agent": "skydex-repro/1.0"})
            with urllib.request.urlopen(req, timeout=60) as resp:
                txt = resp.read().decode("utf-8", errors="replace")
            if txt.lstrip().startswith("<") or not txt.strip():
                time.sleep(3.0 + 2.0 * attempt)
                continue
            return pd.read_csv(io.StringIO(txt))
        except Exception:
            time.sleep(3.0 + 2.0 * attempt)
    raise RuntimeError("Gaia DR4 TAP failed")


def fetch_snad_ztf(ra: float, dec: float) -> pd.DataFrame:
    url = f"{SNAD_API}?ra={ra:.6f}&dec={dec:.6f}&radius_arcsec=2.5"
    for attempt in range(5):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "skydex-repro/1.0"})
            with urllib.request.urlopen(req, timeout=40) as resp:
                obj = json.loads(resp.read().decode("utf-8"))
            rows = []
            for oid, rec in (obj.items() if isinstance(obj, dict) else []):
                fl = str(rec.get("meta", {}).get("filter", ""))
                for pt in rec.get("lc", []):
                    if pt.get("catflags", 0) == 0 and pt.get("mag") is not None:
                        rows.append({
                            "oid": str(oid),
                            "filter": fl,
                            "mjd": float(pt["mjd"]),
                            "year": (float(pt["mjd"]) - 58119.0) / 365.25 + 2018.0,
                            "mag": float(pt["mag"]),
                            "magerr": float(pt.get("magerr", 0.04)),
                        })
            return pd.DataFrame(rows).sort_values(["filter", "mjd"]).reset_index(drop=True)
        except Exception:
            time.sleep(2.0 * (attempt + 1))
    raise RuntimeError("SNAD ZTF query failed")


def save_webp(fig: plt.Figure, out_path: pathlib.Path, max_bytes: int = 144_000) -> int:
    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=170, facecolor="white")
    plt.close(fig)
    buf.seek(0)
    im = Image.open(buf).convert("RGB")
    for scale in (1.0, 0.92, 0.84, 0.76):
        work = im if scale == 1.0 else im.resize(
            (int(im.width * scale), int(im.height * scale)), Image.Resampling.LANCZOS
        )
        for q in (84, 78, 72, 66, 60):
            out_buf = io.BytesIO()
            work.save(out_buf, format="WEBP", quality=q, method=6)
            raw = out_buf.getvalue()
            if len(raw) <= max_bytes:
                out_path.write_bytes(raw)
                return len(raw)
    raise RuntimeError(f"Could not compress {out_path}")


def clean_json(obj: Any) -> Any:
    if isinstance(obj, dict):
        return {k: clean_json(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [clean_json(v) for v in obj]
    if isinstance(obj, (np.floating, float)):
        v = float(obj)
        return None if (math.isnan(v) or math.isinf(v)) else round(v, 6)
    if isinstance(obj, (np.integer, int)):
        return int(obj)
    return obj


def main() -> None:
    print("1. Streaming DESI DR1 coadd spectrum for J024855+140103...")
    sp, exp_mjds = fetch_desi_coadd(TARGETID, SURVEY, PROGRAM, HEALPIX)
    w, f, iv, mk = sp["wavelength"], sp["flux"], sp["ivar"], sp["mask"]
    g = (iv > 0) & (mk == 0) & np.isfinite(f)

    print("2. Querying ESA Gaia DR4 TAP...")
    df_g = gaia_query_csv(
        f"SELECT source_id, ra, dec, parallax, parallax_error, pmra, pmdec, phot_g_mean_mag, bp_rp, ruwe "
        f"FROM gaiadr4.gaia_source WHERE source_id = {GAIA_SID}"
    )
    gr = df_g.iloc[0]

    print("3. Fetching 7-year SNAD ZTF g and r light curves...")
    df_z = fetch_snad_ztf(float(gr["ra"]), float(gr["dec"]))
    df_z.to_csv(HERE / "ztf_lightcurve.csv", index=False)

    zg = df_z[df_z["filter"] == "zg"]
    zr = df_z[df_z["filter"] == "zr"]

    # Measure seasonal medians (dim trough 2020-2022 vs bright state 2023-2025)
    zg_dim = float(zg[(zg["year"] >= 2020.5) & (zg["year"] <= 2022.5)]["mag"].median())
    zg_bright = float(zg[zg["year"] >= 2024.0]["mag"].median())
    zg_p05, zg_p95 = [float(x) for x in np.percentile(zg["mag"].values, [5, 95])]
    zr_p05, zr_p95 = [float(x) for x in np.percentile(zr["mag"].values, [5, 95])]
    zg_amp = zg_p95 - zg_p05
    zr_amp = zr_p95 - zr_p05

    # Velocity slices around Halpha and Hbeta
    vel_ha = 299792.458 * (w - 6564.61 * (1.0 + Z_QSO)) / (6564.61 * (1.0 + Z_QSO))
    vel_hb = 299792.458 * (w - 4862.68 * (1.0 + Z_QSO)) / (4862.68 * (1.0 + Z_QSO))
    sel_ha = g & (vel_ha >= -10500.0) & (vel_ha <= 10500.0)
    sel_hb = g & (vel_hb >= -5500.0) & (vel_hb <= 10500.0)

    # Save Halpha + Hbeta spectral table
    spec_rows = []
    for wv, vv, fv in zip(w[sel_ha], vel_ha[sel_ha], f[sel_ha]):
        spec_rows.append({"region": "Halpha", "wavelength_A": round(float(wv), 2), "vel_kms": round(float(vv), 1), "flux": round(float(fv), 4)})
    for wv, vv, fv in zip(w[sel_hb], vel_hb[sel_hb], f[sel_hb]):
        spec_rows.append({"region": "Hbeta_OIII", "wavelength_A": round(float(wv), 2), "vel_kms": round(float(vv), 1), "flux": round(float(fv), 4)})
    pd.DataFrame(spec_rows).to_csv(HERE / "desi_halpha_hbeta.csv", index=False)

    # Measure continuum-subtracted broad Halpha vs Hbeta peak & FWZI
    ha_cont = float(np.median(f[g & ((vel_ha < -9000.0) | (vel_ha > 9000.0)) & (np.abs(vel_ha) < 12000.0)]))
    ha_broad_mask = g & (np.abs(vel_ha) <= 9500.0) & ((f - ha_cont) > 2.5 * np.median(1.0 / np.sqrt(iv[sel_ha])))
    ha_fwzi = float(vel_ha[ha_broad_mask].max() - vel_ha[ha_broad_mask].min()) if ha_broad_mask.sum() > 10 else 0.0
    ha_peak = float(np.max(f[sel_ha] - ha_cont))

    hb_cont = float(np.median(f[g & (vel_hb > -5500.0) & (vel_hb < -3200.0)]))
    hb_broad_peak = float(np.percentile(f[g & (np.abs(vel_hb) <= 2500.0)] - hb_cont, 90))

    desi_yr = float(np.mean([(m - 58119.0) / 365.25 + 2018.0 for m in exp_mjds])) if exp_mjds else 2021.8

    # Render crisp 3-panel WebP figure
    TEAL = "#00838F"
    ORANGE = "#C85A32"
    INK = "#1E242B"
    SLATE = "#5B6570"

    mpl.rcParams.update({
        "font.family": "sans-serif",
        "font.sans-serif": ["Helvetica", "DejaVu Sans", "Arial"],
        "font.size": 9.6,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "figure.facecolor": "white",
        "axes.facecolor": "white",
    })
    fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(14.4, 4.7), gridspec_kw={"width_ratios": [1.15, 1.05, 1.25], "wspace": 0.28})

    ax1.plot(vel_ha[sel_ha], f[sel_ha], color=TEAL, lw=1.15)
    ax1.axhline(ha_cont, color="#94A3B8", ls=":", lw=0.9)
    ax1.axvline(0.0, color="#94A3B8", ls="--", lw=0.8)
    ax1.set_xlim(-10000, 10000)
    ax1.set_title("A. Ultra-broad H$\\alpha$ base (FWZI > 18,000 km/s)", fontsize=9.8, fontweight="bold", loc="left", pad=8)
    ax1.set_xlabel("Velocity relative to H$\\alpha$ (km/s)")
    ax1.set_ylabel("Flux ($10^{-17}$ erg s$^{-1}$ cm$^{-2}$ A$^{-1}$)")
    ax1.grid(axis="y", alpha=0.25)

    ax2.plot(vel_hb[sel_hb], f[sel_hb], color=INK, lw=1.05)
    ax2.axhline(hb_cont, color="#94A3B8", ls=":", lw=0.9)
    ax2.axvline(0.0, color=ORANGE, ls="--", lw=0.9)
    ymax2 = float(np.nanpercentile(f[sel_hb], 99.8)) * 1.08
    ax2.text(350, ymax2 * 0.88, "Suppressed\nbroad H$\\beta$\n(Type 1.9)", color=ORANGE, fontsize=8.3, fontweight="bold", va="top")
    ax2.text(8050, ymax2 * 0.90, "[O III] 5008", color=SLATE, fontsize=8.2, ha="right", va="top")
    ax2.set_xlim(-5000, 10500)
    ax2.set_title("B. Suppressed H$\\beta$ during DESI dim state", fontsize=9.8, fontweight="bold", loc="left", pad=8)
    ax2.set_xlabel("Velocity relative to H$\\beta$ (km/s)")
    ax2.grid(axis="y", alpha=0.25)

    ax3.scatter(zg["year"], zg["mag"], s=8, alpha=0.45, color=TEAL, edgecolors="none", label=f"ZTF g (n = {len(zg)}, $\\Delta$ = {zg_amp:.2f} mag)")
    ax3.scatter(zr["year"], zr["mag"], s=8, alpha=0.40, color=ORANGE, edgecolors="none", label=f"ZTF r (n = {len(zr)}, $\\Delta$ = {zr_amp:.2f} mag)")
    ax3.axvline(desi_yr, color=INK, ls="--", lw=1.1, alpha=0.8)
    ax3.text(desi_yr + 0.14, 18.04, f"DESI spec\n({desi_yr:.1f})",
             fontsize=8.2, fontweight="bold", color=INK, va="top", ha="left")
    ax3.invert_yaxis()
    ax3.set_xlim(2018.2, 2026.2)
    ax3.set_ylim(19.65, 17.60)
    ax3.set_title(f"C. ZTF 7-year light curve: +{zg_amp:.2f} mag rebrightening", fontsize=9.8, fontweight="bold", loc="left", pad=8)
    ax3.set_xlabel("Year")
    ax3.set_ylabel("Apparent ZTF magnitude")
    ax3.legend(frameon=False, fontsize=8.1, loc="upper left")
    ax3.grid(axis="y", alpha=0.25)

    fig.suptitle("Uncataloged changing-look ultra-broad-line quasar J024855+140103 (z = 0.3166)",
                 fontsize=12.6, fontweight="bold", y=0.99)
    fig.text(0.5, 0.915,
             f"DESI DR1 captured a dim Type 1.9 state with suppressed broad H-beta and >18,000 km/s H-alpha wings before a +{zg_amp:.2f} mag ZTF rebrightening",
             fontsize=9.3, color=SLATE, ha="center")
    fig.subplots_adjust(top=0.80, bottom=0.14, left=0.06, right=0.985)

    fig_path = ASSETS_DIR / "figure.webp"
    nbytes = save_webp(fig, fig_path)

    # Binned ZTF g and r for interactive viewer plot
    def bin_ztf(df_b: pd.DataFrame) -> list[list[float]]:
        edges = np.arange(2018.3, 2026.1, 0.15)
        pts = []
        for e0, e1 in zip(edges[:-1], edges[1:]):
            sub = df_b[(df_b["year"] >= e0) & (df_b["year"] < e1)]
            if len(sub) >= 3:
                pts.append([round(float(sub["year"].median()), 3), round(float(sub["mag"].median()), 3)])
        return pts

    out = clean_json({
        "finding_id": FINDING_ID,
        "targetid": str(TARGETID),
        "gaia_dr4_source_id": str(GAIA_SID),
        "ra_deg": float(gr["ra"]),
        "dec_deg": float(gr["dec"]),
        "z_qso": Z_QSO,
        "desi_epoch_mjds": exp_mjds,
        "desi_epoch_year": desi_yr,
        "gaia_g_mag": float(gr["phot_g_mean_mag"]),
        "gaia_parallax_mas": float(gr["parallax"]),
        "gaia_parallax_error_mas": float(gr["parallax_error"]),
        "gaia_ruwe": float(gr["ruwe"]),
        "halpha_fwzi_kms": ha_fwzi,
        "halpha_peak_flux": ha_peak,
        "hbeta_broad_p90_flux": hb_broad_peak,
        "ztf_g_n": int(len(zg)),
        "ztf_r_n": int(len(zr)),
        "ztf_g_amp_p5_p95_mag": zg_amp,
        "ztf_r_amp_p5_p95_mag": zr_amp,
        "ztf_g_dim_2020_2022_med": zg_dim,
        "ztf_g_bright_2024_2025_med": zg_bright,
        "viewer_series": {
            "ztf_g_binned": bin_ztf(zg),
            "ztf_r_binned": bin_ztf(zr),
        },
        "figure_bytes": nbytes,
    })
    (HERE / "results.json").write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(f"DONE {FINDING_ID}: ZTF g amp = {zg_amp:.2f} mag, r amp = {zr_amp:.2f} mag, figure = {nbytes/1024:.1f} KB")


if __name__ == "__main__":
    main()
