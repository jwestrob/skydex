---
id: psr-j1904-0708-black-widow-counterpart
name: Gaia DR4 4205482687504597632 (Optical Counterpart Candidate to PSR J1904-0708 / 4FGL J1904.7-0708)
short_description: Uncataloged 5.47-hr irradiated spider optical counterpart to FAST MSP PSR J1904-0708; rules out Swift AGN
claim: 'Candidate optical black-widow spider counterpart to the single-epoch 2.06 ms FAST millisecond pulsar PSR J1904-0708 inside the 68% core of unassociated gamma-ray source 4FGL J1904.7-0708: Gaia DR4 4205482687504597632 (G = 20.00, BP-RP = 0.88, 0.58'' from the Fermi centroid) exhibits a phase-coherent P = 5.4735024 hr (0.228062600 d, FAP = 2.71e-94) single-peaked day-side irradiation light curve across 7.4 years of ZTF photometry (439 r, 96 g observations), holding phase to 27 s across 7,827 orbits with a >1.5 mag night-side drop and redder minimum color (1/32 g detections near minimum). Simultaneously, Gaia DR4 astrometry (zero proper motion, prob_agn = 0.9989) and an aperiodic 0.43-mag ZTF state jump establish that the archival Swift-XRT source 2SXPS J190444.5-070739 (Gaia DR4 4205482893680961024) is an unrelated background AGN.'
claim_type: new discovery
kind: spider-pulsar-binary
moving: false
known_host: false
discoverer: Jacob West-Roberts (@jwestrob)
discovered_date: '2026-12-13'
credit:
  discovered_by: Jacob West-Roberts (@jwestrob)
  measured_by: Jacob West-Roberts (@jwestrob), with Antigravity (Google DeepMind) as analysis agent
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
  figure_caption: 'Left: Localization inside 4FGL J1904.7-0708 showing the Fermi 68%/95% error ellipses and FAST 3'' beam; the irradiated optical counterpart sits 0.58'' from the gamma-ray center, while archival Swift-XRT source 2SXPS J190444.5-070739 is a background AGN. Center: Phase-folded 7.4-year ZTF r and g curves at P = 5.4735024 hr showing symmetric day-side heating and night-side dropout. Right: Split-epoch 2018-2019 vs 2020-2025 stability (27 s drift over 7,827 orbits) contrasted with the aperiodic 0.43-mag secular state jump of the archival Swift AGN.'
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
- label: Orbital period
  value: 5.4735024 hr
  dim: 0.2280626 d · ZTF r FAP 2.7e-94
- label: 7.4-yr coherence
  value: 27 s drift
  dim: across 7,827 orbits (2018-2025)
- label: Irradiation drop
  value: '>1.5 mag (r -> g dropout)'
  dim: peak r=19.60, g=20.23; 1/32 night g
- label: Fermi/FAST offset
  value: 0.58' from 4FGL
  dim: inside 68% core & FAST 3' beam
- label: Empirical P_chance
  value: 3.9e-4 (single source)
  dim: 1.18e-3 all Gaia DR4 CVs at 4<=|b|<=10 deg
- label: Swift XRT source
  value: Background AGN
  dim: prob_agn=0.9989, zero PM, 0.43m ZTF jump
viewer_data:
  plot:
    mode: scatter
    title: Phase-folded 7.4-year ZTF light curve (P = 5.4735024 hr)
    x_label: Orbital phase (two cycles; day-side maximum at 0.5)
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
  date: '2026-12-13'
  sources:
  - SIMBAD
  - 'ATel #17384'
  - ATNF Pulsar Catalogue
  - AAVSO VSX
  - Fermi 4FGL-DR4
  - HEASARC Swift 2SXPS
  - OpenAlex
  - arXiv
  - Skydex
  result: 'ATel #17384 (March 2025) reports only the single-epoch FAST radio spin period (2.06 ms, DM = 87.15 pc cm^-3) for PSR J1904-0708 without an optical counterpart or orbital period. Gaia DR4 4205482687504597632 previously triggered an automated 2019 Gaia Science Alert (Gaia19byg / AT 2019gah; single ZTF alert ZTF22abnvzjo) misclassified as a tentative dwarf nova (VSX type UG:), with zero prior orbital period, zero arXiv papers, zero SIMBAD entries, zero Skydex matches, and zero prior association with 4FGL J1904.7-0708 or PSR J1904-0708.'
