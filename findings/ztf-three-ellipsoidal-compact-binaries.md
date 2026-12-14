---
id: ztf-three-ellipsoidal-compact-binaries
name: Three ellipsoidal compact binary candidates in ZTF
batch_count: 3
short_description: Orbital periods at 70 to 106 min with unequal minima confirmed across ZTF and Gaia DR4
claim: Three subluminous stars show 69.9 to 106.1 min periods with phase-matched unequal minima across ZTF and Gaia DR4, indicating near Roche-filling ellipsoidal compact binaries.
claim_type: candidate detection
status: candidate
kind: ellipsoidal-compact-binary-candidates
moving: false
discoverer: "Jacob West-Roberts (@jwestrob)"
discovered_date: "2026-12-14"
viewer: data-plot
coords:
  ra_deg: 332.730418
  dec_deg: 54.604553
identifiers:
  - "Gaia DR4 2005492067877090432"
  - "TIC 2015509951"
  - "Gaia DR4 1462985329828028288"
  - "TIC 950043994"
  - "Gaia DR4 4231611718022614784"
  - "TIC 1984223074"
images:
  cutout: findings/assets/ztf-three-ellipsoidal-compact-binaries/cutout.webp
  cutout_label: "Gaia DR4 2005492067877090432 · Pan-STARRS1 color cutout · 40 arcsec field (N up, E left)"
  fov_arcsec: 40
  scale_label: "10 arcsec"
  figure: findings/assets/ztf-three-ellipsoidal-compact-binaries/figure.webp
  figure_caption: "Orbital phase folds in ZTF g (teal), ZTF r (orange), and Gaia DR4 G (open diamonds), repeated across two cycles. Panels show Gaia DR4 2005492067877090432 at 69.924 min, Gaia DR4 1462985329828028288 at 96.157 min, and Gaia DR4 4231611718022614784 at 106.077 min. All three stars match deeper minima at phase 0.0 and shallower minima at phase 0.5 across ZTF and Gaia DR4."
summary_rows:
  - label: Gaia DR4 2005492067877090432
    value: "P = 69.924094 min · 10.9σ ZTF / 8.4σ Gaia"
    dim: "Hot subdwarf + WD candidate · A_V = 0.99 mag · TESS S83 half-period 6.8σ"
  - label: Gaia DR4 1462985329828028288
    value: "P = 96.157200 min · 10.7σ ZTF / 5.7σ Gaia"
    dim: "Stripped donor + WD candidate · b = +84.5 deg · TESS S49 half-period 6.4σ"
  - label: Gaia DR4 4231611718022614784
    value: "P = 106.077189 min · 10.4σ ZTF / 5.4σ Gaia"
    dim: "Stripped donor + WD candidate · 12.5σ ZTF minima diff · TESS S54 6.3σ"
  - label: Gaia DR4 period doubling
    value: "2 × VariShortTimescale period"
    dim: "GaiaSource flagged generic short-timescale variability at half periods"
  - label: LISA 4-yr SNR
    value: "0.22 to 0.63 avg (0.12 to 0.35 edge-on)"
    dim: "Subthreshold foreground; zero new LISA double white dwarfs below 20 min"
