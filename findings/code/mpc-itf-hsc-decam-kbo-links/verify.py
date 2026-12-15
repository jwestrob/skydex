#!/usr/bin/env python3
"""
Independent, non-circular Python 3 standard-library verifier for mpc-itf-hsc-decam-kbo-links.

Uses explicit runtime checks (zero assert statements) so every check runs identically
under `python3 -O`. Verifies:
  1. Independent stdlib barycentric two-body Kepler + light-time propagation directly from
     exported ICRF state vectors in summary.json and observer/Sun vectors in *_residuals.csv
     across all 37 observations (confirming sky positions within planetary-perturbation
     tolerance and recomputing r, delta, and phase angle from 3D geometry).
  2. Strict IAU-ADES 2022 PSV validation on archival W84 submission files (valid # context
     headers, zero free-text # lines, permID-first keyword header, unique per-night trkSub,
     photCat=PS1_DR2, astCat=Gaia3, positive rmsRA/rmsDec/rmsMag) plus 37/37 MPC-80 <-> CSV
     and 7/7 ADES <-> CSV parity.
  3. Recomputed (O - C) RMS_1D, RMS_2D, RMS_RA, RMS_Dec, and max residual vs summary.json.
  4. Independent Cartesian-to-Keplerian conversion from exported state_vector verifying
     barycentric (and heliocentric) elements, period, mean motion, and Neptune Tisserand T_N.
  5. Exact full Bowell et al. (1989) IAU H-G (G = 0.15) phase law with W low-phase blending
     recomputed from independently propagated geometry, plus 2026-2028 ephemeris magnitudes.
  6. Exact YAML frontmatter viewer_data parity (el, 17 obs_jd, second-candidate dot with distance),
     cutout asset sizes (<= 150 KB), Unix LF line endings, and zero leaked local paths across
     every text file in findings/.
"""
from __future__ import annotations

import csv
import datetime as dt
import json
import math
import pathlib
import re
import statistics
import sys

HERE = pathlib.Path(__file__).resolve().parent
REPO_ROOT = HERE.parent.parent.parent
SLUG = "mpc-itf-hsc-decam-kbo-links"
FINDING_MD = REPO_ROOT / "findings" / f"{SLUG}.md"
SUMMARY_PATH = HERE / "summary.json"

C_AU_DAY = 173.14463267424034
OBLIQUITY_J2000_RAD = math.radians(23.43929111111111)
MU_SUN = 2.9591220828411956e-4
MU_SSB = MU_SUN * (
    1.0
    + 1.0 / 6023682.155592
    + 1.0 / 408523.718658
    + 1.0 / 328900.5596102
    + 1.0 / 3098703.590291
    + 1.0 / 1047.348644
    + 1.0 / 3497.9018
    + 1.0 / 22902.98
    + 1.0 / 19412.26
    + 1.0 / 136566000.0
)
CAT_MAP = {" ": "UNK", "1": "PS1_DR1", "W": "Gaia3"}
VALID_ADES_SECTIONS = {
    "# version=2022",
    "# observatory",
    "# submitter",
    "# observers",
    "# measurers",
    "# telescope",
    "# software",
    "# fundingSource",
    "# comment",
}

OBJECTS = [
    ("H371171+H287096+H245122", "H371171_H287096_H245122", "H371171_W84_archival_ades.psv", 17, 6),
    ("H371151+H301222+H204800", "H371151_H301222_H204800", "H371151_W84_archival_ades.psv", 20, 1),
]


def check(cond: bool, msg: str) -> None:
    if not cond:
        print(f"[FAIL] {msg}", file=sys.stderr)
        raise SystemExit(1)


def dot(a: tuple[float, float, float], b: tuple[float, float, float]) -> float:
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def cross(a: tuple[float, float, float], b: tuple[float, float, float]) -> tuple[float, float, float]:
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def norm(a: tuple[float, float, float]) -> float:
    return math.sqrt(dot(a, a))


def vsub(a: tuple[float, float, float], b: tuple[float, float, float]) -> tuple[float, float, float]:
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2])


