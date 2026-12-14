---
id: euclid-dr1-three-subarcsecond-quasar-pairs
name: Three sub-arcsecond quasar pair candidates in Euclid DR1
batch_count: 3
short_description: Three stationary sub-arcsecond quasar pair candidates in Euclid DR1, separated by 0.50 to 0.99 arcseconds
claim: Euclid DR1 resolves three stationary sub-arcsecond Gaia multiplets (0.50 to 0.99 arcseconds) with AGN-like AllWISE colors and zero archival HST or JWST imaging. One pair is absent from published lensed-quasar and dual-AGN catalogs, and two receive their first space-resolved optical and near-infrared photometry after Gaia proper-motion vetting removed four wider star-projection interlopers.
claim_type: candidate detection
status: candidate
kind: lensed-quasar-candidate
moving: false

discoverer: "Jacob West-Roberts (@jwestrob)"
credit:
  discovered_by: "Jacob West-Roberts (@jwestrob)"
  measured_by: "Jacob West-Roberts (@jwestrob), with AI agents (Antigravity / Gemini, Claude, Codex)"
discovered_date: "2026-12-13"
data_source: "ESA Euclid DR1 (VIS, NIR-Y, NIR-J, NIR-H mosaics; DOI 10.57780/esa-d079c51), Gaia DR4 multiplet list, Gaia DR3 astrometry (I/355/gaiadr3), AllWISE, Milliquas v8, and Legacy Surveys DR9/DR10"
data_credit: "Data from ESA Euclid/Euclid Consortium/NASA/DR1-2026"
reported_to: "not yet"

coords:
  ra_deg: 355.96467
  dec_deg: -29.17717

images:
  cutout: findings/assets/euclid-dr1-three-subarcsecond-quasar-pairs/cutout.webp
  cutout_label: "2QZ J234351.4-291037 · Euclid DR1 H/Y/VIS · 0.99\" stationary pair (z = 1.44)"
  fov_arcsec: 6.4
  scale_label: "1 arcsec"
  figure: findings/assets/euclid-dr1-three-subarcsecond-quasar-pairs/figure.webp
  figure_caption: "Euclid DR1 VIS, H/Y/VIS color, and PSF-subtracted NIR-H cutouts for three stationary sub-arcsecond quasar pair candidates, North up and East left. Right panels compare separation against AllWISE W1 - W2 (including 11 literature recoveries, four Gaia proper-motion rejections, and one star-pair imposter) and component color differences."

viewer: data-plot

summary_rows:
  - label: New sub-arcsecond candidate
    value: "2QZ J234351.4-291037 (0.99\", Tier 2)"
    note: "Zero-PM Gaia DR3 pair (0.6 and 2.7 sigma); catalog z = 1.44; absent from pair catalogs"
  - label: Tightest space-resolved pair
    value: "WISE J023955.33-504607.9 (0.50\", Tier 2)"
    note: "Color-matched cores over a bright red host galaxy; prior CDAGN candidate"
  - label: Third stationary pair
    value: "WISEA J023237.86-582125.8 (0.64\", Tier 2)"
    note: "|d(Y - H)| = 0.11 mag, VIS flux ratio 7.35; prior CDAGN and H22 candidate"
  - label: Gaia DR3 proper-motion vetting
    value: "Four wider pairs rejected (7.1 to 15.7 sigma)"
    note: "Exposed foreground Milky Way stars in Gaia DR3 4818607067325339520, DESI 3963, SDSS J1518, and 2QZ J2356"
  - label: Literature recoveries
    value: "11 known systems recovered"
    note: "6 confirmed lenses, 4 lens candidates, 1 HST QSO-galaxy pair; all absent from ECLIPSE DR1"
  - label: Space archive coverage
    value: "Zero HST or JWST frames within 3 arcmin"
    note: "Live MAST CAOM check on 2026-12-14 (nearest HST pointing for 2QZ J2343 is STIS at 137\")"