viewer_data:
  export_pill: "Three Ellipsoidal Compact Binary Phase Curves (ZTF DR24)"
  plot:
    title: "ZTF DR24 orbital phase curves (deep vs. shallow minima)"
    mode: phase
    x_label: "Orbital phase (deep minimum at 0.0)"
    y_label: "Relative magnitude (Δmag)"
    invert_y: true
    x_min: 0.0
    x_max: 1.0
    y_min: -0.16
    y_max: 0.17
    annotations:
      - x: 0.04
        y: 0.148
        text: "Deep min (phase 0)"
      - x: 0.52
        y: 0.087
        text: "Shallow min (phase 0.5)"
    series:
      - label: "Gaia DR4 2005492067877090432 (69.92 min)"
        color: "#1F4E79"
        style: line+points
        points:
          - [0.0208, 0.0822]
          - [0.0625, 0.06]
          - [0.1042, 0.0252]
          - [0.1458, -0.0152]
          - [0.1875, -0.0495]
          - [0.2292, -0.0725]
          - [0.2708, -0.077]
          - [0.3125, -0.0576]
          - [0.3542, -0.0247]
          - [0.3958, 0.0069]
          - [0.4375, 0.0381]
          - [0.4792, 0.0586]
          - [0.5208, 0.0593]
          - [0.5625, 0.0444]
          - [0.6042, 0.0149]
          - [0.6458, -0.0214]
          - [0.6875, -0.0535]
          - [0.7292, -0.0702]
          - [0.7708, -0.0739]
          - [0.8125, -0.0534]
          - [0.8542, -0.0157]
          - [0.8958, 0.0235]
          - [0.9375, 0.0577]
          - [0.9792, 0.0856]
      - label: "Gaia DR4 1462985329828028288 (96.16 min)"
        color: "#6B3FA0"
        style: line+points
        points:
          - [0.0208, 0.1142]
          - [0.0625, 0.0986]
          - [0.1042, 0.0685]
          - [0.1458, -0.0337]
          - [0.1875, -0.0931]
          - [0.2292, -0.1148]
          - [0.2708, -0.1312]
          - [0.3125, -0.0881]
          - [0.3542, -0.0479]
          - [0.3958, 0.0077]
          - [0.4375, 0.0408]
          - [0.4792, 0.0551]
          - [0.5208, 0.0691]
          - [0.5625, 0.0405]
          - [0.6042, 0.0048]
          - [0.6458, -0.0333]
          - [0.6875, -0.0835]
          - [0.7292, -0.1115]
          - [0.7708, -0.0874]
          - [0.8125, -0.0714]
          - [0.8542, -0.0245]
          - [0.8958, 0.0618]
          - [0.9375, 0.1112]
          - [0.9792, 0.1385]
      - label: "Gaia DR4 4231611718022614784 (106.08 min)"
        color: "#2E7D32"
        style: line+points
        points:
          - [0.0208, 0.1476]
          - [0.0625, 0.1008]
          - [0.1042, 0.0462]
          - [0.1458, -0.0021]
          - [0.1875, -0.0824]
          - [0.2292, -0.128]
          - [0.2708, -0.1272]
          - [0.3125, -0.0982]
          - [0.3542, -0.0478]
          - [0.3958, 0.0113]
          - [0.4375, 0.0596]
          - [0.4792, 0.0814]
          - [0.5208, 0.0799]
          - [0.5625, 0.065]
          - [0.6042, 0.0186]
          - [0.6458, -0.0105]
          - [0.6875, -0.0627]
          - [0.7292, -0.1147]
          - [0.7708, -0.1129]
          - [0.8125, -0.0891]
          - [0.8542, -0.0396]
          - [0.8958, 0.0382]
          - [0.9375, 0.1061]
          - [0.9792, 0.1286]
reproduce:
  command: python3 findings/code/ztf-three-ellipsoidal-compact-binaries/verify.py
  files:
    - path: findings/code/ztf-three-ellipsoidal-compact-binaries/verify.py
      label: Stdlib verifier checking astrometry, Babusiaux dust, Roche physics, LISA SNR, phase curves, viewer data, and controls
    - path: findings/code/ztf-three-ellipsoidal-compact-binaries/catalog.csv
      label: Three ellipsoidal compact binary candidates with ZTF DR24, Gaia DR4, TESS FFI, and physical parameters
    - path: findings/code/ztf-three-ellipsoidal-compact-binaries/benchmarks.csv
      label: Seven blind benchmark recoveries, ZTF J0526+5934, four Gaia DR3 neighbor null checks, and three rejected controls
    - path: findings/code/ztf-three-ellipsoidal-compact-binaries/phase_curves.csv
      label: 24-bin ZTF DR24 orbital phase curves (combined, zg, zr) on unified BMJD_TDB for all three candidates
  data_inputs: "Public ZTF DR24 photometry via SNAD v3 API (catflags=0, epochs through October 2025), ESA Gaia DR4 CDN GaiaSource/EpochPhotometry/Variability Parquet shards, MAST TESScut FFIs (S83, S49, S54), StarHorse2021 (VizieR I/354/starhorse2021), and Schlegel, Finkbeiner & Davis (1998) dust maps."
credit:
  discovered_by: "Jacob West-Roberts (@jwestrob)"
  measured_by: "Jacob West-Roberts (@jwestrob), with AI agents (Antigravity / Gemini, Claude, Codex)"
  observed_by: "Zwicky Transient Facility (Caltech / IPAC), ESA Gaia Mission (DR4), NASA TESS Mission, and Pan-STARRS1"
  found_by: "ESA Gaia DR4 previously flagged all three stars as short timescale variables at half their orbital periods. Jacob West-Roberts (@jwestrob) identified the doubled orbital periods, alternating minima, and candidate ellipsoidal binary classifications."
data:
  survey: "ZTF DR24, ESA Gaia DR4, and TESS FFI"
  release: "ZTF DR24 via SNAD v3; ESA Gaia DR4 (GaiaSource, EpochPhotometry, Variability); TESS Sectors 49, 54, and 83"
  usage_rules: "All photometric, astrometric, and imaging datasets are public archive releases."
