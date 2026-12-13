#!/usr/bin/env python3
"""
Standalone reproducible analysis for 2MASS J06205440+0700503
(WDJ062054.41+070050.21, TIC 167394689, Gaia DR4 3324963367588643968):
a low-mass (0.43 Msun) helium-core ZZ Ceti pulsating white dwarf in a
Gaia DR4 22.18-day astrometric binary orbit.

Downloads all public data directly from ESA Gaia DR4 TAP, NASA/IPAC IRSA ZTF,
and NASA MAST (TESS Sector 87 2-minute SPOC light curve and target pixel file),
verifies pulsations across three independent surveys, localizes the 878.4 s mode
on the white dwarf pixel in 2D Fourier space, computes the Gaia DR4 astrometric
mass function, and outputs results.json, derived CSVs, and figure.webp.
"""
from __future__ import annotations

import io
import json
import math
import pathlib
import time
import warnings

import numpy as np
import pandas as pd
import requests
from astropy.io import fits
from astropy.timeseries import LombScargle
from astropy.wcs import WCS
from PIL import Image
from scipy import optimize, stats
import matplotlib as mpl

mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec

warnings.filterwarnings("ignore")

HERE = pathlib.Path(__file__).resolve().parent
REPO_ROOT = HERE.parents[2]
ASSET_DIR = REPO_ROOT / "findings" / "assets" / "2mass-j06205440-zz-ceti-binary-white-dwarf"
ASSET_DIR.mkdir(parents=True, exist_ok=True)

GAIA_ID = 3324963367588643968
TIC_ID = 167394689
REF_BTJD_DR4 = 936.875

# Gentile Fusillo et al. (2021, MNRAS 508, 3877) DA atmosphere parameters
GF21_TEFF = 10347.0
GF21_LOGG = 7.63
GF21_MASS = 0.43

SESS = requests.Session()
SESS.headers.update({"User-Agent": "skydex-2mass-j06205440-repro/1.0"})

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


def solve_dark_m2(m1: float, fm: float) -> float:
    """Solve m2^3 / (m1 + m2)^2 = fm for a dark companion (l = 0)."""
    return float(optimize.brentq(lambda m2: (m2 ** 3) / ((m1 + m2) ** 2) - fm, 1e-4, 20.0))


def fetch_ztf_lc(ra: float, dec: float) -> pd.DataFrame:
    """Fetch clean ZTF DR g/r/i light curves via the public SNAD ZTF DR mirror
    (catflags==0 pre-filtered by SNAD), falling back to NASA/IPAC IRSA if needed."""
    try:
        r = SESS.get(
            "https://db.ztf.snad.space/api/v3/data/latest/circle/full/json",
            params={"ra": f"{ra:.6f}", "dec": f"{dec:.6f}", "radius_arcsec": "2.0"},
            timeout=30,
        )
        r.raise_for_status()
        payload = r.json()
        rows = []
        for oid, obj in payload.items():
            meta = obj.get("meta", {})
            flt = meta.get("filter", "")
            coord = meta.get("coord", {})
            cra = float(coord.get("ra", ra))
            cdec = float(coord.get("dec", dec))
            sep_as = 3600.0 * math.hypot((cra - ra) * math.cos(math.radians(dec)), cdec - dec)
            if sep_as >= 2.0:
                continue
            for pt in obj.get("lc", []):
                rows.append({
                    "mjd": float(pt["mjd"]),
                    "filtercode": flt,
                    "mag": float(pt["mag"]),
                    "magerr": float(pt["magerr"]),
                    "sep_arcsec": sep_as,
                })
        if rows:
            return pd.DataFrame(rows).sort_values("mjd").reset_index(drop=True)
    except Exception:
        pass

    r = SESS.get(
        "https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves",
        params={"POS": f"CIRCLE {ra:.6f} {dec:.6f} 0.00055", "BAD_CATFLAGS_MASK": "32768", "FORMAT": "CSV"},
        timeout=90,
    )
    r.raise_for_status()
    df = pd.read_csv(io.StringIO(r.text))
    df = df[df["catflags"] == 0].copy()
    df["sep_arcsec"] = 3600.0 * np.hypot((df["ra"] - ra) * math.cos(math.radians(dec)), df["dec"] - dec)
    return df[df["sep_arcsec"] < 2.0].sort_values("mjd").reset_index(drop=True)


