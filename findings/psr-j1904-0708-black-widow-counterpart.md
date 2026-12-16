---
id: psr-j1904-0708-black-widow-counterpart
name: Gaia DR4 4205482687504597632 (Candidate 5.47-hr Optical Counterpart to PSR J1904-0708 / 4FGL J1904.7-0708)
short_description: Candidate 5.47-hr optical variable (0.90-mag ZTF r swing) inside 4FGL J1904.7-0708; Swift source is a likely AGN
claim: 'Candidate 5.4735-hour optical counterpart to the single-epoch 2.06 ms FAST millisecond pulsar PSR J1904-0708 inside the 68% core of unassociated gamma-ray source 4FGL J1904.7-0708. Across 439 ZTF r-band detections spanning 7.4 years (11,855 cycles), Gaia DR4 4205482687504597632 (G = 20.00, BP - RP = 0.88, 0.58'' from the Fermi centroid) shows a coherent weighted Lomb-Scargle period of P = 5.4735024 hr (0.22806260 d, FAP = 2.71e-94) with a 0.903-mag bright-to-faint median decline (Gaia trimmed G range 2.04 mag). The 96 ZTF g-band detections support modulation at the prespecified r-band frequency (single-frequency p = 1.28e-4) but do not peak there independently. Simultaneously, Gaia DR4 astrometry (near-zero proper motion, prob_agn = 0.9989) and a 0.430-mag ZTF r secular brightening between 2018 and 2019-2025 favor a background AGN for the archival Swift-XRT source 2SXPS J190444.5-070739 (Gaia DR4 4205482893680961024). Physical association with PSR J1904-0708, night-side reddening (catalog photometry lacks exposure-specific upper limits), and binary subtype remain unestablished; a magnetic CV or 10.947-hr ellipsoidal binary remains viable.'
claim_type: candidate detection
kind: spider-pulsar-binary
moving: false
known_host: false
discoverer: Jacob West-Roberts (@jwestrob)
discovered_date: '2026-12-13'
credit:
  discovered_by: Jacob West-Roberts (@jwestrob)
  measured_by: Jacob West-Roberts (@jwestrob), with AI agents (Antigravity / Gemini, Codex)
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
  blink_surveys:
  - dss2
  - legacy
  - unwise
  figure: findings/assets/psr-j1904-0708-black-widow-counterpart/figure.webp
  figure_caption: '(a) Localization inside 4FGL J1904.7-0708 showing the Fermi 68% and 95% error ellipses and FAST 3'' beam; Gaia DR4 4205482687504597632 sits 0.58'' from the gamma-ray center, while archival Swift-XRT source 2SXPS J190444.5-070739 is a likely background AGN at 0.74''. (b) Phase-folded 7.4-year ZTF r (439 obs) and g (96 obs) detections and binned medians at P = 5.473502 hr showing a 0.903-mag bright-to-faint median decline in r. (c) Top: split-epoch ZTF r curves for early 306 vs. late 133 observations (phase offset 27 ± 185 s across the 7,827-cycle median gap). Bottom: 749 ZTF r detections and yearly medians for the archival Swift-XRT AGN showing a -0.430-mag median brightening after 2018.'
coords:
  ra_deg: 286.197334
  dec_deg: -7.128334
  epoch_mjd: null
identifiers:
- Gaia DR4 4205482687504597632
- Gaia19byg
- AT 2019gah
- ZTF22abnvzjo
- 4FGL J1904.7-0708
- PSR J1904-0708
- PSO J286.1973-07.1283
summary_rows:
- label: ZTF r period
  value: 5.4735024 hr (0.2280626 d)
  dim: 439 r obs · FAP 2.71e-94 · g at r freq p = 1.28e-4 (blind g peak 1.245 d)
- label: Split-epoch phase
  value: 27 ± 185 s offset
  dim: early 306 vs late 133 r obs · median gap 7,827 cycles (total span 11,855 cycles)