reproduce:
  command: python3 findings/code/psr-j1904-0708-black-widow-counterpart/analyze.py
  files:
  - path: findings/code/psr-j1904-0708-black-widow-counterpart/analyze.py
    label: Standalone public-archive Gaia DR4 + HEASARC + SNAD ZTF reproduction script
  - path: findings/code/psr-j1904-0708-black-widow-counterpart/results.json
    label: Verified Gaia DR4, ZTF periodogram, coherence, and Swift AGN measurements
  - path: findings/code/psr-j1904-0708-black-widow-counterpart/ztf_spider.csv
    label: Clean 7.4-year SNAD ZTF r and g photometry for Gaia DR4 4205482687504597632
  - path: findings/code/psr-j1904-0708-black-widow-counterpart/ztf_swift_agn.csv
    label: Clean 7.4-year SNAD ZTF photometry for background AGN Gaia DR4 4205482893680961024
  data_inputs: Public ESA Gaia DR4 TAP (gaia_source, vari_summary, vari_classifier_result), Fermi-LAT 4FGL-DR4, HEASARC Swift 2SXPS, SNAD ZTF DR v3.
---

## Evidence

Inside the 68% localization core of the bright, steady, spectrally curved unassociated gamma-ray source **4FGL J1904.7-0708** (`Signif_Avg = 24.9`, `Variability_Index = 22.7`, `PLEC_SigCurv = 6.69`, `b = -6.20 deg`), FAST reported a single-epoch radio detection of the 2.06 ms millisecond pulsar **PSR J1904-0708** (`DM = 87.15 pc cm^-3`, implying `d ~ 3 kpc`) within a 3' beam (ATel #17384), while noting the archival Swift-XRT source `2SXPS J190444.5-070739` as a potential counterpart.

Cross-matching ESA Gaia DR4 variability tables and 7.4-year SNAD ZTF photometry across the entire 95% error ellipse resolves both sources cleanly:

1. **Optical black-widow counterpart candidate (`Gaia DR4 4205482687504597632` / `Gaia19byg` / `AT 2019gah`):** Located at `RA = 286.197334 deg, Dec = -7.128334 deg` (`0.58'` from the Fermi centroid, inside both the 68% Fermi core and FAST's 3' beam), this `G = 20.00` (`BP - RP = 0.88`, `RUWE = 1.033`) star previously triggered an automated May 2019 Gaia Science Alert (`Gaia19byg` / `AT 2019gah`, tentatively typed `UG:` in AAVSO VSX without a period or gamma-ray link). Gaia DR4 measures Galactic proper motion `(+2.17, -1.62) mas/yr`, parallax `+0.36 +/- 0.60 mas` (consistent with `d ~ 3 kpc`), large Gaia G-band swing (`trimmed_range_g = 2.04 mag`, `full_range = 2.91 mag`), and `prob_cv = 0.8895` (`prob_agn = 3.92e-05`).
2. **Clockwork 5.47-hour irradiation waveform:** Across `7.4` years of SNAD ZTF data (`439` `r` and `96` `g` observations, MJD `58256`–`60960`), Lomb-Scargle analysis recovers a single razor-sharp period **`P = 5.4735024 hr`** (`0.228062600 d`, `FAP = 2.71e-94` in `r`), independently recovered in `g` at `0.228061880 d`. Splitting `r`-band observations into `2018-2019` (`306` pts) and `2020-2025` (`133` pts) — separated by `7,827` orbital cycles — preserves the semi-amplitude (`0.553` vs `0.557 mag`) with a phase drift of only `27.0 s`.
3. **Day-side heating signature:** The folded curve peaks symmetrically at `r = 19.60`, `g = 20.23` (`g - r = +0.64`) and drops by `>1.5 mag` into a faint night-side trough (`r = 20.50` censored near the detection limit). Near orbital minimum, ZTF `r` records `32` detections while `g` records only `1/32` (`g > 21.5`, requiring a redder `g - r > +1.0` night side consistent with pulsar wind irradiation).
4. **Disqualifying the archival Swift-XRT source (`2SXPS J190444.5-070739`):** Its `0.35"` optical match is `Gaia DR4 4205482893680961024` (`G = 19.77`, `0.74'` from the Fermi center), which shows zero proper motion (`-0.23, -0.18 mas/yr`), zero parallax (`-0.16 +/- 0.41 mas`), Gaia DR4 `prob_agn = 0.9989` (`prob_blazar = 0.765`), and an aperiodic `0.43-mag` secular brightening between 2018 and 2019-2025 across `749` ZTF `r` epochs.

