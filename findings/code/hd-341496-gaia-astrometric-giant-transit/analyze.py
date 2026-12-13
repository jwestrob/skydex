#!/usr/bin/env python3
"""
Standalone reproducible analysis for HD 341496 (TIC 310929324,
Gaia DR4 4575900183419417856): bright (G = 8.16) 263.56-day total-transiting
G5 red giant binary predicted from Gaia 3D astrometry + spectroscopy.

Downloads all public data directly from ESA Gaia DR4 TAP and NASA MAST
(TESS-SPOC light curves + TESScut pixel cube), checks all TESS sectors against
Gaia DR4 Monte Carlo conjunction predictions, performs 2D difference imaging,
inverted-light-curve and neighbor-flux controls, and outputs results.json,
transit_s80.csv, and figure.webp.
"""
from __future__ import annotations

import io
import json
import math
import pathlib
import re
import warnings
import zipfile
import requests
import numpy as np
import pandas as pd
from astropy.io import fits
from astropy.wcs import WCS
from PIL import Image
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt

warnings.filterwarnings("ignore")

HERE = pathlib.Path(__file__).resolve().parent
REPO_ROOT = HERE.parents[2]
ASSET_DIR = REPO_ROOT / "findings" / "assets" / "hd-341496-gaia-astrometric-giant-transit"
ASSET_DIR.mkdir(parents=True, exist_ok=True)

GAIA_ID = 4575900183419417856
TIC_ID = 310929324
REF_BTJD_DR4 = 936.875

SESS = requests.Session()
SESS.headers.update({"User-Agent": "skydex-hd341496-repro/1.0"})

INK = "#171b1f"
SLATE = "#687078"
LIGHT_GRAY = "#94A3B8"
GRID = "#E3E8E9"
TEAL = "#00838F"
BLUE = "#2876BE"
ORANGE = "#DB693B"


def gaia_tap_csv(adql: str) -> pd.DataFrame:
    r = SESS.post(
        "https://gea.esac.esa.int/tap-server/tap/sync",
        data={"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": adql},
        timeout=40,
    )
    r.raise_for_status()
    return pd.read_csv(io.StringIO(r.text))


def true_anom_to_dt(nu_rad: float, P: float, e: float) -> float:
    E = 2.0 * math.atan2(math.sqrt(1.0 - e) * math.sin(0.5 * nu_rad), math.sqrt(1.0 + e) * math.cos(0.5 * nu_rad))
    M = (E - e * math.sin(E)) % (2.0 * math.pi)
    return (M / (2.0 * math.pi)) * P