known_check:
  date: "2026-12-14"
  sources:
    - "Local Skydex archive (1,026 Markdown findings within 120 arcsec; 2,633 CSV tables within 60 arcsec) and 27 keyword-matched open PR diffs among 100 open PRs"
    - "ESA Gaia DR4 CDN Variability tables (VariShortTimescale, VariClassifierResult, VariEclipsingBinary, VariCompactCompanion)"
    - "CfA SIMBAD TAP, arXiv API, SDSS DR18 SpecObj, LAMOST DR7 LRS, and 18 verified VizieR catalogs (VSX, Ritter & Kolb, Chen+2020, Heinze+2018, ASAS-SN, Burdge+2020, Schaffenroth+2022, El-Badry+2021 J/MNRAS/508/4106, Keller+2022 J/MNRAS/509/4171, McWhirter+2022, Prsa+2022, Gaia DR3 I/358/vcc/vshort/veb, 2RXS, 4XMM-DR13 IX/69, 2SXPS, CSC2)"
    - "Public Western eRASS1 catalog (all three sit in the Eastern Galactic hemisphere outside its footprint)"
  result: "Zero matches appear in Skydex, inspected PRs, SIMBAD, arXiv, SDSS DR18 or LAMOST DR7 spectra, or the 18 checked VizieR variable and X-ray catalogs. Gaia DR4 lists all three in VariShortTimescale at half their orbital periods (34.962, 48.079, and 53.039 min), with class S in GaiaSource and no classifier assignment in VariClassifierResult. Zero entries appear in VariEclipsingBinary or VariCompactCompanion."
reported_to: "not yet"
---

## Evidence

Three subluminous stars show 69.9 to 106.1 min periods with alternating minima confirmed in ZTF DR24 and ESA Gaia DR4. Each star varies mainly at half that period in ZTF g and r across 7.3 to 7.5 yr, reaching 39 to 85σ. A four-harmonic fit recovers the orbital subharmonic at twice the main period in all three stars at 10.4 to 10.9σ. Weighted averages of differential magnitudes inside ±0.06 phase windows confirm deeper minima at phase 0.0 than at phase 0.5 by 8.7 to 12.5σ.

Gaia DR4 G epoch photometry spanning 5.1 to 5.4 yr confirms both the main wave and the subharmonic in every target. Converting ZTF heliocentric UTC times and Gaia barycentric coordinate times to barycentric dynamical time (`BMJD_TDB`) anchors both datasets on one clock. Gaia DR4 recovers all three subharmonics at 5.4 to 8.4σ after reduced chi-squared error scaling. Matching Gaia DR4 window averages confirm alternating minima at 8.2 to 10.8σ. Homologous Gaia minus ZTF fundamental phases agree within 1.7σ across all three targets (`catalog.csv`). TESS full-frame image (FFI) cutouts recover the dominant half-period wave on each star at 6.3 to 6.8σ peak pixel signal-to-noise ratio (SNR). TESS aperture SNRs at the doubled period stay below 2.4σ and do not independently test the subharmonic.

Five checks separate ellipsoidal distortion from period aliases, blends, and pulsations. First, testing four times the main period yields null harmonic signals at 0.3 to 1.9σ and null minima differences from -0.4 to +0.6σ. Second, ZTF amplitudes are nearly achromatic with g-to-r ratios of 1.06 to 1.13 and zero color phase lag. Space-based Gaia DR4 BP, G, and RP amplitudes for Gaia DR4 2005492067877090432 likewise stay flat at 0.074, 0.072, and 0.069 mag. Third, the twice-dominant harmonic stays at 0.15% to 6.0% of the main amplitude, disfavoring sawtooth pulsations. Fourth, subtracting per-band harmonics leaves no high-frequency residual modes above 2 d^-1, with false-alarm probabilities (FAP) from 0.006 to 0.78. Gaia DR4 1462985329828028288 shows only a ground-based diurnal sampling peak at 1.003 d^-1. Fifth, all four Gaia DR3 neighbors within 7 arcsec of Gaia DR4 2005492067877090432 show null ZTF signals from 0.7 to 2.6σ.