- label: Modulation depth
  value: 0.903 mag ZTF r median decline
  dim: bright r = 19.60, g = 20.23; faint r = 20.50; Gaia trimmed G range 2.04 mag
- label: Fermi / FAST offset
  value: 0.58' from 4FGL center
  dim: inside 68% core & FAST 3' beam
- label: Local P_chance
  value: 3.9e-4 (high-amp CV) / 1.18e-3 (all CV)
  dim: single-field Poisson odds; ~10%–27% illustrative across 268 unassociated fields
- label: Swift XRT source
  value: Likely background AGN
  dim: prob_agn = 0.9989, near-zero PM, -0.430 mag ZTF r median shift after 2018
viewer_data:
  plot:
    mode: scatter
    title: Phase-folded 7.4-year ZTF light curve (P = 5.4735024 hr)
    x_label: Orbital phase (two cycles; bright maximum at 0.5)
    y_label: Apparent ZTF magnitude (brighter downward)
    y_invert: true
    series:
    - label: ZTF r-band phase median (439 obs)
      color: '#C85A32'
      style: line
      points:
      - - 0.0357
        - 20.601
      - - 0.1071
        - 20.502
      - - 0.1786
        - 20.519
      - - 0.25
        - 20.339
      - - 0.3214
        - 20.046
      - - 0.3929
        - 19.784
      - - 0.4643
        - 19.54
      - - 0.5357
        - 19.595
      - - 0.6071
        - 19.748
      - - 0.6786
        - 19.975
      - - 0.75
        - 20.173
      - - 0.8214
        - 20.366
      - - 0.8929
        - 20.511
      - - 0.9643
        - 20.443
      - - 1.0357
        - 20.601
      - - 1.1071
        - 20.502
      - - 1.1786
        - 20.519
      - - 1.25
        - 20.339
      - - 1.3214
        - 20.046
      - - 1.3929
        - 19.784
      - - 1.4643
        - 19.54
      - - 1.5357
        - 19.595
      - - 1.6071
        - 19.748
      - - 1.6786
        - 19.975
      - - 1.75
        - 20.173
      - - 1.8214
        - 20.366
      - - 1.8929
        - 20.511
      - - 1.9643
        - 20.443
    - label: ZTF g-band phase median (96 obs)
      color: '#1F5A7A'
      style: line
      points:
      - - 0.2917
        - 20.611
      - - 0.375
        - 20.403
      - - 0.4583
        - 20.152
      - - 0.5417
        - 20.242
      - - 0.625
        - 20.315
      - - 0.7083
        - 20.834
      - - 1.2917
        - 20.611
      - - 1.375
        - 20.403
      - - 1.4583
        - 20.152
      - - 1.5417
        - 20.242
      - - 1.625
        - 20.315
      - - 1.7083
        - 20.834
known_check:
  date: '2026-12-15'
  sources:
  - SIMBAD
  - 'ATel #17384 & ATel #17387 (published 2025-09-11 for 2025-03-23 FAST epoch)'
  - ATNF Pulsar Catalogue
  - AAVSO VSX
  - Fermi 4FGL-DR4
  - HEASARC Swift 2SXPS
  - OpenAlex
  - arXiv
  - Skydex
  result: 'ATel #17384 and correction ATel #17387 (Fang et al., published 11 Sep 2025) report a single-epoch 23 March 2025 FAST radio detection of PSR J1904-0708 (P = 2.05794 ± 0.00003 ms, DM = 87.15 ± 0.05 pc cm^-3) and note an archival Swift-XRT source without an optical counterpart or orbital period. Gaia DR4 4205482687504597632 previously triggered an automated May 2019 Gaia Science Alert (Gaia19byg / AT 2019gah; single ZTF alert ZTF22abnvzjo) tentatively typed UG: in AAVSO VSX with zero prior orbital period, zero arXiv papers, zero SIMBAD entries, and zero prior association with 4FGL J1904.7-0708 or PSR J1904-0708.'