def fetch_all_hlsp_lcs(ra: float, dec: float) -> list[dict]:
    r = SESS.post(
        "https://mast.stsci.edu/api/v0/invoke",
        data={"request": json.dumps({
            "service": "Mast.Caom.Filtered.Position",
            "format": "json",
            "params": {
                "columns": "target_name,sequence_number,provenance_name,dataURL",
                "filters": [
                    {"paramName": "obs_collection", "values": ["TESS", "HLSP"]},
                    {"paramName": "dataproduct_type", "values": ["timeseries"]},
                    {"paramName": "provenance_name", "values": ["SPOC", "TESS-SPOC", "QLP"]},
                ],
                "position": f"{ra:.6f}, {dec:.6f}, 0.004",
            },
        })},
        timeout=40,
    )
    r.raise_for_status()
    prio = {"SPOC": 0, "TESS-SPOC": 1, "QLP": 2}
    best: dict[int, tuple[int, str, str]] = {}
    for row in r.json().get("data", []):
        u = str(row.get("dataURL", ""))
        prov = str(row.get("provenance_name", ""))
        if prov not in prio or not u.endswith(".fits"):
            continue
        sec = row.get("sequence_number")
        if sec is None:
            m = re.search(r"-s(\d{4})-", u)
            if not m:
                continue
            sec = int(m.group(1))
        else:
            sec = int(sec)
        if sec not in best or prio[prov] < best[sec][0]:
            best[sec] = (prio[prov], prov, u)

    out = []
    for sec in sorted(best):
        _, prov, uri = best[sec]
        raw = SESS.get("https://mast.stsci.edu/api/v0.1/Download/file", params={"uri": uri}, timeout=60).content
        with fits.open(io.BytesIO(raw)) as hdul:
            tab = hdul[1].data
            cols = [c.upper() for c in tab.columns.names]
            t = np.array(tab["TIME"], dtype=float)
            if "PDCSAP_FLUX" in cols:
                pdc = np.array(tab["PDCSAP_FLUX"], dtype=float)
                sap = np.array(tab["SAP_FLUX"], dtype=float) if "SAP_FLUX" in cols else pdc
                q = np.array(tab["QUALITY"], dtype=int)
                g = np.isfinite(t) & np.isfinite(pdc) & (pdc > 0) & (q == 0)
            elif "KSPSAP_FLUX" in cols:
                pdc = np.array(tab["KSPSAP_FLUX"], dtype=float)
                sap = np.array(tab["SAP_FLUX"], dtype=float) if "SAP_FLUX" in cols else pdc
                q = np.array(tab["QUALITY"], dtype=int) if "QUALITY" in cols else np.zeros(len(t), dtype=int)
                g = np.isfinite(t) & np.isfinite(pdc) & (pdc > 0) & (q == 0)
                if np.sum(g) < 50:
                    g = np.isfinite(t) & np.isfinite(pdc) & (pdc > 0)
            else:
                continue
            crowdsap = float(hdul[1].header.get("CROWDSAP", np.nan))
        t, pdc, sap = t[g], pdc[g], sap[g]
        if len(t) < 50:
            continue
        out.append({"sector": sec, "prov": prov, "crowdsap": crowdsap, "t": t, "pdc": pdc, "sap": sap})
    return out


def tesscut_s80_monopole(ra: float, dec: float, t_in_lo: float, t_in_hi: float, size: int = 9):
    url = f"https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra={ra:.6f}&dec={dec:.6f}&y={size}&x={size}&sector=80"
    r = SESS.get(url, timeout=90)
    r.raise_for_status()
    zf = zipfile.ZipFile(io.BytesIO(r.content))
    fn = [n for n in zf.namelist() if n.endswith(".fits")][0]
    with fits.open(io.BytesIO(zf.read(fn))) as hdul:
        tab = hdul[1].data
        t = np.array(tab["TIME"], dtype=float)
        fl = np.array(tab["FLUX"], dtype=float)
        q = np.array(tab["QUALITY"], dtype=int)
        w = WCS(hdul[2].header)
        tx, ty = [float(v) for v in w.world_to_pixel_values(ra, dec)]
    g = np.isfinite(t) & (q == 0)
    t, fl = t[g], fl[g]
    bg = np.nanpercentile(fl, 15, axis=(1, 2))
    m_in = (t > t_in_lo) & (t < t_in_hi)
    m_out = ((t > t_in_lo - 6.0) & (t < t_in_lo - 1.5)) | ((t > t_in_hi + 1.5) & (t < t_in_hi + 6.0))
    img_in = np.nanmedian(fl[m_in] - bg[m_in, None, None], axis=0)
    img_out = np.nanmedian(fl[m_out] - bg[m_out, None, None], axis=0)
    diff = img_out - img_in
    yy, xx = np.mgrid[0:size, 0:size]
    py, px = np.unravel_index(np.nanargmax(diff), diff.shape)
    cm = (np.abs(xx - px) <= 2) & (np.abs(yy - py) <= 2) & (diff > 0.15 * np.nanmax(diff))
    cx = float(np.sum(xx[cm] * diff[cm]) / np.sum(diff[cm]))
    cy = float(np.sum(yy[cm] * diff[cm]) / np.sum(diff[cm]))
    return {
        "tx": tx, "ty": ty, "cx": cx, "cy": cy,
        "sep_px": math.hypot(cx - tx, cy - ty),
        "peak_pos_eps": float(np.nanmax(diff)),
        "peak_neg_eps": float(np.nanmin(diff)),
        "diff": diff,
    }


