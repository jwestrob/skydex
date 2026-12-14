---
id: two-short-period-compact-binary-candidates
name: Two 99 to 105 min compact binary candidates
batch_count: 2
short_description: New 98.9 and 105.4 min periods in two hot compact stars confirmed across Gaia DR4, ZTF, and TESS
claim: GALEX J074540.2+000313 and GALEX J054714.2-392253 show coherent 98.92 and 105.36 min modulations whose amplitudes grow toward redder passbands in unblended photometry, indicating irradiated compact binaries.
claim_type: candidate detection
status: candidate
kind: short-period-compact-binary-candidates
moving: false
discoverer: "Jacob West-Roberts (@jwestrob)"
discovered_date: "2026-12-14"
viewer: data-plot
coords:
  ra_deg: 116.417533
  dec_deg: 0.053675
identifiers:
  - "GALEX J074540.2+000313"
  - "Gaia DR4 3085872326447049344"
  - "WDJ074540.20+000313.35"
  - "TIC 755208561"
  - "GALEX J054714.2-392253"
  - "Gaia DR4 4805297955811200384"
  - "WDJ054714.35-392253.21"
  - "TIC 734923482"
images:
  cutout: findings/assets/two-short-period-compact-binary-candidates/cutout.webp
  cutout_label: "GALEX J074540.2+000313 · Pan-STARRS1 color cutout · 40 arcsec field (N up, E left)"
  fov_arcsec: 40
  scale_label: "10 arcsec"
  figure: findings/assets/two-short-period-compact-binary-candidates/figure.webp
  figure_caption: "Top left shows GALEX J074540.2+000313 at 98.922 min in ZTF g, ZTF r, and Gaia DR4 G. Top right maps its TESS Sector 88 per-pixel signal to 0.02 pixels from Gaia coordinates at 15.4σ. Bottom left shows GALEX J054714.2-392253 at 105.359 min in unblended Gaia DR4 G and RP alongside crowded TESS Sector 98 data. Bottom right maps its TESS Sector 98 signal to 0.16 pixels at 21.7σ."
summary_rows:
  - label: GALEX J074540.2+000313
    value: "P = 98.9222 min · Ag/Ar = 0.48 ± 0.03"
    dim: "ZTF r 54.0σ · Gaia DR4 G 47.5σ & RP 0.155 mag · TESS S88 15.4σ (0.02 px)"
  - label: GALEX J054714.2-392253
    value: "P = 105.35866 min · Gaia RP/G = 2.15 ± 0.41"
    dim: "Gaia DR4 G 28.4σ & RP 0.130 mag · TESS S98 21.7σ & S87 10.2σ · 11.3 yr"
  - label: compact radii
    value: "0.038 and 0.029 R_sun (< 17% Roche fill)"
    dim: "1.8 to 2.4 mag brighter than 0.6 M_sun white dwarfs at same temperature"
  - label: Western eRASS1 X-ray
    value: "L_X < 6.9e30 and < 1.6e30 erg/s"
    dim: "Zero hits within 30 arcsec inside verified public eRASS1 coverage"
