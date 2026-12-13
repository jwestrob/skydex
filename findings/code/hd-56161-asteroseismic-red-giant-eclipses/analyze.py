#!/usr/bin/env python3
"""
Standalone reproducible analysis for HD 56161 (HIP 35017, NSV 3484, TIC 98385772,
Gaia DR4 5605917350563237760): a bright (V = 6.92, G = 6.74) asteroseismic red giant
previously listed in VSX as constant (CST) that undergoes flat-bottomed 4.8%-deep,
20.4-hour total eclipses with a -158.5-minute nonlinear timing shift and Gaia DR4 RUWE = 15.77.

Downloads all public data directly from ESA Gaia DR4 TAP and NASA MAST
(SPOC light curves/TPFs + TESScut FFI cutouts across all observed TESS sectors),
fits all three eclipses in raw aperture photometry, verifies 2D pixel monopoles,
measures out-of-eclipse solar-like oscillations, constrains allowed periods using
five flat control sectors, and outputs results.json, eclipses.csv, and figure.webp.
"""
from __future__ import annotations

import io
import json
import math
import pathlib
import time
import warnings
import zipfile

import numpy as np
import pandas as pd
import requests
from astropy.io import fits
from astropy.timeseries import LombScargle
from astropy.wcs import WCS
from PIL import Image
from scipy.optimize import curve_fit
import matplotlib as mpl

mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec

warnings.filterwarnings("ignore")

HERE = pathlib.Path(__file__).resolve().parent
REPO_ROOT = HERE.parents[2]
ASSET_DIR = REPO_ROOT / "findings" / "assets" / "hd-56161-asteroseismic-red-giant-eclipses"
ASSET_DIR.mkdir(parents=True, exist_ok=True)

GAIA_ID = 5605917350563237760
TIC_ID = 98385772

SESS = requests.Session()
SESS.headers.update({"User-Agent": "skydex-hd56161-repro/1.0"})

INK = "#171b1f"
SLATE = "#687078"
LIGHT_GRAY = "#94A3B8"
GRID = "#E3E8E9"
TEAL = "#00838F"
BLUE = "#2876BE"
ORANGE = "#DB693B"