- **Gaia DR4 2005492067877090432:** The 69.924094 min period appears in 1,969 ZTF epochs and 105 Gaia DR4 G transits. ZTF recovers the subharmonic at 10.9σ and splits evenly across both halves of the baseline at 7.8σ and 8.0σ. The twice-dominant harmonic is null at 0.13σ.
- **Gaia DR4 1462985329828028288:** The 96.157200 min period appears in 1,486 ZTF epochs and 108 cleaned Gaia DR4 G transits. ZTF recovers the subharmonic at 10.7σ and splits evenly across both halves at 7.3σ and 7.7σ. High Galactic latitude at b = +84.5 deg keeps foreground dust minimal at A_V = 0.03 mag.
- **Gaia DR4 4231611718022614784:** The 106.077189 min period appears in 1,288 ZTF epochs and 59 Gaia DR4 G transits. ZTF recovers the subharmonic at 10.4σ with a 12.5σ direct minima depth difference.

These three candidates emerged from a periodic sweep of 4,508 ZTF and 2,797 TESS compact stars searching 5 to 120 min. Selection thresholds were fixed before running the blind sweep on seven known ultracompact benchmarks plus ZTF J0526+5934 (`benchmarks.csv`). ESA Gaia DR4 `VariShortTimescale` lists all three targets at half their orbital periods. `GaiaSource` flags generic short timescale class `S`, `VariClassifierResult` assigns no class, and `VariEclipsingBinary` and `VariCompactCompanion` list zero entries.

## Measured

| Candidate | RA, Dec (deg) | `P_orb` ± err (min) | `G` / `BP-RP` / `M_G` | `plx` SNR | ZTF `A(f_orb)` (mag / σ) | Gaia `A(f_orb)` (mag / σ) | ZTF `Ag/Ar` | ZTF `4P` (σ) | TESS FFI half-period (px σ / cen px) | Gaia DR4 VST (min) |
|---|---|---|---:|---:|---:|---:|---|---:|---|---:|
| Gaia DR4 2005492067877090432 | 332.730418, +54.604553 | 69.924094 ± 0.000004 | 17.88 / +0.19 / 5.42 | 5.6 | 0.0096 / 10.9 | 0.0125 / 8.4 | 1.06 ± 0.02 | 1.4 | S83 (6.8 / 0.32) | 34.962 |
| Gaia DR4 1462985329828028288 | 198.062153, +30.279663 | 96.157200 ± 0.000023 | 18.82 / +0.58 / 7.78 | 4.7 | 0.0312 / 10.7 | 0.0263 / 5.7 | 1.13 ± 0.06 | 1.9 | S49 (6.4 / 0.17) | 48.079 |
| Gaia DR4 4231611718022614784 | 309.452905, +1.779888 | 106.077189 ± 0.000012 | 18.57 / +0.48 / 7.36 | 4.3 | 0.0203 / 10.4 | 0.0153 / 5.4 | 1.08 ± 0.04 | 0.3 | S54 (6.3 / 0.16) | 53.039 |

Direct ±0.06 phase window minima differences in ZTF measure 0.0214 ± 0.0025, 0.0678 ± 0.0072, and 0.0549 ± 0.0044 mag. Matching Gaia DR4 window differences measure 0.0250 ± 0.0028, 0.0484 ± 0.0045, and 0.0676 ± 0.0083 mag. Residual reduced chi-squared around four-harmonic ZTF fits equals 1.09, 1.46, and 1.78, with no multi-epoch outbursts over 7.3 to 7.5 yr. Only one isolated ZTF g epoch in Gaia DR4 1462985329828028288 sits 0.70 mag bright of median. All three stars show clean Gaia DR4 single-star astrometric fit residuals with renormalized unit weight error (RUWE) from 0.97 to 1.01. For Gaia DR4 2005492067877090432, the 0.32 pixel TESS centroid offset equals 6.7 arcsec and cannot separate the brighter 6.07 arcsec neighbor. Direct null ZTF light curves of all four neighbors instead localize the signal onto the target. All three stars lie in the Eastern Galactic hemisphere outside German public eRASS1 coverage. No detections appear in all-sky 2RXS or archival pointed 4XMM-DR13, 2SXPS, and CSC2 catalogs. Archival optical spectra are absent in SDSS DR18 and LAMOST DR7.

## Inferred

Surface brightness radii and orbital periods place all three visible stars near their Roche lobes, accounting for large tidal amplitudes and unequal minima. We apply color-dependent Gaia extinction from Babusiaux et al. (2018) and exact quartic bolometric corrections from Andrae et al. (2018). The mass-independent Roche period-density relation then implies donor masses of 0.24, 0.21, and 0.18 M_sun if filling. Parallax errors alone span 0.15 to 0.42, 0.11 to 0.42, and 0.09 to 0.38 M_sun (`catalog.csv`).

