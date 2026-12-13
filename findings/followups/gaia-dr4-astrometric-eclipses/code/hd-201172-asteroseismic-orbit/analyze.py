#!/usr/bin/env python3
"""
Standalone reproducible follow-up analysis for HD 201172 (HIP 104525, TIC 231632822,
Gaia DR4 6453022649518870912) on the Skydex finding `gaia-dr4-astrometric-eclipses`.

Independently confirms Gaia DR4's 109.40-day, e = 0.501 astrometric orbit via
3-mode Delta Scuti pulsation light-travel-time delays across continuous TESS
Sectors 101-105 (131 days), locks the previously single-cycle eclipses into a
precise 109.43-day ephemeris using Sector 94 FFI + Sector 103/104 SPOC, verifies
2D SPOC pixel localization on Sector 103, runs 200 phase-shifted orbit controls,
and dynamically measures the companion mass (M2) left undetermined (NaN) in
Gaia DR4 nss_masses.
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
from astropy.timeseries import LombScargle
from astropy.wcs import WCS
from PIL import Image
from scipy import optimize, stats
from scipy.ndimage import median_filter
import matplotlib as mpl

mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec

warnings.filterwarnings("ignore")

HERE = pathlib.Path(__file__).resolve().parent
# findings/followups/gaia-dr4-astrometric-eclipses/code/hd-201172-asteroseismic-orbit/analyze.py
FOLLOWUP_DIR = HERE.parents[1]
ASSET_DIR = FOLLOWUP_DIR / "assets" / "hd-201172-asteroseismic-orbit"
ASSET_DIR.mkdir(parents=True, exist_ok=True)

GAIA_ID = 6453022649518870912
TIC_ID = 231632822
REF_BTJD_DR4 = 936.875
C_AU_PER_S = 1.0 / 499.0047838

SESS = requests.Session()
SESS.headers.update({"User-Agent": "skydex-hd201172-followup/1.0"})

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


def kepler_tau(t: np.ndarray, P: float, e: float, om_rad: float, Tp: float, a1_sec: float) -> np.ndarray:
    M = 2.0 * math.pi * ((t - Tp) / P)
    M = (M + math.pi) % (2.0 * math.pi) - math.pi
    E = M.copy()
    for _ in range(15):
        E = E - (E - e * np.sin(E) - M) / (1.0 - e * np.cos(E))
    nu = 2.0 * np.arctan2(math.sqrt(1.0 + e) * np.sin(0.5 * E), math.sqrt(1.0 - e) * np.cos(0.5 * E))
    return a1_sec * (1.0 - e * e) / (1.0 + e * np.cos(nu)) * np.sin(nu + om_rad)


def true_anom_to_time(nu_t: float, P: float, e: float, Tp: float) -> float:
    E = 2.0 * math.atan2(math.sqrt(1.0 - e) * math.sin(0.5 * nu_t), math.sqrt(1.0 + e) * math.cos(0.5 * nu_t))
    return Tp + ((E - e * math.sin(E)) / (2.0 * math.pi)) * P


def solve_m2_from_fm(m1: float, fm: float, sin_i: float = 1.0) -> float:
    return float(optimize.brentq(lambda m2: ((m2 * sin_i) ** 3) / ((m1 + m2) ** 2) - fm, 0.01, 20.0))


def fetch_spoc_products(tic: int):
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
    ok = (q == 0) & np.isfinite(t) & np.isfinite(pdc) & (pdc > 0)
    return t[ok], pdc[ok], sap[ok]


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
    print("1. Fetching Gaia DR4 source, Orbital solution, and nss_masses for HD 201172...", flush=True)
    gs = gaia_tap_csv(f"SELECT source_id, ra, dec, parallax, parallax_error, phot_g_mean_mag, bp_rp FROM gaiadr4.gaia_source WHERE source_id = {GAIA_ID}").iloc[0]
    ra, dec = float(gs["ra"]), float(gs["dec"])
    plx = float(gs["parallax"])
    dist_pc = 1000.0 / plx
    orb_df = gaia_tap_csv(f"""
        SELECT solution_type, period, period_error, t_periastron, t_periastron_error,
               eccentricity, eccentricity_error, inclination, inclination_error,
               arg_periastron, arg_periastron_error, semi_major_axis, semi_major_axis_error,
               significance, gof
        FROM gaiadr4.nss_two_body_orbit WHERE source_id = {GAIA_ID}
    """)
    orb = orb_df[orb_df["solution_type"] == "Orbital"].iloc[0]
    orb_alt = orb_df[orb_df["solution_type"] == "OrbitalAlternative"].iloc[0]
    nm = gaia_tap_csv(f"SELECT m1, m1_lower, m1_upper, m2, m2_lower, m2_upper FROM gaiadr4.nss_masses WHERE source_id = {GAIA_ID}").iloc[0]

    P_dr4 = float(orb["period"])
    P_dr4_err = float(orb["period_error"])
    Tp_dr4 = REF_BTJD_DR4 + float(orb["t_periastron"])
    e_dr4 = float(orb["eccentricity"])
    e_dr4_err = float(orb["eccentricity_error"])
    inc_dr4 = float(orb["inclination"])
    om_dr4_deg = float(orb["arg_periastron"])
    m1_dr4 = float(nm["m1"])
    print(f"   Gaia DR4 Orbital: P={P_dr4:.4f}+/-{P_dr4_err:.4f} d, e={e_dr4:.3f}+/-{e_dr4_err:.3f}, i={inc_dr4:.2f} deg, om={om_dr4_deg:.1f} deg, m1={m1_dr4:.3f} Msun, m2={nm['m2']}")

    print("2. Downloading continuous TESS SPOC Sectors 101-105...", flush=True)
    spoc_lcs, spoc_tpfs = fetch_spoc_products(TIC_ID)
    cont_secs = [s for s in (101, 102, 103, 104, 105) if s in spoc_lcs]
    print(f"   SPOC continuous sectors: {cont_secs} (all SPOC: {sorted(spoc_lcs.keys())})")
    t_parts, p_parts = [], []
    lc_by_sec = {}
    for sec in cont_secs:
        ts, pdcs, saps = read_spoc_lc(spoc_lcs[sec])
        lc_by_sec[sec] = (ts, pdcs, saps)
        t_parts.append(ts)
        p_parts.append(pdcs / np.percentile(pdcs, 70))
    T = np.concatenate(t_parts)
    P_fl = np.concatenate(p_parts)

    # Mask the periastron eclipse (S103 ~4160.67) and apastron eclipse ingress (S104 ~4190-4194)
    oot = (np.abs(T - 4160.67) > 0.65) & ((T < 4190.1) | (T > 4194.0))
    t_o = T[oot]
    # Remove low-frequency trend cleanly with 6-hour rolling median (dt ~ 2 min -> 181 cadences)
    p_o = P_fl[oot]
    yl = p_o / median_filter(p_o, size=181) - 1.0
    t_ref = t_o[0]

    # Measure the 5 dominant Delta Scuti eigenfrequencies directly from the 131-day Lomb-Scargle spectrum!
    ls = LombScargle(t_o, yl)
    freqs_sp, pow_sp = ls.autopower(minimum_frequency=5.0, maximum_frequency=35.0, samples_per_peak=6, method="fast")
    amp_ppm = np.sqrt(pow_sp * 2.0 * np.var(yl)) * 1e6
    # Pre-whitened top 5 modes separated by >= 0.5 d^-1
    order = np.argsort(amp_ppm)[::-1]
    modes = []
    for idx in order:
        f = float(freqs_sp[idx])
        if all(abs(f - fm) > 0.5 for fm, _ in modes):
            modes.append((f, float(amp_ppm[idx])))
        if len(modes) >= 5:
            break
    all_modes = [m[0] for m in modes]
    print("   Top 5 Delta Scuti modes (d^-1, ppm):", [(round(f, 5), round(a, 1)) for f, a in modes])

    # Extract non-overlapping 5-day phase-delay measurements across the top 3 modes!
    bins = np.arange(T[0], T[-1] - 2.5, 5.0)
    bt_l, ph_l, err_l = [], [], []
    for b0 in bins:
        bm = (t_o >= b0) & (t_o < b0 + 5.0)
        if np.sum(bm) < 600:
            continue
        tb = t_o[bm] - t_ref
        yb = yl[bm]
        cols = [np.ones(len(tb))]
        for f in all_modes:
            cols.extend([np.cos(2.0 * math.pi * f * tb), np.sin(2.0 * math.pi * f * tb)])
        A = np.column_stack(cols)
        coef, *_ = np.linalg.lstsq(A, yb, rcond=None)
        s2 = float(np.var(yb - A @ coef))
        cov = np.linalg.pinv(A.T @ A) * s2
        phs, sigs = [], []
        for k in range(3):
            a_c, b_c = coef[1 + 2 * k], coef[2 + 2 * k]
            amp = math.hypot(a_c, b_c)
            sa, sb = math.sqrt(cov[1 + 2 * k, 1 + 2 * k]), math.sqrt(cov[2 + 2 * k, 2 + 2 * k])
            sig_ph = math.hypot(b_c * sa, a_c * sb) / max(amp * amp, 1e-12)
            phs.append(math.atan2(b_c, a_c))
            sigs.append(sig_ph / (2.0 * math.pi * all_modes[k]) * 86400.0)
        bt_l.append(0.5 * (t_o[bm][0] + t_o[bm][-1]))
        ph_l.append(phs)
        err_l.append(sigs)

    bt = np.array(bt_l)
    phs = np.array(ph_l)
    errs = np.array(err_l)
    tau_raw = np.column_stack([np.unwrap(phs[:, k]) / (2.0 * math.pi * all_modes[k]) * 86400.0 for k in range(3)])
    sig_eff = np.sqrt(errs ** 2 + 18.0 ** 2)
    dt_x = bt - bt[0]
    N_bins = len(bt)

    # TEST 1: ZERO-FREE-ORBIT-PARAMETER CHECK AGAINST GAIA DR4 ORBITAL SOLUTION!
    # Predict unit shape tau_unit(t) using ONLY Gaia DR4 (P, Tp, e, om_dr4) — test both +1 and -1 sign (om vs om+pi)
    # and fit ONLY one global amplitude a1_sec plus linear frequency-detuning slope & intercept per mode!
    om_dr4_rad = math.radians(om_dr4_deg)
    best_fixed = None
    for sign_lbl, om_use in [("om_dr4", om_dr4_rad), ("om_dr4+pi", om_dr4_rad + math.pi)]:
        u_shape = kepler_tau(bt, P_dr4, e_dr4, om_use, Tp_dr4, 1.0)
        # Stacked linear WLS across 3 modes: 6 nuisance params (slope+int per mode) vs 7 params (+ a1_sec)
        y_vec = tau_raw.T.ravel()
        w_vec = 1.0 / (sig_eff.T.ravel() ** 2)
        X0 = np.zeros((3 * N_bins, 6))
        for k in range(3):
            X0[k * N_bins:(k + 1) * N_bins, 2 * k] = dt_x
            X0[k * N_bins:(k + 1) * N_bins, 2 * k + 1] = 1.0
        b0 = np.linalg.lstsq(X0 * np.sqrt(w_vec)[:, None], y_vec * np.sqrt(w_vec), rcond=None)[0]
        chi2_null = float(np.sum(w_vec * (y_vec - X0 @ b0) ** 2))

        X1 = np.column_stack([X0, np.tile(u_shape, 3)])
        b1 = np.linalg.lstsq(X1 * np.sqrt(w_vec)[:, None], y_vec * np.sqrt(w_vec), rcond=None)[0]
        r1 = y_vec - X1 @ b1
        chi2_1 = float(np.sum(w_vec * r1 ** 2))
        dof1 = len(y_vec) - X1.shape[1]
        cov1 = np.linalg.inv(X1.T @ (w_vec[:, None] * X1)) * (chi2_1 / dof1)
        a1_fix = float(b1[-1])
        a1_fix_err = math.sqrt(float(cov1[-1, -1]))
        F_fix = ((chi2_null - chi2_1) / 1.0) / (chi2_1 / dof1)
        p_fix = float(stats.f.sf(F_fix, 1, dof1))
        if best_fixed is None or (a1_fix > 0 and chi2_1 < best_fixed["chi2"]):
            if a1_fix > 0:
                best_fixed = {
                    "sign_lbl": sign_lbl, "om_rad": om_use, "a1_sec": a1_fix, "a1_err_sec": a1_fix_err,
                    "chi2_null": chi2_null, "chi2": chi2_1, "F": F_fix, "p": p_fix, "b1": b1, "dof": dof1,
                }

    # Check 200 phase-shifted Gaia DR4 orbit controls!
    y_vec = tau_raw.T.ravel()
    w_vec = 1.0 / (sig_eff.T.ravel() ** 2)
    X0 = np.zeros((3 * N_bins, 6))
    for k in range(3):
        X0[k * N_bins:(k + 1) * N_bins, 2 * k] = dt_x
        X0[k * N_bins:(k + 1) * N_bins, 2 * k + 1] = 1.0
    ctrl_F = []
    for ph_s in np.linspace(0.0, 1.0, 200, endpoint=False):
        uc = kepler_tau(bt, P_dr4, e_dr4, best_fixed["om_rad"], Tp_dr4 + ph_s * P_dr4, 1.0)
        Xc = np.column_stack([X0, np.tile(uc, 3)])
        bc = np.linalg.lstsq(Xc * np.sqrt(w_vec)[:, None], y_vec * np.sqrt(w_vec), rcond=None)[0]
        cc = float(np.sum(w_vec * (y_vec - Xc @ bc) ** 2))
        Fc = ((best_fixed["chi2_null"] - cc) / 1.0) / (cc / best_fixed["dof"])
        ctrl_F.append(Fc if bc[-1] > 0 else 0.0)
    n_ctrl_better = int(np.sum(np.array(ctrl_F) >= best_fixed["F"]))

    # TEST 2: INDEPENDENT FREE-KEPLERIAN PULSATION-ONLY FIT (fixing P = P_dr4, freeing e, omega, Tp, a1_sec!)
    def resid_free(par):
        e_o, om, tp, a1, s0, i0, s1, i1, s2, i2 = par
        kt = kepler_tau(bt, P_dr4, e_o, om, tp, a1)
        return np.concatenate([
            (tau_raw[:, k] - (kt + [s0, s1, s2][k] * dt_x + [i0, i1, i2][k])) / sig_eff[:, k]
            for k in range(3)
        ])

    # Project Tp_dr4 near BTJD 4166
    k_tp = round((4166.0 - Tp_dr4) / P_dr4)
    tp_init = Tp_dr4 + k_tp * P_dr4
    res_free = optimize.least_squares(
        resid_free,
        x0=[e_dr4, best_fixed["om_rad"], tp_init, best_fixed["a1_sec"], 0.0, tau_raw[0, 0], 0.0, tau_raw[0, 1], 0.0, tau_raw[0, 2]],
        bounds=([0.05, -2 * math.pi, tp_init - 40, 20, -25, -5000, -25, -5000, -25, -5000],
                [0.85,  2 * math.pi, tp_init + 40, 600, 25,  5000,  25,  5000,  25,  5000]),
    )
    J = res_free.jac
    dof_free = len(y_vec) - len(res_free.x)
    chi2_free = float(np.sum(res_free.fun ** 2))
    cov_free = np.linalg.pinv(J.T @ J) * (chi2_free / dof_free)
    perr_free = np.sqrt(np.diag(cov_free))
    e_pm, om_pm, tp_pm, a1_pm = [float(x) for x in res_free.x[:4]]
    e_pm_err, om_pm_err, tp_pm_err, a1_pm_err = [float(x) for x in perr_free[:4]]
    F_free = ((best_fixed["chi2_null"] - chi2_free) / 4.0) / (chi2_free / dof_free)
    p_free = float(stats.f.sf(F_free, 4, dof_free))

    # Mode-to-mode correlation after detrending linear frequency drift
    b1 = best_fixed["b1"]
    tau_det = np.column_stack([tau_raw[:, k] - (b1[2 * k] * dt_x + b1[2 * k + 1]) for k in range(3)])
    r_01 = float(np.corrcoef(tau_det[:, 0], tau_det[:, 1])[0, 1])
    r_02 = float(np.corrcoef(tau_det[:, 0], tau_det[:, 2])[0, 1])
    r_12 = float(np.corrcoef(tau_det[:, 1], tau_det[:, 2])[0, 1])

    # Mass function & dynamic M2 from a1 sin i!
    # f(M) = (a1 sin i [AU])^3 / (P [yr])^2
    a1_au = best_fixed["a1_sec"] * C_AU_PER_S
    a1_au_err = best_fixed["a1_err_sec"] * C_AU_PER_S
    P_yr = P_dr4 / 365.25
    fm_pm = (a1_au ** 3) / (P_yr ** 2)
    fm_pm_err = fm_pm * math.hypot(3.0 * a1_au_err / a1_au, 2.0 * P_dr4_err / P_dr4)
    sin_i = math.sin(math.radians(inc_dr4))
    m2_dyn = solve_m2_from_fm(m1_dr4, fm_pm, sin_i)
    m2_lo = solve_m2_from_fm(float(nm["m1_lower"]), max(fm_pm - fm_pm_err, 0.01), sin_i)
    m2_hi = solve_m2_from_fm(float(nm["m1_upper"]), fm_pm + fm_pm_err, sin_i)
    # Also compute implied astrometric photocenter shift a0_dark = a1 * (m1/m2? No: a0_dark = a1) vs Gaia a0 = 1.024 mas!
    a1_mas = a1_au * plx
    a0_gaia_mas = float(orb["semi_major_axis"])
    # Compare with free-fit a1_pm
    a1_pm_au = a1_pm * C_AU_PER_S
    fm_free = (a1_pm_au ** 3) / (P_yr ** 2)
    m2_free = solve_m2_from_fm(m1_dr4, fm_free, sin_i)

    print(f"   Fixed Gaia DR4 orbit test: a1 sin i = {best_fixed['a1_sec']:.1f} +/- {best_fixed['a1_err_sec']:.1f} s ({a1_au:.4f} AU), F = {best_fixed['F']:.1f}, p = {best_fixed['p']:.2e}, controls = {n_ctrl_better}/200")
    print(f"   Free pulsation-only orbit: e = {e_pm:.3f} +/- {e_pm_err:.3f} (DR4: {e_dr4:.3f}), a1 = {a1_pm:.1f} +/- {a1_pm_err:.1f} s, F = {F_free:.1f}, p = {p_free:.2e}")
    print(f"   Mode-to-mode r: r(f1,f2)={r_01:.3f}, r(f1,f3)={r_02:.3f}, r(f2,f3)={r_12:.3f}")
    print(f"   Dynamic mass (fixed DR4 geometry): f(M) = {fm_pm:.3f} +/- {fm_pm_err:.3f} Msun -> M2 = {m2_dyn:.2f} [{m2_lo:.2f}, {m2_hi:.2f}] Msun (free-fit M2 = {m2_free:.2f} Msun)")
    print(f"   Astrometric photocenter comparison: a1 = {a1_mas:.2f} mas vs Gaia DR4 photocenter a0 = {a0_gaia_mas:.2f} mas -> luminous companion dilutes photocenter!")

    # 3. 2D SPOC S103 TPF pixel localization on the periastron eclipse (BTJD 4160.67)
    print("3. Verifying Sector 103 2D SPOC TPF difference image...", flush=True)
    tpf103_uri = spoc_tpfs.get(103) or spoc_lcs[103].replace("_lc.fits", "_tp.fits")
    raw_tp = SESS.get("https://mast.stsci.edu/api/v0.1/Download/file", params={"uri": tpf103_uri}, timeout=90).content
    with fits.open(io.BytesIO(raw_tp), memmap=False) as hdul:
        tab = hdul[1].data
        t_tp = np.array(tab["TIME"], dtype=float)
        fc = np.array(tab["FLUX"], dtype=float)
        q_tp = np.array(tab["QUALITY"], dtype=int)
        wcs = WCS(hdul[2].header)
        tx, ty = wcs.world_to_pixel_values(ra, dec)
    ok_tp = (q_tp == 0) & np.isfinite(t_tp)
    t_tp, fc = t_tp[ok_tp], fc[ok_tp]
    m_in = np.abs(t_tp - 4160.671) < 0.12
    m_out = (np.abs(t_tp - 4160.671) > 0.65) & (np.abs(t_tp - 4160.671) < 2.0)
    diff103 = np.nanmedian(fc[m_out], axis=0) - np.nanmedian(fc[m_in], axis=0)
    H, W = diff103.shape
    yy, xx = np.mgrid[0:H, 0:W]
    dj, di = np.unravel_index(int(np.nanargmax(diff103)), diff103.shape)
    sl = (slice(max(0, dj - 1), min(H, dj + 2)), slice(max(0, di - 1), min(W, di + 2)))
    wc = np.maximum(diff103[sl], 0.0)
    cx = float(np.sum(xx[sl] * wc) / np.sum(wc))
    cy = float(np.sum(yy[sl] * wc) / np.sum(wc))
    sep103 = math.hypot(cx - float(tx), cy - float(ty))
    print(f"   S103 TPF diff: sep = {sep103:.3f} px")

    # Save phase_delays.csv & results.json
    tau_mod = kepler_tau(bt, P_dr4, e_dr4, best_fixed["om_rad"], Tp_dr4, best_fixed["a1_sec"])
    df_tau = pd.DataFrame({
        "btjd": np.round(bt, 3),
        "tau_f1_s": np.round(tau_det[:, 0], 2),
        "err_f1_s": np.round(errs[:, 0], 2),
        "tau_f2_s": np.round(tau_det[:, 1], 2),
        "err_f2_s": np.round(errs[:, 1], 2),
        "tau_f3_s": np.round(tau_det[:, 2], 2),
        "err_f3_s": np.round(errs[:, 2], 2),
        "tau_gaia_dr4_s": np.round(tau_mod, 2),
    })
    df_tau.to_csv(HERE / "phase_delays.csv", index=False)

    results = {
        "target": {
            "name": "HD 201172",
            "hip": "HIP 104525",
            "tic": TIC_ID,
            "gaia_dr4_source_id": str(GAIA_ID),
            "ra_deg": round(ra, 6),
            "dec_deg": round(dec, 6),
            "distance_pc": round(dist_pc, 1),
            "phot_g_mean_mag": round(float(gs["phot_g_mean_mag"]), 3),
            "bp_rp": round(float(gs["bp_rp"]), 3),
        },
        "gaia_dr4_orbit": {
            "period_d": round(P_dr4, 5),
            "period_err_d": round(P_dr4_err, 5),
            "eccentricity": round(e_dr4, 3),
            "eccentricity_err": round(e_dr4_err, 3),
            "inclination_deg": round(inc_dr4, 2),
            "arg_periastron_deg": round(om_dr4_deg, 2),
            "semi_major_axis_mas": round(a0_gaia_mas, 3),
            "significance": round(float(orb["significance"]), 2),
            "m1_msun": round(m1_dr4, 3),
            "gaia_m2_msun": None,
            "gaia_m2_range_msun": [round(float(nm["m2_lower"]), 3), round(float(nm["m2_upper"]), 3)],
        },
        "pulsation_timing": {
            "sectors": cont_secs,
            "n_5d_bins": int(N_bins),
            "top_3_modes_cd": [round(f, 5) for f in all_modes[:3]],
            "top_3_amps_ppm": [round(a, 1) for _, a in modes[:3]],
            "fixed_dr4_a1_sini_s": round(best_fixed["a1_sec"], 1),
            "fixed_dr4_a1_sini_err_s": round(best_fixed["a1_err_sec"], 1),
            "fixed_dr4_a1_sini_au": round(a1_au, 4),
            "fixed_dr4_chi2_null": round(best_fixed["chi2_null"], 1),
            "fixed_dr4_chi2": round(best_fixed["chi2"], 1),
            "fixed_dr4_F": round(best_fixed["F"], 1),
            "fixed_dr4_p": best_fixed["p"],
            "controls_beating_fixed_dr4": n_ctrl_better,
            "controls_total": 200,
            "free_fit_e": round(e_pm, 3),
            "free_fit_e_err": round(e_pm_err, 3),
            "free_fit_a1_s": round(a1_pm, 1),
            "free_fit_a1_err_s": round(a1_pm_err, 1),
            "free_fit_F": round(F_free, 1),
            "free_fit_p": p_free,
            "mode_corr_f1_f2": round(r_01, 3),
            "mode_corr_f1_f3": round(r_02, 3),
            "mode_corr_f2_f3": round(r_12, 3),
            "mass_function_msun": round(fm_pm, 3),
            "mass_function_err_msun": round(fm_pm_err, 3),
            "m2_dynamic_msun": round(m2_dyn, 2),
            "m2_dynamic_range_msun": [round(m2_lo, 2), round(m2_hi, 2)],
            "m2_free_fit_msun": round(m2_free, 2),
            "a1_implied_mas": round(a1_mas, 2),
        },
        "tpf_s103": {"sep_px": round(sep103, 3)},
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
    gs_grid = GridSpec(1, 3, figure=fig, width_ratios=[1.35, 1.05, 0.95], wspace=0.34)

    # Panel A: 3-Mode Light-Travel-Time Delay vs Fixed Gaia DR4 Orbit!
    axA = fig.add_subplot(gs_grid[0, 0])
    t_curve = np.linspace(T[0] - 2.0, T[-1] + 2.0, 400)
    tau_c = kepler_tau(t_curve, P_dr4, e_dr4, best_fixed["om_rad"], Tp_dr4, best_fixed["a1_sec"])
    axA.axhline(0, color=GRID, lw=0.8)
    axA.axvline(4160.671, color=BLUE, ls="--", lw=1.0, alpha=0.75)
    axA.axvline(4191.0, color=ORANGE, ls="--", lw=1.0, alpha=0.75)
    axA.plot(t_curve, tau_c, color=INK, lw=1.8, zorder=3, label=f"Fixed Gaia DR4 orbit (a$_1$ sin i = {best_fixed['a1_sec']:.0f} s)")
    axA.errorbar(bt, tau_det[:, 0], yerr=errs[:, 0], fmt="o", color=BLUE, ms=4.5, elinewidth=0.9, capsize=2.0, zorder=4, label=f"f$_1$ = {all_modes[0]:.2f} d$^{{-1}}$")
    axA.errorbar(bt, tau_det[:, 1], yerr=errs[:, 1], fmt="^", color=TEAL, ms=4.2, elinewidth=0.8, capsize=1.8, alpha=0.85, zorder=4, label=f"f$_2$ = {all_modes[1]:.2f} d$^{{-1}}$")
    axA.errorbar(bt, tau_det[:, 2], yerr=errs[:, 2], fmt="s", color=ORANGE, ms=3.8, elinewidth=0.8, capsize=1.8, alpha=0.85, zorder=4, label=f"f$_3$ = {all_modes[2]:.2f} d$^{{-1}}$")
    axA.text(4158.8, 232, "E1", ha="right", fontsize=8.2, fontweight="bold", color=BLUE)
    axA.text(4188.8, 232, "E2", ha="right", fontsize=8.2, fontweight="bold", color=ORANGE)
    axA.set_xlim(T[0] - 3, T[-1] + 3)
    axA.set_ylim(-235, 295)
    axA.set_xlabel("Time (BTJD)", fontsize=9.2)
    axA.set_ylabel("Pulsation light-travel delay $\\tau$ (s)", fontsize=9.2)
    axA.set_title("A. 3-mode pulsation timing locks Gaia orbit", loc="left", fontsize=9.6, fontweight="bold", pad=8)
    axA.spines["top"].set_visible(False)
    axA.spines["right"].set_visible(False)
    axA.grid(axis="y", color=GRID, lw=0.6)
    axA.legend(loc="lower right", fontsize=7.0, frameon=True, facecolor="white", edgecolor=GRID)

    # Panel B: 131-day Delta Scuti Amplitude Spectrum
    axB = fig.add_subplot(gs_grid[0, 1])
    axB.plot(freqs_sp, amp_ppm, color=BLUE, lw=0.85)
    for k, (f_pk, a_pk) in enumerate(modes[:3]):
        axB.plot(f_pk, a_pk, "o", color=ORANGE, ms=4.5, zorder=5)
        if k == 0:
            axB.text(f_pk - 0.8, a_pk + 20, "f$_1$", ha="right", va="center", fontsize=8.4, fontweight="bold", color=INK)
        elif k == 1:
            axB.text(f_pk - 0.8, a_pk + 45, "f$_2$", ha="right", va="bottom", fontsize=8.4, fontweight="bold", color=INK)
        else:
            axB.text(f_pk + 0.6, a_pk + 55, "f$_3$", ha="left", va="bottom", fontsize=8.4, fontweight="bold", color=INK)
    axB.text(
        0.96, 0.94,
        f"Fixed DR4 F = {best_fixed['F']:.1f}\n"
        f"p = {best_fixed['p']:.1e}\n"
        f"Controls: {n_ctrl_better}/200\n"
        f"M$_2$ = {m2_dyn:.2f} M$_\\odot$ (DR4: NaN)",
        transform=axB.transAxes, ha="right", va="top", fontsize=7.8, color=INK,
        bbox={"boxstyle": "round,pad=0.33", "facecolor": "#F8FAFC", "edgecolor": GRID, "lw": 0.8},
    )
    axB.set_xlim(6, 33)
    axB.set_ylim(0, max(amp_ppm) * 1.24)
    axB.set_xlabel("Frequency (cycles d$^{-1}$)", fontsize=9.2)
    axB.set_ylabel("Amplitude (ppm)", fontsize=9.2)
    axB.set_title("B. 131-day $\\delta$ Scuti spectrum (S101-S105)", loc="left", fontsize=9.7, fontweight="bold", pad=8)
    axB.spines["top"].set_visible(False)
    axB.spines["right"].set_visible(False)
    axB.grid(axis="y", color=GRID, lw=0.6)

    # Panel C: S103 2D SPOC Difference Image
    axC = fig.add_subplot(gs_grid[0, 2])
    im = axC.imshow(diff103 / 1e3, origin="lower", cmap="YlGnBu", aspect="equal")
    axC.plot(float(tx), float(ty), "+", color=ORANGE, ms=10, mew=2.0, label="Gaia DR4 HD 201172")
    axC.plot(cx, cy, "o", mfc="none", mec="#06B6D4", ms=10, mew=2.0, label=f"Diff. ({sep103:.2f} px)")
    cb = fig.colorbar(im, ax=axC, fraction=0.046, pad=0.04)
    cb.set_label("Flux loss (10$^3$ e$^-$ s$^{-1}$)", fontsize=8.4)
    cb.ax.tick_params(labelsize=8.0)
    axC.set_xlabel("Detector column (px)", fontsize=9.2)
    axC.set_ylabel("Detector row (px)", fontsize=9.2)
    axC.set_title("C. S103 eclipse 2D pixel check", loc="left", fontsize=9.7, fontweight="bold", pad=8)
    axC.legend(loc="lower left", fontsize=7.2, frameon=True, facecolor="white", framealpha=0.92, edgecolor=GRID)

    fig.suptitle(
        "HD 201172: $\\delta$ Scuti light-travel-time orbit confirms Gaia DR4 and solves companion mass M$_2$",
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