reproduce:
  command: python3 findings/code/psr-j1904-0708-black-widow-counterpart/analyze.py
  files:
  - path: findings/code/psr-j1904-0708-black-widow-counterpart/analyze.py
    label: Standalone public-archive Gaia DR4 + HEASARC + SNAD ZTF reproduction script
  - path: findings/code/psr-j1904-0708-black-widow-counterpart/results.json
    label: Audited Gaia DR4, ZTF periodogram, split-epoch uncertainty, 2P harmonic test, and Swift AGN measurements
  - path: findings/code/psr-j1904-0708-black-widow-counterpart/ztf_spider.csv
    label: Clean 7.4-year SNAD ZTF r and g photometry for Gaia DR4 4205482687504597632
  - path: findings/code/psr-j1904-0708-black-widow-counterpart/ztf_swift_agn.csv
    label: Clean 7.4-year SNAD ZTF photometry for background AGN Gaia DR4 4205482893680961024
  data_inputs: Public ESA Gaia DR4 TAP (gaia_source, vari_summary, vari_classifier_result), Fermi-LAT 4FGL-DR4, HEASARC Swift 2SXPS, SNAD ZTF DR v3.
---

## Evidence

Inside the 68% localization core of the bright, steady, spectrally curved unassociated gamma-ray source **4FGL J1904.7-0708** (`Signif_Avg = 24.9`, `Variability_Index = 22.7`, `PLEC_SigCurv = 6.69`, `b = -6.20 deg`), FAST reported a single-epoch radio detection on 23 March 2025 of the millisecond pulsar **PSR J1904-0708** (`P = 2.05794 ± 0.00003 ms`, `DM = 87.15 ± 0.05 pc cm^-3`; Fang et al., ATel #17384 and ATel #17387, published 11 September 2025), noting an archival Swift-XRT X-ray source (`(1.0 ± 0.2)e-2 counts/s`, 34 photons) in the region.

Cross-matching ESA Gaia DR4 variability tables and 7.4-year SNAD ZTF photometry across the 95% error ellipse separates two distinct optical sources inside the 68% core:

1. **Candidate optical counterpart (`Gaia DR4 4205482687504597632` / `Gaia19byg` / `AT 2019gah`):** Located at `RA = 286.197334 deg, Dec = -7.128334 deg` (`0.58'` from the Fermi centroid, inside both the 68% core and a 3' FAST beam centered on 4FGL), this `G = 20.00` (`BP - RP = 0.88`, `RUWE = 1.033`) star previously triggered an automated May 2019 Gaia Science Alert (`Gaia19byg` / `AT 2019gah`, tentatively typed `UG:` in AAVSO VSX without a period or gamma-ray link). Gaia DR4 measures Galactic proper motion `(+2.17, -1.62) mas/yr`, parallax `+0.36 ± 0.60 mas`, Gaia G-band variability `trimmed_range_g = 2.04 mag` (`full_range = 2.91 mag`), and classifier probabilities `prob_cv = 0.8895` and `prob_agn = 3.92e-05`.
2. **Coherent 5.4735-hour ZTF r-band modulation:** Across 7.4 years of SNAD ZTF photometry (`439` `r` detections spanning MJD `58256.46`–`60960.15`, `11,855` cycles; `96` `g` detections spanning MJD `58259.42`–`60944.20`), weighted Lomb-Scargle analysis in `r` recovers **`P_r = 5.4735024 hr`** (`0.22806260 d`, `FAP = 2.71e-94`). A blind Lomb-Scargle search on the 96 `g` detections peaks at `1.2453 d` (`FAP = 0.126`) rather than `5.47 hr`; at the prespecified `r`-band frequency, `g` supports modulation with single-frequency `p = 1.28e-4`. Splitting `r` into the early 306 detections (2018–2019 plus two May 2020 points) and late 133 detections (2020–2025, separated by a median gap of `1,785.05 d` = `7,827` cycles) yields consistent semi-amplitudes (`0.553` vs. `0.557 mag`) and a phase offset of `27 ± 185 s` (fixed-period uncertainty).
3. **Measured ZTF amplitude and color limitation:** The folded `r` light curve has a bright-window (`phi in [0.40, 0.60]`) median of `r = 19.598` (`g = 20.234`) and a faint-window (`|phi| <= 0.12`) median of `r = 20.502`, giving a measured **`0.903 mag`** bright-to-faint median decline (`1.060 mag` across plotted `r`-bin medians). Within `±0.12` cycles of minimum, the SNAD catalog contains `32` `r` detections and `1` `g` detection without exposure-specific upper limits; that lone `g` detection (`20.254 ± 0.129` at MJD `58342.3178`) paired with an `r` detection 8.4 minutes later (`19.689 ± 0.098`) gives `g - r ≈ 0.56 ± 0.16`, consistent with the bright-window color (`0.64`). Night-side reddening and any `>1.5 mag` ZTF drop are therefore unestablished without forced photometry.
4. **Likely background AGN for the archival Swift-XRT source (`2SXPS J190444.5-070739`):** Its `0.35"` optical match is `Gaia DR4 4205482893680961024` (`G = 19.77`, `0.74'` from the Fermi center), which shows near-zero proper motion (`-0.23, -0.18 mas/yr`), parallax `-0.16 ± 0.41 mas`, Gaia DR4 `prob_agn = 0.9989` (`prob_blazar = 0.765`), and a `-0.430 mag` median brightening in ZTF `r` from `19.830` in 2018 (288 detections) to `19.400` in 2019–2025 (461 detections), with no convincing periodic signal at `5.47 hr`.

## Measured

- **Optical variable (`Gaia DR4 4205482687504597632`):** `P_r = 0.22806260 d` (`5.4735024 hr`, `FAP = 2.71e-94` across `439` `r` obs / `11,855` cycles), blind `g`-band peak `1.2453 d` (`FAP = 0.126`), `g` single-frequency modulation at `f_r` `p = 1.28e-4`, split-epoch phase offset `27 ± 185 s` across the `7,827`-cycle median gap, `r_bright = 19.598`, `g_bright = 20.234`, `r_faint = 20.502` (`0.903 mag` decline), Gaia `trimmed_range_g = 2.04 mag`, offset `0.584'` from `4FGL J1904.7-0708`.
- **Double-period harmonic check (`2P = 10.947 hr`):** A weighted 6-harmonic F-test on ZTF `r` comparing even harmonics (`[2, 4, 6]`) against full harmonics (`[1..6]`) yields `p = 2.54e-4`, indicating statistically significant asymmetry between alternating cycles at `2P` while leaving ellipsoidal modulation at `2P` viable pending spectroscopy.
- **Local versus survey-wide chance-alignment odds:** Using mid-latitude (`4 <= |b| <= 10 deg`) Gaia DR4 `CV` densities (`1.32 deg^-2` for `trimmed_range_g > 0.8 mag`, `3.95 deg^-2` all `CV`), the single-field Poisson probability inside `r = 0.584'` is `P_chance = 3.9e-4` (`1.18e-3` all `CV`). Because the parent search scanned 268 unassociated 4FGL fields, naive survey-wide trials without conditioning on confirmed FAST pulsars yield illustrative rates of `10%` (high-amplitude `CV`) and `27%` (all `CV`).
- **Archival Swift source (`Gaia DR4 4205482893680961024`):** `prob_agn = 0.9989`, `prob_blazar = 0.765`, near-zero proper motion, `-0.430 mag` ZTF `r` median shift (`2018` vs. `2019–2025`).

## Inferred

The phase-coherent `5.4735 hr` optical modulation, `0.903 mag` ZTF `r` decline (`2.04 mag` Gaia trimmed `G` range), Galactic proper motion, and `0.58'` position inside the 68% core of a curved, steady Fermi-LAT source hosting the confirmed 2.06 ms FAST pulsar `PSR J1904-0708` make `Gaia DR4 4205482687504597632` a candidate spider millisecond pulsar companion (black widow or redback; photometry provides no companion mass to distinguish subtypes), while Gaia astrometry and classification favor a background AGN for `2SXPS J190444.5-070739`.

## Confidence

The `5.4735 hr` ZTF `r` periodicity and the AGN classification of `2SXPS J190444.5-070739` reproduce directly from the attached CSVs and Gaia DR4 catalog. Physical association with `PSR J1904-0708`, night-side reddening, and binary class remain unestablished; a magnetic cataclysmic variable (AM Her / polar), an ellipsoidal binary at `2P = 10.947 hr`, or chance alignment remain viable alternatives pending radio timing, forced photometry, or spectroscopy.

## Left out

Three Southern-sky candidates lying outside the ZTF declination footprint (`4FGL J1905.2-5120`, `4FGL J1526.6-3810`, `4FGL J0718.8-5004`) were excluded from this submission pending ground-based multi-band time-series photometry.

## Similar known objects

The same Fermi-LAT x Gaia DR4 x ZTF pipeline recovered confirmed spider pulsar controls `4FGL J2054.2+6904` (`PSO J313.4958+69.0888`, `P = 7.4666 hr`), `4FGL J1838.2+3223` (`ZTF J1838+3224`), and `4FGL J0653.8-1330` (`P = 6.3599 hr`).

## What would change this

1. Searching archival or new FAST radio observations of `PSR J1904-0708` for binary acceleration or orbital timing modulation at `P_b = 0.2280626 d` (`5.4735024 hr`, or `2P = 10.9470 hr`) directly confirms or refutes the association.
2. ZTF forced photometry (including exposure-specific upper limits) across orbital minimum tests true night-side depth and color evolution.
3. Phase-resolved optical spectroscopy near bright maximum (`r ≈ 19.6`) measures the companion radial velocity semi-amplitude `K_2` and tests for emission lines diagnostic of a magnetic CV versus an irradiated pulsar companion.
4. A short Chandra or XMM-Newton exposure separates any soft intrabinary-shock X-rays at `Gaia DR4 4205482687504597632` from the `42"`-distant Swift AGN.

## Corrections

- `2026-12-15`: Independent Codex audit of the attached ZTF CSVs and analysis script tightened six claims from the initial `2026-12-13` submission: (1) noted that blind ZTF `g` Lomb-Scargle peaks at `1.245 d` (`FAP = 0.126`) rather than `5.47 hr`, replacing the narrow-window `g` period claim with the single-frequency test at `f_r` (`p = 1.28e-4`); (2) replaced `>1.5 mag` ZTF drop and `1/32` night-side reddening claims with the measured `0.903 mag` ZTF `r` median decline and documented that the lone night-side `g` detection matches bright-window color and lacks forced-photometry upper limits; (3) added the `±185 s` fixed-period uncertainty to the `27 s` split-epoch phase offset, clarified that `7,827` cycles is the median gap (`11,855` total cycles) and that the early split includes two May 2020 points; (4) added the `2P = 10.947 hr` harmonic F-test (`p = 2.54e-4`) and explicitly noted magnetic CV and `2P` ellipsoidal alternatives plus black-widow vs. redback mass ambiguity; (5) distinguished local single-field `P_chance` from illustrative 268-field trials (`10%`–`27%`); and (6) corrected the ATel #17384 / #17387 publication date to 11 Sep 2025 (for the 23 Mar 2025 FAST observation) and replaced `figure.webp` with an updated pure-white plot removing unverified depth/color annotations.