reproduce:
  command: python3 findings/code/euclid-dr1-three-subarcsecond-quasar-pairs/verify.py
  files:
    - path: findings/code/euclid-dr1-three-subarcsecond-quasar-pairs/verify.py
      label: Verify three stationary pairs, 11 literature recoveries, four Gaia PM rejections, and star-pair imposter
    - path: findings/code/euclid-dr1-three-subarcsecond-quasar-pairs/catalog.csv
      label: Three stationary sub-arcsecond quasar pair candidates with Gaia DR3 astrometry and Euclid colors
    - path: findings/code/euclid-dr1-three-subarcsecond-quasar-pairs/benchmarks.csv
      label: 11 recovered literature pairs, four Gaia proper-motion star projections, and WISE J1809 imposter
  data_inputs: "Public ESA Euclid DR1 VIS and NISP mosaics (tiles 102043448, 102018643, 102012356), Gaia DR4 multiplet table, Gaia DR3 astrometry (I/355/gaiadr3), AllWISE, Milliquas v8, and Legacy Surveys DR9/DR10."

known_check:
  checked_on: "2026-12-14"
  sources:
    - "ECLIPSE DR1 and Euclid Q1 strong lens catalogs (10 arcsec)"
    - "VizieR lensed-quasar and dual-AGN catalogs (CDAGN 2023ApJS..264....4, Ducourant+2024 2024A&A...685A.130, He+2023 2023A&A...672A.123, Delchambre+2019, Lemon+2019/2023, Dawes+2023; 5 arcsec)"
    - "Gaia DR3 astrometry (I/355/gaiadr3; 3.5 arcsec)"
    - "SIMBAD, Milliquas v8, SkyVet, and Skydex (10 arcsec)"
    - "MAST HST and JWST imaging archive (3 arcmin footprint check)"
  result: "2QZ J234351.4-291037 appears in SIMBAD and Milliquas only as a single quasar and is absent from every lensed-quasar and dual-AGN catalog checked. WISE J023955.33-504607.9 and WISEA J023237.86-582125.8 appear in ground-based Gaia multiplet and CDAGN candidate lists (plus He+2023 for WISEA J0232) with zero prior HST or JWST coverage within 3 arcminutes."

viewer_data:
  plot:
    title: "Component separation vs. AllWISE W1 - W2"
    x_label: "Component separation (arcsec)"
    y_label: "AllWISE W1 - W2 (Vega mag)"
    mode: scatter
    y_ref: 0.80
    export:
      pill: "Three Euclid DR1 sub-arcsecond pairs"
      caption: "Separation and blended AllWISE W1 - W2 color for three stationary sub-arcsecond pairs, 11 literature recoveries, four Gaia DR3 proper-motion rejections, and one star-pair imposter."
    annotations:
      - x: 0.99
        y: 1.068
        text: "2QZ J2343 (0.99\")"
      - x: 0.50
        y: 0.925
        text: "WISE J0239 (0.50\")"
      - x: 3.61
        y: 0.354
        text: "WISE J1809 (star pair)"
    series:
      - name: "Three stationary pairs (<1\")"
        color: "#0072B2"
        points:
          - [0.99, 1.068]
          - [0.50, 0.925]
          - [0.64, 1.026]
      - name: "Gaia PM star projections (n=4)"
        color: "#E69F00"
        points:
          - [2.09, 1.227]
          - [2.25, 1.221]
          - [1.64, 0.881]
          - [0.93, 0.871]
      - name: "Literature pairs recovered (n=11)"
        color: "#6b7280"
        points:
          - [0.71, 1.199]
          - [0.60, 1.577]
          - [1.72, 1.173]
          - [1.92, 0.853]
          - [1.38, 1.049]
          - [1.64, 1.036]
          - [3.54, 0.958]
          - [2.44, 1.394]
          - [1.26, 1.422]
          - [1.08, 1.184]
          - [0.84, 1.009]
      - name: "Star-pair color imposter (J1809)"
        color: "#D55E00"
        points:
          - [3.61, 0.354]
---

## Evidence

Three stationary Gaia multiplets resolve into sub-arcsecond candidate quasar pairs (0.50 to 0.99 arcseconds) in Euclid DR1 VIS and NISP images. We screened 4,338 Euclid cutouts matched to Gaia DR4 gravitational-lens multiplet entries by subtracting a circular point-source model from each component and comparing leftover NISP-H light against an azimuthally rotated control region. Because a circular Moffat profile is a coarse approximation to the Euclid PSF and AllWISE has a 6-arcsecond beam, mid-infrared colors measure the blended system and cannot confirm two separate quasars.

A live Gaia DR3 astrometric audit (`I/355/gaiadr3`) removed four wider pairs that initially passed our imaging screen. All four showed clean 7.1 to 15.7 sigma proper motions on one component, identifying foreground Milky Way stars projected beside quasars (documented in `Left out` and `benchmarks.csv`). Only the three sub-arcsecond pairs below survive both Euclid resolved photometry and Gaia DR3 proper-motion vetting.