viewer_data:
  export_pill: "Two Short-Period Compact Binary Phase Curves (ZTF DR24 & TESS)"
  plot:
    title: "Multiband phase folds (redward-growing single-hump modulations)"
    mode: phase
    x_label: "Orbital phase (minimum light at 0.0)"
    y_label: "Relative magnitude (Δmag)"
    invert_y: true
    x_min: 0.0
    x_max: 1.0
    y_min: -0.21
    y_max: 0.19
    annotations:
      - x: 0.48
        y: -0.183
        text: "GALEX J0547 TESS S98"
      - x: 0.48
        y: -0.131
        text: "GALEX J0745 ZTF r (2.1x g semi-amp)"
    series:
      - label: "GALEX J074540.2+000313 · ZTF r (98.92 min)"
        color: "#DB693B"
        style: line+points
        points:
          - [0.0208, 0.0849]
          - [0.0625, 0.1032]
          - [0.1042, 0.0694]
          - [0.1458, 0.0602]
          - [0.1875, 0.0328]
          - [0.2292, 0.0253]
          - [0.2708, -0.009]
          - [0.3125, -0.0491]
          - [0.3542, -0.0624]
          - [0.3958, -0.1015]
          - [0.4375, -0.1263]
          - [0.4792, -0.1255]
          - [0.5208, -0.1287]
          - [0.5625, -0.1173]
          - [0.6042, -0.1007]
          - [0.6458, -0.0856]
          - [0.6875, -0.0314]
          - [0.7292, -0.0228]
          - [0.7708, 0.0139]
          - [0.8125, 0.0409]
          - [0.8542, 0.052]
          - [0.8958, 0.0742]
          - [0.9375, 0.0772]
          - [0.9792, 0.1012]
      - label: "GALEX J074540.2+000313 · ZTF g (98.92 min)"
        color: "#00838F"
        style: line+points
        points:
          - [0.0208, 0.0522]
          - [0.0625, 0.0261]
          - [0.1042, 0.0473]
          - [0.1458, 0.0315]
          - [0.1875, 0.0435]
          - [0.2292, 0.0236]
          - [0.2708, -0.0079]
          - [0.3125, -0.011]
          - [0.3542, -0.0387]
          - [0.3958, -0.0421]
          - [0.4375, -0.044]
          - [0.4792, -0.0699]
          - [0.5208, -0.0639]
          - [0.5625, -0.0534]
          - [0.6042, -0.0401]
          - [0.6458, -0.0257]
          - [0.6875, -0.0145]
          - [0.7292, -0.0016]
          - [0.7708, 0.0182]
          - [0.8125, 0.0355]
          - [0.8542, 0.0143]
          - [0.8958, 0.032]
          - [0.9375, 0.036]
          - [0.9792, 0.0576]
      - label: "GALEX J054714.2-392253 · TESS S98 (105.36 min)"
        color: "#2876BE"
        style: line+points
        points:
          - [0.0208, 0.1088]
          - [0.0625, 0.1612]
          - [0.1042, 0.1112]
          - [0.1458, 0.1003]
          - [0.1875, 0.0725]
          - [0.2292, 0.0499]
          - [0.2708, -0.0367]
          - [0.3125, -0.0635]
          - [0.3542, -0.1448]
          - [0.3958, -0.1492]
          - [0.4375, -0.1355]
          - [0.4792, -0.1836]
          - [0.5208, -0.1707]
          - [0.5625, -0.1677]
          - [0.6042, -0.1677]
          - [0.6458, -0.0839]
          - [0.6875, -0.0617]
          - [0.7292, -0.0146]
          - [0.7708, 0.0148]
          - [0.8125, 0.0491]
          - [0.8542, 0.1598]
          - [0.8958, 0.1048]
          - [0.9375, 0.1036]
          - [0.9792, 0.1066]
reproduce:
  command: python3 findings/code/two-short-period-compact-binary-candidates/verify.py
  files:
    - path: findings/code/two-short-period-compact-binary-candidates/verify.py
      label: Stdlib verifier checking astrometry, Babusiaux dust, Roche geometry, color ratios, eRASS1 limits, viewer data, and controls
    - path: findings/code/two-short-period-compact-binary-candidates/catalog.csv
      label: Two retained compact binary candidates with ZTF DR24, TESS, Gaia DR4 G/BP/RP, eRASS1, and prior-catalog metrics
    - path: findings/code/two-short-period-compact-binary-candidates/controls.csv
      label: 13 controls including two excluded Gaia DR4 period targets, neighbor checks, rejected imposters, and known reflection binaries
    - path: findings/code/two-short-period-compact-binary-candidates/phase_curves.csv
      label: 24-bin phase curves for GALEX J074540.2+000313 (ZTF g/r) and GALEX J054714.2-392253 (TESS S98 linear flux)
  data_inputs: "Public ZTF DR24 photometry via SNAD v3 API (catflags=0), TESS SPOC Sector 98 light curve and TPF on AWS S3 (s3://stpubdata/tess/public/tid/s0098/0000/0007/3492/3482/tess2025312202959-s0098-0000000734923482-0298-s_lc.fits), MAST TESScut FFIs (S87, S88), ESA Gaia DR4 CDN EpochPhotometry (G/BP/RP) and Variability shards, Schlegel, Finkbeiner & Davis (1998) dust maps, and Western eRASS1 Main/Hard catalogs."
credit:
  discovered_by: "Jacob West-Roberts (@jwestrob)"
  measured_by: "Jacob West-Roberts (@jwestrob), with AI agents (Antigravity / Gemini, Claude, Codex)"
  observed_by: "Zwicky Transient Facility (Caltech / IPAC), NASA TESS Mission, ESA Gaia Mission (DR4), eROSITA / eRASS1, and Pan-STARRS1"
  found_by: "Culpan et al. (2022), Gentile Fusillo et al. (2021), Pelisoli & Vos (2019), and Vincent et al. (2024) listed static compact star classifications. Barlow et al. (2022) and Gaia DR4 flagged prior photometric variability without true periods. Jacob West-Roberts (@jwestrob) identified the 98.922 and 105.359 min periods, unblended redward amplitude gradients, and candidate binary classifications."