## Measured

- **Optical counterpart (`Gaia DR4 4205482687504597632`):** `P_r = 0.228062600 d` (`5.4735024 hr`), `P_g = 0.228061880 d`, `FAP = 2.71e-94`, split-epoch phase drift `27.0 s` over `7,827` orbits, `r_peak = 19.60`, `g_peak = 20.23`, night-side `g` dropout `1/32`, offset `0.58'` from `4FGL J1904.7-0708`.
- **Empirical chance-alignment rate:** Across 268 unassociated 4FGL-DR4 ellipses (`2.648 deg^2`), Gaia DR4 contains only 3 `CV`-classified stars with `trimmed_range_g > 0.8 mag` (this target, confirmed spider `4FGL J1838.2+3223`, and southern candidate `4FGL J1905.2-5120`). Using the mid-latitude (`4 <= |b| <= 10 deg`) density (`1.32 deg^-2` high-amplitude `CV`, `3.95 deg^-2` all `CV`), the single-source Poisson probability inside `r = 0.58'` is `P_chance = 3.9e-4` (`1.18e-3` for all `CV`s).
- **Archival Swift source (`Gaia DR4 4205482893680961024`):** `prob_agn = 0.9989`, `prob_blazar = 0.765`, zero proper motion, `0.43-mag` aperiodic ZTF brightening.

## Inferred

The strictly phase-coherent `5.4735 hr` single-peaked day-side heating curve, deep `>1.5 mag` optical amplitude, redder night-side color, Galactic kinematics, and `0.58'` coincidence inside the 68% core of a curved, steady Fermi-LAT source hosting the confirmed 2.06 ms FAST pulsar `PSR J1904-0708` match a black-widow millisecond pulsar binary whose low-mass companion is strongly irradiated by the pulsar wind.

## Confidence

High for the `5.4735 hr` irradiated compact-binary identification and for ruling out `2SXPS J190444.5-070739` as a background AGN; physical association with `PSR J1904-0708` remains a candidate pending radio orbital timing at `P_b = 5.4735024 hr`.

## Left out

Three Southern-sky Track 6A candidates lying outside the ZTF declination footprint (`4FGL J1905.2-5120`, `4FGL J1526.6-3810`, `4FGL J0718.8-5004`) were held back from this submission pending ground-based multi-band time-series photometry.

## Similar known objects

The exact same Fermi-LAT x Gaia DR4 x ZTF pipeline independently recovered confirmed spider pulsar controls `4FGL J2054.2+6904` (`PSO J313.4958+69.0888`, Karpova et al. 2023, recovered at `P = 7.4666 hr`), `4FGL J1838.2+3223` (`ZTF J1838+3224`, recovered at `nr95 = 0.05` in Gaia DR4's `CV` class), and `4FGL J0653.8-1330` (`P = 6.3599 hr`), while cleanly rejecting ordinary W UMa contact binaries with flat phase-folded colors.

## What would change this

1. Searching archival or new FAST radio timing observations of `PSR J1904-0708` specifically at `P_b = 0.2280626 d` (`5.4735024 hr`) directly confirms or refutes the binary association.
2. Phase-resolved optical spectroscopy near day-side maximum (`r = 19.60`) measures the companion radial velocity semi-amplitude `K_2` and neutron star mass.
3. A short Chandra or XMM-Newton exposure separates soft intrabinary-shock X-rays at the pulsar position from the `42"`-distant Swift AGN.

## Notes

Reproduces directly from live public ESA Gaia DR4, HEASARC, and SNAD ZTF APIs via `python3 findings/code/psr-j1904-0708-black-widow-counterpart/analyze.py`.
