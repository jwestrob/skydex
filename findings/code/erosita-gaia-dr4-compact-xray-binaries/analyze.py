#!/usr/bin/env python3
"""
Standalone public-archive reproduction for four dynamically supported uncataloged
compact X-ray binaries cross-matched between eROSITA eRASS1 and ESA Gaia DR4
(plus confirmed neutron-star symbiotic positive control IGR J16194-2810).

Queries live public endpoints:
  - ESA Gaia DR4 TAP (gaia_source, nss_two_body_orbit, nss_masses)
  - HEASARC TAP (erass1main, erass1hard, nvss, sumss)
  - NASA MAST CAOM/TESS light curves (QLP / SPOC / TESS-SPOC)

Outputs:
  - results.json
  - compact_xray_binaries.csv
  - ../../assets/erosita-gaia-dr4-compact-xray-binaries/figure.webp
"""
from __future__ import annotations

import io
import json
import math
import pathlib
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
from astropy.io.votable import parse_single_table
from astropy.timeseries import LombScargle

HERE = pathlib.Path(__file__).resolve().parent
FINDING_ID = "erosita-gaia-dr4-compact-xray-binaries"
ASSETS_DIR = HERE.parents[1] / "assets" / FINDING_ID
ASSETS_DIR.mkdir(parents=True, exist_ok=True)

GAIA_TAP = "https://gea.esac.esa.int/tap-server/tap/sync"
HEASARC_TAP = "https://heasarc.gsfc.nasa.gov/xamin/vo/tap/sync"
MAST_URL = "https://mast.stsci.edu/api/v0/invoke"

TERRACOTTA = "#C85A32"
SLATE = "#1F5A7A"
TEAL = "#2A7F62"
GRAY_DARK = "#4A5560"
GRAY_MID = "#8A94A0"

TARGETS = [
    {
        "role": "tier1_discovery",
        "label": "1eRASS J160601.2-400651",
        "alt_name": "Gaia DR4 5996887295822366976",
        "source_id": 5996887295822366976,
        "erass_name": "1eRASS J160601.2-400651",
        "check_tess": True,
        "qlp_uri": "mast:HLSP/qlp/s0012/0000/0000/6988/4655/hlsp_qlp_tess_ffi_s0012-0000000069884655_tess_v01_llc.fits",
        "class_desc": "Ultra-massive ONe WD or low-mass NS + active K-dwarf (202 pc)",
    },
    {
        "role": "tier1_discovery",
        "label": "1eRASS J092639.2-471919",
        "alt_name": "2MASS J09263914-4719218",
        "source_id": 5422389996390004096,
        "erass_name": "1eRASS J092639.2-471919",
        "check_tess": False,
        "qlp_uri": None,
        "class_desc": "Symbiotic X-ray binary candidate (NS twin of IGR J16194-2810, 2.46 kpc)",
    },
    {
        "role": "tier1_discovery",
        "label": "1eRASS J035351.7-125506",
        "alt_name": "Gaia DR4 5111424640348386944",
        "source_id": 5111424640348386944,
        "erass_name": "1eRASS J035351.7-125506",
        "check_tess": True,
        "qlp_uri": "mast:HLSP/qlp/s0005/0000/0002/7945/5062/hlsp_qlp_tess_ffi_s0005-0000000279455062_tess_v01_llc.fits",
        "class_desc": "Post-common-envelope dark CO white dwarf + active M-dwarf (40.7 pc)",
    },
    {
        "role": "tier1_discovery",
        "label": "1eRASS J111212.6-523943",
        "alt_name": "HD 97448",
        "source_id": 5347712609748531200,
        "erass_name": "1eRASS J111212.6-523943",
        "check_tess": True,
        "qlp_uri": "mast:HLSP/qlp/s0063/0000/0000/8178/8977/hlsp_qlp_tess_ffi_s0063-0000000081788977_tess_v01_llc.fits",
        "class_desc": "Dark massive white dwarf + tidally distorted hard-X-ray giant (359 pc)",
    },
    {
        "role": "positive_control",
        "label": "IGR J16194-2810",
        "alt_name": "1eRASS J161933.3-280738",
        "source_id": 6039227323926220544,
        "erass_name": "1eRASS J161933.3-280738",
        "check_tess": False,
        "qlp_uri": None,
        "class_desc": "Confirmed neutron-star symbiotic X-ray binary (positive control)",
    },
    {
        "role": "rejected_triple_control",
        "label": "1eRASS J151934.7-141629",
        "alt_name": "TYC 5606-953-1",
        "source_id": 6308107498013839360,
        "erass_name": "1eRASS J151934.7-141629",
        "check_tess": True,
        "qlp_uri": "mast:HLSP/qlp/s0091/0000/0003/0837/8173/hlsp_qlp_tess_ffi_s0091-0000000308378173_tess_v01_llc.fits",
        "class_desc": "Rejected inner K+K hierarchical triple (1.839 d TESS modulation)",
    },
]