data:
  survey: "ZTF DR24, NASA TESS (SPOC and FFI), ESA Gaia DR4 (G, BP, RP), and eRASS1"
  release: "ZTF DR24 via SNAD v3; TESS Sectors 87, 88, and 98; ESA Gaia DR4; eRASS1 DR1"
  usage_rules: "All photometric, astrometric, X-ray, and imaging datasets are public archive releases."
known_check:
  date: "2026-12-14"
  sources:
    - "Local Skydex archive (1,026 Markdown findings within 120 arcsec; 2,633 CSV tables within 60 arcsec) and 27 keyword-matched open PR diffs among 100 open PRs"
    - "ESA Gaia DR4 CDN Variability tables (VariShortTimescale, VariClassifierResult, VariEclipsingBinary, VariCompactCompanion)"
    - "CfA SIMBAD TAP, arXiv API, SDSS DR18 SpecObj, LAMOST DR7 LRS, and 18 verified VizieR catalogs (VSX, Ritter & Kolb, Chen+2020, Heinze+2018, ASAS-SN, Burdge+2020, Schaffenroth+2022, El-Badry+2021 J/MNRAS/508/4106, Keller+2022 J/MNRAS/509/4171, McWhirter+2022, Prsa+2022, Gaia DR3 I/358/vcc/vshort/veb, 2RXS, 4XMM-DR13 IX/69, 2SXPS, CSC2)"
    - "Western public eRASS1 Main and Hard catalogs with verified local X-ray sky coverage"
  result: "Neither star has a published period in Skydex, inspected PRs, SIMBAD, arXiv, or the 18 verified VizieR variable catalogs. GALEX J074540.2+000313 appears in Culpan+2022, Gentile Fusillo+2021 (Pwd=0.459), Barlow+2022 (V_G=0.068 excess uncertainty index), and Gaia DR4 VariShortTimescale at a 9.41 h alias (2.5501 d^-1). GALEX J054714.2-392253 appears in Pelisoli & Vos (2019), Gentile Fusillo+2021 (Pwd=0.962), and Vincent+2024 (Gaia XP DA), and is absent from VariShortTimescale. Two sweep targets with matching periods in VariShortTimescale (Gaia DR4 4996506979251027584 and GALEX J055704.9-574404) appear in Left out."
reported_to: "not yet"
---

## Evidence

Two hot blue compact stars exhibit coherent 98.92 and 105.36 min modulations whose amplitudes grow toward redder passbands in unblended photometry. Both periods emerged from a calibrated 5 to 120 min sweep of 4,508 ZTF and 2,797 TESS compact stars. Neither period appears in variable star catalogs. Both stars keep stable phases across decade-long baselines spanning Gaia DR4, ZTF DR24, and TESS.

- **GALEX J074540.2+000313:** Three independent instruments confirm this 98.9222 min period across an 11.1 yr baseline. Across 1,066 ZTF DR24 epochs over 7.6 yr, the r-band semi-amplitude of 0.1112 ± 0.0021 mag doubles the g-band value of 0.0528 ± 0.0031 mag. This gives Ag/Ar = 0.475 ± 0.029 with zero color phase lag and steady r-band split-half amplitudes of 0.1113 and 0.1134 mag. Per-band ZTF r analysis yields a null half-frequency subharmonic at 1.48σ and null odd-even minima difference at -0.98σ. A blind Lomb-Scargle search of 56 Gaia DR4 G transits recovers 98.922 min at false-alarm probability (FAP) 1.4e-32. That detection corrects Gaia DR4 `VariShortTimescale`, which reported a 9.41 h alias at 2.5501 d^-1. Unblended Gaia DR4 photometry reinforces the redward rise from BP at 0.050 mag through G at 0.084 mag to RP at 0.155 mag. Gaia G phase matches ZTF within -0.0002 ± 0.0070 cycles. A per-pixel signal map of TESS Sector 88 full-frame images (FFIs) localizes the wave 0.02 pixels from Gaia coordinates at 15.4σ. Direct ZTF light curves of brighter neighbors at 13.09 and 16.33 arcsec are null at 1.7σ and 1.9σ.
- **GALEX J054714.2-392253:** Two space instruments spanning three observing epochs and 11.29 yr (56,357 cycles) confirm this southern star's 105.35866 min period. It lies south of ZTF coverage and is absent from Gaia DR4 `VariShortTimescale`. Five-year Gaia DR4 G photometry across 94 transits blindly detects 105.35870 ± 0.00008 min at 28.4σ, with FAP = 1.9e-38 across 0.1 to 60 d^-1. Unblended Gaia DR4 prism photometry measures an intrinsic redward rise from BP at 0.053 ± 0.019 mag to G at 0.0603 ± 0.0021 mag. Redder Gaia RP jumps to 0.130 ± 0.024 mag, yielding RP/G = 2.15 ± 0.41 and 2.8σ redward excess. Projecting the Gaia-only ephemeris forward with zero TESS input predicts TESS Sector 87 within -0.018 ± 0.039 cycles after 7.48 yr. The same Gaia-only ephemeris predicts Sector 98 within -0.018 ± 0.032 cycles after 8.41 yr and 41,985 cycles. A joint Gaia plus TESS fit locks the cycle count uniquely (Δχ² > 525 against ±1 cycle aliases) to 105.358660 ± 0.000021 min. TESS Sector 98 spans 57.4 days in Cycle 8 with 29,947 quality-zero 120 s cadences. Linear-flux fitting recovers a 14.7 ± 0.7% semi-amplitude (0.160 ± 0.007 mag statistical) with null half-frequency power at 1.2σ. Per-pixel signal maps localize the modulation on target in Sector 98 at 21.7σ (0.16 pixels) and Sector 87 at 10.2σ (0.12 pixels). The nearest Gaia neighbor lies 17.91 arcsec (0.85 TESS pixels) from target coordinates and is fainter at G = 18.93 versus 18.28.