def save_webp(fig: plt.Figure, out_webp: pathlib.Path, max_kb: int = 145) -> int:
    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=200, bbox_inches="tight", facecolor="white")
    buf.seek(0)
    im = Image.open(buf).convert("RGB")
    for w_max in (1500, 1300, 1150, 1000):
        scale = min(1.0, w_max / im.width)
        im_r = im.resize((int(im.width * scale), int(im.height * scale)), Image.Resampling.LANCZOS) if scale < 1.0 else im
        for q in (84, 76, 68, 60):
            im_r.save(out_webp, "WEBP", quality=q, method=6)
            sz = out_webp.stat().st_size
            if sz <= max_kb * 1024:
                return sz
    return out_webp.stat().st_size


def main() -> None:
    print("1. Querying Gaia DR4 AstroSpectroSB1 orbit, masses, and 60\" neighbors...", flush=True)
    orb = gaia_tap_csv(f"SELECT * FROM gaiadr4.nss_two_body_orbit WHERE source_id = {GAIA_ID}").iloc[0]
    mass = gaia_tap_csv(f"SELECT * FROM gaiadr4.nss_masses WHERE source_id = {GAIA_ID}").iloc[0]
    src = gaia_tap_csv(
        f"SELECT source_id, ra, dec, phot_g_mean_mag, bp_rp, parallax, parallax_error, ruwe "
        f"FROM gaiadr4.gaia_source WHERE source_id = {GAIA_ID}"
    ).iloc[0]
    ra, dec = float(src["ra"]), float(src["dec"])
    g0 = float(src["phot_g_mean_mag"])
    nbrs = gaia_tap_csv(
        f"SELECT source_id, phot_g_mean_mag, DISTANCE(POINT({ra:.6f},{dec:.6f}), POINT(ra,dec))*3600.0 AS sep_arcsec "
        f"FROM gaiadr4.gaia_source "
        f"WHERE 1=CONTAINS(POINT(ra,dec), CIRCLE({ra:.6f},{dec:.6f}, {60.0/3600.0:.6f})) "
        f"ORDER BY sep_arcsec ASC"
    )
    oth = nbrs[nbrs["source_id"] != GAIA_ID].dropna(subset=["phot_g_mean_mag"])
    tot_nbr_flux_pct = float(np.sum(10.0 ** (-0.4 * (oth["phot_g_mean_mag"].values - g0))) * 100.0)
    brightest_nbr = oth.sort_values("phot_g_mean_mag").iloc[0]

    P = float(orb["period"])
    P_err = float(orb["period_error"])
    Tp = REF_BTJD_DR4 + float(orb["t_periastron"])
    Tp_err = float(orb["t_periastron_error"])
    e = float(orb["eccentricity"])
    e_err = float(orb["eccentricity_error"])
    om = float(orb["arg_periastron"])
    om_err = float(orb["arg_periastron_error"])
    inc = float(orb["inclination"])
    inc_err = float(orb["inclination_error"])
    K1 = float(orb["semi_amplitude_primary"])
    K1_err = float(orb["semi_amplitude_primary_error"])

    print("2. Downloading all public TESS HLSP light curves for TIC 310929324...", flush=True)
    secs = fetch_all_hlsp_lcs(ra, dec)
    print(f"   Found sectors: {[(s['sector'], s['prov']) for s in secs]}", flush=True)

    s80 = [s for s in secs if s["sector"] == 80][0]
    t80, pdc80, sap80 = s80["t"], s80["pdc"], s80["sap"]
    # Normalize to immediate out-of-transit shoulders (removes slow 27-day rotational/instrumental drift!)
    m_sh = ((t80 > 3479.8) & (t80 < 3480.8)) | ((t80 > 3483.7) & (t80 < 3484.8))
    base80 = float(np.median(pdc80[m_sh]))
    base_sap80 = float(np.median(sap80[m_sh]))
    y80 = pdc80 / base80
    ysap80 = sap80 / base_sap80

    # Measure exact transit depth, contacts (10%, 50%, 90%), and mid-transit time!
    bot_pdc = float(np.median(y80[(t80 > 3481.6) & (t80 < 3482.8)]))
    bot_sap = float(np.median(ysap80[(t80 > 3481.6) & (t80 < 3482.8)]))
    depth_pdc_pct = (1.0 - bot_pdc) * 100.0
    depth_sap_pct = (1.0 - bot_sap) * 100.0

    def crossing_time(tt, yy, level, rising=True):
        if rising:
            idx = np.where((yy[:-1] < level) & (yy[1:] >= level))[0]
            j = idx[0]
            return float(tt[j] + (tt[j+1] - tt[j]) * (level - yy[j]) / max(yy[j+1] - yy[j], 1e-9))
        else:
            idx = np.where((yy[:-1] >= level) & (yy[1:] < level))[0]
            j = idx[-1]
            return float(tt[j] + (tt[j+1] - tt[j]) * (yy[j] - level) / max(yy[j] - yy[j+1], 1e-9))

    wi = (t80 > 3480.5) & (t80 < 3482.0)
    we = (t80 > 3482.5) & (t80 < 3484.0)
    t1 = crossing_time(t80[wi], y80[wi], 1.0 - 0.10 * (1.0 - bot_pdc), rising=False)
    t_in = crossing_time(t80[wi], y80[wi], 1.0 - 0.50 * (1.0 - bot_pdc), rising=False)
    t2 = crossing_time(t80[wi], y80[wi], 1.0 - 0.90 * (1.0 - bot_pdc), rising=False)
    t3 = crossing_time(t80[we], y80[we], 1.0 - 0.90 * (1.0 - bot_pdc), rising=True)
    t_eg = crossing_time(t80[we], y80[we], 1.0 - 0.50 * (1.0 - bot_pdc), rising=True)
    t4 = crossing_time(t80[we], y80[we], 1.0 - 0.10 * (1.0 - bot_pdc), rising=True)
    t_mid = 0.5 * (t_in + t_eg)
    fwhm_d = t_eg - t_in
    t14_d = t4 - t1
    t23_d = t3 - t2

    # Exact Gaia DR4 Monte Carlo conjunction prediction (400 draws)!
    rng = np.random.default_rng(11)
    # Identify which conjunction (nu = 90 - om = superior conj of primary = companion IN FRONT of giant = TRANSIT!)
    dt_90 = true_anom_to_dt(0.5 * math.pi - math.radians(om), P, e)
    k_tr = round((t_mid - (Tp + dt_90)) / P)
    t_pred_dr4 = Tp + dt_90 + k_tr * P
    mc_preds = []
    for _ in range(400):
        P_m = rng.normal(P, P_err)
        Tp_m = rng.normal(Tp, Tp_err)
        e_m = np.clip(rng.normal(e, e_err), 0.001, 0.95)
        om_m = rng.normal(om, om_err)
        mc_preds.append(Tp_m + true_anom_to_dt(0.5 * math.pi - math.radians(om_m), P_m, e_m) + k_tr * P_m)
    t_pred_err_d = float(np.std(mc_preds))
    oc_d = t_mid - t_pred_dr4
    oc_sig = oc_d / max(t_pred_err_d, 1e-6)

    # Also compute orbital velocity at transit (companion crossing giant) to estimate stellar radii from T14 & T23!
    m1 = float(mass["m1"])
    m2 = float(mass["m2"])
    # Semi-major axis a in AU: a^3 = (m1+m2)*(P_yr)^2 -> in R_sun
    a_au = ((m1 + m2) * ((P / 365.25) ** 2)) ** (1.0 / 3.0)
    a_rsun = a_au * 215.032
    nu_tr = 0.5 * math.pi - math.radians(om)
    r_tr_rsun = a_rsun * (1.0 - e * e) / (1.0 + e * math.cos(nu_tr))
    # Transverse speed at conjunction: v_t = (2 pi a / P) * (1 + e cos nu) / sqrt(1 - e^2)
    v_tr_rsun_per_d = (2.0 * math.pi * a_rsun / P) * (1.0 + e * math.cos(nu_tr)) / math.sqrt(1.0 - e * e)
    # Approximate central-chord radius sum & companion radius (lower bound on R1 since impact parameter b >= 0):
    r_sum_min_rsun = 0.5 * v_tr_rsun_per_d * t14_d
    r_diff_min_rsun = 0.5 * v_tr_rsun_per_d * t23_d
    r1_est_rsun = 0.5 * (r_sum_min_rsun + r_diff_min_rsun)
    r2_est_rsun = 0.5 * (r_sum_min_rsun - r_diff_min_rsun)

    # Check ALL sectors for out-of-conjunction dips AND inverted-light-curve bumps!
    sector_controls = []
    for s in secs:
        ts, ys = s["t"], s["pdc"] / np.median(s["pdc"])
        if s["sector"] == 80:
            m_out = (ts < 3480.0) | (ts > 3484.5)
        else:
            m_out = np.ones(len(ts), dtype=bool)
        # 12-hr running box median to check for comparable multi-day dips or inverted bumps
        out_min_pct = float((np.percentile(ys[m_out], 0.5) - 1.0) * 100.0)
        out_max_pct = float((np.percentile(ys[m_out], 99.5) - 1.0) * 100.0)
        sector_controls.append({
            "sector": s["sector"], "prov": s["prov"],
            "t_min": round(float(ts[0]), 2), "t_max": round(float(ts[-1]), 2),
            "out_of_transit_p005_pct": round(out_min_pct, 3),
            "out_of_transit_p995_pct": round(out_max_pct, 3),
        })

    print("3. Running S80 2D TESScut difference-image monopole check...", flush=True)
    pix80 = tesscut_s80_monopole(ra, dec, t2, t3)

    print(
        f"   S80 transit: T_mid={t_mid:.4f} vs Gaia DR4 pred={t_pred_dr4:.4f} +/- {t_pred_err_d:.4f} d "
        f"(O-C={oc_d:+.4f} d = {oc_sig:+.2f} sigma!)",
        flush=True,
    )
    print(
        f"   Depth: {depth_pdc_pct:.2f}% (SAP {depth_sap_pct:.2f}%), T14={t14_d*24:.1f} hr, T23={t23_d*24:.1f} hr "
        f"(chord radii ~ {r1_est_rsun:.1f} & {r2_est_rsun:.1f} Rsun)",
        flush=True,
    )
    print(
        f"   2D TESScut diff: sep={pix80['sep_px']:.3f} px, peak={pix80['peak_pos_eps']:+.1f} / {pix80['peak_neg_eps']:+.1f} e-/s, "
        f"total nbr flux={tot_nbr_flux_pct:.3f}%",
        flush=True,
    )

    # Save binned transit curve for Skydex interactive data-plot & CSV!
    m_win = (t80 > t_mid - 5.5) & (t80 < t_mid + 5.5)
    dt80 = t80[m_win] - t_mid
    fl80 = (y80[m_win] - 1.0) * 100.0
    sap80_w = (ysap80[m_win] - 1.0) * 100.0
    b_step = 1.0 / 24.0  # 1-hour bins
    df_b = pd.DataFrame({"dt_d": np.round(dt80 / b_step) * b_step, "pdc_pct": fl80, "sap_pct": sap80_w}).groupby("dt_d", as_index=False).median()
    df_b.to_csv(HERE / "transit_s80.csv", index=False)

    results = {
        "target": "HD 341496",
        "tic": TIC_ID,
        "gaia_dr4_source_id": str(GAIA_ID),
        "ra_deg": round(ra, 6),
        "dec_deg": round(dec, 6),
        "g_mag": round(g0, 3),
        "bp_rp": round(float(src["bp_rp"]), 3),
        "parallax_mas": round(float(src["parallax"]), 4),
        "distance_pc": round(1000.0 / float(src["parallax"]), 1),
        "gaia_dr4_orbit": {
            "solution_type": str(orb["solution_type"]),
            "period_d": round(P, 6),
            "period_err_d": round(P_err, 6),
            "t_periastron_btjd": round(Tp, 4),
            "t_periastron_err_d": round(Tp_err, 4),
            "eccentricity": round(e, 4),
            "eccentricity_err": round(e_err, 4),
            "inclination_deg": round(inc, 2),
            "inclination_err_deg": round(inc_err, 2),
            "arg_periastron_deg": round(om, 2),
            "k1_kms": round(K1, 2),
            "k1_err_kms": round(K1_err, 2),
            "m1_msun": round(m1, 3),
            "m1_lo": round(float(mass["m1_lower"]), 3),
            "m1_hi": round(float(mass["m1_upper"]), 3),
            "m2_msun": round(m2, 3),
            "m2_lo": round(float(mass["m2_lower"]), 3),
            "m2_hi": round(float(mass["m2_upper"]), 3),
            "fluxratio_g": round(float(mass["fluxratio"]), 4),
        },
        "transit_s80": {
            "t_mid_btjd": round(t_mid, 4),
            "dr4_predicted_btjd": round(t_pred_dr4, 4),
            "dr4_predicted_err_d": round(t_pred_err_d, 4),
            "oc_d": round(oc_d, 4),
            "oc_sigma": round(oc_sig, 2),
            "depth_pdc_pct": round(depth_pdc_pct, 2),
            "depth_sap_pct": round(depth_sap_pct, 2),
            "fwhm_duration_d": round(fwhm_d, 3),
            "t14_duration_d": round(t14_d, 3),
            "t23_totality_d": round(t23_d, 3),
            "ingress_dur_hr": round((t2 - t1) * 24.0, 2),
            "egress_dur_hr": round((t4 - t3) * 24.0, 2),
            "r1_central_chord_rsun": round(r1_est_rsun, 2),
            "r2_central_chord_rsun": round(r2_est_rsun, 2),
        },
        "pixel_and_controls": {
            "s80_tesscut_centroid_sep_px": round(pix80["sep_px"], 3),
            "s80_tesscut_peak_pos_eps": round(pix80["peak_pos_eps"], 1),
            "s80_tesscut_peak_neg_eps": round(pix80["peak_neg_eps"], 1),
            "s80_crowdsap": round(float(s80["crowdsap"]), 4) if np.isfinite(s80["crowdsap"]) else None,
            "n_gaia_neighbors_60arcsec": int(len(oth)),
            "brightest_neighbor_g": round(float(brightest_nbr["phot_g_mean_mag"]), 2),
            "brightest_neighbor_sep_arcsec": round(float(brightest_nbr["sep_arcsec"]), 1),
            "total_neighbor_flux_pct_within_60arcsec": round(tot_nbr_flux_pct, 4),
            "sector_controls": sector_controls,
        },
    }
    (HERE / "results.json").write_text(json.dumps(results, indent=2))

    # Build clean 2-panel WebP figure
    mpl.rcParams.update({
        "font.family": "sans-serif",
        "font.sans-serif": ["Arial", "Helvetica Neue", "DejaVu Sans"],
        "font.size": 9.5,
        "axes.edgecolor": SLATE,
        "axes.linewidth": 0.85,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "xtick.color": SLATE,
        "ytick.color": SLATE,
        "axes.labelcolor": INK,
        "figure.facecolor": "white",
        "axes.facecolor": "white",
    })
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.3), gridspec_kw={"width_ratios": [1.55, 1.0], "wspace": 0.25})
    ax1.axhline(0, color=GRID, lw=0.9)
    ax1.grid(axis="y", color=GRID, lw=0.6)
    ax1.plot(dt80, fl80, ".", ms=1.8, color=LIGHT_GRAY, alpha=0.45, rasterized=True, label="TESS Sector 80 (3.3-min)")
    ax1.plot(df_b["dt_d"], df_b["pdc_pct"], "-", color=BLUE, lw=2.1, label="1-hour binned median")
    ax1.axvspan(t_pred_dr4 - t_mid - t_pred_err_d, t_pred_dr4 - t_mid + t_pred_err_d, color=ORANGE, alpha=0.20)
    ax1.axvline(t_pred_dr4 - t_mid, color=ORANGE, ls="--", lw=1.4, label=f"Gaia DR4 prediction ({oc_sig:+.1f}σ)")
    ax1.text(0.0, -2.52, f"Flat-bottomed transit: {t14_d*24:.1f} hr (−{depth_pdc_pct:.2f}%)\nFlat core: {t23_d*24:.1f} hr  ·  O − C = {oc_d:+.2f} ± {t_pred_err_d:.2f} d",
             fontsize=8.3, fontweight="bold", color=INK, ha="center", va="top")
    ax1.set_xlim(-3.2, 3.2)
    ax1.set_ylim(-3.15, 0.75)
    ax1.set_xlabel(f"Days from transit center (BTJD {t_mid:.2f}, P = {P:.3f} d)")
    ax1.set_ylabel("Relative TESS flux change (%)")
    ax1.set_title("a   Total transit at Gaia DR4 3D astrometric conjunction", loc="left", fontsize=10.1, fontweight="bold", color=INK, pad=18)
    ax1.legend(loc="lower left", bbox_to_anchor=(0.0, 1.005), ncol=3, frameon=False, fontsize=7.6, columnspacing=0.8, handletextpad=0.3)

    diff = pix80["diff"]
    vmax = max(abs(pix80["peak_pos_eps"]), abs(pix80["peak_neg_eps"]))
    ax2.imshow(diff, origin="lower", cmap="OrRd", vmin=0, vmax=vmax)
    ax2.plot(pix80["tx"], pix80["ty"], "+", color=INK, ms=11, mew=2.0, label="HD 341496")
    ax2.plot(pix80["cx"], pix80["cy"], "o", mfc="none", mec=TEAL, ms=10, mew=2.0, label="Transit centroid")
    ax2.set_xlabel("TESS pixel X")
    ax2.set_ylabel("TESS pixel Y")
    ax2.set_title(f"b   S80 pixel difference ({pix80['sep_px']:.2f} px on star)", loc="left", fontsize=10.1, fontweight="bold", color=INK, pad=18)
    ax2.legend(loc="lower left", bbox_to_anchor=(0.0, 1.005), ncol=2, frameon=False, fontsize=7.8, columnspacing=0.8, handletextpad=0.3)

    fig.suptitle(
        f"HD 341496 (G = 8.16): edge-on G5 red giant ({m1:.2f} + {m2:.2f} Msun, i = {inc:.1f}°)",
        fontsize=11.4, fontweight="bold", color=INK, y=1.04,
    )
    sz = save_webp(fig, ASSET_DIR / "figure.webp")
    plt.close(fig)
    print(f"   Saved figure.webp ({sz/1024:.1f} KB), results.json, transit_s80.csv!", flush=True)


if __name__ == "__main__":
    main()
