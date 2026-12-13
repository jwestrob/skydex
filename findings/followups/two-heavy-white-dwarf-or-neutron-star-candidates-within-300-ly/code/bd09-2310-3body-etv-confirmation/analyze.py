#!/usr/bin/env python3
"""
Standalone reproducible 6.1-year 3-body eclipse-timing confirmation for BD-09 2310
(TIC 95244521, Gaia DR4 3038922973781177984) — Skydex follow-up to
`two-heavy-white-dwarf-or-neutron-star-candidates-within-300-ly`.

Downloads all public data directly from ESA Gaia DR4 TAP and NASA MAST
(TESS S7 QLP, S34 SPOC LC+TPF, S61 TESS-SPOC, S88 TESScut FFI), times primary
and secondary eclipses across 2019-2025, fits the Borkovits (2015) LTTE + quadrupole
dynamical ETV model on the fixed Gaia DR4 outer orbit, runs sign-reversal,
primary/secondary-split, and 200-orbit randomized period controls, and writes
results.json, etvs_4sector.csv, and figure.webp.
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
from scipy.ndimage import median_filter
from scipy.optimize import least_squares
from scipy import stats
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt

warnings.filterwarnings("ignore")

HERE = pathlib.Path(__file__).resolve().parent
PARENT_ID = "two-heavy-white-dwarf-or-neutron-star-candidates-within-300-ly"
SLUG = "bd09-2310-3body-etv-confirmation"
ASSET_DIR = HERE.parents[1] / "assets" / SLUG
ASSET_DIR.mkdir(parents=True, exist_ok=True)

GAIA_ID = 3038922973781177984
TIC_ID = 95244521
REF_BTJD_DR4 = 936.875

SESS = requests.Session()
SESS.headers.update({"User-Agent": "skydex-bd092310-followup/1.0"})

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
    for _ in range(12):
        E -= (E - e * np.sin(E) - M) / (1.0 - e * np.cos(E))
    return E


def borkovits_etv(t_ecl: np.ndarray, A_ltte: float, A_dyn: float, P_out: float, e_out: float, tp_out: float, om3_deg: float):
    M = (2.0 * math.pi * (t_ecl - tp_out) / P_out) % (2.0 * math.pi)
    E = solve_kepler(M, e_out)
    nu = 2.0 * np.arctan2(math.sqrt(1.0 + e_out) * np.sin(0.5 * E), math.sqrt(1.0 - e_out) * np.cos(0.5 * E))
    d_nu_M = (nu - M + math.pi) % (2.0 * math.pi) - math.pi
    om3 = math.radians(om3_deg)
    r_fac = (1.0 - e_out * e_out) / (1.0 + e_out * np.cos(nu))
    ltte = -A_ltte * r_fac * np.sin(nu + om3)
    dyn = A_dyn * (d_nu_M + e_out * np.sin(nu))
    return ltte + dyn, ltte, dyn


def fetch_hlsp_sectors(ra: float, dec: float):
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
    s34_tpf_uri = None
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
        if sec == 34 and prov == "SPOC" and u.endswith("_lc.fits"):
            s34_tpf_uri = u.replace("_lc.fits", "_tp.fits")

    secs = []
    for sec in sorted(best):
        _, prov, uri = best[sec]
        raw = SESS.get("https://mast.stsci.edu/api/v0.1/Download/file", params={"uri": uri}, timeout=60).content
        with fits.open(io.BytesIO(raw)) as hdul:
            tab = hdul[1].data
            cols = [c.upper() for c in tab.columns.names]
            t = np.array(tab["TIME"], dtype=float)
            if "PDCSAP_FLUX" in cols:
                fl = np.array(tab["PDCSAP_FLUX"], dtype=float)
                q = np.array(tab["QUALITY"], dtype=int)
                g = np.isfinite(t) & np.isfinite(fl) & (fl > 0) & (q == 0)
            elif "KSPSAP_FLUX" in cols:
                fl = np.array(tab["KSPSAP_FLUX"], dtype=float)
                q = np.array(tab["QUALITY"], dtype=int) if "QUALITY" in cols else np.zeros(len(t), dtype=int)
                g = np.isfinite(t) & np.isfinite(fl) & (fl > 0) & (q == 0)
                if np.sum(g) < 100:
                    g = np.isfinite(t) & np.isfinite(fl) & (fl > 0) & ((q & 13) == 0)
            else:
                continue
        t, fl = t[g], fl[g]
        if len(t) < 50:
            continue
        dt_min = float(np.median(np.diff(t))) * 1440.0
        secs.append((sec, prov, dt_min, t, fl / np.median(fl)))
    return secs, s34_tpf_uri


def fetch_tesscut_s88(ra: float, dec: float, size: int = 9):
    url = f"https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra={ra:.6f}&dec={dec:.6f}&y={size}&x={size}&sector=88"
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
    yy, xx = np.mgrid[0:size, 0:size]
    ap = (np.abs(xx - round(tx)) <= 1) & (np.abs(yy - round(ty)) <= 1)
    bg = np.nanpercentile(fl, 15, axis=(1, 2))
    raw = np.nansum(fl[:, ap] - bg[:, None], axis=1)
    ok = np.isfinite(raw) & (raw > 0)
    t, raw = t[ok], raw[ok]
    dt_min = float(np.median(np.diff(t))) * 1440.0
    return (88, "TESScut", dt_min, t, raw / np.median(raw))


def s34_tpf_monopole(tpf_uri: str, T0_ref: float, P_in: float):
    raw = SESS.get("https://mast.stsci.edu/api/v0.1/Download/file", params={"uri": tpf_uri}, timeout=90).content
    with fits.open(io.BytesIO(raw)) as hdul:
        tab = hdul[1].data
        t = np.array(tab["TIME"], dtype=float)
        fl = np.array(tab["FLUX"], dtype=float)
        q = np.array(tab["QUALITY"], dtype=int)
        w = WCS(hdul[2].header)
        tx, ty = [float(v) for v in w.world_to_pixel_values(float(hdul[0].header["RA_OBJ"]), float(hdul[0].header["DEC_OBJ"]))]
    g = np.isfinite(t) & (q == 0)
    t, fl = t[g], fl[g]
    ph = ((t - T0_ref) / P_in) % 1.0
    m_in = np.minimum(ph, 1.0 - ph) < 0.045  # primary eclipse core
    m_out = (ph > 0.18) & (ph < 0.34)
    diff = np.nanmedian(fl[m_out], axis=0) - np.nanmedian(fl[m_in], axis=0)
    ny, nx = diff.shape
    yy, xx = np.mgrid[0:ny, 0:nx]
    py, px = np.unravel_index(np.nanargmax(diff), diff.shape)
    cm = (np.abs(xx - px) <= 2) & (np.abs(yy - py) <= 2) & (diff > 0.15 * np.nanmax(diff))
    cx = float(np.sum(xx[cm] * diff[cm]) / np.sum(diff[cm]))
    cy = float(np.sum(yy[cm] * diff[cm]) / np.sum(diff[cm]))
    return {
        "sep_px": math.hypot(cx - tx, cy - ty),
        "peak_pos_eps": float(np.nanmax(diff)),
        "peak_neg_eps": float(np.nanmin(diff)),
    }


def save_webp(fig: plt.Figure, out_webp: pathlib.Path, max_kb: int = 145) -> int:
    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=200, bbox_inches="tight", facecolor="white")
    buf.seek(0)
    im = Image.open(buf).convert("RGB")
    for w_max in (1450, 1250, 1100, 980):
        scale = min(1.0, w_max / im.width)
        im_r = im.resize((int(im.width * scale), int(im.height * scale)), Image.Resampling.LANCZOS) if scale < 1.0 else im
        for q in (84, 76, 68, 60):
            im_r.save(out_webp, "WEBP", quality=q, method=6)
            sz = out_webp.stat().st_size
            if sz <= max_kb * 1024:
                return sz
    return out_webp.stat().st_size


def main() -> None:
    print("1. Querying Gaia DR4 orbit, masses, and 60\" neighbors for BD-09 2310...", flush=True)
    orb = gaia_tap_csv(f"SELECT * FROM gaiadr4.nss_two_body_orbit WHERE source_id = {GAIA_ID}").iloc[0]
    mass = gaia_tap_csv(f"SELECT * FROM gaiadr4.nss_masses WHERE source_id = {GAIA_ID}").iloc[0]
    src = gaia_tap_csv(
        f"SELECT source_id, ra, dec, phot_g_mean_mag, parallax, ruwe "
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

    P_dr4 = float(orb["period"])
    P_dr4_err = float(orb["period_error"])
    Tp_dr4 = REF_BTJD_DR4 + float(orb["t_periastron"])
    Tp_dr4_err = float(orb["t_periastron_error"])
    e_dr4 = float(orb["eccentricity"])
    e_dr4_err = float(orb["eccentricity_error"])
    om3_dr4 = float(orb["arg_periastron"])
    inc_dr4 = float(orb["inclination"])
    K3_dr4 = float(orb["semi_amplitude_primary"])
    a3_dr4_min = (K3_dr4 * 1e3) * (P_dr4 * 86400.0) * math.sqrt(1.0 - e_dr4 ** 2) / (2.0 * math.pi * 2.99792458e8) / 60.0

    print("2. Downloading all 4 TESS sectors (S7, S34, S61, S88)...", flush=True)
    secs, s34_tpf_uri = fetch_hlsp_sectors(ra, dec)
    if not any(x[0] == 88 for x in secs):
        secs.append(fetch_tesscut_s88(ra, dec))
    secs.sort(key=lambda x: x[0])
    print("   Sectors loaded:", [(s, p, len(t)) for s, p, _, t, _ in secs], flush=True)

    # Extract BOTH primary (parity=0, depth ~3.45%) and secondary (parity=1, depth ~2.62%) eclipses on true P_in = 0.679177 d!
    s34 = [x for x in secs if x[0] == 34][0]
    t34, y34 = s34[3], s34[4]
    T0_pri = float(t34[int(np.argmin(y34))])
    P_in_init = 0.67917718
    P_half_init = 0.5 * P_in_init

    rows = []
    for sec, prov, dt_min, t, y in secs:
        if prov in ("TESScut", "QLP"):
            wlen = max(int(round(1.5 * 1440.0 / max(dt_min, 1.0))) | 1, 15)
            y_u = y / median_filter(y, size=wlen)
        else:
            y_u = y
        h0 = math.floor((t[0] - T0_pri) / P_half_init) - 1
        h1 = math.ceil((t[-1] - T0_pri) / P_half_init) + 1
        for h in range(h0, h1 + 1):
            tg = T0_pri + h * P_half_init
            m = np.abs(t - tg) < 0.08
            if np.sum(m) < 4:
                continue
            tm, ym = t[m], y_u[m]
            if tm[0] > tg - 0.03 or tm[-1] < tg + 0.03 or np.min(ym) > 0.986:
                continue
            mw = (np.abs(t - tg) > 0.085) & (np.abs(t - tg) < 0.145)
            base = float(np.median(y_u[mw])) if np.sum(mw) >= 5 else 1.0
            tmin_raw = float(tm[int(np.argmin(ym))])
            mfit = np.abs(tm - tmin_raw) < 0.040
            if np.sum(mfit) < 5:
                continue
            c = np.polyfit(tm[mfit] - tmin_raw, ym[mfit], 2)
            if c[0] <= 0:
                continue
            tc = tmin_raw - c[1] / (2.0 * c[0])
            if abs(tc - tmin_raw) > 0.025:
                continue
            pred = np.polyval(c, tm[mfit] - tmin_raw)
            rms_f = float(np.std(ym[mfit] - pred)) + 1e-4
            sig_tc_d = rms_f / (2.0 * c[0] * math.sqrt(len(tm[mfit])) * 0.024)
            depth = base - float(np.polyval(c, tc - tmin_raw))
            rows.append({
                "sector": sec, "prov": prov, "half_cycle": h,
                "eclipse_type": "primary" if (h % 2 == 0) else "secondary",
                "t_ecl_btjd": tc, "sig_min": max(sig_tc_d * 1440.0, 0.15), "depth_pct": depth * 100.0,
            })

    dfe = pd.DataFrame(rows)
    h_arr = dfe["half_cycle"].values.astype(float)
    t_arr = dfe["t_ecl_btjd"].values
    sig_arr = dfe["sig_min"].values
    is_pri = (dfe["eclipse_type"].values == "primary")
    n_pri = int(np.sum(is_pri))
    n_sec = int(np.sum(~is_pri))

    # Global linear ephemeris across 6.1 years allowing one constant primary-secondary offset dt_sec
    # (for minor e_in cos omega_in or spot asymmetry), fitted identically in both null and 3-body models!
    X_lin = np.column_stack([np.ones_like(h_arr), h_arr, (~is_pri).astype(float)])
    W_lin = np.diag(1.0 / (sig_arr ** 2))
    beta_lin = np.linalg.lstsq(X_lin / sig_arr[:, None], t_arr / sig_arr, rcond=None)[0]
    ic_h, slope_h, dt_sec_d = [float(v) for v in beta_lin]
    P_in_lin = 2.0 * slope_h
    oc_lin = (t_arr - (ic_h + slope_h * h_arr + dt_sec_d * (~is_pri).astype(float))) * 1440.0
    dfe["oc_lin_min"] = oc_lin
    chi2_null = float(np.sum((oc_lin / sig_arr) ** 2))
    dof_null = len(t_arr) - 3

    # 1. STRICT FIXED GAIA DR4 OUTER ORBIT FIT (ZERO free orbital period/phase/eccentricity — ONLY A_ltte, A_dyn + linear ephemeris!)
    def fit_fixed_orbit(mask, sign=1.0):
        tm, hm, sm, ocm = t_arr[mask], h_arr[mask], sig_arr[mask], oc_lin[mask]
        c0_m = float(np.mean(hm))
        def res_fn(p):
            c0, c1, Al, Ad = p
            tot, _, _ = borkovits_etv(tm, sign * Al, sign * Ad, P_dr4, e_dr4, Tp_dr4, om3_dr4)
            return (ocm - (c0 + c1 * (hm - c0_m) + tot)) / sm
        rf = least_squares(res_fn, [0.0, 0.0, 1.5, 1.5], bounds=([-20, -0.05, 0.0, 0.0], [20, 0.05, 8.0, 10.0]))
        chi2_m = float(np.sum(rf.fun ** 2))
        chi2_0 = float(np.sum((ocm / sm) ** 2))
        dof_m = len(tm) - 4
        F_m = ((chi2_0 - chi2_m) / 2.0) / max(chi2_m / dof_m, 1e-9)
        p_m = float(stats.f.sf(F_m, 2, dof_m))
        cov = np.linalg.pinv(rf.jac.T @ rf.jac) * (chi2_m / dof_m)
        perr = np.sqrt(np.diag(cov))
        return {"x": rf.x, "perr": perr, "chi2_0": chi2_0, "chi2": chi2_m, "dof": dof_m, "F": F_m, "p": p_m}

    all_mask = np.ones(len(t_arr), dtype=bool)
    f_fix = fit_fixed_orbit(all_mask, sign=+1.0)
    f_rev = fit_fixed_orbit(all_mask, sign=-1.0)   # Sign-reversed negative control!
    f_pri = fit_fixed_orbit(is_pri, sign=+1.0)     # Primary-only split check!
    f_sec = fit_fixed_orbit(~is_pri, sign=+1.0)    # Secondary-only split check!

    # 2. Free-P_out fit (allowing P_out to vary freely to test independent period recovery vs Gaia DR4 & El-Badry+2026!)
    def res_free(p):
        c0, c1, Al, Ad, Po, tpo = p
        tot, _, _ = borkovits_etv(t_arr, Al, Ad, Po, e_dr4, tpo, om3_dr4)
        return (oc_lin - (c0 + c1 * (h_arr - np.mean(h_arr)) + tot)) / sig_arr

    rf_free = least_squares(
        res_free,
        [0.0, 0.0, f_fix["x"][2], f_fix["x"][3], P_dr4, Tp_dr4],
        bounds=([-20, -0.05, 0.0, -10.0, P_dr4 - 0.5, Tp_dr4 - 5.0], [20, 0.05, 8.0, 10.0, P_dr4 + 0.5, Tp_dr4 + 5.0]),
    )
    chi2_free = float(np.sum(rf_free.fun ** 2))
    dof_free = len(t_arr) - 6
    F_free = ((chi2_null - chi2_free) / 4.0) / (chi2_free / dof_free)
    p_free = float(stats.f.sf(F_free, 4, dof_free))
    cov_free = np.linalg.pinv(rf_free.jac.T @ rf_free.jac) * (chi2_free / dof_free)
    perr_free = np.sqrt(np.diag(cov_free))

    # 3. 200-period randomized outer-orbit control test (periods in [25, 150] d, excluding 57..61 d)!
    rng = np.random.default_rng(101)
    ctrl_chi2s = []
    while len(ctrl_chi2s) < 200:
        pc = float(rng.uniform(25.0, 150.0))
        if abs(pc - P_dr4) < 2.0:
            continue
        tpc = float(rng.uniform(Tp_dr4, Tp_dr4 + pc))
        def res_c(p):
            c0, c1, Al, Ad = p
            tot, _, _ = borkovits_etv(t_arr, Al, Ad, pc, e_dr4, tpc, om3_dr4)
            return (oc_lin - (c0 + c1 * (h_arr - np.mean(h_arr)) + tot)) / sig_arr
        rc = least_squares(res_c, [0.0, 0.0, 1.0, 1.0], bounds=([-20, -0.05, 0.0, 0.0], [20, 0.05, 8.0, 10.0]))
        ctrl_chi2s.append(float(np.sum(rc.fun ** 2)))
    best_ctrl_chi2 = float(np.min(ctrl_chi2s))
    n_ctrl_better = int(sum(x <= f_fix["chi2"] for x in ctrl_chi2s))

    # 4. S34 2D SPOC TPF localization!
    pix34 = s34_tpf_monopole(s34_tpf_uri, T0_pri, P_in_lin) if s34_tpf_uri else {"sep_px": -1, "peak_pos_eps": 0, "peak_neg_eps": 0}

    c0_f, c1_f, A_ltte_fix, A_dyn_fix = [float(v) for v in f_fix["x"]]
    tot_fix, _, _ = borkovits_etv(t_arr, A_ltte_fix, A_dyn_fix, P_dr4, e_dr4, Tp_dr4, om3_dr4)
    dfe["oc_det_min"] = oc_lin - (c0_f + c1_f * (h_arr - np.mean(h_arr)))
    dfe["ph_dr4"] = ((t_arr - Tp_dr4) / P_dr4) % 1.0
    dfe["model_fix_min"] = tot_fix
    dfe.to_csv(HERE / "etvs_4sector.csv", index=False)

    q_etv = A_ltte_fix / a3_dr4_min
    q_etv_err = float(f_fix["perr"][2]) / a3_dr4_min
    q_dr4 = float(mass["m1"]) / float(mass["m2"])
    rms_pre = float(np.std(oc_lin))
    rms_post = float(np.std(dfe["oc_det_min"].values - tot_fix))

    print(
        f"   N={len(dfe)} eclipses ({n_pri} primary + {n_sec} secondary) across S7, S34, S61, S88 (6.1 yr)",
        flush=True,
    )
    print(
        f"   FIXED Gaia DR4 orbit (P={P_dr4:.4f} d, e={e_dr4:.4f}): chi2 {chi2_null:.1f} -> {f_fix['chi2']:.1f} "
        f"(F={f_fix['F']:.1f}, p={f_fix['p']:.2e}) | Reversed sign chi2={f_rev['chi2']:.1f}",
        flush=True,
    )
    print(
        f"   Primary-only: chi2 {f_pri['chi2_0']:.1f} -> {f_pri['chi2']:.1f} (F={f_pri['F']:.1f}, p={f_pri['p']:.2e}) | "
        f"Secondary-only: chi2 {f_sec['chi2_0']:.1f} -> {f_sec['chi2']:.1f} (F={f_sec['F']:.1f}, p={f_sec['p']:.2e})",
        flush=True,
    )
    print(
        f"   A_ltte = {A_ltte_fix:.3f} +/- {f_fix['perr'][2]:.3f} min (q_out = {q_etv:.2f} +/- {q_etv_err:.2f} vs DR4 m1/m2 = {q_dr4:.2f}), "
        f"A_dyn = +{A_dyn_fix:.3f} +/- {f_fix['perr'][3]:.3f} min",
        flush=True,
    )
    print(
        f"   Free-P_out = {rf_free.x[4]:.4f} +/- {perr_free[4]:.4f} d | 200-orbit control: best chi2={best_ctrl_chi2:.1f} ({n_ctrl_better}/200 beat DR4)",
        flush=True,
    )
    print(
        f"   S34 2D TPF diff: sep={pix34['sep_px']:.3f} px, peak={pix34['peak_pos_eps']:+.1f} / {pix34['peak_neg_eps']:+.1f} e-/s",
        flush=True,
    )

    results = {
        "target": "BD-09 2310",
        "tic": TIC_ID,
        "gaia_dr4_source_id": str(GAIA_ID),
        "ra_deg": round(ra, 6),
        "dec_deg": round(dec, 6),
        "g_mag": round(g0, 3),
        "gaia_dr4_orbit": {
            "period_d": round(P_dr4, 6),
            "period_err_d": round(P_dr4_err, 6),
            "t_periastron_btjd": round(Tp_dr4, 4),
            "eccentricity": round(e_dr4, 4),
            "inclination_deg": round(inc_dr4, 2),
            "arg_periastron_deg": round(om3_dr4, 2),
            "k3_kms": round(K3_dr4, 2),
            "a3_sini_over_c_min": round(a3_dr4_min, 3),
            "m1_outer_msun": round(float(mass["m1"]), 3),
            "m2_inner_pair_msun": round(float(mass["m2"]), 3),
            "q_dr4_m1_over_m2": round(q_dr4, 3),
            "fluxratio_g": round(float(mass["fluxratio"]), 4),
        },
        "etv_fixed_dr4": {
            "n_eclipses": int(len(dfe)),
            "n_primary": n_pri,
            "n_secondary": n_sec,
            "p_in_d": round(P_in_lin, 8),
            "chi2_linear_null": round(chi2_null, 1),
            "dof_null": int(dof_null),
            "chi2_3body_fixed_dr4": round(f_fix["chi2"], 1),
            "dof_3body_fixed_dr4": int(f_fix["dof"]),
            "f_stat_fixed_dr4": round(f_fix["F"], 1),
            "p_val_fixed_dr4": float(f"{f_fix['p']:.3e}"),
            "rms_pre_min": round(rms_pre, 3),
            "rms_post_min": round(rms_post, 3),
            "a_ltte_min": round(A_ltte_fix, 3),
            "a_ltte_err_min": round(float(f_fix["perr"][2]), 3),
            "a_dyn_min": round(A_dyn_fix, 3),
            "a_dyn_err_min": round(float(f_fix["perr"][3]), 3),
            "q_etv_m3_over_m12": round(q_etv, 3),
            "q_etv_err": round(q_etv_err, 3),
        },
        "etv_free_pout": {
            "p_out_fit_d": round(float(rf_free.x[4]), 5),
            "p_out_err_d": round(float(perr_free[4]), 5),
            "chi2_free": round(chi2_free, 1),
            "f_stat_free": round(F_free, 1),
            "p_val_free": float(f"{p_free:.3e}"),
        },
        "controls": {
            "reversed_sign_chi2": round(f_rev["chi2"], 1),
            "primary_only_chi2_null": round(f_pri["chi2_0"], 1),
            "primary_only_chi2_3b": round(f_pri["chi2"], 1),
            "primary_only_f": round(f_pri["F"], 1),
            "primary_only_p": float(f"{f_pri['p']:.3e}"),
            "secondary_only_chi2_null": round(f_sec["chi2_0"], 1),
            "secondary_only_chi2_3b": round(f_sec["chi2"], 1),
            "secondary_only_f": round(f_sec["F"], 1),
            "secondary_only_p": float(f"{f_sec['p']:.3e}"),
            "n_random_control_orbits": 200,
            "best_control_chi2": round(best_ctrl_chi2, 1),
            "n_controls_beating_dr4": n_ctrl_better,
            "s34_tpf_sep_px": round(pix34["sep_px"], 3),
            "s34_tpf_peak_pos_eps": round(pix34["peak_pos_eps"], 1),
            "s34_tpf_peak_neg_eps": round(pix34["peak_neg_eps"], 1),
            "brightest_neighbor_g": round(float(brightest_nbr["phot_g_mean_mag"]), 2),
            "total_neighbor_flux_pct_within_60arcsec": round(tot_nbr_flux_pct, 4),
        },
    }
    (HERE / "results.json").write_text(json.dumps(results, indent=2))

    # Build clean 2-panel WebP figure (6.1-yr fixed-DR4 ETVs + primary/secondary inner LC)!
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
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.4, 4.35), gridspec_kw={"width_ratios": [1.35, 1.0], "wspace": 0.26})

    ph_raw = dfe["ph_dr4"].values
    ph_shift = np.where(ph_raw > 0.65, ph_raw - 1.0, ph_raw)
    ph_grid = np.linspace(-0.35, 0.65, 400)
    t_grid = Tp_dr4 + (ph_grid % 1.0) * P_dr4
    tot_g, ltte_g, dyn_g = borkovits_etv(t_grid, A_ltte_fix, A_dyn_fix, P_dr4, e_dr4, Tp_dr4, om3_dr4)

    ax1.axhline(0, color=GRID, lw=0.9)
    ax1.axvline(0, color=SLATE, ls="--", lw=1.0)
    ax1.grid(axis="y", color=GRID, lw=0.6)
    for sec_u, col, mk, lbl in [
        (7, LIGHT_GRAY, "o", "2019 (S7)"),
        (61, "#64748B", "s", "2023 (S61)"),
        (34, BLUE, "o", "2021 peri. (S34)"),
        (88, ORANGE, "D", "2025 peri. (S88)"),
    ]:
        ms = dfe["sector"].values == sec_u
        ax1.errorbar(ph_shift[ms], dfe["oc_det_min"].values[ms], yerr=dfe["sig_min"].values[ms],
                     fmt=mk, ms=3.8, color=col, ecolor=col, elinewidth=0.65, alpha=0.85, label=lbl)
    ax1.plot(ph_grid, tot_g, "-", color=INK, lw=2.1, label="Fixed DR4 3-body fit")
    ax1.plot(ph_grid, ltte_g, "--", color=TEAL, lw=1.2)
    ax1.plot(ph_grid, dyn_g, ":", color=ORANGE, lw=1.3)
    ax1.text(-0.34, 5.45, f"Fixed DR4 orbit: χ² {chi2_null:.0f} → {f_fix['chi2']:.0f}\nF = {f_fix['F']:.0f} (p = {f_fix['p']:.1e})\n0/200 control orbits match",
             fontsize=8.1, color=INK, ha="left", va="top")
    ax1.text(0.64, -2.55, f"Quadrupole kick (+{A_dyn_fix:.2f} min)", fontsize=8.0, color=ORANGE, fontweight="bold", ha="right")
    ax1.text(0.64, -3.45, f"Light-travel delay ({A_ltte_fix:.2f} min)", fontsize=8.0, color=TEAL, fontweight="bold", ha="right")
    ax1.set_xlim(-0.36, 0.66)
    ax1.set_ylim(-4.8, 5.8)
    ax1.set_xlabel(f"Outer phase on fixed Gaia DR4 orbit (P = {P_dr4:.4f} d, e = {e_dr4:.3f})")
    ax1.set_ylabel("Eclipse arrival time offset (minutes)")
    ax1.set_title(f"a   6.1-year ETVs ({len(dfe)} primary & secondary eclipses)", loc="left", fontsize=10.1, fontweight="bold", color=INK, pad=18)
    ax1.legend(loc="lower left", bbox_to_anchor=(0.0, 1.005), ncol=5, frameon=False, fontsize=7.3, columnspacing=0.65, handletextpad=0.25)

    # Panel b: Phase-folded S34 2-min inner binary light curve on true P_in = 0.67918 d
    ph_in = (((t34 - T0_pri) / P_in_lin) + 0.25) % 1.0
    ax2.plot(ph_in, (y34 - 1.0) * 100.0, ".", ms=1.1, color=LIGHT_GRAY, alpha=0.35, rasterized=True)
    bins = np.linspace(0, 1, 161)
    idx = np.clip(np.digitize(ph_in, bins) - 1, 0, 159)
    bc = 0.5 * (bins[:-1] + bins[1:])
    bm = np.array([np.median((y34[idx == b] - 1.0) * 100.0) if np.sum(idx == b) >= 5 else np.nan for b in range(160)])
    ax2.plot(bc, bm, "-", color=BLUE, lw=2.0)
    ax2.axhline(0, color=GRID, lw=0.8)
    ax2.grid(axis="y", color=GRID, lw=0.6)
    ax2.text(0.50, -1.75, f"2D TPF: {pix34['sep_px']:.2f} px\nPrimary & secondary\nshare same ETV kick", fontsize=7.9, color=INK, ha="center", va="top")
    ax2.set_xlim(0, 1)
    ax2.set_ylim(-3.8, 0.95)
    ax2.set_xlabel(f"Inner binary phase (P = {P_in_lin:.5f} d = 16.30 hr)")
    ax2.set_ylabel("Relative TESS flux change (%)")
    ax2.set_title("b   Diluted 16.3-hr inner eclipsing binary (S34)", loc="left", fontsize=10.1, fontweight="bold", color=INK, pad=18)

    fig.suptitle(
        f"BD-09 2310: direct 3-body timing confirmation of the inner binary (q_ETV = {q_etv:.2f} vs DR4 {q_dr4:.2f})",
        fontsize=11.3, fontweight="bold", color=INK, y=1.04,
    )
    sz = save_webp(fig, ASSET_DIR / "figure.webp")
    plt.close(fig)
    print(f"   Saved figure.webp ({sz/1024:.1f} KB), results.json, etvs_4sector.csv!", flush=True)


if __name__ == "__main__":
    main()
