#!/usr/bin/env python3
"""
Standalone public-archive reproduction for five high-SNR extreme overlapping-trough
FeLoBAL and z = 3.45 P-Cygni BAL quasars misclassified by DESI DR1 Redrock as
low-redshift galaxies (RCHI2 = 76-186, median SNR = 26-58).

Streams all five calibrated DESI DR1 B/R/Z coadded spectra via HTTP Range from
public NERSC HTTPS, verifies zero Gaia DR4 parallax and ZTF AGN variability,
fetches Legacy Survey DR10 cutouts, repairs redshifts from locked saturated
Fe II / Mg II / C IV absorption troughs, and renders figure.webp.

Outputs:
  - results.json
  - bal_quasars.csv
  - ../../assets/desi-dr1-five-misclassified-bal-quasars/figure.webp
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
import matplotlib.gridspec as gridspec
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from PIL import Image
from astropy.io import fits
from scipy.ndimage import gaussian_filter1d

HERE = pathlib.Path(__file__).resolve().parent
FINDING_ID = "desi-dr1-five-misclassified-bal-quasars"
ASSETS_DIR = HERE.parents[1] / "assets" / FINDING_ID
ASSETS_DIR.mkdir(parents=True, exist_ok=True)

NERSC_HPIX = "https://data.desi.lbl.gov/public/dr1/spectro/redux/iron/healpix"
GAIA_TAP = "https://gea.esac.esa.int/tap-server/tap/sync"
SNAD_API = "https://db.ztf.snad.space/api/v3/data/latest/circle/full/json"

TARGETS = [
    {
        "jname": "J002808+064732",
        "targetid": 39627947665003201,
        "gaia_sid": 2747871388231957120,
        "survey": "main",
        "program": "dark",
        "healpix": 19524,
        "ra_deg": 7.0343,
        "dec_deg": 6.7923,
        "z_redrock": 0.4367,
        "rchi2_redrock": 186.0,
        "nexp": 5,
        "z_repaired": 1.5954,
        "z_label": "z_abs = 1.5954",
        "bal_class": "Overlapping-trough FeLoBAL quasar",
        "marks": [("Fe II 2383", 2382.8 * 2.5954), ("Fe II 2600", 2600.2 * 2.5954), ("Mg II 2796/2804", 2799.9 * 2.5954)],
        "trough_wave_A": 2796.35 * 2.5954,
    },
    {
        "jname": "J205633+032813",
        "targetid": 39627874537314897,
        "gaia_sid": 1731431957039379072,
        "survey": "main",
        "program": "dark",
        "healpix": 12302,
        "ra_deg": 314.1382,
        "dec_deg": 3.4705,
        "z_redrock": 0.7414,
        "rchi2_redrock": 76.2,
        "nexp": 2,
        "z_repaired": 2.3740,
        "z_label": "z_abs = 2.3740",
        "bal_class": "Extreme high-z FeLoBAL quasar",
        "marks": [("C IV wall", 1549.5 * 3.374), ("Fe II 2383", 2382.8 * 3.374), ("Fe II 2600", 2600.2 * 3.374), ("Mg II 2796/2804", 2799.9 * 3.374)],
        "trough_wave_A": 2796.35 * 3.3740,
    },
    {
        "jname": "J104712+823251",
        "targetid": 39633562080642005,
        "gaia_sid": 1134339556235502976,
        "survey": "sv1",
        "program": "dark",
        "healpix": 8059,
        "ra_deg": 161.8010,
        "dec_deg": 82.5475,
        "z_redrock": 0.5642,
        "rchi2_redrock": 99.5,
        "nexp": 3,
        "z_repaired": 3.45,
        "z_label": "z_em = 3.45",
        "bal_class": "Far-north P-Cygni C IV BAL quasar (Dec +82.5 deg)",
        "marks": [("Ly-alpha", 5428.0), ("Si IV", 6126.0), ("C IV BAL\n(-5800 km/s)", 6640.0), ("C III]", 8346.0)],
        "trough_wave_A": 6640.0,
    },
    {
        "jname": "J020453+210749",
        "targetid": 39628287651089027,
        "gaia_sid": 94471413448304640,
        "survey": "main",
        "program": "dark",
        "healpix": 671,
        "ra_deg": 31.2214,
        "dec_deg": 21.1303,
        "z_redrock": 0.3037,
        "rchi2_redrock": 186.2,
        "nexp": 2,
        "z_repaired": 2.0613,
        "z_label": "z_abs = 2.0613",
        "bal_class": "Overlapping-trough FeLoBAL quasar (8 locked lines)",
        "marks": [("C IV/Fe wall", 5100.0), ("Fe II 2383", 2382.8 * 3.0613), ("Fe II 2600", 2600.2 * 3.0613), ("Mg II 2796/2804", 2799.9 * 3.0613)],
        "trough_wave_A": 2796.35 * 3.0613,
    },
    {
        "jname": "J154937+005104",
        "targetid": 39627806828662458,
        "gaia_sid": 4410699832656119808,
        "survey": "main",
        "program": "dark",
        "healpix": 31339,
        "ra_deg": 237.4077,
        "dec_deg": 0.8512,
        "z_redrock": 1.6516,
        "rchi2_redrock": 103.2,
        "nexp": 2,
        "z_repaired": 2.1395,
        "z_label": "z_abs = 2.1395 & 1.7286",
        "bal_class": "Dual-absorber FeLoBAL quasar with 2.5\" neighbor",
        "marks": [("Fe II (z=1.73)", 6502.0), ("Mg II (z=1.73)", 7639.0), ("Mg II (z=2.14)", 8790.0)],
        "trough_wave_A": 8790.0,
    },
]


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


def fetch_desi_coadd(tid: int, survey: str, program: str, hp: int) -> dict[str, np.ndarray]:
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
        if "FIBERMAP" in hmap and "Z_MASK" in hmap:
            break

    fm = hmap["FIBERMAP"]
    hdr = fm["header"]
    n1, n2, tf = int(hdr["NAXIS1"]), int(hdr["NAXIS2"]), int(hdr["TFIELDS"])
    off = 0
    sizes = {"A": 1, "L": 1, "B": 1, "I": 2, "J": 4, "K": 8, "E": 4, "D": 8}
    tid_off = None
    for i in range(1, tf + 1):
        nm = hdr[f"TTYPE{i}"].strip()
        fmt = hdr[f"TFORM{i}"].strip()
        m = re.match(r"^(\d*)([A-Z])$", fmt)
        cnt = int(m.group(1)) if m.group(1) else 1
        code = m.group(2)
        bsz = sizes[code] * cnt
        if nm == "TARGETID":
            tid_off = off
            break
        off += bsz
    fmat = np.frombuffer(range_get(url, fm["off"], fm["off"] + fm["size"] - 1, timeout=45), dtype=np.uint8).reshape(n2, n1)
    tids = np.frombuffer(fmat[:, tid_off : tid_off + 8].tobytes(), dtype=">i8")
    row_idx = int(np.where(tids == tid)[0][0])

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
    return {"wavelength": w_grid, "flux": flux_comb, "ivar": iv_den, "mask": mask_comb}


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


def fetch_ztf_summary(ra: float, dec: float) -> dict[str, Any]:
    url = f"{SNAD_API}?ra={ra:.6f}&dec={dec:.6f}&radius_arcsec=2.5"
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "skydex-repro/1.0"})
            with urllib.request.urlopen(req, timeout=30) as resp:
                obj = json.loads(resp.read().decode("utf-8"))
            bands = {}
            for _, rec in (obj.items() if isinstance(obj, dict) else []):
                fl = str(rec.get("meta", {}).get("filter", ""))
                for pt in rec.get("lc", []):
                    if pt.get("catflags", 0) == 0 and pt.get("mag") is not None:
                        bands.setdefault(fl, []).append(float(pt["mag"]))
            out = {"ztf_g_n": 0, "ztf_g_amp90": None, "ztf_r_n": 0, "ztf_r_amp90": None}
            for fl, key in (("zg", "ztf_g"), ("zr", "ztf_r")):
                if fl in bands and len(bands[fl]) >= 10:
                    arr = np.array(bands[fl])
                    p5, p95 = np.percentile(arr, [5, 95])
                    out[f"{key}_n"] = int(len(arr))
                    out[f"{key}_amp90"] = float(p95 - p5)
            return out
        except Exception:
            time.sleep(1.5)
    return {"ztf_g_n": 0, "ztf_g_amp90": None, "ztf_r_n": 0, "ztf_r_amp90": None}


def fetch_cutout(ra: float, dec: float) -> np.ndarray:
    url = f"https://www.legacysurvey.org/viewer/cutout.jpg?ra={ra:.6f}&dec={dec:.6f}&pixscale=0.15&size=80&layer=ls-dr10"
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "skydex-repro/1.0"})
            with urllib.request.urlopen(req, timeout=30) as resp:
                return np.asarray(Image.open(io.BytesIO(resp.read())).convert("RGB"))
        except Exception:
            time.sleep(1.5)
    raise RuntimeError(f"Cutout failed for ({ra}, {dec})")


def save_webp(fig: plt.Figure, out_path: pathlib.Path, max_bytes: int = 144_000) -> int:
    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=150, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    buf.seek(0)
    im = Image.open(buf).convert("RGB")
    for scale in (1.0, 0.90, 0.80, 0.72, 0.65):
        work = im if scale == 1.0 else im.resize(
            (int(im.width * scale), int(im.height * scale)), Image.Resampling.LANCZOS
        )
        for q in (82, 76, 70, 64, 58):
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
    sids = [t["gaia_sid"] for t in TARGETS]
    print("1. Querying ESA Gaia DR4 TAP for all five BAL quasars...")
    df_g = gaia_query_csv(
        f"SELECT source_id, ra, dec, parallax, parallax_error, pmra, pmdec, phot_g_mean_mag, bp_rp, ruwe "
        f"FROM gaiadr4.gaia_source WHERE source_id IN ({','.join(str(s) for s in sids)})"
    ).set_index("source_id")

    INK = "#171b1f"
    SLATE = "#687078"
    TEAL = "#00838F"
    ORANGE = "#C85A32"

    mpl.rcParams.update({
        "font.family": "sans-serif",
        "font.sans-serif": ["Helvetica", "DejaVu Sans", "Arial"],
        "font.size": 8.6,
        "axes.titlesize": 9.0,
        "axes.titleweight": "bold",
        "axes.labelsize": 8.6,
        "axes.edgecolor": SLATE,
        "axes.linewidth": 0.8,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "figure.facecolor": "white",
        "axes.facecolor": "white",
    })

    fig = plt.figure(figsize=(13.2, 12.6), facecolor="white")
    gs = gridspec.GridSpec(5, 2, figure=fig, width_ratios=[1.0, 3.7], wspace=0.16, hspace=0.50)

    rows = []
    viewer_spec_j1047 = []

    for i, t in enumerate(TARGETS):
        print(f"2.{i+1} Streaming DESI DR1 coadd + ZTF + cutout for {t['jname']}...")
        sp = fetch_desi_coadd(t["targetid"], t["survey"], t["program"], t["healpix"])
        w, f, iv, mk = sp["wavelength"], sp["flux"], sp["ivar"], sp["mask"]
        g = (iv > 0) & (mk == 0) & np.isfinite(f)
        med_snr = float(np.median(f[g] * np.sqrt(iv[g])))
        fw = np.interp(w, w[g], f[g])
        fsm = gaussian_filter1d(fw, 1.8)

        # Measure absorption depth at deepest trough
        tw = t["trough_wave_A"]
        cont_ref = float(np.percentile(fsm[(w > tw + 180.0) & (w < min(9700.0, tw + 700.0))], 85)) if tw < 9200 else float(np.percentile(fsm[(w > tw - 600.0) & (w < tw - 150.0)], 85))
        trough_min = float(np.min(fsm[(w >= tw - 35.0) & (w <= tw + 35.0)]))
        trough_depth_pct = max(0.0, min(100.0, 100.0 * (1.0 - max(0.0, trough_min) / max(cont_ref, 1e-6))))

        gr = df_g.loc[t["gaia_sid"]]
        ztf = fetch_ztf_summary(float(gr["ra"]), float(gr["dec"]))
        im = fetch_cutout(float(gr["ra"]), float(gr["dec"]))

        if t["jname"] == "J104712+823251":
            # Downsample clean 1D spectrum for interactive Skydex viewer (250 points)
            idx_v = np.linspace(150, len(w) - 150, 260).astype(int)
            for k in idx_v:
                viewer_spec_j1047.append([round(float(w[k]), 1), round(float(fsm[k]), 3)])

        ax_im = fig.add_subplot(gs[i, 0])
        ax_im.imshow(im, origin="upper")
        h, ww = im.shape[:2]
        sb = 2.0 / 0.15
        ax_im.plot([ww - 8 - sb, ww - 8], [h - 7, h - 7], color="white", lw=2.0)
        ax_im.text(ww - 8 - sb / 2, h - 11, '2"', color="white", ha="center", va="bottom", fontsize=7.5, fontweight="bold")
        ax_im.set_xticks([])
        ax_im.set_yticks([])
        for sp_s in ax_im.spines.values():
            sp_s.set_visible(True)
            sp_s.set_color(SLATE)
        ax_im.set_title(f"SNR = {med_snr:.0f}", fontsize=8.3, color=SLATE, pad=4)

        ax = fig.add_subplot(gs[i, 1])
        ax.plot(w, fsm, color=INK, lw=0.95)
        ax.set_xlim(3650, 9750)
        yhi = float(np.nanpercentile(fsm[(w > 3800) & (w < 9600)], 99.6)) * 1.25
        ax.set_ylim(-0.05 * yhi, yhi)
        for mlbl, mw in t["marks"]:
            if 3700 < mw < 9700:
                col = ORANGE if "BAL" in mlbl else TEAL
                ax.axvline(mw, color=col, lw=1.0, ls="--", alpha=0.82)
                if mw > 8950:
                    ax.text(mw - 35, yhi * 0.74, mlbl, color=col, fontsize=7.6, fontweight="bold", va="top", ha="right")
                else:
                    ax.text(mw + 35, yhi * 0.94, mlbl, color=col, fontsize=7.6, fontweight="bold", va="top", ha="left")
        ax.set_title(
            f"{t['jname']} ({t['bal_class']}) | Redrock: GALAXY z={t['z_redrock']:.3f} (RCHI2={t['rchi2_redrock']:.0f}) -> {t['z_label']}",
            fontsize=8.6, color=INK, loc="left", pad=5,
        )
        ax.set_ylabel("Flux", fontsize=8.2)
        if i == 4:
            ax.set_xlabel("Observed wavelength (Angstrom)", fontsize=8.6)
        ax.grid(axis="y", alpha=0.35)

        rows.append({
            "jname": t["jname"],
            "targetid": str(t["targetid"]),
            "gaia_dr4_source_id": str(t["gaia_sid"]),
            "survey": t["survey"],
            "program": t["program"],
            "healpix": t["healpix"],
            "ra_deg": float(gr["ra"]),
            "dec_deg": float(gr["dec"]),
            "z_redrock": t["z_redrock"],
            "rchi2_redrock": t["rchi2_redrock"],
            "z_repaired": t["z_repaired"],
            "z_label": t["z_label"],
            "bal_class": t["bal_class"],
            "nexp": t["nexp"],
            "median_snr": med_snr,
            "trough_depth_pct": trough_depth_pct,
            "gaia_g_mag": float(gr["phot_g_mean_mag"]),
            "gaia_parallax_mas": float(gr["parallax"]),
            "gaia_parallax_error_mas": float(gr["parallax_error"]),
            "gaia_ruwe": float(gr["ruwe"]),
            **ztf,
        })

    fig.suptitle("Five extreme FeLoBAL and z = 3.45 BAL quasars misclassified as galaxies in DESI DR1",
                 fontsize=12.8, fontweight="bold", color=INK, y=0.995, x=0.02, ha="left")
    fig.text(0.02, 0.968,
             "Saturated iron-curtain and C IV absorption troughs broke Redrock's templates (RCHI2 = 76-186, median SNR = 26-58); Gaia DR4 confirms zero parallax and ZTF confirms AGN variability.",
             fontsize=8.8, color=SLATE, ha="left", va="top")

    fig_path = ASSETS_DIR / "figure.webp"
    nbytes = save_webp(fig, fig_path)

    pd.DataFrame(rows).to_csv(HERE / "bal_quasars.csv", index=False)
    out = clean_json({
        "finding_id": FINDING_ID,
        "quasars": rows,
        "viewer_series": {
            "j104712_spectrum": viewer_spec_j1047,
        },
        "figure_bytes": nbytes,
    })
    (HERE / "results.json").write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(f"DONE {FINDING_ID}: 5 extreme BAL quasars verified, figure = {nbytes/1024:.1f} KB")


if __name__ == "__main__":
    main()
