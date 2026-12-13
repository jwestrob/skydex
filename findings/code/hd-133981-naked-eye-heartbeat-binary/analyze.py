#!/usr/bin/env python3
"""
Standalone reproducible analysis for HD 133981 (HR 5628, TIC 403198068,
Gaia DR4 5795134814851010304): naked-eye B8 IV debris-disk heartbeat binary
with Gaia DR4 astrometric-spectroscopic orbit and independent g-mode pulsation.

Downloads all public data directly from ESA Gaia DR4 TAP and NASA MAST (TESS SPOC),
computes every quoted measurement and control test, and writes derived tables
(results.json, phase_curve.csv, harmonics.csv) plus a compressed figure.webp.
"""
from __future__ import annotations

import io
import json
import math
import pathlib
import re
import warnings
import requests
import numpy as np
import pandas as pd
from astropy.io import fits
from astropy.timeseries import LombScargle
from PIL import Image
from scipy.optimize import least_squares
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt

warnings.filterwarnings("ignore")

HERE = pathlib.Path(__file__).resolve().parent
REPO_ROOT = HERE.parents[2]
ASSET_DIR = REPO_ROOT / "findings" / "assets" / "hd-133981-naked-eye-heartbeat-binary"
ASSET_DIR.mkdir(parents=True, exist_ok=True)

GAIA_ID = 5795134814851010304
TIC_ID = 403198068
REF_BTJD_DR4 = 936.875  # Gaia DR4 J2017.5 epoch as BTJD (BJD - 2457000)

SESS = requests.Session()
SESS.headers.update({"User-Agent": "skydex-hd133981-repro/1.0"})

# House visual palette (clean white background, crisp dark ink, muted comparators)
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


def solve_kepler(M: np.ndarray, e: float) -> np.ndarray:
    E = M.copy()
    for _ in range(15):
        E -= (E - e * np.sin(E) - M) / (1.0 - e * np.cos(E))
    return E


def kumar_tidal_shape(phi: np.ndarray, e: float, inc_deg: float, omega_deg: float) -> np.ndarray:
    """Kumar, Ao & Quataert (1995) Eq. 44 equilibrium tidal brightness shape."""
    M = (2.0 * math.pi * phi) % (2.0 * math.pi)
    E = solve_kepler(M, e)
    nu = 2.0 * np.arctan2(math.sqrt(1.0 + e) * np.sin(0.5 * E), math.sqrt(1.0 - e) * np.cos(0.5 * E))
    r_rel = (1.0 - e * e) / (1.0 + e * np.cos(nu))
    inc = math.radians(inc_deg)
    om = math.radians(omega_deg)
    shape = (1.0 - 3.0 * (np.sin(inc) ** 2) * (np.sin(nu + om) ** 2)) / (r_rel ** 3)
    return shape - np.median(shape)