Our search also recovered 11 known systems absent from ECLIPSE DR1, listed in `benchmarks.csv`. These comprise six confirmed lensed quasars (including HE 0512-3329 and WISE J055147.83-462953.6), four published lens candidates, and one HST-archived quasar-galaxy pair (ESI J044652-310215). On a small positive control panel, 3 of 6 ECLIPSE rows passed the deflector bin. That corresponds to 2 of 5 unique systems (one-sided 95% lower bound 22%, or 37% on the 3 resolved-deflector rows). Among 13 measured double-star controls (two more had blank cutouts), 0 of 13 triggered the deflector bin and 1 of 13 triggered the deflector-free bin (one-sided 95% upper bound 32%). Excess red H-band light near a pair does not establish a gravitational deflector. Both the rejected star pair WISE J180912.31+662153.3 (deflector SNR 65.5) and the rejected proper-motion interloper Gaia DR3 4818607067325339520 (deflector excess SNR 40.6) show strong H-band residuals without lensing.

- **2QZ J234351.4-291037** (0.99 arcseconds, Tier 2) is our primary new candidate, absent from every lensed-quasar and dual-AGN catalog we checked. SIMBAD and Milliquas list a single blended spectroscopic quasar at redshift 1.44. Both Gaia DR3 components are stationary, with proper-motion significances of 0.6 and 2.7 sigma and RUWE of 1.01 and 0.98. Euclid VIS resolves two clean cores (flux ratio 1.39) with moderate color offsets (|d(Y - H)| = 0.51 mag, |d(VIS - H)| = 0.43 mag) and no detected central galaxy.
- **WISE J023955.33-504607.9** (0.50 arcseconds, Tier 2) is a prior Gaia multiplet and CDAGN candidate resolved from space for the first time in Euclid DR1. Euclid VIS separates two cores with matched colors (|d(Y - H)| = 0.23 mag, |d(VIS - H)| = 0.21 mag, VIS flux ratio 2.11). Both sit over a bright symmetric red galaxy (host H-band SNR 249). A central deflector test is limited because the 5.0-pixel separation sits near the 4.0-pixel NISP-H FWHM; the wing-corrected peak excess returned SNR -6.9, which we attribute to oversubtraction. Gaia DR3 gives a 3.0 sigma proper motion on the primary with multi-peak blending flags (`IPDfmp = 25`, excess noise significance 4.8) expected for a 0.50 arcsecond blend; the secondary has a two-parameter solution.
- **WISEA J023237.86-582125.8** (0.64 arcseconds, Tier 2) is a prior CDAGN, He et al. (2023), and Gaia multiplet candidate resolved from space for the first time in Euclid DR1. Milliquas lists a blended photometric redshift of 1.80. Euclid measures the tightest color match among the three survivors (|d(Y - H)| = 0.11 mag, |d(VIS - H)| = 0.17 mag). The pair shows a high Euclid VIS flux ratio of 7.35 and no detected central galaxy. Gaia DR3 records a 3.0 sigma proper motion on the primary (`IPDfmp = 8`, quasar probability 1.00) and a two-parameter solution on the fainter component.

## Measured