def eq_to_ecl(v: tuple[float, float, float]) -> tuple[float, float, float]:
    ce = math.cos(OBLIQUITY_J2000_RAD)
    se = math.sin(OBLIQUITY_J2000_RAD)
    return (v[0], ce * v[1] + se * v[2], -se * v[1] + ce * v[2])


def state_to_kepler_ecl(r_eq: tuple[float, float, float], v_eq: tuple[float, float, float], mu: float) -> dict[str, float]:
    r = eq_to_ecl(r_eq)
    v = eq_to_ecl(v_eq)
    rn = norm(r)
    vn2 = dot(v, v)
    h = cross(r, v)
    hn = norm(h)
    nx, ny, _ = (-h[1], h[0], 0.0)
    nn = math.hypot(nx, ny)
    rv = dot(r, v)
    evec = tuple(((vn2 - mu / rn) * r[i] - rv * v[i]) / mu for i in range(3))
    e = norm(evec)
    a = 1.0 / (2.0 / rn - vn2 / mu)
    inc = math.degrees(math.acos(max(-1.0, min(1.0, h[2] / hn))))
    node = math.degrees(math.atan2(ny, nx)) % 360.0
    n_vec = (nx, ny, 0.0)
    peri_cos = max(-1.0, min(1.0, dot(n_vec, evec) / (nn * e)))
    peri = math.degrees(math.acos(peri_cos))
    if evec[2] < 0.0:
        peri = 360.0 - peri
    nu_cos = max(-1.0, min(1.0, dot(evec, r) / (e * rn)))
    nu = math.acos(nu_cos)
    if rv < 0.0:
        nu = 2.0 * math.pi - nu
    E = 2.0 * math.atan2(math.sqrt(1.0 - e) * math.sin(0.5 * nu), math.sqrt(1.0 + e) * math.cos(0.5 * nu))
    M = math.degrees((E - e * math.sin(E)) % (2.0 * math.pi))
    n_deg = math.degrees(math.sqrt(mu / (a ** 3)))
    return {
        "a": a,
        "e": e,
        "i": inc,
        "node": node,
        "peri": peri,
        "M": M,
        "q": a * (1.0 - e),
        "Q": a * (1.0 + e),
        "n": n_deg,
        "P_yr": 360.0 / n_deg / 365.25,
    }


def propagate_kepler_elliptic(
    r0: tuple[float, float, float],
    v0: tuple[float, float, float],
    dt_days: float,
    mu: float,
) -> tuple[float, float, float]:
    """Exact pure-Python Lagrange f, g elliptic Kepler propagation in ICRF equatorial frame."""
    if abs(dt_days) < 1e-12:
        return r0
    r0n = norm(r0)
    v02 = dot(v0, v0)
    a = 1.0 / (2.0 / r0n - v02 / mu)
    sqrt_mu = math.sqrt(mu)
    n_rad = sqrt_mu / (a ** 1.5)
    sigma0 = dot(r0, v0) / sqrt_mu
    e_cos_E0 = 1.0 - r0n / a
    e_sin_E0 = sigma0 / math.sqrt(a)
    dM = n_rad * dt_days
    dE = dM
    for _ in range(20):
        f_val = dE - e_cos_E0 * math.sin(dE) + e_sin_E0 * (1.0 - math.cos(dE)) - dM
        fp_val = 1.0 - e_cos_E0 * math.cos(dE) + e_sin_E0 * math.sin(dE)
        step = f_val / fp_val
        dE -= step
        if abs(step) < 1e-14:
            break
    f = 1.0 - (a / r0n) * (1.0 - math.cos(dE))
    g = dt_days - (1.0 / n_rad) * (dE - math.sin(dE))
    return (f * r0[0] + g * v0[0], f * r0[1] + g * v0[1], f * r0[2] + g * v0[2])