Both stars lie inside the German public Western eRASS1 footprint, where 28 and 49 catalog X-ray sources appear within 0.5 deg. Neither target matches an X-ray source within 30 arcsec in eRASS1 or all-sky 2RXS, nor in pointed 4XMM-DR13, 2SXPS, or CSC2 catalogs. Local 10th-percentile eRASS1 detection fluxes inside 1 deg set 0.2 to 2.3 keV luminosity limits of L_X < 6.9e30 and < 1.6e30 erg/s.

## Measured

| Candidate | RA, Dec (deg) | `P_orb` ± err (min) | `G` / `BP-RP` / `M_G` | `plx` SNR | Primary Amp (mag / σ) | Gaia `G` (mag / σ) | Gaia `RP` (mag) | `f/2` Null (σ) | TESS Signal Map (σ / px) | Western eRASS1 `L_X` |
|---|---|---|---:|---:|---:|---:|---:|---:|---|---|
| GALEX J074540.2+000313 | 116.417533, +0.053675 | 98.92220 ± 0.00003 | 18.04 / -0.26 / 7.76 | 8.6 | 0.1112 / 54.0 (ZTF r) | 0.0841 / 47.5 | 0.155 ± 0.025 | 1.5 ZTF r / 1.0 Gaia | S88 FFI (15.4 / 0.02) | < 6.9e30 erg/s |
| GALEX J054714.2-392253 | 86.809734, -39.381453 | 105.35866 ± 0.00002 | 18.28 / -0.15 / 8.78 | 17.2 | 0.1602 / 22.3 (TESS) | 0.0603 / 28.4 | 0.130 ± 0.024 | 1.2 TESS / 0.6 Gaia | S98 SPOC (21.7 / 0.16); S87 FFI (10.2 / 0.12) | < 1.6e30 erg/s |

For GALEX J054714.2-392253, TESS Sector 98 crowding factor `CROWDSAP = 0.0849` scales the raw 1.4% aperture signal upward by 11.8x. That large dilution factor introduces substantial systematic scale uncertainty on the 0.160 mag TESS amplitude. Unblended Gaia DR4 RP photometry independently measures 0.130 ± 0.024 mag across the overlapping red band. That measurement corroborates both the redward gradient and the TESS scale within 1.2σ. Both stars show clean Gaia DR4 single-star astrometric residuals with RUWE of 1.03 and 1.00. Archival spectra are absent in SDSS DR18 and LAMOST DR7.

## Inferred