- **Gaia DR4 2005492067877090432:** Foreground dust is A_V = 0.99 ± 0.16 mag, measured from 53 StarHorse2021 stars within 3 arcmin at 2.5 to 3.8 kpc. Dereddening places this 3.10 kpc star at intrinsic color (BP-RP)_0 = -0.35 and M_G0 = 4.43. Its photometric temperature spans 24,000 to 30,000 K across the dust uncertainty. Its radius of 0.163 [0.139 to 0.198] R_sun fills 80% [68% to 97%] of its lobe for an assumed 0.47 + 0.60 M_sun pair. These properties match the detached, tidally distorted hot subdwarf binary CD-30 11223 at 70.53 min and Gaia M_G = 4.55 (Geier et al. 2013). Any distance past 2 kpc on this sightline implies A_V >= 0.8 mag and pushes the star bluer than the delta Scuti blue edge. The 10.9σ subharmonic and null 0.13σ sawtooth harmonic disfavor a 35 min blue large-amplitude pulsator (BLAP).
- **Gaia DR4 1462985329828028288 and Gaia DR4 4231611718022614784:** Full-column dust corrections give M_G0 = 7.75 and 7.14 with temperatures of 6,550 and 7,530 K. Their radii measure 0.187 [0.154 to 0.238] and 0.190 [0.154 to 0.247] R_sun, sitting well below the F-type main sequence. Both conflict with the McNamara (2011) SX Phoenicis period-luminosity relation at 4.0σ and 3.6σ in Gaia parallax. Because candidates were selected on parallax luminosity, upward parallax scatter biases this sample. Still, coherent subharmonics, sinusoidal shapes, and near-achromatic colors independently disfavor SX Phe pulsations. For assumed 0.22 + 0.70 M_sun pairs, both fill 98% [80% to 124%] and 93% [75% to 120%] of their Roche lobes. Both match stripped pre-extremely low-mass (pre-ELM) white dwarfs or evolved cataclysmic variable donors. The 0.068 ± 0.007 mag minima difference in Gaia DR4 1462985329828028288 likely adds a grazing eclipse or mild irradiation to gravity darkening.

All three binaries sit strictly below LISA's 4-year individual detection threshold under Robson, Cornish & Liu (2019) sensitivity. Gravitational wave frequencies span 0.31 to 0.48 mHz, giving sky-averaged SNRs of 0.22 to 0.63 and edge-on SNRs of 0.12 to 0.35.

## Confidence

The 69.924, 96.157, and 106.077 min photometric periods and alternating minima are firmly established by independent phase-matched detections in ZTF DR24 and Gaia DR4. Ellipsoidal compact binarity, stellar classifications, and assumed component masses are candidate interpretations requiring radial velocity spectroscopy.

## Left out

Fifteen control records from the same 5 to 120 min sweep are logged in `benchmarks.csv`.

- **Sub-20-min LISA search null:** Searching 4,508 ZTF and 2,797 TESS compact stars yielded zero new double white dwarfs below 20 min detectable by LISA. The sweep blindly recovered all seven known ultracompact benchmarks plus ZTF J0526+5934 at 20.51 min (`benchmarks.csv`). TIC 624056565 at 12.75 min overfills its Roche lobe by 3.84x and matches a pulsator. Gaia DR4 6897274241047663232 at 13.65 min shows a 1.8% wave, 16x larger than tidal limits for a 7,500 K white dwarf.
- **Outside period window:** SDSS J103104.59-021315.9 is a double-eclipsing hot subdwarf binary at 197.48 min, above our 120 min search limit.
- **Neighbor and pipeline controls:** Direct ZTF tests on all four Gaia DR3 neighbors within 7 arcsec of Gaia DR4 2005492067877090432 returned null signals. The pipeline rejected 57 SX Phe and high-amplitude delta Scuti (HADS) pulsators and all 44 slow eclipsing white dwarf binaries. It flagged 2 of 395 quiet white dwarf controls, a 0.51% false-positive rate.

## Open questions

- **Phase-resolved optical spectroscopy:** Eight or more spectra spanning one orbit per star will measure radial velocity curves and separate orbital motion from pulsation. Those spectra will distinguish hot subdwarf, stripped pre-ELM, and evolved cataclysmic variable donor atmospheres.
- **Fast multiband light curves:** Continuous u, g, r, and i photometry across one orbit will test for shallow grazing eclipses and measure orbital inclination directly.

## Reproduce

Run `python3 findings/code/ztf-three-ellipsoidal-compact-binaries/verify.py` using only the Python standard library. The script verifies `catalog.csv` and recomputes Babusiaux et al. (2018) dust, Andrae et al. (2018) bolometric corrections, radii, fills, donor masses, and LISA SNRs. It also checks alternating minima in `phase_curves.csv`, verifies all 15 controls in `benchmarks.csv`, and reconciles every `viewer_data` point against `phase_curves.csv`.