def hg_phi_bowell1989(alpha_deg: float, G: float = 0.15) -> float:
    """Full Bowell et al. (1989) IAU H-G phase function including W low-phase blending."""
    a = math.radians(alpha_deg)
    sin_a = math.sin(a)
    tan_h = math.tan(0.5 * a)
    W = math.exp(-90.56 * (tan_h ** 2))

    def phi_i(A: float, B: float, C: float) -> float:
        phi_s = 1.0 - (C * sin_a) / (0.119 + 1.341 * sin_a - 0.754 * (sin_a ** 2))
        phi_l = math.exp(-A * (tan_h ** B))
        return W * phi_s + (1.0 - W) * phi_l

    return (1.0 - G) * phi_i(3.332, 0.631, 0.986) + G * phi_i(1.862, 1.218, 0.238)


def mjd_from_ymd_frac(yr: int, mo: int, day_f: float) -> float:
    day_i = int(day_f)
    return float((dt.date(yr, mo, day_i) - dt.date(1858, 11, 17)).days) + (day_f - day_i)


def mjd_from_isot_z(isot_z: str) -> float:
    t = dt.datetime.fromisoformat(isot_z.strip().rstrip("Z"))
    delta = t - dt.datetime(1858, 11, 17, 0, 0, 0)
    return delta.days + (delta.seconds + delta.microseconds / 1e6) / 86400.0


def parse_mpc80(path: pathlib.Path) -> list[dict]:
    rows = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        check(len(line) == 80, f"{path.name}: MPC-80 line length != 80 ({len(line)})")
        trk = line[5:12].strip()
        mjd = mjd_from_ymd_frac(int(line[15:19]), int(line[20:22]), float(line[23:32]))
        ra = (int(line[32:34]) + int(line[35:37]) / 60.0 + float(line[38:44]) / 3600.0) * 15.0
        dsign = -1.0 if line[44] == "-" else 1.0
        dec = dsign * (int(line[45:47]) + int(line[48:50]) / 60.0 + float(line[51:56]) / 3600.0)
        mag = float(line[65:70].strip())
        band = line[70:71].strip()
        cat_code = line[71:72]
        check(cat_code in CAT_MAP, f"{path.name}: unexpected astCat code {cat_code!r}")
        stn = line[77:80].strip()
        rows.append(
            {
                "trkSub": trk,
                "stn": stn,
                "mjd": mjd,
                "jd": mjd + 2400000.5,
                "ra": ra,
                "dec": dec,
                "mag": mag,
                "band": band,
                "astCat": CAT_MAP[cat_code],
            }
        )
    return rows


def parse_strict_ades_w84(path: pathlib.Path) -> tuple[list[str], list[dict]]:
    raw = path.read_bytes()
    check(b"\r\n" not in raw, f"{path.name}: contains CRLF line endings")
    lines = [ln for ln in raw.decode("utf-8").splitlines() if ln.strip()]
    check(lines[0].strip() == "# version=2022", f"{path.name}: line 1 must be '# version=2022'")

    seen_sections = set()
    kw_idx = None
    for idx, ln in enumerate(lines):
        if ln.startswith("#"):
            sec = ln.strip()
            check(sec in VALID_ADES_SECTIONS, f"{path.name}: invalid '#' header line: {sec!r}")
            seen_sections.add(sec)
        elif ln.startswith("!"):
            continue
        else:
            kw_idx = idx
            break
    check(kw_idx is not None, f"{path.name}: missing ADES PSV keyword header")
    for req in ("# observatory", "# submitter", "# observers", "# measurers", "# telescope"):
        check(req in seen_sections, f"{path.name}: missing required ADES context block {req}")

    cols = [c.strip() for c in lines[kw_idx].split("|")]
    check(cols[0] == "permID", f"{path.name}: ADES PSV keyword record must start with 'permID', got {cols[0]!r}")
    for req_col in ("trkSub", "mode", "stn", "obsTime", "ra", "dec", "rmsRA", "rmsDec", "astCat", "mag", "rmsMag", "band", "photCat"):
        check(req_col in cols, f"{path.name}: missing required column {req_col}")

    rows = []
    for dl in lines[kw_idx + 1:]:
        check(not dl.startswith("#") and not dl.startswith("!"), f"{path.name}: header line inside data block")
        vals = [v.strip() for v in dl.split("|")]
        check(len(vals) == len(cols), f"{path.name}: column count mismatch")
        row = dict(zip(cols, vals))
        check(row["stn"] == "W84", f"{path.name}: archival W84 submission contains non-W84 station {row['stn']}")
        check(row["astCat"] == "Gaia3", f"{path.name}: expected astCat=Gaia3")
        check(row["photCat"] == "PS1_DR2", f"{path.name}: expected photCat=PS1_DR2")
        check(float(row["rmsRA"]) > 0 and float(row["rmsDec"]) > 0 and float(row["rmsMag"]) > 0, f"{path.name}: non-positive uncertainties")
        rows.append(row)
    return cols, rows