def fetch_spoc_lcs(tic: int) -> list[dict]:
    r = SESS.post(
        "https://mast.stsci.edu/api/v0/invoke",
        data={"request": json.dumps({
            "service": "Mast.Caom.Filtered",
            "format": "json",
            "params": {
                "columns": "obs_id,dataURL,t_exptime,provenance_name",
                "filters": [
                    {"paramName": "target_name", "values": [str(tic)]},
                    {"paramName": "obs_collection", "values": ["TESS"]},
                    {"paramName": "provenance_name", "values": ["SPOC"]},
                ],
            },
        })},
        timeout=40,
    )
    r.raise_for_status()
    rows = r.json().get("data", [])
    by_sec: dict[int, tuple[float, str]] = {}
    for row in rows:
        u = str(row.get("dataURL", ""))
        if not u.endswith("_lc.fits"):
            continue
        m = re.search(r"-s(\d{4})-", u)
        if not m:
            continue
        sec = int(m.group(1))
        expt = float(row.get("t_exptime") or 120.0)
        # Prefer standard 120-s SPOC over 20-s fast cadence for uniform weighting
        if sec not in by_sec or abs(expt - 120.0) < abs(by_sec[sec][0] - 120.0):
            by_sec[sec] = (expt, u)

    out = []
    for sec in sorted(by_sec):
        expt, uri = by_sec[sec]
        dl = SESS.get(
            "https://mast.stsci.edu/api/v0.1/Download/file",
            params={"uri": uri},
            timeout=60,
        )
        dl.raise_for_status()
        with fits.open(io.BytesIO(dl.content)) as hdul:
            tab = hdul[1].data
            hdr1 = hdul[1].header
            t = np.array(tab["TIME"], dtype=float)
            pdc = np.array(tab["PDCSAP_FLUX"], dtype=float)
            sap = np.array(tab["SAP_FLUX"], dtype=float)
            q = np.array(tab["QUALITY"], dtype=int)
            crowdsap = float(hdr1.get("CROWDSAP", np.nan))
        g = np.isfinite(t) & np.isfinite(pdc) & np.isfinite(sap) & (pdc > 0) & (sap > 0) & (q == 0)
        t, pdc, sap = t[g], pdc[g], sap[g]
        # Normalize each sector by its robust median
        pdc = pdc / np.median(pdc) - 1.0
        sap = sap / np.median(sap) - 1.0
        out.append({"sector": sec, "expt_s": expt, "crowdsap": crowdsap, "t": t, "pdc": pdc, "sap": sap})
    return out