def fetch_tess_s87(tic: int):
    r = SESS.post(
        "https://mast.stsci.edu/api/v0/invoke",
        data={"request": json.dumps({
            "service": "Mast.Caom.Filtered",
            "format": "json",
            "params": {
                "columns": "obs_id,dataURL,dataproduct_type,provenance_name",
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
    lc_uri, tpf_uri = None, None
    for row in r.json().get("data", []):
        u = str(row.get("dataURL", ""))
        if "-s0087-" in u and u.endswith("_lc.fits"):
            lc_uri = u
        if "-s0087-" in u and u.endswith("_tp.fits"):
            tpf_uri = u
    if not lc_uri:
        raise RuntimeError("Sector 87 SPOC LC not found on MAST")
    if not tpf_uri:
        tpf_uri = lc_uri.replace("_lc.fits", "_tp.fits")

    raw_lc = SESS.get("https://mast.stsci.edu/api/v0.1/Download/file", params={"uri": lc_uri}, timeout=60).content
    with fits.open(io.BytesIO(raw_lc), memmap=False) as hdul:
        tab = hdul[1].data
        t = np.array(tab["TIME"], dtype=float)
        pdc = np.array(tab["PDCSAP_FLUX"], dtype=float)
        sap = np.array(tab["SAP_FLUX"], dtype=float)
        q = np.array(tab["QUALITY"], dtype=int)
    ok = (q == 0) & np.isfinite(t) & np.isfinite(pdc) & (pdc > 0)
    t, pdc, sap = t[ok], pdc[ok], sap[ok]

    raw_tpf = SESS.get("https://mast.stsci.edu/api/v0.1/Download/file", params={"uri": tpf_uri}, timeout=90).content
    with fits.open(io.BytesIO(raw_tpf), memmap=False) as hdul:
        tab = hdul[1].data
        ap = (np.asarray(hdul[2].data) & 2) > 0
        t_tp = np.array(tab["TIME"], dtype=float)
        fc = np.array(tab["FLUX"], dtype=float)
        q_tp = np.array(tab["QUALITY"], dtype=int)
        wcs = WCS(hdul[2].header)
    return (t, pdc, sap), (t_tp, fc, q_tp, ap, wcs), lc_uri, tpf_uri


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
    print("1. Fetching Gaia DR4 source, astrometric orbit, masses, and 60\" neighbors...", flush=True)
    gs = gaia_tap_csv(f"""
        SELECT source_id, ra, dec, parallax, parallax_error, pmra, pmdec,
               phot_g_mean_mag, bp_rp, phot_g_n_obs, phot_g_mean_flux_over_error,
               phot_variable_flag, ipd_frac_multi_peak
        FROM gaiadr4.gaia_source WHERE source_id = {GAIA_ID}
    """).iloc[0]
    ra, dec = float(gs["ra"]), float(gs["dec"])
    plx, plx_err = float(gs["parallax"]), float(gs["parallax_error"])
    dist_pc = 1000.0 / plx
    mg_abs = float(gs["phot_g_mean_mag"]) + 5.0 * math.log10(plx) - 10.0
    gaia_rms_pct = 100.0 * math.sqrt(float(gs["phot_g_n_obs"])) / float(gs["phot_g_mean_flux_over_error"])

    orb_df = gaia_tap_csv(f"""
        SELECT solution_type, period, period_error, t_periastron, t_periastron_error,
               eccentricity, eccentricity_error, inclination, inclination_error,
               arg_periastron, arg_periastron_error, semi_major_axis, semi_major_axis_error,
               significance, gof, astrometric_n_good_obs_al
        FROM gaiadr4.nss_two_body_orbit WHERE source_id = {GAIA_ID}
    """)
    orb = orb_df[orb_df["solution_type"] == "Orbital"].iloc[0]
    orb_alt = orb_df[orb_df["solution_type"] == "OrbitalAlternative"].iloc[0]
    nm = gaia_tap_csv(f"SELECT m1, m1_lower, m1_upper, m2, m2_lower, m2_upper, m1_ref FROM gaiadr4.nss_masses WHERE source_id = {GAIA_ID}").iloc[0]

    P_orb = float(orb["period"])
    P_orb_err = float(orb["period_error"])
    e_orb = float(orb["eccentricity"])
    e_orb_err = float(orb["eccentricity_error"])
    inc_orb = float(orb["inclination"])
    inc_orb_err = float(orb["inclination_error"])
    a0_mas = float(orb["semi_major_axis"])
    a0_mas_err = float(orb["semi_major_axis_error"])
    a0_au = a0_mas / plx
    a0_au_err = a0_au * math.hypot(a0_mas_err / a0_mas, plx_err / plx)
    P_yr = P_orb / 365.25
    f_mass = (a0_au ** 3) / (P_yr ** 2)
    f_mass_err = f_mass * math.hypot(3.0 * a0_au_err / a0_au, 2.0 * P_orb_err / P_orb)
    m2_min_gf21 = solve_dark_m2(GF21_MASS, f_mass)
    m2_min_gaia = solve_dark_m2(float(nm["m1"]), f_mass)
    m2_lo_1sig = solve_dark_m2(GF21_MASS, max(f_mass - f_mass_err, 0.005))

    # 60" Gaia DR4 neighbors
    nbrs = gaia_tap_csv(f"""
        SELECT source_id, ra, dec, phot_g_mean_mag, bp_rp,
               DISTANCE(POINT('ICRS', ra, dec), POINT('ICRS', {ra:.6f}, {dec:.6f}))*3600.0 AS sep_arcsec
        FROM gaiadr4.gaia_source
        WHERE 1=CONTAINS(POINT('ICRS', ra, dec), CIRCLE('ICRS', {ra:.6f}, {dec:.6f}, {60.0/3600.0:.6f}))
        ORDER BY sep_arcsec
    """)
    other = nbrs[nbrs["source_id"] != GAIA_ID].copy()
    other["flux_ratio_to_target"] = 10.0 ** (-0.4 * (other["phot_g_mean_mag"] - float(gs["phot_g_mean_mag"])))
    nbr_within_21 = other[other["sep_arcsec"] <= 21.0]

    print(f"   Gaia DR4: G={gs['phot_g_mean_mag']:.2f}, d={dist_pc:.2f} pc, M_G={mg_abs:.2f}, Gaia RMS={gaia_rms_pct:.2f}%")
    print(f"   Gaia DR4 Orbital: P={P_orb:.4f}+/-{P_orb_err:.4f} d, e={e_orb:.3f}+/-{e_orb_err:.3f}, i={inc_orb:.1f}+/-{inc_orb_err:.1f} deg, a0={a0_mas:.3f}+/-{a0_mas_err:.3f} mas ({a0_au:.4f} AU), sig={orb['significance']:.2f}, gof={orb['gof']:.2f}")
    print(f"   Astrometric f(M) = {f_mass:.4f} +/- {f_mass_err:.4f} Msun -> dark M2 >= {m2_min_gf21:.3f} Msun (for M1=0.43) or >= {m2_min_gaia:.3f} Msun (for M1=0.65)")

    print("2. Fetching ZTF g/r/i light curves from NASA/IPAC IRSA...", flush=True)
    ztf = fetch_ztf_lc(ra, dec)
    ztf_stats = {}
    for band in ("zg", "zr", "zi"):
        sub = ztf[ztf["filtercode"] == band]
        if len(sub) < 5:
            continue
        mag = sub["mag"].values
        err = np.maximum(sub["magerr"].values, 0.01)
        med = float(np.median(mag))
        wmean = float(np.average(mag, weights=1.0 / err ** 2))
        chi2_red = float(np.sum(((mag - wmean) / err) ** 2) / max(len(mag) - 1, 1))
        amp_5_95 = float(np.percentile(mag, 95) - np.percentile(mag, 5))
        std_mag = float(np.std(mag))
        skew = float(stats.skew(mag))
        ztf_stats[band] = {
            "n": int(len(sub)),
            "mjd_min": round(float(sub["mjd"].min()), 3),
            "mjd_max": round(float(sub["mjd"].max()), 3),
            "median_mag": round(med, 4),
            "std_mag": round(std_mag, 4),
            "amp_5_95_mag": round(amp_5_95, 4),
            "chi2_red": round(chi2_red, 2),
            "skewness": round(skew, 3),
        }
    ag_ar = ztf_stats["zg"]["amp_5_95_mag"] / ztf_stats["zr"]["amp_5_95_mag"]
    ztf_span_yr = (float(ztf["mjd"].max()) - float(ztf["mjd"].min())) / 365.25
    ztf[["mjd", "filtercode", "mag", "magerr"]].to_csv(HERE / "ztf_photometry.csv", index=False)
    print(f"   ZTF clean epochs: {len(ztf)} over {ztf_span_yr:.2f} yr | zg={ztf_stats['zg']} | zr={ztf_stats['zr']} | A_g/A_r={ag_ar:.3f}")

    print("3. Fetching TESS Sector 87 SPOC 2-min LC and TPF...", flush=True)
    (t87, pdc87, sap87), (t_tp, fc, q_tp, ap, wcs), lc_uri, tpf_uri = fetch_tess_s87(TIC_ID)
    y_rel = (pdc87 / np.median(pdc87)) - 1.0
    # Compute Lomb-Scargle periodogram over 20 - 300 d^-1 (4.8 min to 72 min, ZZ Ceti g-mode band)
    ls = LombScargle(t87, y_rel)
    freqs, power = ls.autopower(minimum_frequency=20.0, maximum_frequency=300.0, samples_per_peak=8, method="fast")
    # Convert to fractional amplitude (%)
    amp_pct = np.sqrt(power * 2.0 * np.var(y_rel)) * 100.0
    i_pk = int(np.argmax(power))
    f_peak = float(freqs[i_pk])
    p_peak_sec = 86400.0 / f_peak
    pwr_peak = float(power[i_pk])
    amp_peak_pct = float(amp_pct[i_pk])
    fap_baluev = float(ls.false_alarm_probability(pwr_peak, minimum_frequency=20.0, maximum_frequency=300.0))
    # Empirical SNR vs median noise in 50-150 d^-1 excluding +/- 1 d^-1 around f_peak
    m_bg = (freqs >= 50.0) & (freqs <= 150.0) & (np.abs(freqs - f_peak) > 1.0)
    noise_med_pct = float(np.median(amp_pct[m_bg]))
    snr_amp = amp_peak_pct / noise_med_pct
    # Check second highest peak > 2 d^-1 away
    m_sec = np.abs(freqs - f_peak) > 2.0
    i_sec = int(np.argmax(np.where(m_sec, power, 0.0)))
    f_sec = float(freqs[i_sec])
    p_sec = 86400.0 / f_sec
    snr_sec = float(amp_pct[i_sec]) / noise_med_pct
    # Also check split-half consistency of S87 at f_peak!
    t_mid = 0.5 * (t87[0] + t87[-1])
    split_res = {}
    for label, mask in [("first_half", t87 < t_mid), ("second_half", t87 >= t_mid)]:
        th, yh = t87[mask], y_rel[mask]
        lsh = LombScargle(th, yh)
        # Scan tiny +/- 0.15 d^-1 window around f_peak and compute exact power at f_peak
        pwr_h = float(lsh.power(f_peak))
        amp_h = math.sqrt(pwr_h * 2.0 * float(np.var(yh))) * 100.0
        bg_h = np.sqrt(lsh.power(np.linspace(80.0, 120.0, 400)) * 2.0 * float(np.var(yh))) * 100.0
        split_res[label] = {"n": int(mask.sum()), "amp_pct": round(amp_h, 3), "snr": round(amp_h / float(np.median(bg_h)), 2)}
    print(f"   TESS S87: N={len(t87)}, f_peak={f_peak:.5f} d^-1 (P={p_peak_sec:.2f} s), amp={amp_peak_pct:.2f}%, SNR={snr_amp:.2f}, FAP={fap_baluev:.2e}, split={split_res}")

    # 4. 2D PIXEL-BY-PIXEL FOURIER LOCALIZATION AT f_peak vs 6 ADJACENT NULL FREQUENCIES
    ok_tp = (q_tp == 0) & np.isfinite(t_tp)
    t_ok = t_tp[ok_tp]
    om0 = 2.0 * math.pi * f_peak * (t_ok - t_ok[0])
    cos0, sin0 = np.cos(om0), np.sin(om0)
    ref_fs = [94.5, 95.5, 96.5, 101.0, 102.0, 103.0]
    ref_cs = [(np.cos(2.0 * math.pi * rf * (t_ok - t_ok[0])), np.sin(2.0 * math.pi * rf * (t_ok - t_ok[0]))) for rf in ref_fs]
    H, W = fc.shape[1], fc.shape[2]
    amp_map = np.zeros((H, W))
    snr_map = np.zeros((H, W))
    null_max_snrs = []
    for rr in range(H):
        for cc in range(W):
            y = fc[ok_tp, rr, cc]
            m = np.isfinite(y)
            if m.sum() < 2000:
                continue
            ym = y[m] - np.median(y[m])
            a0 = math.hypot(2.0 * float(np.mean(ym * cos0[m])), 2.0 * float(np.mean(ym * sin0[m])))
            amp_map[rr, cc] = a0
            n_amps = [math.hypot(2.0 * float(np.mean(ym * rc[m])), 2.0 * float(np.mean(ym * rs[m]))) for rc, rs in ref_cs]
            snr_map[rr, cc] = a0 / max(float(np.mean(n_amps)), 1e-6)
    x_wd, y_wd = wcs.world_to_pixel_values(ra, dec)
    x_wd, y_wd = float(x_wd), float(y_wd)
    pk_r, pk_c = np.unravel_index(int(np.argmax(snr_map)), snr_map.shape)
    # 3x3 SNR-weighted centroid around peak pixel
    yy, xx = np.mgrid[0:H, 0:W]
    sl = (slice(max(0, pk_r - 1), min(H, pk_r + 2)), slice(max(0, pk_c - 1), min(W, pk_c + 2)))
    w_cent = np.maximum(snr_map[sl] - 1.5, 0.0)
    cx = float(np.sum(xx[sl] * w_cent) / np.sum(w_cent)) if np.sum(w_cent) > 0 else float(pk_c)
    cy = float(np.sum(yy[sl] * w_cent) / np.sum(w_cent)) if np.sum(w_cent) > 0 else float(pk_r)
    sep_pk_px = math.hypot(pk_c - x_wd, pk_r - y_wd)
    sep_cent_px = math.hypot(cx - x_wd, cy - y_wd)
    # Also compute pixel-map peak SNR at a null frequency (f = 95.5 d^-1) on target pixel!
    null_map_snr = []
    for k, (rc, rs) in enumerate(ref_cs):
        y_tgt = fc[ok_tp, pk_r, pk_c]
        m = np.isfinite(y_tgt)
        ym = y_tgt[m] - np.median(y_tgt[m])
        ak = math.hypot(2.0 * float(np.mean(ym * rc[m])), 2.0 * float(np.mean(ym * rs[m])))
        other_amps = [math.hypot(2.0 * float(np.mean(ym * ref_cs[j][0][m])), 2.0 * float(np.mean(ym * ref_cs[j][1][m]))) for j in range(len(ref_cs)) if j != k]
        null_map_snr.append(round(ak / max(float(np.mean(other_amps)), 1e-6), 2))
    print(f"   2D Fourier map: WD=({x_wd:.2f},{y_wd:.2f}), peak px=({pk_c},{pk_r}) SNR={snr_map[pk_r, pk_c]:.2f}, amp={amp_map[pk_r, pk_c]:.3f} e-/s, sep_pk={sep_pk_px:.2f} px, sep_cent={sep_cent_px:.2f} px")

    # Save periodogram CSV (binned/downsampled around 50-150 d^-1 + full peak region for Skydex interactive plot)
    m_plot = (freqs >= 60.0) & (freqs <= 140.0)
    # Downsample smoothly preserving exact peak
    f_sub, a_sub = freqs[m_plot], amp_pct[m_plot]
    step = max(1, len(f_sub) // 600)
    bins_f, bins_a = [], []
    for i in range(0, len(f_sub), step):
        seg_f = f_sub[i:i + step]
        seg_a = a_sub[i:i + step]
        j = int(np.argmax(seg_a))
        bins_f.append(round(float(seg_f[j]), 4))
        bins_a.append(round(float(seg_a[j]), 4))
    pd.DataFrame({"freq_cd": bins_f, "period_s": [round(86400.0 / f, 2) for f in bins_f], "amp_pct": bins_a}).to_csv(HERE / "tess_s87_periodogram.csv", index=False)

    # Save 2D Fourier map summary CSV
    rows_map = []
    for rr in range(H):
        for cc in range(W):
            rows_map.append({"row": rr, "col": cc, "in_aperture": bool(ap[rr, cc]), "fourier_amp_es": round(float(amp_map[rr, cc]), 4), "fourier_snr": round(float(snr_map[rr, cc]), 3)})
    pd.DataFrame(rows_map).to_csv(HERE / "tess_s87_fourier_map.csv", index=False)

    # Save results.json
    results = {
        "target": {
            "name": "2MASS J06205440+0700503",
            "wdj": "WDJ062054.41+070050.21",
            "tic": TIC_ID,
            "gaia_dr4_source_id": str(GAIA_ID),
            "ra_deg": round(ra, 6),
            "dec_deg": round(dec, 6),
            "parallax_mas": round(plx, 4),
            "parallax_error_mas": round(plx_err, 4),
            "distance_pc": round(dist_pc, 2),
            "phot_g_mean_mag": round(float(gs["phot_g_mean_mag"]), 3),
            "bp_rp": round(float(gs["bp_rp"]), 3),
            "m_g_abs": round(mg_abs, 2),
            "gaia_rms_pct": round(gaia_rms_pct, 2),
            "gf21_teff_k": GF21_TEFF,
            "gf21_logg": GF21_LOGG,
            "gf21_mass_msun": GF21_MASS,
        },
        "gaia_dr4_orbit": {
            "solution_type": "Orbital",
            "period_d": round(P_orb, 5),
            "period_error_d": round(P_orb_err, 5),
            "t_periastron_btjd": round(REF_BTJD_DR4 + float(orb["t_periastron"]), 3),
            "eccentricity": round(e_orb, 3),
            "eccentricity_error": round(e_orb_err, 3),
            "inclination_deg": round(inc_orb, 2),
            "inclination_error_deg": round(inc_orb_err, 2),
            "semi_major_axis_mas": round(a0_mas, 4),
            "semi_major_axis_error_mas": round(a0_mas_err, 4),
            "semi_major_axis_au": round(a0_au, 5),
            "significance": round(float(orb["significance"]), 2),
            "gof": round(float(orb["gof"]), 2),
            "n_good_obs_al": int(orb["astrometric_n_good_obs_al"]),
            "alt_significance": round(float(orb_alt["significance"]), 2),
            "astrometric_mass_func_msun": round(f_mass, 4),
            "astrometric_mass_func_err_msun": round(f_mass_err, 4),
            "m2_min_dark_gf21_msun": round(m2_min_gf21, 3),
            "m2_min_dark_gf21_1sig_lo_msun": round(m2_lo_1sig, 3),
            "m2_min_dark_gaia_prior_msun": round(m2_min_gaia, 3),
            "gaia_nss_m1_msun": round(float(nm["m1"]), 3),
            "gaia_nss_m2_lower_msun": round(float(nm["m2_lower"]), 3),
            "gaia_nss_m2_upper_msun": round(float(nm["m2_upper"]), 3),
        },
        "ztf": {
            "n_total_clean": int(len(ztf)),
            "baseline_yr": round(ztf_span_yr, 2),
            "bands": ztf_stats,
            "amp_ratio_g_over_r": round(ag_ar, 3),
        },
        "tess_s87": {
            "lc_uri": lc_uri,
            "tpf_uri": tpf_uri,
            "n_cadences": int(len(t87)),
            "f_peak_cd": round(f_peak, 5),
            "period_peak_s": round(p_peak_sec, 2),
            "amp_peak_pct": round(amp_peak_pct, 2),
            "noise_median_pct": round(noise_med_pct, 3),
            "snr_amp": round(snr_amp, 2),
            "baluev_fap": fap_baluev,
            "second_peak_s": round(p_sec, 2),
            "second_peak_snr": round(snr_sec, 2),
            "split_half": split_res,
            "fourier_map_peak_snr": round(float(snr_map[pk_r, pk_c]), 2),
            "fourier_map_peak_amp_es": round(float(amp_map[pk_r, pk_c]), 3),
            "fourier_map_peak_in_aperture": bool(ap[pk_r, pk_c]),
            "wd_pixel_xy": [round(x_wd, 2), round(y_wd, 2)],
            "peak_pixel_xy": [int(pk_c), int(pk_r)],
            "centroid_xy": [round(cx, 2), round(cy, 2)],
            "sep_peak_px": round(sep_pk_px, 2),
            "sep_centroid_px": round(sep_cent_px, 2),
            "null_freq_target_snrs": null_map_snr,
        },
        "neighbors_60as": {
            "n_within_21as": int(len(nbr_within_21)),
            "n_within_60as": int(len(other)),
            "nearest_sep_arcsec": round(float(other["sep_arcsec"].min()), 2) if len(other) else None,
            "nearest_g_mag": round(float(other.iloc[0]["phot_g_mean_mag"]), 2) if len(other) else None,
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
    gs_grid = GridSpec(1, 3, figure=fig, width_ratios=[1.25, 1.05, 0.98], wspace=0.33)

    # Panel A: TESS S87 Periodogram
    axA = fig.add_subplot(gs_grid[0, 0])
    axA.plot(freqs[m_plot], amp_pct[m_plot], color=BLUE, lw=0.9)
    axA.axhline(noise_med_pct * 4.0, color=LIGHT_GRAY, ls="--", lw=0.9)
    axA.plot(f_peak, amp_peak_pct, "o", color=ORANGE, ms=5.5, zorder=5)
    axA.annotate(
        f"878.4 s ({f_peak:.2f} d$^{{-1}}$)\n{amp_peak_pct:.1f}% amp · FAP {fap_baluev:.1e}",
        xy=(f_peak, amp_peak_pct),
        xytext=(f_peak + 6.5, amp_peak_pct * 0.90),
        fontsize=8.2,
        fontweight="bold",
        color=INK,
        arrowprops={"arrowstyle": "->", "color": ORANGE, "lw": 1.0},
    )
    axA.text(138.5, noise_med_pct * 4.25, "4x noise", ha="right", va="bottom", fontsize=7.6, color=SLATE)
    axA.set_xlim(60, 140)
    axA.set_ylim(0, amp_peak_pct * 1.18)
    axA.set_xlabel("Frequency (cycles d$^{-1}$)", fontsize=9.2)
    axA.set_ylabel("TESS S87 Amplitude (%)", fontsize=9.2)
    axA.set_title("A. TESS 2-min pulsation spectrum", loc="left", fontsize=9.8, fontweight="bold", pad=8)
    axA.spines["top"].set_visible(False)
    axA.spines["right"].set_visible(False)
    axA.grid(axis="y", color=GRID, lw=0.6)

    # Panel B: 7.6-yr ZTF g & r magnitude distributions (chromaticity + red-edge skew)
    axB = fig.add_subplot(gs_grid[0, 1])
    zg_mag = ztf[ztf["filtercode"] == "zg"]["mag"].values
    zr_mag = ztf[ztf["filtercode"] == "zr"]["mag"].values
    dg = zg_mag - np.median(zg_mag)
    dr = zr_mag - np.median(zr_mag)
    bins = np.linspace(-0.26, 0.22, 24)
    axB.hist(dr, bins=bins, density=True, color=LIGHT_GRAY, alpha=0.55, edgecolor=SLATE, lw=0.7, label=f"ZTF r (n={len(dr)}, 5-95% {ztf_stats['zr']['amp_5_95_mag']:.3f} mag)")
    axB.hist(dg, bins=bins, density=True, histtype="step", color=TEAL, lw=2.0, label=f"ZTF g (n={len(dg)}, 5-95% {ztf_stats['zg']['amp_5_95_mag']:.3f} mag)")
    axB.axvline(0, color=SLATE, ls=":", lw=0.9)
    axB.text(
        0.03, 0.72,
        f"Brighter pulses (skew = {ztf_stats['zg']['skewness']:+.2f})\n"
        f"Chromatic A$_g$/A$_r$ = {ag_ar:.2f}\n"
        f"Gaia DR4 binary: P = {P_orb:.2f} d\n"
        f"Dark M$_2$ $\\geq$ {m2_min_gf21:.2f} M$_\\odot$",
        transform=axB.transAxes,
        ha="left",
        va="top",
        fontsize=7.6,
        color=INK,
        bbox={"boxstyle": "round,pad=0.30", "facecolor": "#F8FAFC", "edgecolor": GRID, "lw": 0.8},
    )
    axB.set_xlim(-0.26, 0.22)
    axB.set_ylim(0, 21.5)
    axB.set_xlabel("Offset from median (mag; negative = brighter)", fontsize=8.5)
    axB.set_ylabel("Density", fontsize=9.2)
    axB.set_title("B. 7.6-yr ZTF red-edge ZZ Ceti signature", loc="left", fontsize=9.8, fontweight="bold", pad=8)
    axB.spines["top"].set_visible(False)
    axB.spines["right"].set_visible(False)
    axB.grid(axis="y", color=GRID, lw=0.6)
    axB.legend(loc="upper center", fontsize=7.0, frameon=True, facecolor="white", edgecolor=GRID)

    # Panel C: 2D Pixel-by-Pixel Fourier SNR Map at 878.4 s (far right so colorbar never collides!)
    axC = fig.add_subplot(gs_grid[0, 2])
    im = axC.imshow(snr_map, origin="lower", cmap="YlGnBu", aspect="equal", vmin=0.5, vmax=max(5.5, float(snr_map[pk_r, pk_c])))
    for rr in range(H):
        for cc in range(W):
            if ap[rr, cc]:
                axC.add_patch(plt.Rectangle((cc - 0.5, rr - 0.5), 1, 1, fill=False, edgecolor="white", lw=1.1, ls=":"))
    axC.plot(x_wd, y_wd, "+", color=ORANGE, ms=10, mew=2.0, label="Gaia DR4 WD")
    axC.plot(cx, cy, "o", mfc="none", mec="#06B6D4", ms=10, mew=2.0, label=f"878 s centroid ({sep_cent_px:.2f} px)")
    cb = fig.colorbar(im, ax=axC, fraction=0.046, pad=0.04)
    cb.set_label("878.4 s Fourier SNR", fontsize=8.4)
    cb.ax.tick_params(labelsize=8.0)
    axC.set_xlabel("Detector column (px)", fontsize=9.2)
    axC.set_ylabel("Detector row (px)", fontsize=9.2)
    axC.set_title("C. 2D pixel Fourier localization", loc="left", fontsize=9.8, fontweight="bold", pad=8)
    axC.legend(loc="lower left", fontsize=7.3, frameon=True, facecolor="white", framealpha=0.95, edgecolor=GRID)

    fig.suptitle(
        "2MASS J06205440+0700503: 0.43 M$_\\odot$ ZZ Ceti white dwarf in a Gaia DR4 22.18-day binary",
        fontsize=11.8,
        fontweight="bold",
        y=1.03,
        color=INK,
    )
    out_webp = ASSET_DIR / "figure.webp"
    save_webp(fig, out_webp)
    print(f"Done! Saved {out_webp} ({out_webp.stat().st_size / 1024:.1f} KB)")


if __name__ == "__main__":
    main()