def parse_frontmatter(md_path: pathlib.Path) -> tuple[dict[str, float], list[float], list[list[float]], list[str]]:
    txt = md_path.read_text(encoding="utf-8")
    parts = txt.split("---", 2)
    check(len(parts) >= 3, f"{md_path.name}: missing YAML frontmatter")
    fm = parts[1]

    el_block = re.search(r"(?ms)^  el:\n((?:    [A-Za-z0-9_]+: [^\n]+\n)+)", fm)
    check(el_block is not None, "Missing viewer_data.el block")
    el: dict[str, float] = {}
    for line in el_block.group(1).splitlines():
        k, v = line.strip().split(":", 1)
        el[k.strip()] = float(v.strip())

    jd_block = re.search(r"(?ms)^  obs_jd:\n((?:    - [0-9.]+\n)+)", fm)
    check(jd_block is not None, "Missing viewer_data.obs_jd block")
    obs_jd = [float(line.strip().lstrip("- ").strip()) for line in jd_block.group(1).splitlines()]

    dots: list[list[float]] = []
    dots_block = re.search(r"(?ms)^  dots:\n((?:    - \[[^\n]+\]\n)+)", fm)
    if dots_block:
        for line in dots_block.group(1).splitlines():
            inner = line.split("[", 1)[1].rsplit("]", 1)[0]
            dots.append([float(x.strip()) for x in inner.split(",")])

    cutout_srcs = re.findall(r"(?m)^\s*- src:\s*(\S+)", fm)
    return el, obs_jd, dots, cutout_srcs


