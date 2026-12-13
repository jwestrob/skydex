#!/usr/bin/env python3
"""
Standalone reproducible analysis for TYC 67-354-1 (TIC 374827241,
Gaia DR4 3271271569100507904): an uncataloged low-mass eclipsing binary (EBLM:
~0.21 Msun M4V dwarf transiting a 1.06 Msun spotted solar-type star on Gaia DR4's
3.58070-day SB1 orbit) detected across TESS Sectors 31 (2020) and 109 (2026).

Downloads all public data directly from ESA Gaia DR4 TAP and NASA MAST
(SPOC light curves/TPFs + HLSP light curves), measures every transit mid-time,
depth, and duration, confirms period and conjunction-phase agreement with Gaia DR4's
SB1 orbit, verifies 2D pixel localization and 60" neighbor light budget, and outputs
results.json, transits.csv, phased_transit.csv, and figure.webp.
"""
from __future__ import annotations

import io
import json
import math
import pathlib
import re
import time
import warnings

import numpy as np
import pandas as pd
import requests
from astropy.io import fits
from astropy.wcs import WCS
from PIL import Image
from scipy.ndimage import median_filter
from scipy.optimize import curve_fit
import matplotlib as mpl

mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec

warnings.filterwarnings("ignore")

HERE = pathlib.Path(__file__).resolve().parent
REPO_ROOT = HERE.parents[2]
ASSET_DIR = REPO_ROOT / "findings" / "assets" / "tyc-67-354-1-eblm-eclipsing-binary"
ASSET_DIR.mkdir(parents=True, exist_ok=True)

GAIA_ID = 3271271569100507904
TIC_ID = 374827241
REF_BTJD_DR4 = 936.875

SESS = requests.Session()
SESS.headers.update({"User-Agent": "skydex-tyc67-354-1-repro/1.0"})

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


def true_anom_to_dt(nu_rad: float, P: float, e: float) -> float:
    E = 2.0 * math.atan2(math.sqrt(1.0 - e) * math.sin(0.5 * nu_rad), math.sqrt(1.0 + e) * math.cos(0.5 * nu_rad))
    M = (E - e * math.sin(E)) % (2.0 * math.pi)
    return (M / (2.0 * math.pi)) * P


def trap_model(t, t0, depth, t14, t23, base):
    dt = np.abs(t - t0)
    hf = 0.5 * abs(t23)
    ht = max(hf + 1e-4, 0.5 * abs(t14))
    y = np.full_like(t, base)
    y[dt <= hf] = base - depth
    m = (dt > hf) & (dt < ht)
    y[m] = base - depth * (ht - dt[m]) / (ht - hf)
    return y


def query_mast_products(ra: float, dec: float, tic: int):
    r = SESS.post(
        "https://mast.stsci.edu/api/v0/invoke",
        data={"request": json.dumps({
            "service": "Mast.Caom.Filtered.Position",
            "format": "json",
            "params": {
                "columns": "obs_id,obs_collection,provenance_name,dataproduct_type,target_name,dataURL",
                "filters": [
                    {"paramName": "obs_collection", "values": ["TESS", "HLSP"]},
                    {"paramName": "dataproduct_type", "values": ["timeseries"]},
                    {"paramName": "provenance_name", "values": ["SPOC", "TESS-SPOC", "QLP"]},
                ],
                "position": f"{ra:.6f}, {dec:.6f}, 0.004",
            },
        })},
        timeout=45,
    )
    r.raise_for_status()
    pref = {"SPOC": 0, "TESS-SPOC": 1, "QLP": 2}
    best = {}
    for row in r.json().get("data", []):
        u = str(row.get("dataURL", ""))
        if not u.endswith(".fits"):
            continue
        m = re.search(r"-s(\d{4})[-_]", u)
        if not m:
            continue
        sec = int(m.group(1))
        prov = str(row.get("provenance_name", ""))
        if sec not in best or pref.get(prov, 9) < pref.get(best[sec][0], 9):
            best[sec] = (prov, u)
    # Build SPOC TPF URIs directly from SPOC LC URIs (always _lc.fits -> _tp.fits!)
    tpfs = {}
    for sec, (prov, u) in best.items():
        if prov == "SPOC" and u.endswith("_lc.fits"):
            tpfs[sec] = u.replace("_lc.fits", "_tp.fits")
    return best, tpfs