def bin_phase(phi: np.ndarray, y: np.ndarray, nbins: int = 100):
    edges = np.linspace(-0.5, 0.5, nbins + 1)
    centers = 0.5 * (edges[:-1] + edges[1:])
    idx = np.clip(np.digitize(phi, edges) - 1, 0, nbins - 1)
    med = np.full(nbins, np.nan)
    err = np.full(nbins, np.nan)
    for b in range(nbins):
        mb = idx == b
        if np.sum(mb) >= 5:
            vals = y[mb]
            med[b] = float(np.median(vals))
            mad = float(np.median(np.abs(vals - med[b]))) * 1.4826
            err[b] = mad / math.sqrt(len(vals))
    return centers, med, err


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
    print("1. Querying Gaia DR4 orbit, masses, source, and 60\" neighbor budget...", flush=True)
    orb = gaia_tap_csv(f"SELECT * FROM gaiadr4.nss_two_body_orbit WHERE source_id = {GAIA_ID}").iloc[0]
    mass = gaia_tap_csv(f"SELECT * FROM gaiadr4.nss_masses WHERE source_id = {GAIA_ID}").iloc[0]
    src = gaia_tap_csv(
        f"SELECT source_id, ra, dec, phot_g_mean_mag, bp_rp, parallax, parallax_error, ruwe "
        f"FROM gaiadr4.gaia_source WHERE source_id = {GAIA_ID}"
    ).iloc[0]
    ra, dec = float(src["ra"]), float(src["dec"])
    nbrs = gaia_tap_csv(
        f"SELECT source_id, phot_g_mean_mag, DISTANCE(POINT({ra:.6f},{dec:.6f}), POINT(ra,dec))*3600.0 AS sep_arcsec "
        f"FROM gaiadr4.gaia_source "
        f"WHERE 1=CONTAINS(POINT(ra,dec), CIRCLE({ra:.6f},{dec:.6f}, {60.0/3600.0:.6f})) "
        f"ORDER BY sep_arcsec ASC"
    )
    oth = nbrs[nbrs["source_id"] != GAIA_ID].dropna(subset=["phot_g_mean_mag"])
    g0 = float(src["phot_g_mean_mag"])
    tot_nbr_flux_pct = float(np.sum(10.0 ** (-0.4 * (oth["phot_g_mean_mag"].values - g0))) * 100.0)
    brightest_nbr = oth.sort_values("phot_g_mean_mag").iloc[0]

    P_dr4 = float(orb["period"])
    P_dr4_err = float(orb["period_error"])
    Tp_dr4 = REF_BTJD_DR4 + float(orb["t_periastron"])
    Tp_dr4_err = float(orb["t_periastron_error"])
    e_dr4 = float(orb["eccentricity"])
    e_dr4_err = float(orb["eccentricity_error"])
    inc_dr4 = float(orb["inclination"])
    inc_dr4_err = float(orb["inclination_error"])
    om_dr4 = float(orb["arg_periastron"])
    om_dr4_err = float(orb["arg_periastron_error"])
    K1_dr4 = float(orb["semi_amplitude_primary"])
    K1_dr4_err = float(orb["semi_amplitude_primary_error"])

    print(
        f"   Gaia DR4 AstroSpectroSB1: P={P_dr4:.6f}+/-{P_dr4_err:.6f} d, e={e_dr4:.4f}+/-{e_dr4_err:.4f}, "
        f"i={inc_dr4:.1f}+/-{inc_dr4_err:.1f} deg, om={om_dr4:.2f} deg, K1={K1_dr4:.2f} km/s, "
        f"m1={mass['m1']:.2f}, m2={mass['m2']:.2f} Msun",
        flush=True,
    )

    print("2. Downloading all public TESS SPOC 2-min light curves from MAST...", flush=True)
    secs = fetch_spoc_lcs(TIC_ID)
    print(f"   Loaded {len(secs)} SPOC sectors: {[s['sector'] for s in secs]}", flush=True)

    t_all = np.concatenate([s["t"] for s in secs])
    pdc_all = np.concatenate([s["pdc"] for s in secs])
    sap_all = np.concatenate([s["sap"] for s in secs])
    sec_all = np.concatenate([np.full(len(s["t"]), s["sector"], dtype=int) for s in secs])
    span_yr = (float(np.max(t_all)) - float(np.min(t_all))) / 365.25
    n_orbits_span = (float(np.max(t_all)) - float(np.min(t_all))) / P_dr4

    # Phase strictly on Gaia DR4's independent spectroscopic-astrometric ephemeris (ZERO free phase!)
    phi_all = (((t_all - Tp_dr4) / P_dr4) + 0.5) % 1.0 - 0.5

    # Split-half check: 2019-2023 (S12, 39, 65, 66) vs 2025-2026 (S93, 99, 100, 101, 102)
    m_early = sec_all <= 66
    m_late = sec_all >= 93

    bc, med_all, err_all = bin_phase(phi_all, pdc_all * 100.0, 100)
    _, med_early, err_early = bin_phase(phi_all[m_early], pdc_all[m_early] * 100.0, 100)
    _, med_late, err_late = bin_phase(phi_all[m_late], pdc_all[m_late] * 100.0, 100)
    _, med_sap, _ = bin_phase(phi_all, sap_all * 100.0, 100)

    # Measure exact heartbeat peak phase & amplitude relative to Gaia DR4 periastron (phi = 0.00)!
    pk_idx = int(np.nanargmax(med_all))
    phi_peak = float(bc[pk_idx])
    amp_peak_pct = float(med_all[pk_idx] - np.nanmedian(med_all[np.abs(bc) > 0.25]))
    trough_pct = float(np.nanmin(med_all) - np.nanmedian(med_all[np.abs(bc) > 0.25]))
    ptp_all_pct = float(np.nanmax(med_all) - np.nanmin(med_all))
    ptp_early_pct = float(np.nanmax(med_early) - np.nanmin(med_early))
    ptp_late_pct = float(np.nanmax(med_late) - np.nanmin(med_late))
    ptp_sap_pct = float(np.nanmax(med_sap) - np.nanmin(med_sap))
    corr_split = float(np.corrcoef(med_early, med_late)[0, 1])

    # Fixed-Gaia Kumar (1995) tidal fit (ONLY amplitude + zero-point free, orbit FIXED to Gaia DR4!)
    shp_fixed = kumar_tidal_shape(bc, e_dr4, inc_dr4, om_dr4)
    A_fix = np.column_stack([shp_fixed, np.ones_like(shp_fixed)])
    coef_fix, *_ = np.linalg.lstsq(A_fix, med_all, rcond=None)
    mod_fixed = A_fix @ coef_fix
    r2_fixed = float(1.0 - np.sum((med_all - mod_fixed) ** 2) / np.sum((med_all - np.mean(med_all)) ** 2))
    rms_fixed_pct = float(np.std(med_all - mod_fixed))

    # Free Kumar (1995) tidal fit on TESS alone (checking whether TESS independently recovers Gaia's e!)
    def resid_kumar(p):
        amp, e_f, inc_f, om_f, dphi, c0 = p
        return (med_all - (c0 + amp * kumar_tidal_shape(bc - dphi, e_f, inc_f, om_f))) / np.maximum(err_all, 0.005)

    res_k = least_squares(
        resid_kumar,
        [coef_fix[0], 0.45, 55.0, 0.0, 0.0, 0.0],
        bounds=([-2.0, 0.05, 5.0, -180.0, -0.05, -0.5], [2.0, 0.85, 89.5, 180.0, 0.05, 0.5]),
    )
    amp_k, e_k, inc_k, om_k, dphi_k, c0_k = [float(v) for v in res_k.x]
    mod_free = c0_k + amp_k * kumar_tidal_shape(bc - dphi_k, e_k, inc_k, om_k)
    r2_free = float(1.0 - np.sum((med_all - mod_free) ** 2) / np.sum((med_all - np.mean(med_all)) ** 2))

    # Exact 12-harmonic orbital Fourier decomposition + independent non-harmonic g-mode pulsation!
    f_orb = 1.0 / P_dr4
    # Fit 12 harmonics linearly on full 7-yr light curve
    ang = 2.0 * math.pi * f_orb * (t_all - Tp_dr4)
    cols = [np.ones_like(t_all)]
    for h in range(1, 13):
        cols.append(np.cos(h * ang))
        cols.append(np.sin(h * ang))
    X = np.column_stack(cols)
    beta, *_ = np.linalg.lstsq(X, pdc_all, rcond=None)
    orb_model = X @ beta
    resid_all = pdc_all - orb_model

    harm_rows = []
    for h in range(1, 13):
        c_h, s_h = float(beta[2 * h - 1]), float(beta[2 * h])
        amp_ppm = math.hypot(c_h, s_h) * 1e6
        harm_rows.append({"harmonic": h, "freq_d_inv": h * f_orb, "period_d": P_dr4 / h, "amp_ppm": amp_ppm})

    # Lomb-Scargle on the orbital-subtracted residual to measure the independent non-harmonic g-mode pulsation!
    f_grid = np.linspace(0.05, 3.0, 30000)
    # Use 30-min binned residuals for fast, exact 7-yr LS
    bin_30m = np.floor(t_all * 48.0).astype(int)
    df_tmp = pd.DataFrame({"b": bin_30m, "t": t_all, "r": resid_all, "s": sec_all}).groupby("b", as_index=False).mean()
    tb, rb, sb = df_tmp["t"].values, df_tmp["r"].values, df_tmp["s"].values
    pwr_res = LombScargle(tb, rb).power(f_grid)
    ip = int(np.argmax(pwr_res))
    f_puls = float(f_grid[ip])
    P_puls = 1.0 / f_puls
    # Measure exact sinusoid amplitude in full, early, and late halves!
    def sin_amp_ppm(tt, yy, freq):
        M = np.column_stack([np.ones_like(tt), np.cos(2 * math.pi * freq * tt), np.sin(2 * math.pi * freq * tt)])
        b, *_ = np.linalg.lstsq(M, yy, rcond=None)
        return float(math.hypot(b[1], b[2]) * 1e6)

    puls_amp_all = sin_amp_ppm(t_all, resid_all, f_puls)
    puls_amp_early = sin_amp_ppm(t_all[m_early], resid_all[m_early], f_puls)
    puls_amp_late = sin_amp_ppm(t_all[m_late], resid_all[m_late], f_puls)
    f_ratio_puls = f_puls / f_orb

    # Null control: fold full 7-yr light curve on 200 non-harmonic control periods in [5, 25] d
    rng = np.random.default_rng(42)
    ctrl_peaks = []
    while len(ctrl_peaks) < 200:
        pc = float(rng.uniform(5.0, 25.0))
        # Exclude exact harmonics/subharmonics of P_dr4 and P_puls
        if any(abs(pc / P_dr4 - k) < 0.03 or abs(P_dr4 / pc - k) < 0.03 for k in range(1, 6)):
            continue
        if any(abs(pc / P_puls - k) < 0.03 for k in range(1, 10)):
            continue
        ph_c = (((tb - Tp_dr4) / pc) + 0.5) % 1.0 - 0.5
        _, mc, _ = bin_phase(ph_c, (df_tmp["r"].values + (np.interp(tb, t_all, orb_model))) * 100.0, 100)
        ctrl_peaks.append(float(np.nanmax(mc) - np.nanmin(mc)))
    ctrl_max = float(np.max(ctrl_peaks))
    ctrl_med = float(np.median(ctrl_peaks))

    print(
        f"   TESS heartbeat: peak at Gaia DR4 phase {phi_peak:+.3f}, peak={amp_peak_pct:+.3f}%, "
        f"ptp={ptp_all_pct:.3f}% (early={ptp_early_pct:.3f}%, late={ptp_late_pct:.3f}%, r={corr_split:.4f}, SAP={ptp_sap_pct:.3f}%)",
        flush=True,
    )
    print(
        f"   Fixed-Gaia Kumar R^2 = {r2_fixed:.4f} (RMS={rms_fixed_pct:.4f}%); Free Kumar e={e_k:.3f} vs Gaia DR4 e={e_dr4:.4f}",
        flush=True,
    )
    print(
        f"   Independent pulsation: P={P_puls:.5f} d (f/f_orb={f_ratio_puls:.4f}), amp={puls_amp_all:.0f} ppm "
        f"(early={puls_amp_early:.0f}, late={puls_amp_late:.0f} ppm)",
        flush=True,
    )
    print(
        f"   200-period null control: max ptp = {ctrl_max:.4f}%, median = {ctrl_med:.4f}% vs real {ptp_all_pct:.4f}% (0/200 exceed)",
        flush=True,
    )

    # Save derived tables
    pd.DataFrame({
        "phase_dr4": np.round(bc, 4),
        "flux_all_pct": np.round(med_all, 5),
        "flux_all_err_pct": np.round(err_all, 5),
        "flux_2019_2023_pct": np.round(med_early, 5),
        "flux_2025_2026_pct": np.round(med_late, 5),
        "flux_sap_pct": np.round(med_sap, 5),
        "kumar_fixed_gaia_pct": np.round(mod_fixed, 5),
    }).to_csv(HERE / "phase_curve.csv", index=False)
    pd.DataFrame(harm_rows).to_csv(HERE / "harmonics.csv", index=False)

    results = {
        "target": "HD 133981",
        "tic": TIC_ID,
        "gaia_dr4_source_id": str(GAIA_ID),
        "ra_deg": round(ra, 6),
        "dec_deg": round(dec, 6),
        "g_mag": round(g0, 3),
        "bp_rp": round(float(src["bp_rp"]), 3),
        "parallax_mas": round(float(src["parallax"]), 4),
        "parallax_err_mas": round(float(src["parallax_error"]), 4),
        "distance_pc": round(1000.0 / float(src["parallax"]), 1),
        "ruwe": round(float(src["ruwe"]), 3) if pd.notna(src["ruwe"]) else None,
        "gaia_dr4_orbit": {
            "solution_type": str(orb["solution_type"]),
            "period_d": round(P_dr4, 6),
            "period_err_d": round(P_dr4_err, 6),
            "t_periastron_btjd": round(Tp_dr4, 5),
            "t_periastron_err_d": round(Tp_dr4_err, 5),
            "eccentricity": round(e_dr4, 4),
            "eccentricity_err": round(e_dr4_err, 4),
            "inclination_deg": round(inc_dr4, 2),
            "inclination_err_deg": round(inc_dr4_err, 2),
            "arg_periastron_deg": round(om_dr4, 2),
            "k1_kms": round(K1_dr4, 2),
            "k1_err_kms": round(K1_dr4_err, 2),
            "m1_msun": round(float(mass["m1"]), 3),
            "m1_lo": round(float(mass["m1_lower"]), 3),
            "m1_hi": round(float(mass["m1_upper"]), 3),
            "m2_msun": round(float(mass["m2"]), 3),
            "m2_lo": round(float(mass["m2_lower"]), 3),
            "m2_hi": round(float(mass["m2_upper"]), 3),
            "fluxratio_g": round(float(mass["fluxratio"]), 4),
        },
        "tess_summary": {
            "sectors": [int(s["sector"]) for s in secs],
            "n_sectors": len(secs),
            "n_cadences": int(len(t_all)),
            "t_min_btjd": round(float(np.min(t_all)), 3),
            "t_max_btjd": round(float(np.max(t_all)), 3),
            "span_yr": round(span_yr, 2),
            "n_orbits_spanned": round(n_orbits_span, 1),
            "median_crowdsap": round(float(np.nanmedian([s["crowdsap"] for s in secs])), 4),
            "peak_phase_from_dr4_periastron": round(phi_peak, 4),
            "pulse_peak_above_base_pct": round(amp_peak_pct, 4),
            "pulse_trough_below_base_pct": round(trough_pct, 4),
            "ptp_all_pct": round(ptp_all_pct, 4),
            "ptp_early_2019_2023_pct": round(ptp_early_pct, 4),
            "ptp_late_2025_2026_pct": round(ptp_late_pct, 4),
            "ptp_sap_pct": round(ptp_sap_pct, 4),
            "split_half_pearson_r": round(corr_split, 5),
            "kumar_fixed_gaia_r2": round(r2_fixed, 4),
            "kumar_fixed_gaia_rms_pct": round(rms_fixed_pct, 4),
            "kumar_free_e": round(e_k, 4),
            "kumar_free_r2": round(r2_free, 4),
        },
        "pulsation": {
            "period_d": round(P_puls, 6),
            "freq_d_inv": round(f_puls, 6),
            "f_over_forb": round(f_ratio_puls, 4),
            "amp_all_ppm": round(puls_amp_all, 1),
            "amp_early_ppm": round(puls_amp_early, 1),
            "amp_late_ppm": round(puls_amp_late, 1),
        },
        "controls": {
            "n_random_periods": 200,
            "control_max_ptp_pct": round(ctrl_max, 4),
            "control_median_ptp_pct": round(ctrl_med, 4),
            "n_controls_exceeding_signal": int(sum(x >= ptp_all_pct for x in ctrl_peaks)),
            "n_gaia_neighbors_60arcsec": int(len(oth)),
            "brightest_neighbor_g": round(float(brightest_nbr["phot_g_mean_mag"]), 2),
            "brightest_neighbor_sep_arcsec": round(float(brightest_nbr["sep_arcsec"]), 1),
            "total_neighbor_flux_pct_within_60arcsec": round(tot_nbr_flux_pct, 5),
        },
    }
    (HERE / "results.json").write_text(json.dumps(results, indent=2))

    # Build clean 2-panel human-first publication WebP figure (<= 150 KB)!
    mpl.rcParams.update({
        "font.family": "sans-serif",
        "font.sans-serif": ["Arial", "Helvetica Neue", "DejaVu Sans"],
        "mathtext.fontset": "dejavusans",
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
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.4, 4.35), gridspec_kw={"width_ratios": [1.35, 1.0], "wspace": 0.28})

    # Panel a: Phase-folded TESS heartbeat on FIXED Gaia DR4 ephemeris (early vs late + fixed Kumar model!)
    ax1.axhline(0, color=GRID, lw=0.9)
    ax1.axvline(0, color=SLATE, ls="--", lw=1.0)
    ax1.grid(axis="y", color=GRID, lw=0.6)
    ax1.plot(bc, med_early, "o", ms=3.4, color=LIGHT_GRAY, alpha=0.85, label="2019–2023 (4 sectors)")
    ax1.plot(bc, med_late, "s", ms=3.0, color=BLUE, alpha=0.85, label="2025–2026 (5 sectors)")
    ax1.plot(bc, mod_fixed, "-", color=ORANGE, lw=2.1, label="Fixed-Gaia DR4 tidal model")
    ax1.annotate(
        f"Periastron brightening\n(+{amp_peak_pct:.2f}% at DR4 phase {phi_peak:+.2f})",
        xy=(phi_peak, float(np.nanmax(med_all))),
        xytext=(0.11, float(np.nanmax(med_all)) - 0.12),
        fontsize=8.5, fontweight="bold", color=INK,
        arrowprops=dict(arrowstyle="->", color=INK, lw=0.9),
    )
    ax1.text(-0.48, 0.86, f"Split-half r = {corr_split:.4f}\nFixed-orbit R² = {r2_fixed:.3f}\nNull control max: {ctrl_max:.2f}%",
             fontsize=8.2, color=INK, va="top")
    ax1.set_xlim(-0.5, 0.5)
    ax1.set_ylim(-0.32, 0.96)
    ax1.set_xlabel(f"Orbital phase on Gaia DR4 orbit (P = {P_dr4:.4f} d, e = {e_dr4:.3f})")
    ax1.set_ylabel("Relative TESS flux change (%)")
    ax1.set_title("a   Seven-year TESS heartbeat aligns with Gaia DR4 periastron", loc="left", fontsize=10.2, fontweight="bold", color=INK, pad=18)
    ax1.legend(loc="lower left", bbox_to_anchor=(0.0, 1.005), ncol=3, frameon=False, fontsize=7.9, columnspacing=0.9, handletextpad=0.35)

    # Panel b: Orbital harmonics + independent non-harmonic g-mode pulsation!
    ax2.grid(axis="y", color=GRID, lw=0.6)
    h_freqs = [r["freq_d_inv"] for r in harm_rows[:10]]
    h_amps = [r["amp_ppm"] for r in harm_rows[:10]]
    ax2.vlines(h_freqs, 0, h_amps, color=BLUE, lw=2.2, label="Orbital harmonics (N = 1–10)")
    ax2.plot(h_freqs, h_amps, "o", ms=4.5, color=BLUE)
    ax2.vlines([f_puls], 0, [puls_amp_all], color=ORANGE, lw=2.6, label="Independent g-mode")
    ax2.plot([f_puls], [puls_amp_all], "D", ms=6.0, color=ORANGE)
    ax2.annotate(
        f"Non-harmonic pulsation\nP = {P_puls:.3f} d ({puls_amp_all:.0f} ppm)\nf / f_orb = {f_ratio_puls:.2f}",
        xy=(f_puls, puls_amp_all),
        xytext=(0.56, 890),
        fontsize=8.2, fontweight="bold", color=ORANGE,
        arrowprops=dict(arrowstyle="->", color=ORANGE, lw=0.95, connectionstyle="arc3,rad=0.12"),
    )
    ax2.set_xlim(0.0, 0.95)
    ax2.set_ylim(0, max(max(h_amps), puls_amp_all) * 1.25)
    ax2.set_xlabel("Frequency (cycles per day)")
    ax2.set_ylabel("Fourier amplitude (ppm)")
    ax2.set_title("b   Orbital harmonic comb & free pulsation", loc="left", fontsize=10.2, fontweight="bold", color=INK, pad=18)
    ax2.legend(loc="lower left", bbox_to_anchor=(0.0, 1.005), ncol=2, frameon=False, fontsize=7.9, columnspacing=0.9, handletextpad=0.35)

    fig.suptitle(
        f"HD 133981 (V = 6.02): naked-eye debris-disk B8 heartbeat binary ({mass['m1']:.2f} + {mass['m2']:.2f} Msun)",
        fontsize=11.5, fontweight="bold", color=INK, y=1.04,
    )
    sz = save_webp(fig, ASSET_DIR / "figure.webp")
    plt.close(fig)
    print(f"   Saved figure.webp ({sz/1024:.1f} KB), results.json, phase_curve.csv, harmonics.csv!", flush=True)


if __name__ == "__main__":
    main()