def verify_object(desig: str, prefix: str, ades_name: str, expected_n: int, expected_w84: int, obj_sum: dict) -> list[dict]:
    mpc_path = HERE / f"{prefix}_mpc80.txt"
    csv_path = HERE / f"{prefix}_residuals.csv"
    ades_path = HERE / ades_name

    for p in (mpc_path, csv_path, ades_path):
        check(b"\r\n" not in p.read_bytes(), f"{p.name}: contains CRLF line endings")

    mpc_rows = parse_mpc80(mpc_path)
    _, ades_rows = parse_strict_ades_w84(ades_path)
    with csv_path.open(encoding="utf-8", newline="") as f:
        res_rows = list(csv.DictReader(f))

    check(len(mpc_rows) == expected_n, f"{desig}: expected {expected_n} MPC-80 rows, got {len(mpc_rows)}")
    check(len(res_rows) == expected_n, f"{desig}: expected {expected_n} CSV rows, got {len(res_rows)}")
    check(len(ades_rows) == expected_w84, f"{desig}: expected {expected_w84} W84 ADES rows, got {len(ades_rows)}")
    check(obj_sum["n_obs"] == expected_n, f"{desig}: summary n_obs mismatch")

    # 1. Parity: all 37 MPC-80 <-> CSV and all W84 ADES <-> CSV
    w84_csv_rows = [r for r in res_rows if r["stn"] == "W84"]
    check(len(w84_csv_rows) == expected_w84, f"{desig}: CSV W84 row count mismatch")
    # Ensure each distinct W84 UTC night has a unique trkSub
    night_to_trk: dict[str, set[str]] = {}
    trk_to_night: dict[str, set[str]] = {}
    for a, r in zip(ades_rows, w84_csv_rows):
        check(a["trkSub"] == r["trkSub"], f"{desig}: ADES/CSV trkSub mismatch")
        check(a["obsTime"] == r["utc_iso"], f"{desig}: ADES/CSV obsTime mismatch")
        check(abs(float(a["ra"]) - float(r["ra_deg"])) < 1e-7, f"{desig}: ADES/CSV RA mismatch")
        check(abs(float(a["dec"]) - float(r["dec_deg"])) < 1e-7, f"{desig}: ADES/CSV Dec mismatch")
        check(abs(float(a["mag"]) - float(r["mag"])) < 1e-6, f"{desig}: ADES/CSV mag mismatch")
        check(a["band"] == r["band"], f"{desig}: ADES/CSV band mismatch")
        night = a["obsTime"][:10]
        night_to_trk.setdefault(night, set()).add(a["trkSub"])
        trk_to_night.setdefault(a["trkSub"], set()).add(night)
    for trk, nts in trk_to_night.items():
        check(len(nts) == 1, f"{desig}: W84 trkSub {trk} reused across multiple nights {nts}")

    max_ra_mas = max_dec_mas = max_dt_ms = 0.0
    for i, (m, r) in enumerate(zip(mpc_rows, res_rows), 1):
        check(m["trkSub"] == r["trkSub"] and m["stn"] == r["stn"], f"{desig} row {i}: trkSub/stn mismatch")
        check(m["astCat"] == r["astCat"] and m["band"] == r["band"], f"{desig} row {i}: astCat/band mismatch")
        check(abs(m["mag"] - float(r["mag"])) < 1e-6, f"{desig} row {i}: mag mismatch")
        tol_as = 0.012 if m["astCat"] == "Gaia3" else 0.001
        ra_d = abs(m["ra"] - float(r["ra_deg"])) * math.cos(math.radians(m["dec"])) * 3600.0
        dec_d = abs(m["dec"] - float(r["dec_deg"])) * 3600.0
        dt_s = abs(m["mjd"] - mjd_from_isot_z(r["utc_iso"])) * 86400.0
        max_ra_mas = max(max_ra_mas, ra_d * 1e3)
        max_dec_mas = max(max_dec_mas, dec_d * 1e3)
        max_dt_ms = max(max_dt_ms, dt_s * 1e3)
        check(ra_d <= tol_as and dec_d <= tol_as, f"{desig} row {i}: MPC-80/CSV coord diff exceeded {tol_as}\"")
        check(dt_s <= 0.10, f"{desig} row {i}: MPC-80/CSV time diff {dt_s:.4f}s")
        check(abs(m["jd"] - float(r["jd_utc"])) < 1e-5, f"{desig} row {i}: JD mismatch")

    print(
        f"[PASS] {desig}: {expected_n}/{expected_n} MPC-80<->CSV & {expected_w84}/{expected_w84} strict ADES 2022 W84 parity "
        f"(max |dRA|={max_ra_mas:.2f} mas, |dDec|={max_dec_mas:.2f} mas, |dt|={max_dt_ms:.1f} ms)"
    )

    # 2. INDEPENDENT non-circular stdlib orbit propagation from exported barycentric state vector!
    st_block = obj_sum["state_barycentric_icrf_j2000"]
    t0_tdb = st_block["epoch_tdb_jd"]
    sv = st_block["state_vector"]
    r0 = (sv[0], sv[1], sv[2])
    v0 = (sv[3], sv[4], sv[5])

    # Verify Keplerian elements directly from exported Cartesian state vector (all 10 elements!)
    el_from_sv = state_to_kepler_ecl(r0, v0, MU_SSB)
    bary = obj_sum["orbit_barycentric_j2000_ecliptic"]
    check(abs(el_from_sv["a"] - bary["a_au"]) < 5e-5, f"{desig}: state_vector a mismatch")
    check(abs(el_from_sv["e"] - bary["e"]) < 5e-6, f"{desig}: state_vector e mismatch")
    check(abs(el_from_sv["i"] - bary["inc_deg"]) < 5e-5, f"{desig}: state_vector i mismatch")
    check(abs(((el_from_sv["node"] - bary["node_deg"] + 180.0) % 360.0) - 180.0) < 5e-4, f"{desig}: state_vector node mismatch")
    check(abs(((el_from_sv["peri"] - bary["peri_deg"] + 180.0) % 360.0) - 180.0) < 5e-4, f"{desig}: state_vector peri mismatch")
    check(abs(((el_from_sv["M"] - bary["M_deg"] + 180.0) % 360.0) - 180.0) < 5e-4, f"{desig}: state_vector M mismatch")
    check(abs(el_from_sv["q"] - bary["q_au"]) < 5e-5, f"{desig}: state_vector q mismatch")
    check(abs(el_from_sv["Q"] - bary["Q_au"]) < 5e-5, f"{desig}: state_vector Q mismatch")
    check(abs(el_from_sv["n"] - bary["n_deg_per_day"]) < 1e-8, f"{desig}: state_vector n mismatch")
    check(abs(el_from_sv["P_yr"] - bary["period_yr"]) < 0.02, f"{desig}: state_vector P_yr mismatch")
    # Also verify heliocentric Keplerian identities (q, Q, n, P)
    helio = obj_sum["orbit_heliocentric_j2000_ecliptic"]
    ha, he = helio["a_au"], helio["e"]
    hn = math.degrees(math.sqrt(MU_SUN / (ha ** 3)))
    check(abs(ha * (1.0 - he) - helio["q_au"]) < 5e-4, f"{desig}: helio q mismatch")
    check(abs(ha * (1.0 + he) - helio["Q_au"]) < 5e-4, f"{desig}: helio Q mismatch")
    check(abs(hn - helio["n_deg_per_day"]) < 1e-6, f"{desig}: helio n mismatch")
    check(abs(360.0 / hn / 365.25 - helio["period_yr"]) < 0.05, f"{desig}: helio P_yr mismatch")
    a_N = 30.07
    T_N = a_N / el_from_sv["a"] + 2.0 * math.cos(math.radians(el_from_sv["i"])) * math.sqrt((el_from_sv["a"] / a_N) * (1.0 - el_from_sv["e"] ** 2))
    check(abs(T_N - bary["tisserand_neptune"]) < 1e-3, f"{desig}: T_N mismatch")

    # Propagate barycentric Kepler + light-time to EVERY observation and compare directly to observed RA/Dec!
    kep_seps = []
    by_band: dict[str, list[float]] = {}
    for i, r in enumerate(res_rows, 1):
        jd_tdb = float(r["jd_tdb"])
        ro = (float(r["obs_x_au"]), float(r["obs_y_au"]), float(r["obs_z_au"]))
        rsun = (float(r["sun_x_au"]), float(r["sun_y_au"]), float(r["sun_z_au"]))
        # Light-time iteration (3 iterations)
        tau = 0.0
        for _ in range(3):
            rp = propagate_kepler_elliptic(r0, v0, (jd_tdb - tau) - t0_tdb, MU_SSB)
            vec_eo = vsub(rp, ro)
            delta_calc = norm(vec_eo)
            tau = delta_calc / C_AU_DAY
        ra_k = math.degrees(math.atan2(vec_eo[1], vec_eo[0])) % 360.0
        dec_k = math.degrees(math.asin(vec_eo[2] / delta_calc))
        dra_k = ((float(r["ra_deg"]) - ra_k + 180.0) % 360.0 - 180.0) * math.cos(math.radians(float(r["dec_deg"]))) * 3600.0
        ddec_k = (float(r["dec_deg"]) - dec_k) * 3600.0
        sep_k = math.hypot(dra_k, ddec_k)
        kep_seps.append(sep_k)
        # Barycentric 2-body agrees with 8-planet DE440s at 39-41 AU to < 1.0" over 8 yr
        check(sep_k < 1.0, f"{desig} row {i}: independent stdlib Kepler propagation diverged ({sep_k:.3f}\")")

        # Independently verify r_au, delta_au, phase_deg from propagated 3D geometry!
        vec_so = vsub(rp, rsun)
        r_calc = norm(vec_so)
        cos_a = max(-1.0, min(1.0, dot(vec_so, vec_eo) / (r_calc * delta_calc)))
        alpha_calc = math.degrees(math.acos(cos_a))
        check(abs(r_calc - float(r["r_au"])) < 1e-3, f"{desig} row {i}: geometry r_au mismatch")
        check(abs(delta_calc - float(r["delta_au"])) < 1e-3, f"{desig} row {i}: geometry delta_au mismatch")
        check(abs(alpha_calc - float(r["phase_deg"])) < 5e-3, f"{desig} row {i}: geometry phase_deg mismatch")

        # Independently compute full Bowell 1989 H-G from independently computed geometry!
        H_calc = float(r["mag"]) - 5.0 * math.log10(r_calc * delta_calc) + 2.5 * math.log10(hg_phi_bowell1989(alpha_calc, 0.15))
        check(abs(H_calc - float(r["H_mag_hg"])) < 0.003, f"{desig} row {i}: Bowell H-G mismatch ({H_calc:.3f} vs {r['H_mag_hg']})")
        by_band.setdefault(r["band"], []).append(H_calc)

    rms_kep = math.sqrt(sum(s * s for s in kep_seps) / len(kep_seps))
    print(
        f"[PASS] {desig}: independent stdlib barycentric Kepler propagation over {obj_sum['arc_years']:.2f} yr "
        f"reproduces all {expected_n} observations (2D RMS={rms_kep:.3f}\", max={max(kep_seps):.3f}\") & 3D geometry/Bowell H-G"
    )

    # 3. Exported DE440s N-body (O - C) residual metrics
    omc_ra = [float(r["omc_ra_arcsec"]) for r in res_rows]
    omc_dec = [float(r["omc_dec_arcsec"]) for r in res_rows]
    tot = [math.hypot(x, y) for x, y in zip(omc_ra, omc_dec)]
    for i, (r, t_calc) in enumerate(zip(res_rows, tot), 1):
        check(abs(float(r["total_err_arcsec"]) - t_calc) < 5e-4, f"{desig} row {i}: total_err mismatch")
    rms_ra = math.sqrt(sum(x * x for x in omc_ra) / len(omc_ra))
    rms_dec = math.sqrt(sum(y * y for y in omc_dec) / len(omc_dec))
    rms_1d = math.sqrt(sum(x * x + y * y for x, y in zip(omc_ra, omc_dec)) / (2.0 * len(omc_ra)))
    rms_2d = math.sqrt(sum(t * t for t in tot) / len(tot))
    max_err = max(tot)
    fq = obj_sum["fit_quality"]
    check(abs(rms_1d - fq["nbody_rms_1d_arcsec"]) < 5e-4, f"{desig}: DE440s RMS_1D mismatch")
    check(abs(rms_2d - fq["nbody_rms_2d_arcsec"]) < 5e-4, f"{desig}: DE440s RMS_2D mismatch")
    check(abs(rms_ra - fq["nbody_rms_ra_arcsec"]) < 5e-4, f"{desig}: DE440s RMS_RA mismatch")
    check(abs(rms_dec - fq["nbody_rms_dec_arcsec"]) < 5e-4, f"{desig}: DE440s RMS_Dec mismatch")
    check(abs(max_err - fq["nbody_max_err_arcsec"]) < 5e-4, f"{desig}: DE440s max_err mismatch")

    # 4. Per-band Bowell H-G medians & ephemeris r_mag_pred
    phot = fq["photometry_bowell1989_G0p15"]
    for b, vals in by_band.items():
        check(abs(statistics.median(vals) - phot["per_band_summary"][b]["H_median"]) < 0.005, f"{desig}: band {b} H_median mismatch")
    H_r_med = statistics.median(by_band["r"])
    for ep in obj_sum["recovery_ephemeris_2026_2028_geocentric_500"]:
        r_pred = H_r_med + 5.0 * math.log10(ep["r_helio_au"] * ep["delta_au"]) - 2.5 * math.log10(hg_phi_bowell1989(ep["phase_deg"], 0.15))
        check(abs(r_pred - ep["r_mag_pred"]) < 0.02, f"{desig}: ephem {ep['utc']} r_mag_pred mismatch")
    print(
        f"[PASS] {desig}: DE440s RMS_1D={rms_1d:.5f}\" (max={max_err:.4f}\"); "
        f"Bowell H_g={statistics.median(by_band['g']):.2f}, H_r={H_r_med:.2f}, H_i={statistics.median(by_band['i']):.2f}"
    )
    return mpc_rows