Both visible primaries are the size of hot low-mass white dwarfs. Babusiaux et al. (2018) color-dependent extinction and Schlegel, Finkbeiner & Davis (1998) dust give intrinsic colors (BP-RP)_0 = -0.33 and -0.23. Their dereddened absolute magnitudes M_G0 = 7.64 and 8.64 yield photometric temperatures near 28,600 and 22,400 K. Surface brightness radii measure 0.038 [0.034 to 0.043] and 0.029 [0.028 to 0.031] R_sun. Both stars sit 1.8 to 2.4 mag brighter than a typical 0.6 M_sun white dwarf at those temperatures. Those large radii support low-mass white dwarf candidate listings by Pelisoli & Vos (2019) and Gentile Fusillo et al. (2021). They also align with Vincent et al. (2024)'s Gaia XP hydrogen-atmosphere (DA) label for GALEX J054714.2-392253. Both primaries fill under 17% of their Roche lobes for assumed 0.25 + 0.12 and 0.19 + 0.12 M_sun pairs. Small primary fill prevents tidal ellipsoidal modulation on the hot star. At 99 to 105 min, a hydrogen-burning companion fits inside its Roche lobe only below 0.2 M_sun. That limit points to a late M dwarf or brown dwarf near contact.

Companion irradiation is the favored model for both systems, representing irradiated, detached or weakly accreting post-common-envelope binaries (PCEBs). For GALEX J074540.2+000313, ZTF Ag/Ar = 0.475 ± 0.029 matches our measurement of 0.52 for the known reflection binary GALEX J085746.2+034255 (Parsons et al. 2012). Its 2.1x red-over-blue optical ratio, steady 7.6 yr amplitude, and monotonic Gaia BP-G-RP rise disfavor a spotted magnetic white dwarf. An ellipsoidal cool companion cannot generate a 10% r-band modulation while keeping the system color at -0.33. For GALEX J054714.2-392253, unblended Gaia DR4 RP/G = 2.15 ± 0.41 likewise favors a cooler irradiated hemisphere. Western eRASS1 upper limits exclude typical high-state magnetic polars at 10^31 to 10^32 erg/s. Both stars' 1.8 to 2.4 mag overluminosity further disfavors faint low-state normal-mass polars. A low-state magnetic cataclysmic variable or magnetic white dwarf rotator provides the main alternative for spectroscopy to test.

## Confidence

The 98.9222 and 105.35866 min photometric periods are firmly established across decade-long multi-instrument baselines with subpixel TESS localization. Irradiated compact binarity and assumed masses are candidate classifications. Optical spectroscopy is needed to separate irradiated companion emission from magnetic accretion or stellar rotation.

## Left out

Thirteen control records from the same 5 to 120 min sweep are logged in `controls.csv`.

- **Two targets with matching Gaia DR4 periods:** Gaia DR4 4996506979251027584 (112.225 min) and GALEX J055704.9-574404 (110.438 min) were excluded as new candidates. Gaia DR4 `VariShortTimescale` already publishes matching frequencies within 0.005 and 0.083 s. `VariClassifierResult` assigns white dwarf (probability 0.565) and cataclysmic variable (probability 0.869) classes, and TESS localizes both on target (`controls.csv`).
- **Rejected candidates, blends, and neighbor checks:** Gaia DR4 6851348426335334400 shows a 93.12 min, 1.11 mag achromatic wave and was excluded as a probable magnetic polar. We also excluded SDSS J103104.59-021315.9, TIC 624056565, Gaia DR4 6897274241047663232, and off-target TESS blend GALEX J163045.0-730330 (`controls.csv`). Two bright neighbors of GALEX J074540.2+000313 returned null ZTF signals.
- **Known reflection binaries and proposed reclassification:** The sweep blindly recovered WD 0137-349 (114.38 min), ATO J236.1079-18.2809 (94.47 min), and GALEX J085746.2+034255 (93.74 min, M8 dwarf companion, Parsons et al. 2012). GALEX J205249.1-032418 (97.70 min) is listed as a delta Scuti star by Chen et al. (2020); our pipeline measures Ag/Ar = 0.41, suggesting reflection.

## Open questions

- **Phase-resolved optical spectroscopy:** Spectra taken across one orbit will test for narrow antiphase irradiated H-alpha emission versus broad accretion emission or cyclotron humps. Polars lack accretion disks, so orbital velocity curves and cyclotron features provide the decisive diagnostic.
- **Ground-based multiband photometry for GALEX J054714.2-392253:** Simultaneous g and i light curves will measure its unblended optical color amplitude ratio at higher precision than Gaia prism photometry.

## Reproduce

Run `python3 findings/code/two-short-period-compact-binary-candidates/verify.py` using only the Python standard library. The script verifies `catalog.csv` and recomputes Babusiaux et al. (2018) dust, radii, Roche geometry, ZTF Ag/Ar, and Gaia RP/G ratios. It also checks `phase_curves.csv`, verifies all 13 controls in `controls.csv`, checks eRASS1 limits, and reconciles every `viewer_data` point against `phase_curves.csv`.