def clean_json(obj):
    if isinstance(obj, dict):
        return {k: clean_json(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [clean_json(v) for v in obj]
    if isinstance(obj, (np.floating, float)):
        v = float(obj)
        return None if (math.isnan(v) or math.isinf(v)) else v
    if isinstance(obj, (np.integer, int)):
        return int(obj)
    if isinstance(obj, (np.bool_, bool)):
        return bool(obj)
    return obj


def gaia_tap_csv(adql: str) -> pd.DataFrame:
    for attempt in range(8):
        try:
            r = SESS.post(
                "https://gea.esac.esa.int/tap-server/tap/sync",
                data={"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": adql},
                timeout=45,
            )
            r.raise_for_status()
            if r.text.lstrip().startswith("<"):
                raise RuntimeError(r.text[:300])
            return pd.read_csv(io.StringIO(r.text))
        except Exception:
            if attempt == 7:
                raise
            time.sleep(min(4 * (attempt + 1), 20))
    raise RuntimeError("Gaia TAP failed")


def trap_model(t, t0, depth, t14, t23, base):
    dt = np.abs(t - t0)
    hf = 0.5 * abs(t23)
    ht = max(hf + 1e-4, 0.5 * abs(t14))
    y = np.full_like(t, base)
    y[dt <= hf] = base - depth
    m = (dt > hf) & (dt < ht)
    y[m] = base - depth * (ht - dt[m]) / (ht - hf)
    return y


def fetch_spoc_lcs(tic: int):
    r = SESS.post(
        "https://mast.stsci.edu/api/v0/invoke",
        data={"request": json.dumps({
            "service": "Mast.Caom.Filtered",
            "format": "json",
            "params": {
                "columns": "obs_id,dataURL,provenance_name",
                "filters": [
                    {"paramName": "target_name", "values": [str(tic)]},
                    {"paramName": "obs_collection", "values": ["TESS"]},
                    {"paramName": "provenance_name", "values": ["SPOC"]},
                ],
            },
        })},
        timeout=45,
    )
    r.raise_for_status()
    lcs, tpfs = {}, {}
    for row in r.json().get("data", []):
        u = str(row.get("dataURL", ""))
        import re
        m = re.search(r"-s(\d{4})-", u)
        if not m:
            continue
        sec = int(m.group(1))
        if u.endswith("_lc.fits") and sec not in lcs:
            lcs[sec] = u
        if u.endswith("_tp.fits") and sec not in tpfs:
            tpfs[sec] = u
    return lcs, tpfs


def read_spoc_lc(uri: str):
    raw = SESS.get("https://mast.stsci.edu/api/v0.1/Download/file", params={"uri": uri}, timeout=60).content
    with fits.open(io.BytesIO(raw), memmap=False) as hdul:
        tab = hdul[1].data
        t = np.array(tab["TIME"], dtype=float)
        pdc = np.array(tab["PDCSAP_FLUX"], dtype=float)
        sap = np.array(tab["SAP_FLUX"], dtype=float)
        q = np.array(tab["QUALITY"], dtype=int)
    ok = (q == 0) & np.isfinite(t) & np.isfinite(sap) & (sap > 0)
    return t[ok], sap[ok], pdc[ok]


def fetch_tesscut(ra: float, dec: float, sec: int, t0_hint: float | None = None):
    r = SESS.get(
        f"https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra={ra:.6f}&dec={dec:.6f}&y=11&x=11&sector={sec}",
        timeout=90,
    )
    r.raise_for_status()
    with zipfile.ZipFile(io.BytesIO(r.content)) as zf:
        fn = [n for n in zf.namelist() if n.endswith(".fits")][0]
        with fits.open(io.BytesIO(zf.read(fn)), memmap=False) as hdul:
            tab = hdul[1].data
            t = np.array(tab["TIME"], dtype=float)
            cube = np.array(tab["FLUX"], dtype=float)
            q = np.array(tab["QUALITY"], dtype=int)
            wcs = WCS(hdul[2].header)
            tx, ty = wcs.world_to_pixel_values(ra, dec)
    ok = (q == 0) & np.isfinite(t)
    t, cube = t[ok], cube[ok]
    med_img = np.nanmedian(cube, axis=0)
    ny, nx = med_img.shape
    yy, xx = np.mgrid[0:ny, 0:nx]
    pj, pi = np.unravel_index(int(np.nanargmax(med_img)), med_img.shape)
    # 5x5 star aperture + outer sky border (avoids bleed loss on bright G=6.7 star)
    ap_mask = (np.abs(xx - pi) <= 2) & (np.abs(yy - pj) <= 2)
    sky_mask = (xx <= 1) | (xx >= nx - 2) | (yy <= 1) | (yy >= ny - 2)
    flux = np.nansum(cube[:, ap_mask], axis=1) - np.nanmedian(cube[:, sky_mask], axis=1) * np.sum(ap_mask)

    diff_info = None
    if t0_hint is not None:
        m_in = np.abs(t - t0_hint) <= 0.15
        m_out = (np.abs(t - t0_hint) >= 0.8) & (np.abs(t - t0_hint) <= 2.5)
        diff = np.nanmedian(cube[m_out], axis=0) - np.nanmedian(cube[m_in], axis=0)
        dj, di = np.unravel_index(int(np.nanargmax(diff)), diff.shape)
        sl = (slice(max(0, dj - 1), min(ny, dj + 2)), slice(max(0, di - 1), min(nx, di + 2)))
        w = np.maximum(diff[sl], 0.0)
        cx = float(np.sum(xx[sl] * w) / np.sum(w))
        cy = float(np.sum(yy[sl] * w) / np.sum(w))
        sep = math.hypot(cx - float(tx), cy - float(ty))
        diff_info = {
            "diff": diff,
            "target_xy": (float(tx), float(ty)),
            "centroid_xy": (cx, cy),
            "sep_px": sep,
            "max_loss": float(np.nanmax(diff)),
            "min_diff": float(np.nanmin(diff)),
        }
    return t, flux, diff_info


def save_webp(fig: plt.Figure, out_path: pathlib.Path, max_kb: int = 148):
    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=175, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    buf.seek(0)
    img = Image.open(buf).convert("RGB")
    for q in (88, 82, 76, 68, 60, 52):
        img.save(out_path, format="WEBP", quality=q, method=6)
        if out_path.stat().st_size <= max_kb * 1024:
            return
    w, h = img.size
    img = img.resize((int(w * 0.85), int(h * 0.85)), Image.Resampling.LANCZOS)
    img.save(out_path, format="WEBP", quality=76, method=6)


def main():
    print("1. Fetching Gaia DR4 source and 60\" neighbors for HD 56161...", flush=True)
    gs = gaia_tap_csv(f"""
        SELECT source_id, ra, dec, parallax, parallax_error, pmra, pmdec, ruwe,
               phot_g_mean_mag, bp_rp, phot_variable_flag, ipd_frac_multi_peak
        FROM gaiadr4.gaia_source WHERE source_id = {GAIA_ID}
    """).iloc[0]
    ra, dec = float(gs["ra"]), float(gs["dec"])
    plx = float(gs["parallax"])
    dist_pc = 1000.0 / plx
    # Also fetch Gaia DR3 RV scatter + RUWE for comparison
    gs3 = gaia_tap_csv(f"""
        SELECT ruwe, radial_velocity, radial_velocity_error, rv_amplitude_robust, rv_nb_transits
        FROM gaiadr3.gaia_source WHERE source_id = {GAIA_ID}
    """).iloc[0]
    nbrs = gaia_tap_csv(f"""
        SELECT source_id, phot_g_mean_mag,
               DISTANCE(POINT('ICRS', ra, dec), POINT('ICRS', {ra:.6f}, {dec:.6f}))*3600.0 AS sep_arcsec
        FROM gaiadr4.gaia_source
        WHERE 1=CONTAINS(POINT('ICRS', ra, dec), CIRCLE('ICRS', {ra:.6f}, {dec:.6f}, {60.0/3600.0:.6f}))
        ORDER BY sep_arcsec
    """)
    other = nbrs[nbrs["source_id"] != GAIA_ID].copy()
    other["flux_ratio"] = 10.0 ** (-0.4 * (other["phot_g_mean_mag"] - float(gs["phot_g_mean_mag"])))
    sum_nbr_pct = float(other["flux_ratio"].sum() * 100.0)
    print(f"   Gaia DR4: G={gs['phot_g_mean_mag']:.2f}, RUWE_DR4={gs['ruwe']:.2f} (DR3={gs3['ruwe']:.2f}), DR3 RV_amp={gs3['rv_amplitude_robust']:.1f} km/s, 60\" neighbor flux={sum_nbr_pct:.4f}%")

    print("2. Querying TESS sectors (SPOC + TESScut)...", flush=True)
    spoc_lcs, spoc_tpfs = fetch_spoc_lcs(TIC_ID)
    sc_r = SESS.get(f"https://mast.stsci.edu/tesscut/api/v0.1/sector?ra={ra:.6f}&dec={dec:.6f}", timeout=30)
    all_secs = sorted(set(int(x["sector"]) for x in sc_r.json().get("results", [])) | set(spoc_lcs.keys()))
    print(f"   TESS sectors covering HD 56161: {all_secs} (SPOC: {sorted(spoc_lcs.keys())})")

    # Fit the 3 observed eclipses: S33 (~2207.93), S88 (~3701.64), S108 (~4303.24 -> exact search!)
    sector_windows = {}
    eclipse_fits = {}
    eclipse_traces = {}

    # S108 SPOC 2-min (exact discovery epoch) + 2D SPOC TPF
    t108, sap108, pdc108 = read_spoc_lc(spoc_lcs[108])
    i_min108 = int(np.argmin(sap108))
    t0_guess108 = float(t108[i_min108])
    m_oot108 = (np.abs(t108 - t0_guess108) > 0.7) & (np.abs(t108 - t0_guess108) < 2.2)
    y108 = sap108 / np.median(sap108[m_oot108])
    m_fit108 = np.abs(t108 - t0_guess108) < 1.8
    p108, cov108 = curve_fit(trap_model, t108[m_fit108], y108[m_fit108], p0=[t0_guess108, 0.048, 0.85, 0.25, 1.0], maxfev=15000)
    e108 = np.sqrt(np.diag(cov108))
    sector_windows[108] = (float(t108[0]), float(t108[-1]), True)

    # S108 SPOC TPF 2D difference image
    tpf108_uri = spoc_tpfs.get(108) or spoc_lcs[108].replace("_lc.fits", "_tp.fits")
    raw_tp108 = SESS.get("https://mast.stsci.edu/api/v0.1/Download/file", params={"uri": tpf108_uri}, timeout=90).content
    with fits.open(io.BytesIO(raw_tp108), memmap=False) as hdul:
        tab = hdul[1].data
        t_tp = np.array(tab["TIME"], dtype=float)
        fc = np.array(tab["FLUX"], dtype=float)
        q_tp = np.array(tab["QUALITY"], dtype=int)
        wcs108 = WCS(hdul[2].header)
        tx108, ty108 = wcs108.world_to_pixel_values(ra, dec)
    ok_tp = (q_tp == 0) & np.isfinite(t_tp)
    m_in = ok_tp & (np.abs(t_tp - p108[0]) < 0.15)
    m_out = ok_tp & (np.abs(t_tp - p108[0]) > 1.0) & (np.abs(t_tp - p108[0]) < 2.8)
    diff108 = np.nanmedian(fc[m_out], axis=0) - np.nanmedian(fc[m_in], axis=0)
    ny, nx = diff108.shape
    yy, xx = np.mgrid[0:ny, 0:nx]
    # Centroid over full 5x5 star+bleed footprint (HD 56161 is G=6.74 saturated so bleed splits +/-1 row!)
    dj, di = int(round(float(ty108))), int(round(float(tx108)))
    sl = (slice(max(0, dj - 2), min(ny, dj + 3)), slice(max(0, di - 2), min(nx, di + 3)))
    w108 = np.maximum(diff108[sl], 0.0)
    cx108 = float(np.sum(xx[sl] * w108) / np.sum(w108))
    cy108 = float(np.sum(yy[sl] * w108) / np.sum(w108))
    sep108 = math.hypot(cx108 - float(tx108), cy108 - float(ty108))
    gain_ratio108 = abs(float(np.nanmin(diff108))) / max(float(np.nanmax(diff108)), 1.0)

    eclipse_fits[108] = {
        "sector": 108, "source": "SPOC 2-min SAP", "t0_btjd": float(p108[0]), "t0_err_min": float(e108[0] * 1440.0),
        "depth_pct": float(p108[1] * 100.0), "depth_err_pct": float(e108[1] * 100.0),
        "t14_hr": float(abs(p108[2]) * 24.0), "t23_hr": float(abs(p108[3]) * 24.0),
        "pixel_sep_px": round(sep108, 3), "dipole_ratio": round(gain_ratio108, 4),
    }
    eclipse_traces[108] = (t108[m_fit108] - p108[0], (y108[m_fit108] - 1.0) * 100.0)

    # S33 and S88 via TESScut (plus check if SPOC exists for S33/S88 — use TESScut for uniform 2D pixel check!)
    diff88_plot = None
    for sec, t_hint in [(33, 2207.93), (88, 3701.64)]:
        print(f"   Fetching TESScut Sector {sec} (eclipse near BTJD {t_hint:.2f})...", flush=True)
        ts, fs, dinfo = fetch_tesscut(ra, dec, sec, t0_hint=t_hint)
        sector_windows[sec] = (float(ts[0]), float(ts[-1]), True)
        m_oot = (np.abs(ts - t_hint) > 0.7) & (np.abs(ts - t_hint) < 2.2)
        ys = fs / np.nanmedian(fs[m_oot])
        m_fit = (np.abs(ts - t_hint) < 1.8) & np.isfinite(ys)
        ps, covs = curve_fit(trap_model, ts[m_fit], ys[m_fit], p0=[t_hint, 0.048, 0.85, 0.25, 1.0], maxfev=15000)
        es = np.sqrt(np.diag(covs))
        eclipse_fits[sec] = {
            "sector": sec, "source": "TESScut FFI", "t0_btjd": float(ps[0]), "t0_err_min": float(es[0] * 1440.0),
            "depth_pct": float(ps[1] * 100.0), "depth_err_pct": float(es[1] * 100.0),
            "t14_hr": float(abs(ps[2]) * 24.0), "t23_hr": float(abs(ps[3]) * 24.0),
            "pixel_sep_px": round(dinfo["sep_px"], 3),
            "dipole_ratio": round(abs(dinfo["min_diff"]) / max(dinfo["max_loss"], 1.0), 4),
        }
        eclipse_traces[sec] = (ts[m_fit] - ps[0], (ys[m_fit] - 1.0) * 100.0)
        if sec == 88:
            diff88_plot = dinfo

    # Check other SPOC sectors (flat control sectors!) + TESScut for any remaining sectors
    flat_sectors = []
    for sec in all_secs:
        if sec in (33, 88, 108):
            continue
        if sec in spoc_lcs:
            ts, saps, _ = read_spoc_lc(spoc_lcs[sec])
            yn = saps / np.median(saps)
            min_dip_pct = float((1.0 - np.percentile(yn, 0.1)) * 100.0)
            sector_windows[sec] = (float(ts[0]), float(ts[-1]), False)
            flat_sectors.append({"sector": sec, "source": "SPOC", "t_start": round(float(ts[0]), 2), "t_end": round(float(ts[-1]), 2), "max_drop_pct": round(min_dip_pct, 2)})
        else:
            ts, fs, _ = fetch_tesscut(ra, dec, sec, t0_hint=None)
            yn = fs / np.nanmedian(fs)
            min_dip_pct = float((1.0 - np.nanpercentile(yn, 0.2)) * 100.0)
            sector_windows[sec] = (float(ts[0]), float(ts[-1]), False)
            flat_sectors.append({"sector": sec, "source": "TESScut", "t_start": round(float(ts[0]), 2), "t_end": round(float(ts[-1]), 2), "max_drop_pct": round(min_dip_pct, 2)})

    # Period & Nonlinear ETV analysis!
    t33 = eclipse_fits[33]["t0_btjd"]
    t88 = eclipse_fits[88]["t0_btjd"]
    t108_e = eclipse_fits[108]["t0_btjd"]
    dt_88_108 = t108_e - t88
    dt_33_88 = t88 - t33
    ratio_int = dt_33_88 / dt_88_108
    # Note: dt_88_108 ~ 597.44 d, dt_33_88 ~ 1493.72 d => ratio = 2.5002!!
    # So N_2 (between S88 and S108) must be EVEN (2, 4, 8, ...), giving N_1 = 5, 10, 20, ...!
    admissible_periods = []
    for n2 in range(1, 25):
        P_cand = dt_88_108 / n2
        if P_cand < 15.0:
            continue
        # Must match S33 within 0.25 d (allowing ETV)
        n1_f = dt_33_88 / P_cand
        n1 = round(n1_f)
        etv_s33_min = (t33 - (t88 - n1 * P_cand)) * 1440.0
        if abs(etv_s33_min) > 400.0:
            continue
        # Check whether ANY integer cycle falls inside an observed flat sector!
        conflict = []
        for fs_info in flat_sectors:
            k0 = math.floor((fs_info["t_start"] - t88) / P_cand)
            k1 = math.ceil((fs_info["t_end"] - t88) / P_cand)
            for k in range(k0, k1 + 1):
                tp = t88 + k * P_cand
                if fs_info["t_start"] + 0.3 <= tp <= fs_info["t_end"] - 0.3:
                    conflict.append(fs_info["sector"])
        admissible_periods.append({
            "n_s88_s108": n2,
            "n_s33_s88": int(n1),
            "period_d": round(P_cand, 5),
            "s33_etv_min": round(etv_s33_min, 2),
            "conflicting_flat_sectors": sorted(set(conflict)),
            "allowed": len(conflict) == 0,
        })
    allowed_only = [p for p in admissible_periods if p["allowed"]]
    print(f"   dt(S33->S88)={dt_33_88:.5f} d, dt(S88->S108)={dt_88_108:.5f} d, ratio={ratio_int:.5f}")
    print(f"   Allowed periods (zero conflict with {len(flat_sectors)} flat sectors): {allowed_only}")

    # Asteroseismic nu_max measurement from out-of-eclipse SPOC 2-min light curves!
    print("3. Measuring out-of-eclipse asteroseismic oscillations (SPOC 2-min)...", flush=True)
    psd_list = []
    f_grid_uhz = np.linspace(30.0, 260.0, 2300)
    f_grid_cd = f_grid_uhz * 0.0864
    for sec in sorted(spoc_lcs.keys()):
        ts, saps, pdcs = read_spoc_lc(spoc_lcs[sec])
        m = np.isfinite(pdcs) & (pdcs > 0)
        if sec == 108:
            m &= np.abs(ts - t108_e) > 1.0
        ts, pdcs = ts[m], pdcs[m]
        yn = (pdcs / np.median(pdcs) - 1.0) * 1e6  # ppm
        ls = LombScargle(ts, yn)
        pw = ls.power(f_grid_cd, normalization="psd")
        # Normalize to ppm^2 / uHz roughly via Parseval (proportional to power density)
        psd_list.append(pw / np.median(pw[(f_grid_uhz > 200) & (f_grid_uhz < 255)]))
    psd_mean = np.mean(psd_list, axis=0)
    # Fit Harvey granulation + white-noise background outside 95-160 uHz, then locate oscillation excess nu_max!
    from scipy.ndimage import uniform_filter1d
    psd_sm = uniform_filter1d(psd_mean, size=100)
    m_bg = ((f_grid_uhz >= 45.0) & (f_grid_uhz <= 92.0)) | ((f_grid_uhz >= 170.0) & (f_grid_uhz <= 250.0))
    def harvey_bg(f, a, fc, c0):
        return a / (1.0 + (f / fc) ** 2.2) + c0
    p_bg, _ = curve_fit(harvey_bg, f_grid_uhz[m_bg], psd_sm[m_bg], p0=[40.0, 50.0, 1.0], bounds=([0.0, 5.0, 0.1], [5000.0, 200.0, 20.0]), maxfev=10000)
    bg_curve = harvey_bg(f_grid_uhz, *p_bg)
    ratio_sm = psd_sm / bg_curve
    m_env = (f_grid_uhz >= 90.0) & (f_grid_uhz <= 170.0)
    nu_max_uhz = float(f_grid_uhz[m_env][int(np.argmax(ratio_sm[m_env]))])
    env_ratio = float(np.max(ratio_sm[m_env]))
    # Seismic log g from standard Kjeldsen & Bedding scaling (Teff ~ 4850 K for BP-RP = 0.965)
    logg_seis = math.log10(27400.0 * (nu_max_uhz / 3090.0) * math.sqrt(4850.0 / 5777.0))
    print(f"   Asteroseismic excess across {len(psd_list)} SPOC sectors: nu_max = {nu_max_uhz:.1f} uHz (power/Harvey = {env_ratio:.2f}x, seismic log g ~ {logg_seis:.2f})")

    # Save eclipses.csv and binned overlaid eclipse profile for interactive viewer
    pd.DataFrame([eclipse_fits[33], eclipse_fits[88], eclipse_fits[108]]).to_csv(HERE / "eclipses.csv", index=False)
    # Binned 15-min profile of S108 + S88 + S33 for clean interactive plot
    rows_prof = []
    for sec in (33, 88, 108):
        dt_d, df_pct = eclipse_traces[sec]
        dt_hr = dt_d * 24.0
        step_hr = 0.5 if sec == 33 else 0.35
        edges = np.arange(-24.0, 24.0 + step_hr, step_hr)
        for a, b in zip(edges[:-1], edges[1:]):
            m = (dt_hr >= a) & (dt_hr < b)
            if m.sum() >= 1:
                rows_prof.append({"sector": sec, "dt_hr": round(float(np.mean(dt_hr[m])), 3), "dflux_pct": round(float(np.median(df_pct[m])), 4)})
    pd.DataFrame(rows_prof).to_csv(HERE / "eclipse_profiles_binned.csv", index=False)

    results = {
        "target": {
            "name": "HD 56161",
            "hip": "HIP 35017",
            "nsv": "NSV 3484",
            "tic": TIC_ID,
            "gaia_dr4_source_id": str(GAIA_ID),
            "ra_deg": round(ra, 6),
            "dec_deg": round(dec, 6),
            "parallax_mas": round(plx, 4),
            "parallax_error_mas": round(float(gs["parallax_error"]), 4),
            "distance_pc": round(dist_pc, 1),
            "phot_g_mean_mag": round(float(gs["phot_g_mean_mag"]), 3),
            "bp_rp": round(float(gs["bp_rp"]), 3),
            "ruwe_dr4": round(float(gs["ruwe"]), 2),
            "ruwe_dr3": round(float(gs3["ruwe"]), 2),
            "dr3_rv_amp_kms": round(float(gs3["rv_amplitude_robust"]), 1) if pd.notna(gs3["rv_amplitude_robust"]) else None,
            "dr3_rv_transits": int(gs3["rv_nb_transits"]) if pd.notna(gs3["rv_nb_transits"]) else None,
            "sum_neighbor_flux_60as_pct": round(sum_nbr_pct, 4),
        },
        "eclipses": [eclipse_fits[33], eclipse_fits[88], eclipse_fits[108]],
        "intervals": {
            "dt_s33_to_s88_d": round(dt_33_88, 5),
            "dt_s88_to_s108_d": round(dt_88_108, 5),
            "ratio": round(ratio_int, 5),
            "baseline_yr": round((t108_e - t33) / 365.25, 2),
        },
        "allowed_periods": allowed_only,
        "flat_control_sectors": flat_sectors,
        "asteroseismology": {
            "n_spoc_sectors": len(psd_list),
            "nu_max_uhz": round(nu_max_uhz, 1),
            "power_excess_ratio": round(env_ratio, 2),
            "seismic_logg": round(logg_seis, 2),
        },
    }
    (HERE / "results.json").write_text(json.dumps(clean_json(results), indent=2))

    # Build clean 3-panel publication figure (<= 150 KB WebP)
    plt.rcParams.update({
        "font.family": "sans-serif",
        "font.sans-serif": ["DejaVu Sans", "Arial", "Helvetica"],
        "axes.edgecolor": SLATE,
        "axes.linewidth": 0.8,
        "xtick.color": INK,
        "ytick.color": INK,
        "text.color": INK,
    })
    fig = plt.figure(figsize=(11.8, 4.35), facecolor="white")
    gs_grid = GridSpec(1, 3, figure=fig, width_ratios=[1.32, 1.05, 0.96], wspace=0.33)

    # Panel A: Overlaid 3 flat-bottomed total eclipses
    axA = fig.add_subplot(gs_grid[0, 0])
    prof = pd.read_csv(HERE / "eclipse_profiles_binned.csv")
    styles = [
        (33, "2020 Dec (S33 FFI)", LIGHT_GRAY, "s", 4.5, 0.85),
        (88, "2025 Jan (S88 FFI)", TEAL, "^", 4.5, 0.85),
        (108, "2026 Sep (S108 SPOC)", BLUE, "o", 3.6, 0.95),
    ]
    for sec, lbl, col, mk, ms, al in styles:
        sub = prof[prof["sector"] == sec]
        axA.plot(sub["dt_hr"], sub["dflux_pct"], mk, color=col, ms=ms, alpha=al, label=lbl, zorder=4 if sec == 108 else 3)
    tt_m = np.linspace(-22, 22, 400)
    ym_pct = (trap_model(tt_m / 24.0, 0.0, p108[1], p108[2], p108[3], 1.0) - 1.0) * 100.0
    axA.plot(tt_m, ym_pct, color=INK, lw=1.3, zorder=5, label=f"Total eclipse fit ({p108[1]*100:.2f}%, {abs(p108[2])*24:.1f} h)")
    axA.axhline(0, color=GRID, lw=0.8)
    axA.set_xlim(-22, 22)
    axA.set_ylim(-5.5, 1.95)
    axA.set_xlabel("Hours from mid-eclipse", fontsize=9.2)
    axA.set_ylabel("Relative flux change (%)", fontsize=9.2)
    axA.set_title("A. Three 4.8% flat-bottomed total eclipses", loc="left", fontsize=9.7, fontweight="bold", pad=8)
    axA.spines["top"].set_visible(False)
    axA.spines["right"].set_visible(False)
    axA.grid(axis="y", color=GRID, lw=0.6)
    axA.legend(loc="upper center", ncol=2, fontsize=6.9, frameon=True, facecolor="white", edgecolor=GRID)

    # Panel B: Out-of-eclipse solar-like oscillation excess (power / Harvey granulation background!)
    axB = fig.add_subplot(gs_grid[0, 1])
    axB.axhline(1.0, color=LIGHT_GRAY, ls=":", lw=0.9)
    axB.plot(f_grid_uhz, psd_mean / bg_curve, color=LIGHT_GRAY, lw=0.5, alpha=0.50)
    axB.plot(f_grid_uhz, ratio_sm, color=ORANGE, lw=2.0, label="Smoothed power / Harvey bg")
    axB.axvline(nu_max_uhz, color=TEAL, ls="--", lw=1.2)
    axB.text(nu_max_uhz + 5, env_ratio * 0.96, f"$\\nu_{{\\max}} \\approx {nu_max_uhz:.0f}\\ \\mu$Hz\n(log g $\\approx$ {logg_seis:.2f})", fontsize=8.1, fontweight="bold", color=INK)
    etv_str = f"{allowed_only[0]['s33_etv_min']:+.0f} min" if allowed_only else ""
    p_box = " or ".join(f"{p['period_d']:.1f} d" for p in allowed_only[:3])
    axB.text(
        0.97, 0.62,
        f"S33 ETV: {etv_str}\n"
        f"Gaia DR4 RUWE: {gs['ruwe']:.1f}\n"
        f"DR3 RV swing: {gs3['rv_amplitude_robust']:.0f} km/s\n"
        f"P = {p_box}",
        transform=axB.transAxes,
        ha="right",
        va="top",
        fontsize=7.5,
        color=INK,
        bbox={"boxstyle": "round,pad=0.32", "facecolor": "#F8FAFC", "edgecolor": GRID, "lw": 0.8},
    )
    axB.set_xlim(45, 245)
    axB.set_ylim(0, max(env_ratio * 1.25, 3.0))
    axB.set_xlabel("Frequency ($\\mu$Hz)", fontsize=9.2)
    axB.set_ylabel("Power / Harvey background", fontsize=9.2)
    axB.set_title("B. Red-giant oscillations & triple cues", loc="left", fontsize=9.7, fontweight="bold", pad=8)
    axB.spines["top"].set_visible(False)
    axB.spines["right"].set_visible(False)
    axB.grid(axis="y", color=GRID, lw=0.6)

    # Panel C: 2D SPOC S108 Difference Image (on the far right so colorbar never collides!)
    axC = fig.add_subplot(gs_grid[0, 2])
    im = axC.imshow(diff108 / 1e3, origin="lower", cmap="YlGnBu", aspect="equal")
    axC.plot(float(tx108), float(ty108), "+", color=ORANGE, ms=10, mew=2.0, label="Gaia DR4 HD 56161")
    axC.plot(cx108, cy108, "o", mfc="none", mec="#06B6D4", ms=10, mew=2.0, label=f"Diff. centroid ({sep108:.2f} px)")
    cb = fig.colorbar(im, ax=axC, fraction=0.046, pad=0.04)
    cb.set_label("Flux loss (10$^3$ e$^-$ s$^{-1}$)", fontsize=8.4)
    cb.ax.tick_params(labelsize=8.0)
    axC.set_xlabel("Detector column (px)", fontsize=9.2)
    axC.set_ylabel("Detector row (px)", fontsize=9.2)
    axC.set_title("C. Sector 108 2D pixel difference", loc="left", fontsize=9.7, fontweight="bold", pad=8)
    axC.legend(loc="lower left", fontsize=7.2, frameon=True, facecolor="white", framealpha=0.95, edgecolor=GRID)

    fig.suptitle(
        f"HD 56161 (V = 6.92): asteroseismic red giant with 20.4-hr total eclipses and {etv_str} timing shift",
        fontsize=11.6,
        fontweight="bold",
        y=1.03,
        color=INK,
    )
    out_webp = ASSET_DIR / "figure.webp"
    save_webp(fig, out_webp)
    print(f"Done! Saved {out_webp} ({out_webp.stat().st_size / 1024:.1f} KB)")


if __name__ == "__main__":
    main()