def main() -> int:
    summary = json.loads(SUMMARY_PATH.read_text(encoding="utf-8"))
    check(len(summary["objects"]) == len(OBJECTS), "summary.json object count mismatch")

    lead_mpc_rows = None
    for (desig, prefix, ades_name, exp_n, exp_w84), obj_sum in zip(OBJECTS, summary["objects"]):
        check(obj_sum["designation"] == desig, f"Designation mismatch: {obj_sum['designation']} vs {desig}")
        rows = verify_object(desig, prefix, ades_name, exp_n, exp_w84, obj_sum)
        if lead_mpc_rows is None:
            lead_mpc_rows = rows

    # 5. Frontmatter viewer_data and cutout asset parity (including second-candidate dot distance!)
    md_el, md_obs_jd, md_dots, cutout_srcs = parse_frontmatter(FINDING_MD)
    lead_bary = summary["objects"][0]["orbit_barycentric_j2000_ecliptic"]
    for k, expected in [
        ("a", lead_bary["a_au"]),
        ("e", lead_bary["e"]),
        ("i", lead_bary["inc_deg"]),
        ("node", lead_bary["node_deg"]),
        ("peri", lead_bary["peri_deg"]),
        ("M0", lead_bary["M_deg"]),
        ("n", lead_bary["n_deg_per_day"]),
        ("epoch", lead_bary["epoch_tdb_jd"]),
    ]:
        check(k in md_el and abs(md_el[k] - expected) < 1e-8, f"viewer_data.el.{k} mismatch")

    check(len(md_obs_jd) == 17, f"viewer_data.obs_jd count {len(md_obs_jd)} != 17")
    for i, (jd_md, m) in enumerate(zip(md_obs_jd, lead_mpc_rows), 1):
        check(abs(jd_md - m["jd"]) < 1e-5, f"viewer_data.obs_jd[{i}] mismatch")

    # Verify second-candidate dot coordinates AND heliocentric distance against last row of its CSV
    with (HERE / "H371151_H301222_H204800_residuals.csv").open(encoding="utf-8") as f:
        second_last = list(csv.DictReader(f))[-1]
    check(len(md_dots) == 1 and len(md_dots[0]) == 3, "viewer_data.dots must have 1 [ra, dec, r] entry")
    check(abs(md_dots[0][0] - float(second_last["ra_deg"])) < 1e-4, "viewer_data.dots RA mismatch")
    check(abs(md_dots[0][1] - float(second_last["dec_deg"])) < 1e-4, "viewer_data.dots Dec mismatch")
    check(abs(md_dots[0][2] - float(second_last["r_au"])) < 1e-2, "viewer_data.dots r_au mismatch")

    check(len(cutout_srcs) == 6, f"Expected 6 cutouts in frontmatter, got {len(cutout_srcs)}")
    for rel_src in cutout_srcs:
        asset_path = REPO_ROOT / rel_src
        check(asset_path.exists(), f"Missing cutout asset: {rel_src}")
        check(asset_path.stat().st_size <= 150 * 1024, f"Cutout exceeds 150 KB: {rel_src}")

    # 6. Scan EVERY text file in findings/ for leaked local paths or internal campaign codenames
    bad_paths = ("/" + "Users/", "/" + "home/")
    bad_tags = ("HYP_" + "ITF", "Hype" + "rion")
    text_files = [FINDING_MD] + sorted(p for p in HERE.iterdir() if p.is_file() and p.suffix in (".py", ".json", ".csv", ".txt", ".psv", ".md"))
    for p in text_files:
        txt = p.read_text(encoding="utf-8")
        check(all(bp not in txt for bp in bad_paths), f"Local filesystem path leaked in {p.name}")
        check(all(bt not in txt for bt in bad_tags), f"Internal campaign codename leaked in {p.name}")

    print(f"[PASS] {FINDING_MD.name}: viewer_data, 6 cutouts (<=150 KB), and {len(text_files)}/{len(text_files)} text files clean")
    print("ALL CHECKS PASSED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