| Candidate | Sep (") | Gaia G (A / B) | VIS flux ratio | \|d(Y - H)\| | \|d(VIS - H)\| | Gaia DR3 PM (A / B) | Blended W2 | Blended W1 - W2 | Catalog z | Prior pair catalogs |
|---|---:|---|---:|---:|---:|---|---:|---:|---|---|
| 2QZ J234351.4-291037 | 0.99 | 20.19 / 20.32 | 1.39 | 0.51 | 0.43 | 0.6s / 2.7s | 14.66 | +1.07 | 1.44 (2QZ) | None checked |
| WISE J023955.33-504607.9 | 0.50 | 19.78 / 20.58 | 2.11 | 0.23 | 0.21 | 3.0s / 2-param | 13.79 | +0.93 | — | CDAGN, Ducourant+24 |
| WISEA J023237.86-582125.8 | 0.64 | 18.30 / 20.56 | 7.35 | 0.11 | 0.17 | 3.0s / 2-param | 14.37 | +1.03 | 1.80 (phot) | CDAGN, He+23, Ducourant+24 |

All three blended systems exceed the AllWISE W1 - W2 = 0.80 AGN threshold (with W2 = 13.79 to 14.66 Vega mag) and are detected as unresolved blends in Legacy Survey DR10. Exact coordinates, 19-digit Gaia source IDs for both components, RUWE values, and full AllWISE W1/W2/W3 photometry are stored in `catalog.csv`. Component color differences derive from forced Euclid Moffat photometry without individual error propagation.

## Inferred

These Euclid images cannot separate gravitational lensing from a physical binary quasar, a bright host star-forming knot, or a slow foreground star projected within one arcsecond. In 2QZ J234351.4-291037, the 0.43 to 0.51 mag component color offset fits either a dual quasar or a differentially reddened or microlensed double. In WISE J023955.33-504607.9, the bright symmetric red galaxy beneath the 0.50 arcsecond pair matches either a low-redshift dual-AGN merger host or a compact lensing galaxy. In WISEA J023237.86-582125.8, the 7.35 VIS flux ratio makes a projected foreground star or faint host knot a live alternative to lensing until resolved spectra exist.

## Confidence

All three systems are Tier 2 photometric and astrometric candidates assigned after an internal automated referee review and live Gaia DR3 proper-motion vetting. Because all three separations sit below 1 arcsecond and none has resolved spectroscopy for both components, none merits Tier 1 priority. Archive checks cover ECLIPSE DR1, Euclid Q1, SIMBAD, Milliquas v8, Skydex, and MAST HST/JWST through 2026-12-14. We also queried published lensed-quasar and dual-AGN catalogs in VizieR (CDAGN, He+2023, Ducourant+2024, Delchambre+2019, Lemon+2019/2023, Dawes+2023).

## Left out

Twenty-one additional objects from the 4,338-cutout Gaia-Euclid scan are excluded from this three-pair batch:

- **Four Gaia DR3 proper-motion rejections (`benchmarks.csv`):** Live Gaia DR3 astrometry exposed moving foreground stars on one component of four pairs. Gaia DR3 4818607067325339520 (2.09", previously ranked Tier 1 from deflector excess SNR 40.6) has a southern component moving at 2.90 +/- 0.35 mas/yr (8.3 sigma, RUWE 1.06, `IPDfmp = 0`). DESI 39633425254059903 (2.25", Delchambre+2019 Grade C) moves at 3.71 mas/yr (10.2 sigma, RUWE 1.00). SDSS J151811.21+422239.4 (1.64") moves at 6.31 +/- 0.40 mas/yr (15.7 sigma, RUWE 1.05). 2QZ J235652.3-313515 (0.93", SIMBAD star entry) moves at 3.35 +/- 0.49 mas/yr (6.9 sigma; total 7.1 sigma, RUWE 1.42).
- **One star-pair color imposter (`benchmarks.csv`):** WISE J180912.31+662153.3 (3.61") shows blue stellar colors (Y - H = -0.40 and -0.51) and non-AGN AllWISE color (W1 - W2 = +0.35). Its background galaxy (deflector SNR 65.5) sits behind a foreground star pair.
- **11 recovered literature systems (`benchmarks.csv`):** Six confirmed lensed quasars, four lens candidates, and one HST-archived QSO-galaxy pair, all absent from ECLIPSE DR1.
- **Five visual and internal referee rejections:** Two likely galaxy-host blends, one single-star false positive, and two wide pairs lacking mid-IR AGN colors or showing strong color mismatch.

## Open questions

- **Spatially resolved spectroscopy:** Long-slit or adaptive-optics integral-field spectroscopy (VLT MUSE-NFM, Keck OSIRIS, or Gemini GMOS) will measure individual component spectra. Matching broad emission lines and redshifts indicate gravitational lensing; differing redshifts or velocity offsets indicate a physical dual quasar, host knot, or star projection.
- **Empirical PSF subtraction for WISE J023955.33-504607.9:** Fitting empirical field-star PSFs in Euclid VIS and NISP-H will separate host-galaxy light from a compact central deflector at 0.50 arcseconds.

## Reproduce

Run `python3 findings/code/euclid-dr1-three-subarcsecond-quasar-pairs/verify.py` (Python standard library only). The script verifies all three stationary sub-arcsecond pairs in `catalog.csv` against separation, color, AllWISE, Gaia proper-motion, and MAST checks. It also verifies the 11 literature recoveries, four Gaia proper-motion rejections (>= 7.0 sigma), and WISE J1809 imposter in `benchmarks.csv`.