def gaia_query_csv(adql: str, retries: int = 8) -> pd.DataFrame:
    data = urllib.parse.urlencode({
        "REQUEST": "doQuery",
        "LANG": "ADQL",
        "FORMAT": "csv",
        "QUERY": adql,
    }).encode("utf-8")
    last_err = ""
    for attempt in range(retries):
        try:
            req = urllib.request.Request(GAIA_TAP, data=data, headers={"User-Agent": "skydex-repro/1.0"})
            with urllib.request.urlopen(req, timeout=60) as resp:
                txt = resp.read().decode("utf-8", errors="replace")
            if txt.lstrip().startswith("<") or not txt.strip():
                last_err = txt[:200]
                time.sleep(3.0 + 2.5 * attempt)
                continue
            return pd.read_csv(io.StringIO(txt))
        except Exception as exc:
            last_err = str(exc)
            time.sleep(3.0 + 2.5 * attempt)
    raise RuntimeError(f"Gaia DR4 TAP failed: {last_err}")


def heasarc_query(adql: str, retries: int = 4) -> pd.DataFrame:
    data = urllib.parse.urlencode({"REQUEST": "doQuery", "LANG": "ADQL", "QUERY": adql}).encode("utf-8")
    last_err = ""
    for attempt in range(retries):
        try:
            req = urllib.request.Request(HEASARC_TAP, data=data, headers={"User-Agent": "skydex-repro/1.0"})
            with urllib.request.urlopen(req, timeout=60) as resp:
                raw = resp.read()
            if b'value="ERROR"' in raw[:3000]:
                last_err = raw[:400].decode("utf-8", errors="replace")
                time.sleep(2.0 * (attempt + 1))
                continue
            return parse_single_table(io.BytesIO(raw)).to_table().to_pandas()
        except Exception as exc:
            last_err = str(exc)
            time.sleep(2.0 * (attempt + 1))
    raise RuntimeError(f"HEASARC TAP failed: {last_err}")


def mast_query(service: str, params: dict, retries: int = 3) -> list[dict]:
    payload = urllib.parse.urlencode({"request": json.dumps({"service": service, "format": "json", "params": params})}).encode("utf-8")
    for attempt in range(retries):
        try:
            req = urllib.request.Request(MAST_URL, data=payload, headers={"User-Agent": "skydex-repro/1.0"})
            with urllib.request.urlopen(req, timeout=35) as resp:
                return json.loads(resp.read().decode("utf-8")).get("data", [])
        except Exception:
            time.sleep(2.0 * (attempt + 1))
    return []


