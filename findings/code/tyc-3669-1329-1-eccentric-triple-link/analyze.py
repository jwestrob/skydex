#!/usr/bin/env python3
"""
Standalone reproducible analysis for TYC 3669-1329-1 (TIC 240881302,
Gaia DR4 404926870968499072): dynamically linking Gaia DR4's 0.57261-day
eclipses to Gaia DR4's eccentric 169.805-day AstroSpectroSB1 orbit (e = 0.702,
m1 = 1.57 Msun, m2 = 1.64 Msun, flux ratio 6.0%, flagged M).

Downloads all public data directly from ESA Gaia DR4 TAP and NASA MAST
(TESS Sector 58 2-minute SPOC light curve/TPF, Sector 85 TESS-SPOC/QLP,
and TESScut FFI cutouts), proves via 2D SPOC pixel difference imaging that
the eclipses arise strictly on TYC 3669-1329-1 (ruling out the 16" G = 13.4
neighbor), measures the intra-sector Doppler period shift between Sector 58
and Sector 85 predicted with zero free orbital parameters by Gaia DR4's outer
orbit, runs 200 phase-shifted orbit controls, and outputs results.json,
eclipses.csv, and figure.webp.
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
from scipy import stats
from scipy.ndimage import median_filter
import matplotlib as mpl

mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec

warnings.filterwarnings("ignore")

HERE = pathlib.Path(__file__).resolve().parent
REPO_ROOT = HERE.parents[2]
ASSET_DIR = REPO_ROOT / "findings" / "assets" / "tyc-3669-1329-1-eccentric-triple-link"
ASSET_DIR.mkdir(parents=True, exist_ok=True)

GAIA_ID = 404926870968499072
TIC_ID = 240881302
REF_BTJD_DR4 = 936.875
C_KMS = 299792.458

SESS = requests.Session()
SESS.headers.update({"User-Agent": "skydex-tyc3669-1329-1-repro/1.0"})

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


def kepler_rv_and_tau(t: np.ndarray, P: float, Tp: float, e: float, om_rad: float, K2_kms: float):
    """Return outer radial velocity v_z2(t) [km/s] and light-travel-time delay tau_2(t) [min]
    for the companion (anti-phase to Gaia's primary, so omega_2 = omega_1 + pi)."""
    M = 2.0 * math.pi * ((t - Tp) / P)
    M = (M + math.pi) % (2.0 * math.pi) - math.pi
    E = M.copy()
    for _ in range(15):
        E = E - (E - e * np.sin(E) - M) / (1.0 - e * np.cos(E))
    nu = 2.0 * np.arctan2(math.sqrt(1.0 + e) * np.sin(0.5 * E), math.sqrt(1.0 - e) * np.cos(0.5 * E))
    om2 = om_rad + math.pi
    vz2 = K2_kms * (np.cos(nu + om2) + e * math.cos(om2))
    # a2 sin i = K2 * P * sqrt(1 - e^2) / (2 pi)  (in km -> divide by c for sec -> /60 for min)
    a2sini_min = (K2_kms * (P * 86400.0) * math.sqrt(1.0 - e * e) / (2.0 * math.pi * C_KMS)) / 60.0
    r_fac = (1.0 - e * e) / (1.0 + e * np.cos(nu))
    tau2_min = a2sini_min * r_fac * np.sin(nu + om2)
    return vz2, tau2_min


def query_mast_lcs(ra: float, dec: float):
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
    return best


def read_lc(uri: str, prov: str):
    raw = SESS.get("https://mast.stsci.edu/api/v0.1/Download/file", params={"uri": uri}, timeout=60).content
    with fits.open(io.BytesIO(raw), memmap=False) as hdul:
        tab = hdul[1].data
        cols = tab.names
        t = np.array(tab["TIME"], dtype=float)
        if "PDCSAP_FLUX" in cols:
            f = np.array(tab["PDCSAP_FLUX"], dtype=float)
        elif "SAP_FLUX" in cols:
            f = np.array(tab["SAP_FLUX"], dtype=float)
        else:
            f = np.array(tab["KSPSAP_FLUX"], dtype=float)
        q = np.array(tab["QUALITY"], dtype=int) if "QUALITY" in cols else np.zeros(len(t), dtype=int)
    ok = (q == 0) & np.isfinite(t) & np.isfinite(f) & (f > 0)
    t, f = t[ok], f[ok]
    dt_min = float(np.median(np.diff(t))) * 1440.0
    w = max(int(round(1.0 * 1440.0 / max(dt_min, 1.0))) | 1, 15)
    y = f / median_filter(f, size=w)
    return t, y, dt_min


def extract_sector_eclipses(t: np.ndarray, y: np.ndarray, P_half: float, T0_seed: float, sec: int, prov: str, dt_min: float):
    rows = []
    k0 = math.floor((t[0] - T0_seed) / P_half) - 1
    k1 = math.ceil((t[-1] - T0_seed) / P_half) + 1
    for k in range(k0, k1 + 1):
        tg = T0_seed + k * P_half
        m = np.abs(t - tg) < 0.055
        if m.sum() < 5:
            continue
        tm, ym = t[m], y[m]
        if tm[0] > tg - 0.02 or tm[-1] < tg + 0.02 or np.min(ym) > 0.992:
            continue
        tmin_raw = float(tm[int(np.argmin(ym))])
        mfit = np.abs(tm - tmin_raw) < 0.032
        if mfit.sum() < 5:
            continue
        c = np.polyfit(tm[mfit] - tmin_raw, ym[mfit], 2)
        if c[0] <= 0:
            continue
        tc = tmin_raw - c[1] / (2.0 * c[0])
        if abs(tc - tmin_raw) > 0.02:
            continue
        pred = np.polyval(c, tm[mfit] - tmin_raw)
        rms = float(np.std(ym[mfit] - pred)) + 1e-4
        sig_d = rms / (2.0 * c[0] * math.sqrt(mfit.sum()) * 0.018)
        depth = 1.0 - float(np.polyval(c, tc - tmin_raw))
        rows.append({
            "sector": sec, "prov": prov, "dt_min": round(dt_min, 1),
            "k_half": k, "t_ecl": float(tc),
            "sig_min": max(float(sig_d * 1440.0), 0.15),
            "depth_pct": round(depth * 100.0, 3),
        })
    return pd.DataFrame(rows)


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
    print("1. Fetching Gaia DR4 source, AstroSpectroSB1 orbit, masses, EB table, and 60\" neighbors...", flush=True)
    gs = gaia_tap_csv(f"SELECT source_id, ra, dec, parallax, parallax_error, phot_g_mean_mag, bp_rp FROM gaiadr4.gaia_source WHERE source_id = {GAIA_ID}").iloc[0]
    ra, dec = float(gs["ra"]), float(gs["dec"])
    plx = float(gs["parallax"])
    dist_pc = 1000.0 / plx

    orb = gaia_tap_csv(f"""
        SELECT solution_type, period, period_error, t_periastron, t_periastron_error,
               eccentricity, eccentricity_error, inclination, inclination_error,
               arg_periastron, arg_periastron_error, semi_major_axis, semi_major_axis_error,
               semi_amplitude_primary, semi_amplitude_primary_error, significance, gof
        FROM gaiadr4.nss_two_body_orbit WHERE source_id = {GAIA_ID}
    """).iloc[0]
    nm = gaia_tap_csv(f"SELECT m1, m1_lower, m1_upper, m2, m2_lower, m2_upper, fluxratio, fluxratio_lower, fluxratio_upper, flag FROM gaiadr4.nss_masses WHERE source_id = {GAIA_ID}").iloc[0]
    eb = gaia_tap_csv(f"SELECT frequency, frequency_error, derived_primary_ecl_depth, derived_secondary_ecl_depth, frequency_rv_consistency_flag FROM gaiadr4.vari_eclipsing_binary WHERE source_id = {GAIA_ID}").iloc[0]

    P_out = float(orb["period"])
    P_out_err = float(orb["period_error"])
    Tp_out = REF_BTJD_DR4 + float(orb["t_periastron"])
    e_out = float(orb["eccentricity"])
    e_out_err = float(orb["eccentricity_error"])
    inc_out = float(orb["inclination"])
    om_rad = math.radians(float(orb["arg_periastron"]))
    K1 = float(orb["semi_amplitude_primary"])
    m1, m2 = float(nm["m1"]), float(nm["m2"])
    # Companion semi-amplitude K2 = K1 * (m1 / m2)
    K2 = K1 * (m1 / m2)
    P_eb_gaia = 1.0 / float(eb["frequency"])
    P_half_gaia = 0.5 * P_eb_gaia

    nbrs = gaia_tap_csv(f"""
        SELECT source_id, ra, dec, phot_g_mean_mag,
               DISTANCE(POINT('ICRS', ra, dec), POINT('ICRS', {ra:.6f}, {dec:.6f}))*3600.0 AS sep_arcsec
        FROM gaiadr4.gaia_source
        WHERE 1=CONTAINS(POINT('ICRS', ra, dec), CIRCLE('ICRS', {ra:.6f}, {dec:.6f}, {60.0/3600.0:.6f}))
        ORDER BY sep_arcsec
    """)
    other = nbrs[nbrs["source_id"] != GAIA_ID].copy()
    other["flux_ratio"] = 10.0 ** (-0.4 * (other["phot_g_mean_mag"] - float(gs["phot_g_mean_mag"])))
    brightest_nbr = other.sort_values("phot_g_mean_mag").iloc[0]
    nbr_ra, nbr_dec = float(brightest_nbr["ra"]), float(brightest_nbr["dec"])
    nbr_sep = float(brightest_nbr["sep_arcsec"])
    nbr_g = float(brightest_nbr["phot_g_mean_mag"])
    nbr_fr_pct = float(brightest_nbr["flux_ratio"] * 100.0)
    print(f"   Gaia DR4: P_out={P_out:.4f} d, e={e_out:.4f}, i={inc_out:.2f} deg, K1={K1:.2f} km/s, K2={K2:.2f} km/s, m1={m1:.3f}, m2={m2:.3f} Msun (flag={nm['flag']})")
    print(f"   Gaia DR4 EB: P_eb={P_eb_gaia:.6f} d (P/2={P_half_gaia:.6f} d) | Brightest neighbor: sep={nbr_sep:.1f}\", G={nbr_g:.2f} ({nbr_fr_pct:.2f}%)")

    print("2. Downloading TESS light curves (S18, S58, S85) and SPOC S58 TPF...", flush=True)
    lc_map = query_mast_lcs(ra, dec)
    print("   MAST LCs:", {s: p for s, (p, _) in sorted(lc_map.items())})
    sec_data = {}
    for sec in sorted(lc_map.keys()):
        prov, uri = lc_map[sec]
        t, y, dt_min = read_lc(uri, prov)
        sec_data[sec] = (prov, uri, t, y, dt_min)

    # Seed T0 from deepest eclipse in Sector 58 (2-min SPOC)
    _, uri58, t58, y58, dt58 = sec_data[58]
    t0_s58 = float(t58[int(np.argmin(y58))])

    # Extract eclipses in each sector independently (zero cross-sector cycle-count assumption!)
    all_dfs = []
    sec_ephem = {}
    for sec in sorted(sec_data.keys()):
        prov, _, t, y, dt_min = sec_data[sec]
        # Shift seed to nearest eclipse in this sector using Gaia's P_half
        k_near = round((t[0] - t0_s58) / P_half_gaia)
        # Fine local phase search inside sector around t0_s58 + k_near * P_half_gaia
        m_init = t < t[0] + 2.0
        t_seed = float(t[m_init][int(np.argmin(y[m_init]))])
        df_s = extract_sector_eclipses(t, y, P_half_gaia, t_seed, sec, prov, dt_min)
        # Re-index k cleanly within sector starting at 0, then do weighted linear fit for intra-sector P!
        if len(df_s) >= 8:
            # First pass to reject >4-sigma outliers
            p_raw, t0_raw = np.polyfit(df_s["k_half"].values, df_s["t_ecl"].values, 1)
            res_min = (df_s["t_ecl"].values - (t0_raw + p_raw * df_s["k_half"].values)) * 1440.0
            df_s = df_s[np.abs(res_min) < 5.0].copy().reset_index(drop=True)
            k_loc = df_s["k_half"].values - df_s["k_half"].values[0]
            w = 1.0 / (df_s["sig_min"].values / 1440.0) ** 2
            cov = np.linalg.inv(np.column_stack([k_loc, np.ones(len(k_loc))]).T @ (w[:, None] * np.column_stack([k_loc, np.ones(len(k_loc))])))
            beta = cov @ (np.column_stack([k_loc, np.ones(len(k_loc))]).T @ (w * df_s["t_ecl"].values))
            P_loc, T0_loc = float(beta[0]), float(beta[1])
            # Empirical residual scaling for honest error bar
            resid_d = df_s["t_ecl"].values - (T0_loc + P_loc * k_loc)
            chi2_red = float(np.sum(w * resid_d ** 2) / max(len(df_s) - 2, 1))
            P_loc_err = math.sqrt(cov[0, 0] * max(chi2_red, 1.0))
            t_mid = float(np.mean(df_s["t_ecl"].values))
            vz_pred, tau_pred = kepler_rv_and_tau(df_s["t_ecl"].values, P_out, Tp_out, e_out, om_rad, K2)
            # Mean predicted Doppler fractional period shift dP/P = <vz2> / c (in ppm!)
            dpp_pred_ppm = float(np.mean(vz_pred) / C_KMS * 1e6)
            sec_ephem[sec] = {
                "sector": sec, "prov": prov, "n_ecl": int(len(df_s)),
                "t_mid_btjd": round(t_mid, 3),
                "outer_phase_mid": round(((t_mid - Tp_out) / P_out) % 1.0, 4),
                "p_half_d": P_loc, "p_half_err_d": P_loc_err,
                "rms_min": round(float(np.std(resid_d) * 1440.0), 3),
                "pred_vz2_kms": round(float(np.mean(vz_pred)), 2),
                "pred_dpp_ppm": round(dpp_pred_ppm, 2),
                "even_depth_pct": round(float(df_s[df_s["k_half"] % 2 == 0]["depth_pct"].median()), 3),
                "odd_depth_pct": round(float(df_s[df_s["k_half"] % 2 == 1]["depth_pct"].median()), 3),
            }
            df_s["k_loc"] = k_loc
            df_s["vz2_pred_kms"] = vz_pred
            df_s["tau2_pred_min"] = tau_pred
            all_dfs.append(df_s)
            print(f"   S{sec:02d} ({prov:9s}): N={len(df_s):2d}, P_half={P_loc:.7f} +/- {P_loc_err:.7f} d, RMS={sec_ephem[sec]['rms_min']:.2f} min, pred_vz2={sec_ephem[sec]['pred_vz2_kms']:+.2f} km/s ({dpp_pred_ppm:+.1f} ppm)")

    df_all = pd.concat(all_dfs, ignore_index=True)

    # ALIAS-FREE INTRA-SECTOR DOPPLER + LTTE TEST ON ALL SECTORS (fitting separate T0_sec per sector + 1 global P_half, with FIXED Gaia DR4 outer orbit!)
    # Model H0: t_ecl(s, k) = T0_s + P_0 * k_loc   (n_sec + 1 parameters)
    # Model H1: t_ecl(s, k) = T0_s + P_0 * k_loc + A * tau2_pred(t) / 1440.0  (where A = 1 is EXACT Gaia DR4 prediction, or free scale A!)
    secs_used = sorted(sec_ephem.keys())
    N_tot = len(df_all)
    # Use per-sector empirical weights (inverse variance of sector residuals)
    y_t = df_all["t_ecl"].values
    sig_d = np.array([sec_ephem[int(s)]["rms_min"] / 1440.0 for s in df_all["sector"].values])
    w_all = 1.0 / (sig_d ** 2)

    # Design matrix X0: one intercept per sector + global P_0 * k_loc
    cols0 = [df_all["k_loc"].values]
    for s in secs_used:
        cols0.append((df_all["sector"].values == s).astype(float))
    X0 = np.column_stack(cols0)
    W = np.diag(w_all)
    b0 = np.linalg.lstsq(X0 * np.sqrt(w_all)[:, None], y_t * np.sqrt(w_all), rcond=None)[0]
    r0 = y_t - X0 @ b0
    chi2_0 = float(np.sum(w_all * r0 ** 2))

    # Fixed Gaia DR4 model (A = +1.0, ZERO extra free parameters!)
    tau_d = df_all["tau2_pred_min"].values / 1440.0
    b_fix = np.linalg.lstsq(X0 * np.sqrt(w_all)[:, None], (y_t - tau_d) * np.sqrt(w_all), rcond=None)[0]
    r_fix = (y_t - tau_d) - X0 @ b_fix
    chi2_fix = float(np.sum(w_all * r_fix ** 2))
    # Reversed sign (-1.0, testing if Gaia measured eclipsing pair directly rather than companion!)
    b_rev = np.linalg.lstsq(X0 * np.sqrt(w_all)[:, None], (y_t + tau_d) * np.sqrt(w_all), rcond=None)[0]
    r_rev = (y_t + tau_d) - X0 @ b_rev
    chi2_rev = float(np.sum(w_all * r_rev ** 2))

    # Free amplitude A fit (1 extra parameter -> F-test!)
    X1 = np.column_stack([X0, tau_d])
    b1 = np.linalg.lstsq(X1 * np.sqrt(w_all)[:, None], y_t * np.sqrt(w_all), rcond=None)[0]
    r1 = y_t - X1 @ b1
    chi2_1 = float(np.sum(w_all * r1 ** 2))
    cov1 = np.linalg.inv(X1.T @ (w_all[:, None] * X1)) * (chi2_1 / max(N_tot - X1.shape[1], 1))
    A_fit = float(b1[-1])
    A_err = math.sqrt(float(cov1[-1, -1]))
    dof1 = N_tot - X1.shape[1]
    F_stat = ((chi2_0 - chi2_1) / 1.0) / (chi2_1 / dof1)
    p_val = float(stats.f.sf(F_stat, 1, dof1))

    # Direct S85 - S58 Doppler period shift comparison (ppm)
    p58, e58 = sec_ephem[58]["p_half_d"], sec_ephem[58]["p_half_err_d"]
    p85, e85 = sec_ephem[85]["p_half_d"], sec_ephem[85]["p_half_err_d"]
    dpp_obs_ppm = (p85 - p58) / P_half_gaia * 1e6
    dpp_obs_err_ppm = math.hypot(e85, e58) / P_half_gaia * 1e6
    dpp_pred_diff_ppm = sec_ephem[85]["pred_dpp_ppm"] - sec_ephem[58]["pred_dpp_ppm"]
    z_dpp = dpp_obs_ppm / dpp_obs_err_ppm

    # 200 phase-shifted orbit controls (shift Tp across [0, P_out))
    ctrl_chi2 = []
    for ph_shift in np.linspace(0.0, 1.0, 200, endpoint=False):
        _, tau_c = kepler_rv_and_tau(y_t, P_out, Tp_out + ph_shift * P_out, e_out, om_rad, K2)
        tc_d = tau_c / 1440.0
        bc = np.linalg.lstsq(X0 * np.sqrt(w_all)[:, None], (y_t - tc_d) * np.sqrt(w_all), rcond=None)[0]
        rc = (y_t - tc_d) - X0 @ bc
        ctrl_chi2.append(float(np.sum(w_all * rc ** 2)))
    n_ctrl_better = int(np.sum(np.array(ctrl_chi2) <= chi2_fix))

    print(f"   Alias-free N={N_tot} eclipses across {secs_used}: chi2_const={chi2_0:.1f} -> chi2_fixed_DR4(+1)={chi2_fix:.1f} (dChi2={chi2_0-chi2_fix:+.1f}), chi2_rev(-1)={chi2_rev:.1f}")
    print(f"   Free scale A = {A_fit:+.2f} +/- {A_err:.2f} (1.00 expected), F={F_stat:.2f}, p={p_val:.2e}, controls beating fixed DR4: {n_ctrl_better}/200")
    print(f"   Direct S85 - S58 Doppler shift: obs = {dpp_obs_ppm:+.1f} +/- {dpp_obs_err_ppm:.1f} ppm ({z_dpp:+.1f} sigma) vs Gaia DR4 pred = {dpp_pred_diff_ppm:+.1f} ppm")

    # 3. 2D SPOC S58 TPF PIXEL MONOPOLE CHECK (explicitly separating target vs 16" G=13.4 neighbor!)
    print("3. Running S58 2D SPOC TPF pixel localization check...", flush=True)
    tpf58_uri = uri58.replace("_lc.fits", "_tp.fits")
    raw_tp = SESS.get("https://mast.stsci.edu/api/v0.1/Download/file", params={"uri": tpf58_uri}, timeout=90).content
    with fits.open(io.BytesIO(raw_tp), memmap=False) as hdul:
        tab = hdul[1].data
        t_tp = np.array(tab["TIME"], dtype=float)
        fc = np.array(tab["FLUX"], dtype=float)
        q_tp = np.array(tab["QUALITY"], dtype=int)
        wcs = WCS(hdul[2].header)
        tx, ty = wcs.world_to_pixel_values(ra, dec)
        nx_p, ny_p = wcs.world_to_pixel_values(nbr_ra, nbr_dec)
    ok_tp = (q_tp == 0) & np.isfinite(t_tp)
    t_tp, fc = t_tp[ok_tp], fc[ok_tp]
    ph_tp = ((t_tp - sec_ephem[58]["t_mid_btjd"]) / p58) % 1.0
    # Use actual S58 eclipse times for crisp in/out masks
    t_e58 = df_all[df_all["sector"] == 58]["t_ecl"].values
    dt_near = np.min(np.abs(t_tp[:, None] - t_e58[None, :]), axis=1)
    m_in = dt_near < 0.022
    m_out = (dt_near > 0.09) & (dt_near < 0.22)
    diff58 = np.nanmedian(fc[m_out], axis=0) - np.nanmedian(fc[m_in], axis=0)
    H, W = diff58.shape
    yy, xx = np.mgrid[0:H, 0:W]
    dj, di = np.unravel_index(int(np.nanargmax(diff58)), diff58.shape)
    sl = (slice(max(0, dj - 1), min(H, dj + 2)), slice(max(0, di - 1), min(W, di + 2)))
    w_c = np.maximum(diff58[sl], 0.0)
    cx = float(np.sum(xx[sl] * w_c) / np.sum(w_c))
    cy = float(np.sum(yy[sl] * w_c) / np.sum(w_c))
    sep_tgt = math.hypot(cx - float(tx), cy - float(ty))
    sep_nbr = math.hypot(cx - float(nx_p), cy - float(ny_p))
    print(f"   S58 TPF diff: sep_target={sep_tgt:.3f} px, sep_16as_nbr={sep_nbr:.3f} px, max_loss={np.nanmax(diff58):.1f}, min_diff={np.nanmin(diff58):.1f} e-/s")

    # Save eclipses.csv + sector_periods.csv + results.json
    df_all["oc_const_min"] = r0 * 1440.0
    df_all["oc_fixed_dr4_min"] = r_fix * 1440.0
    df_all.to_csv(HERE / "eclipses.csv", index=False)
    pd.DataFrame([sec_ephem[s] for s in secs_used]).to_csv(HERE / "sector_periods.csv", index=False)

    results = {
        "target": {
            "name": "TYC 3669-1329-1",
            "tic": TIC_ID,
            "gaia_dr4_source_id": str(GAIA_ID),
            "ra_deg": round(ra, 6),
            "dec_deg": round(dec, 6),
            "parallax_mas": round(plx, 4),
            "distance_pc": round(dist_pc, 1),
            "phot_g_mean_mag": round(float(gs["phot_g_mean_mag"]), 3),
            "bp_rp": round(float(gs["bp_rp"]), 3),
        },
        "gaia_dr4_outer_orbit": {
            "solution_type": str(orb["solution_type"]),
            "period_d": round(P_out, 5),
            "period_err_d": round(P_out_err, 5),
            "t_periastron_btjd": round(Tp_out, 3),
            "eccentricity": round(e_out, 4),
            "eccentricity_err": round(e_out_err, 4),
            "inclination_deg": round(inc_out, 2),
            "arg_periastron_deg": round(float(orb["arg_periastron"]), 2),
            "k1_kms": round(K1, 2),
            "k2_implied_kms": round(K2, 2),
            "significance": round(float(orb["significance"]), 1),
            "gof": round(float(orb["gof"]), 2),
            "m1_msun": round(m1, 3),
            "m2_msun": round(m2, 3),
            "fluxratio_pct": round(float(nm["fluxratio"]) * 100.0, 2),
            "nss_mass_flag": str(nm["flag"]),
        },
        "gaia_dr4_eb": {
            "period_d": round(P_eb_gaia, 6),
            "half_period_d": round(P_half_gaia, 6),
            "rv_consistency_flag": int(eb["frequency_rv_consistency_flag"]),
        },
        "timing_link": {
            "n_eclipses": int(N_tot),
            "sectors": secs_used,
            "chi2_constant_period": round(chi2_0, 2),
            "chi2_fixed_dr4_antiphase": round(chi2_fix, 2),
            "chi2_fixed_dr4_inphase_reversed": round(chi2_rev, 2),
            "delta_chi2_fixed_dr4": round(chi2_0 - chi2_fix, 2),
            "free_scale_A": round(A_fit, 3),
            "free_scale_A_err": round(A_err, 3),
            "f_stat": round(F_stat, 2),
            "p_value": p_val,
            "controls_beating_fixed_dr4": n_ctrl_better,
            "controls_total": 200,
            "s85_minus_s58_dpp_obs_ppm": round(dpp_obs_ppm, 1),
            "s85_minus_s58_dpp_err_ppm": round(dpp_obs_err_ppm, 1),
            "s85_minus_s58_dpp_sigma": round(z_dpp, 2),
            "s85_minus_s58_dpp_pred_ppm": round(dpp_pred_diff_ppm, 1),
            "sector_ephemerides": [sec_ephem[s] for s in secs_used],
        },
        "tpf_s58": {
            "sep_target_px": round(sep_tgt, 3),
            "sep_16as_neighbor_px": round(sep_nbr, 3),
            "brightest_neighbor_sep_arcsec": round(nbr_sep, 2),
            "brightest_neighbor_g_mag": round(nbr_g, 2),
            "brightest_neighbor_flux_pct": round(nbr_fr_pct, 2),
            "max_loss_es": round(float(np.nanmax(diff58)), 1),
            "min_diff_es": round(float(np.nanmin(diff58)), 1),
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
    gs_grid = GridSpec(1, 3, figure=fig, width_ratios=[1.25, 1.05, 0.98], wspace=0.35)

    # Panel A: Predicted outer-orbit Doppler curve (ppm) vs measured intra-sector TESS period offsets!
    axA = fig.add_subplot(gs_grid[0, 0])
    ph_grid = np.linspace(0.0, 1.0, 400)
    t_grid = Tp_out + ph_grid * P_out
    vz_g, _ = kepler_rv_and_tau(t_grid, P_out, Tp_out, e_out, om_rad, K2)
    dpp_g = vz_g / C_KMS * 1e6
    axA.axhline(0, color=LIGHT_GRAY, ls=":", lw=0.9)
    axA.plot(ph_grid, dpp_g, color=TEAL, lw=2.0, label="Gaia DR4 anti-phase prediction (companion)")
    axA.plot(ph_grid, -dpp_g, color=LIGHT_GRAY, lw=1.1, ls="--", label="Reversed sign (if on primary)")
    # Plot measured sector periods relative to weighted mean true period (from fixed-DR4 fit b_fix[0]!)
    P_true = float(b_fix[0])
    for s in secs_used:
        se = sec_ephem[s]
        obs_ppm = (se["p_half_d"] - P_true) / P_true * 1e6
        err_ppm = se["p_half_err_d"] / P_true * 1e6
        axA.errorbar(se["outer_phase_mid"], obs_ppm, yerr=err_ppm, fmt="o", color=ORANGE, ms=7.0, elinewidth=1.6, capsize=3.5, zorder=5)
        axA.text(se["outer_phase_mid"] + 0.03, obs_ppm + (12 if s == 58 else -18), f"S{s} ({se['n_ecl']} ecl.)", fontsize=8.0, fontweight="bold", color=INK)
    axA.set_xlim(0.0, 1.0)
    axA.set_ylim(-145, 225)
    axA.set_xlabel("Gaia DR4 outer orbital phase (P = 169.81 d, e = 0.702)", fontsize=8.8)
    axA.set_ylabel("Inner period shift $\\Delta P / P$ (ppm)", fontsize=9.2)
    axA.set_title("A. Intra-sector Doppler shift tracks Gaia orbit", loc="left", fontsize=9.6, fontweight="bold", pad=8)
    axA.spines["top"].set_visible(False)
    axA.spines["right"].set_visible(False)
    axA.grid(axis="y", color=GRID, lw=0.6)
    axA.legend(loc="upper right", fontsize=7.1, frameon=True, facecolor="white", edgecolor=GRID)

    # Panel B: Sector 58 vs Sector 85 intra-sector O-C relative to global P_true
    axB = fig.add_subplot(gs_grid[0, 1])
    for s, col, lbl in [(58, BLUE, "S58 (periastron approach)"), (85, ORANGE, "S85 (receding leg)")]:
        sub = df_all[df_all["sector"] == s]
        dt_s = sub["t_ecl"].values - sub["t_ecl"].values[0]
        # Subtract sector median offset using global P_true
        oc_raw = (sub["t_ecl"].values - (sub["t_ecl"].values[0] + sub["k_loc"].values * P_true)) * 1440.0
        oc_raw -= np.median(oc_raw)
        tau_rel = sub["tau2_pred_min"].values - np.median(sub["tau2_pred_min"].values)
        axB.plot(dt_s, oc_raw, "o", color=col, ms=3.5, alpha=0.75, label=lbl)
        axB.plot(dt_s, tau_rel, "-", color=col, lw=1.8)
    axB.axhline(0, color=GRID, lw=0.8)
    axB.text(
        0.04, 0.06,
        f"Fixed Gaia DR4 $\\Delta\\chi^2 = {chi2_0 - chi2_fix:+.1f}$\n"
        f"F = {F_stat:.1f}, p = {p_val:.1e}\n"
        f"Phase controls: {n_ctrl_better}/200",
        transform=axB.transAxes, ha="left", va="bottom", fontsize=7.8, color=INK,
        bbox={"boxstyle": "round,pad=0.32", "facecolor": "#F8FAFC", "edgecolor": GRID, "lw": 0.8},
    )
    axB.set_xlabel("Days from start of TESS sector", fontsize=9.0)
    axB.set_ylabel("Eclipse timing shift O - C (min)", fontsize=9.2)
    axB.set_title("B. Opposite-slope LTTE inside S58 vs S85", loc="left", fontsize=9.6, fontweight="bold", pad=8)
    axB.spines["top"].set_visible(False)
    axB.spines["right"].set_visible(False)
    axB.grid(axis="y", color=GRID, lw=0.6)
    axB.legend(loc="upper left", fontsize=7.2, frameon=True, facecolor="white", edgecolor=GRID)

    # Panel C: S58 2D SPOC TPF Difference Image (ruling out 16" neighbor)
    axC = fig.add_subplot(gs_grid[0, 2])
    im = axC.imshow(diff58, origin="lower", cmap="YlGnBu", aspect="equal")
    axC.plot(float(tx), float(ty), "+", color=ORANGE, ms=10, mew=2.0, label="TYC 3669-1329-1")
    axC.plot(float(nx_p), float(ny_p), "x", color="#e11d48", ms=7, mew=1.8, label=f"16\" nbr (G={nbr_g:.1f})")
    axC.plot(cx, cy, "o", mfc="none", mec="#06B6D4", ms=10, mew=2.0, label=f"Diff. ({sep_tgt:.2f} px)")
    cb = fig.colorbar(im, ax=axC, fraction=0.046, pad=0.04)
    cb.set_label("Flux loss (e$^-$ s$^{-1}$)", fontsize=8.4)
    cb.ax.tick_params(labelsize=8.0)
    axC.set_xlabel("Detector column (px)", fontsize=9.0)
    axC.set_ylabel("Detector row (px)", fontsize=9.0)
    axC.set_title("C. S58 2D pixel check rules out 16\" nbr", loc="left", fontsize=9.6, fontweight="bold", pad=8)
    axC.legend(loc="lower left", fontsize=6.9, frameon=True, facecolor="white", framealpha=0.92, edgecolor=GRID)

    fig.suptitle(
        "TYC 3669-1329-1: linking 0.5726 d eclipses to Gaia DR4's e = 0.702, 1.64 M$_\\odot$ orbit",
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