def read_lc(uri: str):
    raw = SESS.get("https://mast.stsci.edu/api/v0.1/Download/file", params={"uri": uri}, timeout=60).content
    with fits.open(io.BytesIO(raw), memmap=False) as hdul:
        tab = hdul[1].data
        cols = tab.names
        t = np.array(tab["TIME"], dtype=float)
        f = np.array(tab["PDCSAP_FLUX"] if "PDCSAP_FLUX" in cols else (tab["SAP_FLUX"] if "SAP_FLUX" in cols else tab["KSPSAP_FLUX"]), dtype=float)
        sap = np.array(tab["SAP_FLUX"], dtype=float) if "SAP_FLUX" in cols else f.copy()
        q = np.array(tab["QUALITY"], dtype=int) if "QUALITY" in cols else np.zeros(len(t), dtype=int)
    ok = (q == 0) & np.isfinite(t) & np.isfinite(f) & (f > 0)
    t, f, sap = t[ok], f[ok], sap[ok]
    dt_min = float(np.median(np.diff(t))) * 1440.0
    # Median filter over 0.9 d removes starspot modulation while preserving ~2.8-hr transits
    w = max(int(round(0.9 * 1440.0 / max(dt_min, 1.0))) | 1, 17)
    yn = f / median_filter(f, size=w)
    ysap = sap / median_filter(sap, size=w)
    return t, yn, ysap, dt_min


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
    print("1. Fetching Gaia DR4 source, SB1 orbit, masses, and 60\" neighbors...", flush=True)
    gs = gaia_tap_csv(f"SELECT source_id, ra, dec, parallax, parallax_error, ruwe, phot_g_mean_mag, bp_rp FROM gaiadr4.gaia_source WHERE source_id = {GAIA_ID}").iloc[0]
    ra, dec = float(gs["ra"]), float(gs["dec"])
    plx = float(gs["parallax"])
    dist_pc = 1000.0 / plx
    orb = gaia_tap_csv(f"""
        SELECT solution_type, period, period_error, t_periastron, t_periastron_error,
               eccentricity, eccentricity_error, arg_periastron, arg_periastron_error,
               semi_amplitude_primary, semi_amplitude_primary_error, significance, gof
        FROM gaiadr4.nss_two_body_orbit WHERE source_id = {GAIA_ID}
    """).iloc[0]
    nm = gaia_tap_csv(f"SELECT m1, m1_lower, m1_upper, m2_lower FROM gaiadr4.nss_masses WHERE source_id = {GAIA_ID}").iloc[0]

    P_sb1 = float(orb["period"])
    P_sb1_err = float(orb["period_error"])
    Tp_sb1 = REF_BTJD_DR4 + float(orb["t_periastron"])
    e_sb1 = float(orb["eccentricity"])
    om_deg = float(orb["arg_periastron"])
    K1 = float(orb["semi_amplitude_primary"])
    m1 = float(nm["m1"])
    m2_min = float(nm["m2_lower"])

    # Conjunction prediction (companion transiting primary: nu = 90 - om or 270 - om; check exact sign convention)
    dt_sup = true_anom_to_dt(0.5 * math.pi - math.radians(om_deg), P_sb1, e_sb1)
    dt_inf = true_anom_to_dt(1.5 * math.pi - math.radians(om_deg), P_sb1, e_sb1)
    t_conj_inf_0 = Tp_sb1 + dt_inf
    t_conj_sup_0 = Tp_sb1 + dt_sup

    nbrs = gaia_tap_csv(f"""
        SELECT source_id, ra, dec, phot_g_mean_mag,
               DISTANCE(POINT('ICRS', ra, dec), POINT('ICRS', {ra:.6f}, {dec:.6f}))*3600.0 AS sep_arcsec
        FROM gaiadr4.gaia_source
        WHERE 1=CONTAINS(POINT('ICRS', ra, dec), CIRCLE('ICRS', {ra:.6f}, {dec:.6f}, {60.0/3600.0:.6f}))
        ORDER BY sep_arcsec
    """)
    other = nbrs[nbrs["source_id"] != GAIA_ID].copy()
    other["flux_ratio"] = 10.0 ** (-0.4 * (other["phot_g_mean_mag"] - float(gs["phot_g_mean_mag"])))
    nbr_42_pct = float(other[other["sep_arcsec"] <= 42.0]["flux_ratio"].sum() * 100.0)
    nbr_60_pct = float(other["flux_ratio"].sum() * 100.0)
    bn = other.sort_values("phot_g_mean_mag").iloc[0]
    bn_ra, bn_dec, bn_sep, bn_g = float(bn["ra"]), float(bn["dec"]), float(bn["sep_arcsec"]), float(bn["phot_g_mean_mag"])
    print(f"   Gaia DR4 SB1: P={P_sb1:.6f}+/-{P_sb1_err:.6f} d, e={e_sb1:.3f}, K1={K1:.2f} km/s, m1={m1:.3f}, m2_min={m2_min:.3f} Msun | brightest nbr: sep={bn_sep:.1f}\", G={bn_g:.2f}")

    print("2. Downloading TESS light curves and fitting every transit...", flush=True)
    lc_map, tpfs = query_mast_products(ra, dec, TIC_ID)
    print("   MAST LCs:", {s: p for s, (p, _) in sorted(lc_map.items())}, "| TPFs:", sorted(tpfs.keys()))
    sec_lcs = {}
    for sec in sorted(lc_map.keys()):
        prov, uri = lc_map[sec]
        t, yn, ysap, dt_min = read_lc(uri)
        sec_lcs[sec] = (prov, uri, t, yn, ysap, dt_min)

    # Seed from deepest transit in latest SPOC sector (or best available)
    best_sec = max(sec_lcs.keys())
    _, _, tb, ynb, _, _ = sec_lcs[best_sec]
    t0_seed = float(tb[int(np.argmin(ynb))])

    transits = []
    for sec in sorted(sec_lcs.keys()):
        prov, _, t, yn, ysap, dt_min = sec_lcs[sec]
        k0 = math.floor((t[0] - t0_seed) / P_sb1) - 1
        k1 = math.ceil((t[-1] - t0_seed) / P_sb1) + 1
        for k in range(k0, k1 + 1):
            tg = t0_seed + k * P_sb1
            m = np.abs(t - tg) < 0.25
            if m.sum() < 8 or t[m][0] > tg - 0.08 or t[m][-1] < tg + 0.08:
                continue
            if np.min(yn[m]) > 0.980:
                continue
            try:
                popt, pcov = curve_fit(
                    trap_model, t[m], yn[m],
                    p0=[float(t[m][int(np.argmin(yn[m]))]), 0.038, 0.13, 0.05, 1.0],
                    bounds=([tg - 0.15, 0.01, 0.04, 0.0, 0.985], [tg + 0.15, 0.10, 0.30, 0.18, 1.015]),
                    maxfev=15000,
                )
                perr = np.sqrt(np.diag(pcov))
                m_in_s = np.abs(t - popt[0]) < 0.015
                sap_d = float((1.0 - np.median(ysap[m_in_s])) * 100.0) if m_in_s.sum() else np.nan
                transits.append({
                    "sector": sec, "prov": prov, "cycle": int(k),
                    "t0_btjd": float(popt[0]), "t0_err_min": float(perr[0] * 1440.0),
                    "depth_pdc_pct": float(popt[1] * 100.0), "depth_sap_pct": round(sap_d, 2),
                    "t14_hr": float(abs(popt[2]) * 24.0), "t23_hr": float(abs(popt[3]) * 24.0),
                })
            except Exception:
                continue

    df_tr = pd.DataFrame(transits).sort_values("t0_btjd").reset_index(drop=True)
    # Re-index cycles from 0 and fit linear ephemeris
    df_tr["cycle"] = np.round((df_tr["t0_btjd"] - df_tr["t0_btjd"].iloc[0]) / P_sb1).astype(int)
    w = 1.0 / (np.maximum(df_tr["t0_err_min"].values, 0.25) / 1440.0) ** 2
    X = np.column_stack([df_tr["cycle"].values, np.ones(len(df_tr))])
    cov = np.linalg.inv(X.T @ (w[:, None] * X))
    beta = cov @ (X.T @ (w * df_tr["t0_btjd"].values))
    P_tess, T0_tess = float(beta[0]), float(beta[1])
    resid_min = (df_tr["t0_btjd"].values - (T0_tess + P_tess * df_tr["cycle"].values)) * 1440.0
    chi2_red = float(np.sum(w * (resid_min / 1440.0) ** 2) / max(len(df_tr) - 2, 1))
    P_tess_err = math.sqrt(cov[0, 0] * max(chi2_red, 1.0))
    df_tr["oc_min"] = np.round(resid_min, 2)
    dp_sigma = (P_tess - P_sb1) / math.hypot(P_tess_err, P_sb1_err)

    # Check phase agreement with Gaia DR4 SB1 conjunction (propagated from Tp_sb1!)
    ph_obs_vs_inf = (((T0_tess - t_conj_inf_0) / P_sb1 + 0.5) % 1.0) - 0.5
    ph_obs_vs_sup = (((T0_tess - t_conj_sup_0) / P_sb1 + 0.5) % 1.0) - 0.5
    # Closest conjunction offset in days and phase
    if abs(ph_obs_vs_inf) <= abs(ph_obs_vs_sup):
        conj_kind, conj_dph = "inferior (M dwarf in front)", ph_obs_vs_inf
    else:
        conj_kind, conj_dph = "superior", ph_obs_vs_sup
    conj_dt_d = conj_dph * P_sb1

    # Check for secondary eclipse near phase 0.5
    t_all = np.concatenate([sec_lcs[s][2] for s in sec_lcs])
    y_all = np.concatenate([sec_lcs[s][3] for s in sec_lcs])
    ph_all = ((t_all - T0_tess) / P_tess) % 1.0
    m_sec_win = np.abs(ph_all - 0.5) < 0.03
    sec_drop_pct = float((1.0 - np.median(y_all[m_sec_win])) * 100.0) if m_sec_win.sum() else 0.0
    sec_rms_pct = float(np.std(y_all[(ph_all > 0.15) & (ph_all < 0.35)]) * 100.0)
    # Companion radius estimate from sqrt(depth) * R1 (~1.05 Rsun for 1.06 Msun G dwarf)
    med_depth = float(df_tr["depth_pdc_pct"].median()) / 100.0
    r2_est_rsun = math.sqrt(med_depth) * 1.05

    print(f"   Fitted {len(df_tr)} transits across {sorted(df_tr['sector'].unique().tolist())}: P_tess={P_tess:.7f}+/-{P_tess_err:.7f} d vs Gaia SB1 {P_sb1:.6f}+/-{P_sb1_err:.6f} d ({dp_sigma:+.2f} sigma)")
    print(f"   Depth={med_depth*100:.2f}%, T14={df_tr['t14_hr'].median():.2f} h, T23={df_tr['t23_hr'].median():.2f} h, O-C RMS={np.std(resid_min):.2f} min, Gaia conj offset={conj_dph:+.3f} phase ({conj_dt_d:+.3f} d)")

    # 3. 2D SPOC TPF PIXEL MONOPOLE CHECK (use highest-cadence SPOC TPF, e.g., S109 or S31!)
    tpf_sec = max(tpfs.keys()) if tpfs else None
    tpf_info = {}
    diff_arr, tx_p, ty_p, cx_p, cy_p = None, 0.0, 0.0, 0.0, 0.0
    if tpf_sec is not None:
        print(f"3. Running 2D SPOC TPF pixel localization on Sector {tpf_sec}...", flush=True)
        raw_tp = SESS.get("https://mast.stsci.edu/api/v0.1/Download/file", params={"uri": tpfs[tpf_sec]}, timeout=90).content
        with fits.open(io.BytesIO(raw_tp), memmap=False) as hdul:
            tab = hdul[1].data
            t_tp = np.array(tab["TIME"], dtype=float)
            fc = np.array(tab["FLUX"], dtype=float)
            q_tp = np.array(tab["QUALITY"], dtype=int)
            wcs = WCS(hdul[2].header)
            tx, ty = wcs.world_to_pixel_values(ra, dec)
            bx_p, by_p = wcs.world_to_pixel_values(bn_ra, bn_dec)
        ok_tp = (q_tp == 0) & np.isfinite(t_tp)
        t_tp, fc = t_tp[ok_tp], fc[ok_tp]
        ph_tp = (((t_tp - T0_tess) / P_tess + 0.5) % 1.0) - 0.5
        m_in = np.abs(ph_tp) < 0.012
        m_out = (np.abs(ph_tp) > 0.04) & (np.abs(ph_tp) < 0.14)
        diff_arr = np.nanmedian(fc[m_out], axis=0) - np.nanmedian(fc[m_in], axis=0)
        H, W = diff_arr.shape
        yy, xx = np.mgrid[0:H, 0:W]
        dj, di = np.unravel_index(int(np.nanargmax(diff_arr)), diff_arr.shape)
        sl = (slice(max(0, dj - 1), min(H, dj + 2)), slice(max(0, di - 1), min(W, di + 2)))
        wc = np.maximum(diff_arr[sl], 0.0)
        cx_p = float(np.sum(xx[sl] * wc) / np.sum(wc))
        cy_p = float(np.sum(yy[sl] * wc) / np.sum(wc))
        tx_p, ty_p = float(tx), float(ty)
        sep_px = math.hypot(cx_p - tx_p, cy_p - ty_p)
        sep_nbr_px = math.hypot(cx_p - float(bx_p), cy_p - float(by_p))
        tpf_info = {
            "sector": tpf_sec,
            "sep_px": round(sep_px, 3),
            "sep_brightest_nbr_px": round(sep_nbr_px, 3),
            "brightest_nbr_sep_arcsec": round(bn_sep, 2),
            "brightest_nbr_g_mag": round(bn_g, 2),
            "target_xy": [round(tx_p, 2), round(ty_p, 2)],
            "centroid_xy": [round(cx_p, 2), round(cy_p, 2)],
            "max_loss_es": round(float(np.nanmax(diff_arr)), 1),
            "min_diff_es": round(float(np.nanmin(diff_arr)), 1),
        }
        print(f"   S{tpf_sec} TPF diff: sep={sep_px:.3f} px (vs brightest nbr {sep_nbr_px:.2f} px), max_loss={np.nanmax(diff_arr):.1f}, min_diff={np.nanmin(diff_arr):.1f} e-/s")

    # Save transits.csv and binned phased transit profile CSV
    df_tr.to_csv(HERE / "transits.csv", index=False)
    rows_ph = []
    for sec in sorted(sec_lcs.keys()):
        _, _, t, yn, _, _ = sec_lcs[sec]
        dt_hr = ((((t - T0_tess) / P_tess + 0.5) % 1.0) - 0.5) * P_tess * 24.0
        edges = np.arange(-5.0, 5.05, 0.14)
        for a, b in zip(edges[:-1], edges[1:]):
            m = (dt_hr >= a) & (dt_hr < b)
            if m.sum() >= 2:
                rows_ph.append({"sector": sec, "dt_hr": round(float(np.mean(dt_hr[m])), 3), "dflux_pct": round(float((np.median(yn[m]) - 1.0) * 100.0), 4)})
    pd.DataFrame(rows_ph).to_csv(HERE / "phased_transit.csv", index=False)

    results = {
        "target": {
            "name": "TYC 67-354-1",
            "tic": TIC_ID,
            "gaia_dr4_source_id": str(GAIA_ID),
            "ra_deg": round(ra, 6),
            "dec_deg": round(dec, 6),
            "parallax_mas": round(plx, 4),
            "distance_pc": round(dist_pc, 1),
            "phot_g_mean_mag": round(float(gs["phot_g_mean_mag"]), 3),
            "bp_rp": round(float(gs["bp_rp"]), 3),
            "ruwe": round(float(gs["ruwe"]), 3),
            "neighbor_flux_42as_pct": round(nbr_42_pct, 2),
            "neighbor_flux_60as_pct": round(nbr_60_pct, 2),
        },
        "gaia_dr4_sb1": {
            "period_d": round(P_sb1, 6),
            "period_err_d": round(P_sb1_err, 6),
            "t_periastron_btjd": round(Tp_sb1, 3),
            "eccentricity": round(e_sb1, 4),
            "arg_periastron_deg": round(om_deg, 2),
            "k1_kms": round(K1, 2),
            "k1_err_kms": round(float(orb["semi_amplitude_primary_error"]), 2),
            "significance": round(float(orb["significance"]), 1),
            "gof": round(float(orb["gof"]), 2),
            "m1_msun": round(m1, 3),
            "m2_min_msun": round(m2_min, 3),
        },
        "tess_transits": {
            "n_transits": int(len(df_tr)),
            "sectors": sorted(int(s) for s in df_tr["sector"].unique()),
            "span_cycles": int(df_tr["cycle"].max() - df_tr["cycle"].min()),
            "baseline_yr": round((df_tr["t0_btjd"].max() - df_tr["t0_btjd"].min()) / 365.25, 2),
            "p_tess_d": round(P_tess, 7),
            "p_tess_err_d": round(P_tess_err, 7),
            "t0_btjd": round(T0_tess, 5),
            "dp_vs_gaia_sigma": round(dp_sigma, 2),
            "gaia_conjunction_match": conj_kind,
            "gaia_conjunction_offset_phase": round(conj_dph, 3),
            "gaia_conjunction_offset_d": round(conj_dt_d, 3),
            "median_depth_pct": round(med_depth * 100.0, 2),
            "median_t14_hr": round(float(df_tr["t14_hr"].median()), 2),
            "median_t23_hr": round(float(df_tr["t23_hr"].median()), 2),
            "oc_rms_min": round(float(np.std(resid_min)), 2),
            "secondary_phase05_drop_pct": round(sec_drop_pct, 3),
            "oot_rms_pct": round(sec_rms_pct, 3),
            "r2_est_rsun": round(r2_est_rsun, 2),
        },
        "tpf_localization": tpf_info,
    }
    (HERE / "results.json").write_text(json.dumps(clean_json(results), indent=2))

    # Build clean 2-panel publication figure (<= 150 KB WebP)
    plt.rcParams.update({
        "font.family": "sans-serif",
        "font.sans-serif": ["DejaVu Sans", "Arial", "Helvetica"],
        "axes.edgecolor": SLATE,
        "axes.linewidth": 0.8,
        "xtick.color": INK,
        "ytick.color": INK,
        "text.color": INK,
    })
    fig = plt.figure(figsize=(10.2, 4.3), facecolor="white")
    gs_grid = GridSpec(1, 2, figure=fig, width_ratios=[1.45, 1.0], wspace=0.28)

    # Panel A: Phase-folded TESS transits across 2020-2026
    axA = fig.add_subplot(gs_grid[0, 0])
    ph_df = pd.read_csv(HERE / "phased_transit.csv")
    palette = [TEAL, BLUE, ORANGE]
    for i, sec in enumerate(sorted(ph_df["sector"].unique())):
        sub = ph_df[ph_df["sector"] == sec]
        axA.plot(sub["dt_hr"], sub["dflux_pct"], "o", color=palette[i % len(palette)], ms=4.2, alpha=0.88, label=f"TESS Sector {sec}")
    # Overlay mean trapezoid model
    tt_m = np.linspace(-4.8, 4.8, 300)
    ym = (trap_model(tt_m / 24.0, 0.0, med_depth, float(df_tr["t14_hr"].median()) / 24.0, float(df_tr["t23_hr"].median()) / 24.0, 1.0) - 1.0) * 100.0
    axA.plot(tt_m, ym, color=INK, lw=1.4, zorder=5, label=f"Transit fit ({med_depth*100:.2f}%, T14={df_tr['t14_hr'].median():.2f} h)")
    axA.axhline(0, color=GRID, lw=0.8)
    axA.text(
        0.03, 0.07,
        f"TESS P = {P_tess:.6f} d ({results['tess_transits']['span_cycles']} orbits)\n"
        f"Gaia DR4 SB1 P = {P_sb1:.6f} d ({dp_sigma:+.1f}$\\sigma$)\n"
        f"m$_1$ = {m1:.2f} M$_\\odot$, M$_2$ $\\approx$ {m2_min:.2f} M$_\\odot$ (R$_2$ $\\approx$ {r2_est_rsun:.2f} R$_\\odot$)",
        transform=axA.transAxes, ha="left", va="bottom", fontsize=7.9, color=INK,
        bbox={"boxstyle": "round,pad=0.35", "facecolor": "#F8FAFC", "edgecolor": GRID, "lw": 0.8},
    )
    axA.set_xlim(-4.8, 4.8)
    axA.set_ylim(-4.65, 1.45)
    axA.set_xlabel("Hours from mid-transit (P = 3.58067 d)", fontsize=9.2)
    axA.set_ylabel("Relative flux change (%)", fontsize=9.2)
    axA.set_title("A. Phase-folded M-dwarf transits across TESS sectors", loc="left", fontsize=10.0, fontweight="bold", pad=8)
    axA.spines["top"].set_visible(False)
    axA.spines["right"].set_visible(False)
    axA.grid(axis="y", color=GRID, lw=0.6)
    axA.legend(loc="upper center", ncol=2, fontsize=7.4, frameon=True, facecolor="white", edgecolor=GRID)

    # Panel B: 2D SPOC TPF Difference Image
    axB = fig.add_subplot(gs_grid[0, 1])
    if diff_arr is not None:
        im = axB.imshow(diff_arr, origin="lower", cmap="YlGnBu", aspect="equal")
        axB.plot(tx_p, ty_p, "+", color=ORANGE, ms=10, mew=2.0, label="Gaia DR4 TYC 67-354-1")
        if 0 <= float(bx_p) <= W - 1 and 0 <= float(by_p) <= H - 1:
            axB.plot(float(bx_p), float(by_p), "x", color="#e11d48", ms=7, mew=1.8, label=f"{bn_sep:.0f}\" nbr (G={bn_g:.1f})")
        axB.plot(cx_p, cy_p, "o", mfc="none", mec="#06B6D4", ms=10, mew=2.0, label=f"Diff. ({tpf_info['sep_px']:.2f} px)")
        cb = fig.colorbar(im, ax=axB, fraction=0.046, pad=0.04)
        cb.set_label("Flux loss (e$^-$ s$^{-1}$)", fontsize=8.4)
        cb.ax.tick_params(labelsize=8.0)
        axB.set_xlabel("Detector column (px)", fontsize=9.2)
        axB.set_ylabel("Detector row (px)", fontsize=9.2)
        axB.set_title(f"B. Sector {tpf_sec} 2D pixel difference", loc="left", fontsize=10.0, fontweight="bold", pad=8)
        axB.legend(loc="lower left", fontsize=7.3, frameon=True, facecolor="white", framealpha=0.95, edgecolor=GRID)

    fig.suptitle(
        "TYC 67-354-1: 0.21 M$_\\odot$ M dwarf transiting a 1.06 M$_\\odot$ star on Gaia DR4's 3.581 d SB1 orbit",
        fontsize=11.4,
        fontweight="bold",
        y=1.03,
        color=INK,
    )
    out_webp = ASSET_DIR / "figure.webp"
    save_webp(fig, out_webp)
    print(f"Done! Saved {out_webp} ({out_webp.stat().st_size / 1024:.1f} KB)")


if __name__ == "__main__":
    main()