def parse_tess_fits(raw: bytes, prod_label: str) -> tuple[np.ndarray, np.ndarray, str, dict[str, float]] | None:
    with fits.open(io.BytesIO(raw)) as hdul:
        d = hdul[1].data
        cols = [c.upper() for c in d.columns.names]
        t = np.asarray(d["TIME"], dtype=float)
        for colname in ("PDCSAP_FLUX", "SAP_FLUX", "KSPSAP_FLUX"):
            if colname in cols:
                f = np.asarray(d[colname], dtype=float)
                break
        else:
            return None
        q = np.asarray(d["QUALITY"], dtype=int) if "QUALITY" in cols else np.zeros(len(t), dtype=int)
        ok = np.isfinite(t) & np.isfinite(f) & (f > 0) & (q == 0)
        if ok.sum() < 50:
            return None
        extra: dict[str, float] = {}
        if "KSPSAP_FLUX" in cols:
            fk = np.asarray(d["KSPSAP_FLUX"], dtype=float)
            okk = np.isfinite(t) & np.isfinite(fk) & (fk > 0) & (q == 0)
            if okk.sum() >= 50:
                fkn = fk[okk] / np.median(fk[okk])
                extra["kspsap_amp_p5_p95"] = float(np.percentile(fkn, 95) - np.percentile(fkn, 5))
                extra["kspsap_min_flux_p05"] = float(np.percentile(fkn, 0.5))
        return t[ok], f[ok] / np.median(f[ok]), prod_label, extra


def fetch_tess_lc(ra: float, dec: float, qlp_uri: str | None = None) -> tuple[np.ndarray, np.ndarray, str, dict[str, float]] | None:
    if qlp_uri:
        dl_url = "https://mast.stsci.edu/api/v0.1/Download/file?" + urllib.parse.urlencode({"uri": qlp_uri})
        for attempt in range(3):
            try:
                req = urllib.request.Request(dl_url, headers={"User-Agent": "skydex-repro/1.0"})
                with urllib.request.urlopen(req, timeout=30) as resp:
                    raw = resp.read()
                if len(raw) > 5000:
                    parsed = parse_tess_fits(raw, "QLP:" + qlp_uri.rsplit("/", 1)[-1])
                    if parsed is not None:
                        return parsed
            except Exception:
                time.sleep(1.5 * (attempt + 1))
    obs = mast_query(
        "Mast.Caom.Filtered.Position",
        {
            "columns": "obs_id,obsid,obs_collection,provenance_name,t_min,t_max",
            "filters": [
                {"paramName": "obs_collection", "values": ["TESS", "HLSP"]},
                {"paramName": "dataproduct_type", "values": ["timeseries"]},
            ],
            "position": f"{ra:.6f}, {dec:.6f}, 0.004",
        },
    )
    if not obs:
        return None
    pref = {"QLP": 0, "TESS-SPOC": 1, "SPOC": 2}
    obs_sorted = sorted(obs, key=lambda x: pref.get(str(x.get("provenance_name", "")), 9))
    for o in obs_sorted[:3]:
        prods = mast_query("Mast.Caom.Products", {"obsid": str(o.get("obsid"))})
        lc_prods = [p for p in prods if str(p.get("productFilename", "")).endswith(("_lc.fits", "lc.fits"))]
        for lp in lc_prods[:1]:
            uri = lp.get("dataURI")
            if not uri:
                continue
            dl_url = "https://mast.stsci.edu/api/v0.1/Download/file?" + urllib.parse.urlencode({"uri": uri})
            try:
                req = urllib.request.Request(dl_url, headers={"User-Agent": "skydex-repro/1.0"})
                with urllib.request.urlopen(req, timeout=30) as resp:
                    raw = resp.read()
                if len(raw) > 5000:
                    parsed = parse_tess_fits(raw, f"{o.get('provenance_name')}:{lp['productFilename']}")
                    if parsed is not None:
                        return parsed
            except Exception:
                continue
    return None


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
    raise RuntimeError(f"Could not compress {out_path} below {max_bytes} bytes")


def clean_json(obj: Any) -> Any:
    if isinstance(obj, dict):
        return {k: clean_json(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [clean_json(v) for v in obj]
    if isinstance(obj, (np.floating, float)):
        v = float(obj)
        if math.isnan(v) or math.isinf(v):
            return None
        return v if (v != 0.0 and abs(v) < 1e-3) else round(v, 8)
    if isinstance(obj, (np.integer, int)):
        return int(obj)
    return obj


def main() -> None:
    sids = [t["source_id"] for t in TARGETS]
    id_str = ",".join(str(s) for s in sids)

    print("1. Querying ESA Gaia DR4 TAP (gaia_source, nss_two_body_orbit, nss_masses)...")
    df_gs = gaia_query_csv(
        f"SELECT source_id, ra, dec, parallax, parallax_error, phot_g_mean_mag, bp_rp, ruwe, rv_assumed_sb2 "
        f"FROM gaiadr4.gaia_source WHERE source_id IN ({id_str})"
    ).set_index("source_id")

    df_nss = gaia_query_csv(
        f"SELECT source_id, solution_type, period, period_error, eccentricity, eccentricity_error, "
        f"inclination, inclination_error, semi_major_axis, semi_major_axis_error, "
        f"semi_amplitude_primary, semi_amplitude_primary_error, significance, gof, rv_n_good_obs_primary, "
        f"conf_spectro_period, bootstrap_probability "
        f"FROM gaiadr4.nss_two_body_orbit WHERE source_id IN ({id_str})"
    )

    df_m = gaia_query_csv(
        f"SELECT source_id, m1, m1_lower, m1_upper, m2, m2_lower, m2_upper, "
        f"fluxratio, fluxratio_lower, fluxratio_upper, combination_method "
        f"FROM gaiadr4.nss_masses WHERE source_id IN ({id_str})"
    ).drop_duplicates("source_id").set_index("source_id")

    print("2. Querying HEASARC TAP (erass1main + erass1hard)...")
    names_sql = ",".join(f"'{t['erass_name']}'" for t in TARGETS)
    df_em = heasarc_query(
        f"SELECT name, ra, dec, b0_detect_likelihood, b1_counts, b1_flux, p1_flux, p2_flux, p3_flux, p4_flux, p4_detect_likelihood "
        f"FROM erass1main WHERE name IN ({names_sql})"
    ).drop_duplicates("name").set_index("name")

    df_eh = heasarc_query(
        f"SELECT name, ra, dec, b1_flux, b1_detect_likelihood, b2_flux, b2_detect_likelihood, b3_flux, b3_detect_likelihood, b3_counts "
        f"FROM erass1hard WHERE name IN ({names_sql})"
    ).drop_duplicates("name").set_index("name")

    records = []
    tess_folded = {}
    for t in TARGETS:
        sid = t["source_id"]
        gs = df_gs.loc[sid]
        nss_rows = df_nss[df_nss["source_id"] == sid]
        m_row = df_m.loc[sid] if sid in df_m.index else None
        em_row = df_em.loc[t["erass_name"]] if t["erass_name"] in df_em.index else None
        eh_row = df_eh.loc[t["erass_name"]] if t["erass_name"] in df_eh.index else None

        d_pc = 1000.0 / float(gs["parallax"])
        M_G = float(gs["phot_g_mean_mag"]) - 5.0 * math.log10(d_pc / 10.0)

        # Pick SB1 / AstroSpectroSB1 / Orbital primary orbit metrics
        sb1 = nss_rows[nss_rows["solution_type"].isin(["SB1", "AstroSpectroSB1"])]
        orb = nss_rows[nss_rows["solution_type"].isin(["Orbital", "OrbitalAlternative", "AstroSpectroSB1"])]
        p_sb1 = float(sb1.iloc[0]["period"]) if len(sb1) else None
        p_orb = float(orb.iloc[0]["period"]) if len(orb) else None
        p_ref = p_sb1 if p_sb1 is not None else p_orb
        ecc = float(sb1.iloc[0]["eccentricity"]) if len(sb1) else (float(orb.iloc[0]["eccentricity"]) if len(orb) else None)
        k1 = float(sb1.iloc[0]["semi_amplitude_primary"]) if len(sb1) and pd.notna(sb1.iloc[0]["semi_amplitude_primary"]) else None
        incl = float(orb.iloc[0]["inclination"]) if len(orb) and pd.notna(orb.iloc[0]["inclination"]) else None
        incl_err = float(orb.iloc[0]["inclination_error"]) if len(orb) and pd.notna(orb.iloc[0]["inclination_error"]) else None
        sig_sb1 = float(sb1.iloc[0]["significance"]) if len(sb1) else float(orb.iloc[0]["significance"])
        dp_sec = abs(p_sb1 - p_orb) * 86400.0 if (p_sb1 is not None and p_orb is not None and len(nss_rows) >= 2) else None

        # X-ray fluxes and hardness
        flux_tot = None
        flux_hard = None
        hard_frac = None
        b3_over_b2 = None
        if eh_row is not None:
            b1 = float(eh_row["b1_flux"]) if pd.notna(eh_row["b1_flux"]) else 0.0
            b2 = float(eh_row["b2_flux"]) if pd.notna(eh_row["b2_flux"]) else 0.0
            b3 = float(eh_row["b3_flux"]) if pd.notna(eh_row["b3_flux"]) else 0.0
            flux_tot = b1 + b2 + b3
            flux_hard = b3
            hard_frac = b3 / flux_tot if flux_tot > 0 else 0.0
            b3_over_b2 = b3 / b2 if b2 > 0 else None
        elif em_row is not None:
            flux_tot = float(em_row["b1_flux"]) if pd.notna(em_row["b1_flux"]) else 0.0
            p4 = float(em_row["p4_flux"]) if pd.notna(em_row["p4_flux"]) else 0.0
            flux_hard = p4
            hard_frac = p4 / (flux_tot + p4) if (flux_tot + p4) > 0 else 0.0

        d_cm = d_pc * 3.085677581e18
        Lx = 4.0 * math.pi * d_cm * d_cm * flux_tot if flux_tot is not None else None

        # TESS check
        tess_info = None
        if t["check_tess"]:
            print(f"3. Checking NASA MAST TESS light curve for {t['label']}...")
            res = fetch_tess_lc(float(gs["ra"]), float(gs["dec"]), t.get("qlp_uri"))
            if res is not None:
                tt, ff, prod, extra_tess = res
                p5, p95 = np.percentile(ff, [5, 95])
                min_f = float(np.percentile(ff, 0.5))
                amp = float(p95 - p5)
                ls = LombScargle(tt, ff)
                span = float(tt.max() - tt.min())
                freq = np.linspace(max(1.0 / span, 0.04), 5.0, 25_000)
                pwr = ls.power(freq)
                p_best = float(1.0 / freq[int(np.argmax(pwr))])
                tess_info = {
                    "product": prod,
                    "n_points": int(len(tt)),
                    "span_days": span,
                    "amp_p5_p95": amp,
                    "min_flux_p05": min_f,
                    "ls_best_period_d": p_best,
                    "ls_best_power": float(pwr.max()),
                    **extra_tess,
                }
                if p_ref is not None and p_ref < 30.0:
                    ph = (tt / p_ref) % 1.0
                    bins = np.linspace(0.0, 1.0, 25)
                    bx, by = [], []
                    for bi in range(24):
                        m = (ph >= bins[bi]) & (ph < bins[bi + 1])
                        if m.sum() >= 3:
                            bx.append(float(0.5 * (bins[bi] + bins[bi + 1])))
                            by.append(float(np.median(ff[m])))
                    tess_folded[sid] = (np.array(bx), np.array(by))

        rec = {
            "role": t["role"],
            "erass_name": t["erass_name"],
            "label": t["label"],
            "alt_name": t["alt_name"],
            "gaia_dr4_source_id": str(sid),
            "ra_deg": float(gs["ra"]),
            "dec_deg": float(gs["dec"]),
            "distance_pc": d_pc,
            "g_mag": float(gs["phot_g_mean_mag"]),
            "M_G": M_G,
            "bp_rp": float(gs["bp_rp"]),
            "solution_types": "+".join(sorted(nss_rows["solution_type"].astype(str).unique())),
            "period_d": p_ref,
            "period_sb1_d": p_sb1,
            "period_orb_d": p_orb,
            "dual_orbit_diff_sec": dp_sec,
            "eccentricity": ecc,
            "k1_kms": k1,
            "incl_deg": incl,
            "incl_err_deg": incl_err,
            "significance": sig_sb1,
            "m1_msun": float(m_row["m1"]) if m_row is not None and pd.notna(m_row["m1"]) else None,
            "m2_msun": float(m_row["m2"]) if m_row is not None and pd.notna(m_row["m2"]) else None,
            "m2_lower_msun": float(m_row["m2_lower"]) if m_row is not None and pd.notna(m_row["m2_lower"]) else None,
            "m2_upper_msun": float(m_row["m2_upper"]) if m_row is not None and pd.notna(m_row["m2_upper"]) else None,
            "fluxratio": float(m_row["fluxratio"]) if m_row is not None and pd.notna(m_row["fluxratio"]) else None,
            "fluxratio_lower": float(m_row["fluxratio_lower"]) if m_row is not None and pd.notna(m_row["fluxratio_lower"]) else None,
            "fluxratio_upper": float(m_row["fluxratio_upper"]) if m_row is not None and pd.notna(m_row["fluxratio_upper"]) else None,
            "xray_flux_erg_s_cm2": flux_tot,
            "xray_hard_flux_erg_s_cm2": flux_hard,
            "xray_hard_fraction": hard_frac,
            "b3_over_b2": b3_over_b2,
            "Lx_erg_s": Lx,
            "tess": tess_info,
            "class_desc": t["class_desc"],
        }
        records.append(rec)

    # Save tidy CSV
    flat_rows = []
    for r in records:
        row = {k: v for k, v in r.items() if k != "tess"}
        if r["tess"]:
            row["tess_product"] = r["tess"]["product"]
            row["tess_n_points"] = r["tess"]["n_points"]
            row["tess_amp_p5_p95"] = r["tess"]["amp_p5_p95"]
            row["tess_min_flux_p05"] = r["tess"]["min_flux_p05"]
            row["tess_ls_best_period_d"] = r["tess"]["ls_best_period_d"]
        flat_rows.append(row)
    pd.DataFrame(flat_rows).to_csv(HERE / "compact_xray_binaries.csv", index=False)

    # Build clean 2-panel figure (<= 144 KB WebP)
    mpl.rcParams.update({
        "figure.facecolor": "#FFFFFF",
        "axes.facecolor": "#FFFFFF",
        "savefig.facecolor": "#FFFFFF",
        "font.family": "sans-serif",
        "font.sans-serif": ["Helvetica", "DejaVu Sans", "Arial"],
        "font.size": 9.8,
        "axes.labelsize": 10.0,
        "axes.titlesize": 10.8,
        "axes.titleweight": "bold",
        "axes.edgecolor": "#4A5560",
        "axes.linewidth": 0.9,
        "xtick.color": "#333A42",
        "ytick.color": "#333A42",
        "text.color": "#1E242B",
        "axes.spines.top": False,
        "axes.spines.right": False,
        "legend.frameon": False,
    })

    fig, (ax_a, ax_b) = plt.subplots(1, 2, figsize=(14.2, 5.4), gridspec_kw={"width_ratios": [1.02, 1.08], "wspace": 0.27})

    rec_by_sid = {int(r["gaia_dr4_source_id"]): r for r in records}

    # Panel A: X-ray hardness vs L_X
    ax_a.axvspan(1.6e32, 7e33, ymin=0.45, ymax=0.98, color="#FCF3EE", alpha=0.80, zorder=1)
    ax_a.text(5.8e33, 0.99, "Absorbed hard-X-ray\naccretion regime",
              fontsize=8.3, color="#8C3B1E", fontweight="bold", va="top", ha="right")

    pts_a = [
        (5422389996390004096, "1eRASS J092639.2-471919\nUncataloged SyXB candidate\n(205 d, 1.57 $M_\\odot$, b3/b2 = 3.6)",
         TERRACOTTA, "o", 125, (1.1e32, 0.78), "right"),
        (6039227323926220544, "IGR J16194-2810\nConfirmed NS SyXB\n(positive control)",
         SLATE, "D", 92, (2.0e33, 0.34), "center"),
        (5347712609748531200, "HD 97448 (18.7 d)\nDark 1.11 $M_\\odot$ WD\n(TESS 3.3% ellipsoidal)",
         TEAL, "s", 88, (2.2e32, 0.14), "left"),
        (5996887295822366976, "1eRASS J160601.2-400651\nDark 1.27 $M_\\odot$ ONe WD / NS\n(no TESS eclipses, i = 92 deg)",
         TERRACOTTA, "*", 210, (2.8e30, 0.56), "left"),
        (5111424640348386944, "1eRASS J035351.7-125506\n41 pc CO WD + M dwarf\n(soft coronal X-rays)",
         TEAL, "o", 88, (2.6e29, 0.18), "left"),
    ]
    for sid, lbl, col, mk, sz, xyt, ha in pts_a:
        r = rec_by_sid[sid]
        lx = r["Lx_erg_s"]
        hr = r["xray_hard_fraction"]
        ax_a.scatter([lx], [hr], s=sz, color=col, marker=mk, edgecolor="#FFFFFF", lw=1.0, zorder=6)
        ax_a.annotate(lbl, xy=(lx, hr), xytext=xyt,
                      fontsize=8.0, fontweight="bold" if col == TERRACOTTA else "normal",
                      color=col, ha=ha, va="center",
                      arrowprops=dict(arrowstyle="->", color=col, lw=1.05, shrinkA=2, shrinkB=6))

    ax_a.set_xscale("log")
    ax_a.set_xlim(1.5e28, 7.0e33)
    ax_a.set_ylim(-0.04, 1.05)
    ax_a.set_xlabel("X-ray luminosity, $L_X$ (0.2-5 keV, erg s$^{-1}$)")
    ax_a.set_ylabel("Hard X-ray flux fraction (2.3-5.0 keV / total)")
    ax_a.set_title("A. X-ray hardness separates absorbed accretors", loc="left", pad=10)
    ax_a.grid(True, which="major", ls=":", alpha=0.25, color=GRAY_MID)

    # Panel B: Companion mass m2 vs optical light fraction F2 / F1
    m_grid = np.linspace(0.42, 2.15, 200)
    fr_ms = (m_grid / 0.85) ** 4.0
    fr_tr = 2.0 * ((0.5 * m_grid) / 0.85) ** 4.0
    ax_b.plot(m_grid, fr_ms, ls="--", color=GRAY_DARK, lw=1.3, alpha=0.75, zorder=2)
    ax_b.plot(m_grid, fr_tr, ls=":", color=GRAY_DARK, lw=1.4, alpha=0.80, zorder=2)
    ax_b.text(0.79, 0.56, "Single main-sequence star\n(0.85 $M_\\odot$ primary)", fontsize=7.9, color=GRAY_DARK, ha="left", va="center")
    ax_b.text(1.30, 0.58, "Equal-mass inner triple\n(two M/2 dwarfs)", fontsize=7.9, color=GRAY_DARK, ha="left", va="center")
    ax_b.axhspan(-0.02, 0.085, color="#EEF6F3", alpha=0.85, zorder=1)
    ax_b.text(2.05, 0.008, "Dark compact-object zone\n(companion < 8% of optical light)",
              fontsize=8.0, color=TEAL, fontweight="bold", ha="right", va="bottom")

    pts_b = [
        (5996887295822366976, "1eRASS J160601.2-400651\n1.27 $M_\\odot$, 2% light, 2.75 d\n(no TESS eclipses, i = 92 deg;\nultra-massive WD or NS)",
         TERRACOTTA, "*", (1.44, 0.43), "center"),
        (5111424640348386944, "1eRASS J035351.7-125506\n0.62 $M_\\odot$, 6% light, 2.05 d\n(41 pc CO white dwarf)",
         TEAL, "o", (0.71, 0.30), "left"),
        (5347712609748531200, "HD 97448 (18.7 d)\n1.11 $M_\\odot$, 5% light\n(TESS ellipsoidal WD)",
         TEAL, "s", (0.95, 0.175), "center"),
        (5422389996390004096, "1eRASS J092639.2-471919\n1.57 $M_\\odot$ SyXB (M-giant donor)",
         TERRACOTTA, "o", (2.05, 0.31), "right"),
        (6308107498013839360, "1eRASS J151934.7-141629\n1.52 $M_\\odot$ (rejected: 1.84 d triple)",
         GRAY_DARK, "x", (2.05, 0.145), "right"),
    ]
    for sid, lbl, col, mk, xyt, ha in pts_b:
        r = rec_by_sid[sid]
        m2, m2_lo, m2_up = r["m2_msun"], r["m2_lower_msun"], r["m2_upper_msun"]
        fr, fr_up = r["fluxratio"], r["fluxratio_upper"]
        fr_lo = r["fluxratio_lower"] if r["fluxratio_lower"] is not None else max(0.0, fr - (fr_up - fr))
        xerr = [[max(0.0, m2 - m2_lo)], [max(0.0, m2_up - m2)]]
        yerr = [[max(0.0, fr - max(0.0, fr_lo))], [max(0.0, fr_up - fr)]]
        sz = 220 if mk == "*" else (92 if mk != "x" else 70)
        ax_b.errorbar([m2], [fr], xerr=xerr, yerr=yerr, fmt="none", ecolor=col, elinewidth=1.2, capsize=2.4, alpha=0.82, zorder=5)
        if mk == "x":
            ax_b.scatter([m2], [fr], s=sz, color=col, marker=mk, linewidths=2.0, zorder=6)
        else:
            ax_b.scatter([m2], [fr], s=sz, color=col, marker=mk, edgecolor="#FFFFFF", lw=0.9, zorder=6)
        ax_b.annotate(lbl, xy=(m2, fr), xytext=xyt,
                      fontsize=7.9, fontweight="bold" if col == TERRACOTTA else "normal",
                      color=col, ha=ha, va="center",
                      arrowprops=dict(arrowstyle="->", color=col, lw=1.05, shrinkA=2, shrinkB=6))

    ax_b.set_xlim(0.44, 2.08)
    ax_b.set_ylim(-0.02, 0.65)
    ax_b.set_xlabel("Gaia DR4 companion mass, $m_2$ ($M_\\odot$)")
    ax_b.set_ylabel("Companion optical light fraction ($F_2 / F_1$)")
    ax_b.set_title("B. Gaia DR4 flux ratios isolate dark compact objects", loc="left", pad=10)
    ax_b.grid(True, ls=":", alpha=0.25, color=GRAY_MID)

    fig.suptitle("Four uncataloged compact X-ray binaries from eROSITA eRASS1 and Gaia DR4",
                 fontsize=13.0, fontweight="bold", y=0.98)
    fig.text(0.5, 0.922,
             "Hard X-ray spectra isolate an absorbed symbiotic neutron-star twin, while dual orbits and flux ratios prove three dark compact companions",
             fontsize=9.5, color=GRAY_DARK, ha="center")
    fig.subplots_adjust(top=0.81, bottom=0.13, left=0.06, right=0.985)

    fig_path = ASSETS_DIR / "figure.webp"
    nbytes = save_webp(fig, fig_path)

    # Interactive plot points (m2 vs fluxratio for Tier 1 + MS curve)
    tier1_pts = [
        [round(float(r["m2_msun"]), 3), round(float(r["fluxratio"]), 4)]
        for r in records if r["role"] == "tier1_discovery" and r["m2_msun"] is not None
    ]
    ms_curve = [[round(float(m), 3), round(float((m / 0.85) ** 4.0), 4)] for m in np.linspace(0.45, 0.85, 25)]
    tr_curve = [[round(float(m), 3), round(float(2.0 * ((0.5 * m) / 0.85) ** 4.0), 4)] for m in np.linspace(0.60, 1.40, 25)]

    out = clean_json({
        "finding_id": FINDING_ID,
        "records": records,
        "viewer_series": {
            "tier1_compact_binaries": tier1_pts,
            "single_ms_prediction": ms_curve,
            "equal_mass_inner_triple": tr_curve,
        },
        "figure_bytes": nbytes,
    })
    (HERE / "results.json").write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(f"DONE {FINDING_ID}: {len(records)} systems audited, figure = {nbytes/1024:.1f} KB")


if __name__ == "__main__":
    main()
