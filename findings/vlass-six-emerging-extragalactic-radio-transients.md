---
id: vlass-six-emerging-extragalactic-radio-transients
name: Six newly emerging extragalactic radio transients
batch_count: 6
short_description: Six galaxies brightened strongly in multi-epoch VLASS and ASKAP imaging, two
  paired with 2020 mid-infrared outbursts
claim: Six uncataloged extragalactic radio sources brightened strongly across 2017 to 2026 VLASS and
  ASKAP observations, led by a six-epoch monotonic rise from 1.42 to 7.65 mJy in VLASS J2202+0530
  and a 5.1-fold turn-on in a massive z = 0.0750 elliptical galaxy.
claim_type: new discovery
kind: radio-transient
moving: false
known_host: false
discoverer: "Jacob West-Roberts (@jwestrob)"
discovered_date: "2026-12-14"
credit:
  discovered_by: "Jacob West-Roberts (@jwestrob)"
  measured_by: "Jacob West-Roberts (@jwestrob), with AI agents (Antigravity / Gemini, Claude, Codex)"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 30
  survey: legacy
  blink_surveys:
  - dss2
  - ps1
  - legacy
  - unwise
  figure: findings/assets/vlass-six-emerging-extragalactic-radio-transients/figure.webp
  figure_caption: Legacy DR10 optical cutouts and multi-epoch VLASS 3 GHz plus ASKAP RACS 1.4-1.7
    GHz light curves for all six emerging extragalactic radio transients, with dashed orange lines
    marking the 2020 NEOWISE flare peaks in VLASS J0006-3322 and VLASS J0738+3628.
coords:
  ra_deg: 330.680998
  dec_deg: 5.508155
  epoch_mjd: null
identifiers:
- VLASS J2202+0530
- VLASS2QLCIR J220243.43+053029.3
- SDSS J220243.44+053029.3
- 2MASX J13460402+2812081
- VLASS2QLCIR J134604.01+281208.5
- VLASS J0006-3322
- VLASS2QLCIR J000603.82-332204.5
- VLASS J0738+3628
- VLASS2QLCIR J073849.10+362858.5
- VLASS J0847+2448
- VLASS2QLCIR J084757.31+244855.1
- VLASS J1526+3309
- VLASS2QLCIR J152609.44+330905.5
summary_rows:
- label: VLASS J2202+0530 (lead)
  value: 1.42 -> 7.65 mJy
  dim: 6-epoch monotonic VLA + ASKAP rise; W2 reddening
- label: 2MASX J1346+2812
  value: 0.73 -> 3.72 -> 3.26 mJy
  dim: z = 0.0750 elliptical (5.1x rise; flat MIR/opt)
- label: VLASS J0006-3322
  value: 2020.9 IR + alpha = +1.16
  dim: 0.54 mag W1 step precedes 2.89 mJy radio plateau
- label: VLASS J0738+3628
  value: 3-band 2020-2021 flare
  dim: ZTF g + 9.3-sigma W2 flare + 5.14 mJy VLASS surge
- label: J0847+2448 & J1526+3309
  value: ASKAP-confirmed turn-ons
  dim: Rise-and-fade (2.12 mJy) and 5-yr plateau (2.24 mJy)
- label: Catalog check
  value: 0 prior transient refs
  dim: Clear across SIMBAD, OpenAlex, and Skydex
reproduce:
  command: python3 findings/code/vlass-six-emerging-extragalactic-radio-transients/verify.py
  files:
  - path: findings/code/vlass-six-emerging-extragalactic-radio-transients/verify.py
    label: Standard-library verification script checking all six radio rises and mid-IR shifts
  - path: findings/code/vlass-six-emerging-extragalactic-radio-transients/catalog.csv
    label: Coordinates, hosts, redshifts, and multi-epoch radio measurements for all six systems
  - path: findings/code/vlass-six-emerging-extragalactic-radio-transients/lightcurves.csv
    label: Combined VLASS, ASKAP, NEOWISE, and ZTF light curves for the six targets
  data_inputs: Public CIRADA VLASS1QLv3.1/2QLv2, CADC VLASS Epochs 1-4.1 cutouts, ASKAP RACS-mid
    and RACS-high, LOFAR LoTSS DR2, IRSA NEOWISE, SDSS DR16, Legacy DR10, and ZTF photometry.
data:
  survey: VLASS Quick Look, ASKAP RACS, LOFAR LoTSS DR2, NEOWISE, ZTF, SDSS
  release: CIRADA VLASS1QLv3.1/2QLv2, CADC VLASS E1-E4.1, RACS-mid/high
  usage_rules: Public NRAO, CADC, CSIRO ASKAP, LOFAR, IRSA, SDSS, and ZTF archival data.
known_check:
  date: "2026-12-14"
  sources:
  - SIMBAD
  - NED
  - OpenAlex
  - VizieR radio transient catalogs
  - Skydex index
  result: Zero radio transient reports in SIMBAD, OpenAlex, VizieR, or Skydex for all six objects;
    only quiescent host galaxies appear in optical or infrared catalogs.
reported_to: "not yet"
viewer_data:
  export_pill: Six emerging VLASS radio transients led by 6-epoch 1.42 to 7.65 mJy rise in VLASS J2202+0530
  plot:
    mode: timeseries
    title: "Lead target VLASS J2202+0530: Six-epoch monotonic VLA and ASKAP radio rise"
    x_label: Year
    y_label: Flux density (mJy)
    invert_y: false
    x_min: 2017.0
    x_max: 2026.6
    y_min: 0.0
    y_max: 9.0
    annotations:
    - x: 2018.4
      y: 2.3
      text: VLASS E1 1.42 mJy (11 sigma)
      align: left
    - x: 2025.6
      y: 8.35
      text: VLASS E4.1 7.65 mJy (53 sigma)
      align: right
    series:
    - label: VLASS 3.0 GHz
      color: "#00838F"
      style: line+points
      points:
      - [2017.726, 1.42]
      - [2020.6093, 4.84]
      - [2023.0767, 7.25]
      - [2025.8137, 7.65]
    - label: ASKAP RACS (1.37 and 1.66 GHz)
      color: "#1BAF7A"
      style: points
      points:
      - [2021.0301, 5.76]
      - [2022.05, 6.35]
---

## Evidence

Six uncataloged extragalactic sources brightened sharply across eight years of raw VLASS Quick Look imaging. Five are independently confirmed by Australian SKA Pathfinder observations, and two followed sharp 2020 mid-infrared flares. Every candidate passed raw FITS pixel inspection, tile noise checks, and a 15-arcminute archival NVSS sidelobe spoke check. The parent search pipeline recovered all seven known radio transient benchmarks while rejecting 75 sidelobe, duplicate, and extended lobe controls.

**1. VLASS J2202+0530 (lead target).** This edge-on spiral galaxy (SDSS J220243.44+053029.3) rose monotonically across six VLA and ASKAP epochs from 1.42 mJy in 2017 to 7.65 mJy in 2025. Detection significance climbed from 10.8 to 53.5 sigma across stable tile noise with an Epoch 4.1 to Epoch 3 RMS ratio of 0.94. Archival FIRST, NVSS, and RACS-low show zero detection. Over the same decade, NEOWISE W1 - W2 reddened from +0.50 to +0.82 mag while 512 ZTF optical points stayed flat.

**2. 2MASX J13460402+2812081.** This massive elliptical galaxy at spectroscopic redshift z = 0.07495 brightened 5.1-fold at 3 GHz across four VLASS epochs. Flux climbed from 0.73 mJy in 2017 through 1.94 mJy in 2020 to 3.72 mJy in 2023 and 3.26 mJy in October 2025. ASKAP RACS-high confirmed 1.35 mJy at 1.66 GHz in January 2022. A compact field source in the same tile held constant at 1.56 to 1.53 mJy, confirming flux stability. Both NEOWISE (W1 - W2 = +0.04) and 1,794 ZTF points stayed flat.

**3. VLASS J0006-3322.** This compact southern galaxy held flat in NEOWISE near W1 = 15.79 mag for six years before stepping up sharply during 2020.4 to 2020.9. Brightness jumped by 0.54 mag in W1 and 0.46 mag in W2 and stayed elevated through late 2023. Radio emission stayed undetected in RACS-low and RACS-mid through January 2021 and marginal in VLASS Epoch 1 at 0.43 mJy (3.1 sigma). It then emerged simultaneously in ASKAP RACS-high (1.36 mJy, January 2022) and VLASS Epoch 2 (2.71 mJy, February 2022). That quasi-simultaneous pair gives an optically thick spectral index of alpha = +1.16, and VLASS Epoch 3 held steady at 2.89 mJy in September 2024.

**4. VLASS J0738+3628.** Hosted by a quiescent-color galaxy (baseline W1 - W2 = +0.25), this source displayed a chronologically ordered three-band outburst. ZTF g-band photometry brightened by roughly 0.45 mag in early 2020. Eight months later, NEOWISE recorded a sharp 9.3-sigma flare peaking at 2020.79 with Delta W2 = 0.63 mag and color W1 - W2 = +0.57. Mid-infrared emission returned cleanly to baseline by 2021.2. VLASS 3 GHz flux surged 2.6-fold above a pre-existing 1.98 mJy core to 5.14 mJy in November 2021, then faded to 2.68 mJy in July 2024. LOFAR LoTSS also detects 0.68 mJy at 144 MHz.

**5. VLASS J0847+2448 and 6. VLASS J1526+3309.** Both quiescent galaxies stayed below three-sigma VLASS Epoch 1 limits (0.34 and 0.35 mJy) and archival FIRST/NVSS before turning on across multiple epochs. VLASS J0847+2448 peaked at 2.12 mJy in October 2021 and faded to 1.12 mJy in July 2024, confirmed by ASKAP at 1.49 and 1.80 mJy. VLASS J1526+3309 held a five-year plateau of 1.88, 2.24, and 1.80 mJy across VLASS and 2.34 to 2.92 mJy in ASKAP, with flat optical and mid-infrared baselines in both galaxies.

## Measured

| Target | Position (deg) | Host and redshift | ASKAP RACS 1.37 / 1.66 GHz | VLASS 3 GHz E1 / E2 / E3 / E4.1 (mJy) | Mid-IR and optical behavior |
|---|---|---|---|---|---|
| VLASS J2202+0530 | 330.6810, +5.5082 | Edge-on spiral, z_phot = 0.121 | 5.76 / 6.35 mJy | 1.42 / 4.84 / 7.25 / 7.65 | Secular W2 reddening; ZTF flat |
| 2MASX J1346+2812 | 206.5167, +28.2024 | Elliptical, spec z = 0.0750 | — / 1.35 mJy | 0.73 / 1.94 / 3.72 / 3.26 | Flat NEOWISE and ZTF |
| VLASS J0006-3322 | 1.5159, -33.3679 | Compact galaxy, z unknown | <0.72 / 1.36 mJy | <0.41 / 2.71 / 2.89 / — | 2020.9 step (dW1 = 0.54); outside ZTF |
| VLASS J0738+3628 | 114.7046, +36.4829 | Quiescent galaxy, z_phot = 0.198 | — / — | 1.98 / 5.14 / 2.68 / — | 2020.0 ZTF + 2020.8 W2 flare (9.3 sigma) |
| VLASS J0847+2448 | 131.9888, +24.8153 | Edge-on spiral, z_phot = 0.125 | 1.49 / 1.80 mJy | <0.34 / 2.12 / 1.12 / — | Flat NEOWISE and ZTF |
| VLASS J1526+3309 | 231.5394, +33.1516 | Quiescent galaxy, z_phot = 0.094 | 2.34 / 2.92 mJy | <0.35 / 1.88 / 2.24 / 1.80 | Flat NEOWISE and ZTF |

All 331 light-curve measurements across VLASS, ASKAP, LOFAR, NEOWISE, and ZTF live in `findings/code/vlass-six-emerging-extragalactic-radio-transients/catalog.csv` and `lightcurves.csv`.

## Inferred

These six systems span young radio jet launches, episodic active-nucleus flares, and candidate obscured nuclear transients.

**VLASS J2202+0530** reaches roughly 2.9 x 10^30 erg/s/Hz at its photometric redshift of 0.121. Its steady eight-year radio climb and mid-infrared reddening toward W1 - W2 = +0.82 reach active-nucleus color territory. Those signatures point toward a newly launched compact radio jet or a strongly variable obscured active nucleus.

**2MASX J13460402+2812081** reaches 5.1 x 10^29 erg/s/Hz at 339 Mpc, and its SDSS velocity dispersion of 249.4 +/- 5.0 km/s implies a black hole near 5 x 10^8 solar masses. Quiet optical and mid-infrared emission favors a restarting radiatively inefficient radio core launching a young jet. Its exact accretion rate awaits X-ray measurement, and the 15-arcsecond ASKAP beam could blend diffuse host emission.

**VLASS J0006-3322** links a sharp 2020.9 mid-infrared step to a delayed optically thick radio emergence (alpha = +1.16). Its baseline NEOWISE color sits near W1 - W2 = +0.7, close to mid-infrared active-nucleus selection thresholds, and its 3 GHz flux stayed flat over 2.6 years. An obscured active galactic nucleus jet flare therefore stands equally alongside a delayed tidal disruption event pending optical spectroscopy.

**VLASS J0738+3628** shows a synchronized optical, mid-infrared, and radio sequence, with a pre-existing 1.98 mJy Epoch 1 core and 0.68 mJy LoTSS detection ruling out a turn-on from zero. ZTF PSF photometry on an extended host also warrants difference-imaging confirmation. An episodic active-nucleus accretion flare with a dust echo and a tidal disruption event inside a weak radio galaxy are both consistent with the data.

**VLASS J0847+2448** and **VLASS J1526+3309** reach 8.5 x 10^29 and 4.9 x 10^29 erg/s/Hz at their photometric redshifts. Higher ASKAP flux than VLASS flux in VLASS J1526+3309 indicates an optically thin steep spectrum, making the VLASS Epoch 1 to Epoch 2 jump the clean same-instrument turn-on measure. Both systems fit newly switched-on compact active nuclei or obscured nuclear transients.

## Confidence

High that all six sources underwent genuine multi-epoch extragalactic radio brightenings verified in raw VLASS FITS cutouts and independent surveys. Separating young active-nucleus jets from obscured tidal disruption events or supernovae in the five galaxies lacking spectra is a judgment call awaiting optical spectroscopy and broadband radio follow-up.

## Left out

Three real variable radio sources from the parent search were excluded from this six-object catalog because of higher observational ambiguity:
1. **2MASX J12285793+2844015** (187.241126, +28.733784) is a spectroscopic star-forming galaxy showing one bright VLASS Epoch 1 detection (2.84 mJy) followed by 0.45 to 0.52 mJy across Epochs 2 through 4.1. An apparent NEOWISE oscillation was caught and retracted as a six-month scan-direction sawtooth artifact on an extended host.
2. **VLASS J2209+2236** (332.262571, +22.601209) is an optically dark (r > 23) source showing a single-epoch Epoch 2 outburst to 7.14 mJy above a 1 to 2 mJy baseline. Deep near-infrared imaging is needed to find its host redshift and separate blazar flaring from scintillation.
3. **UCAC4 338-079303** (240.001469, -22.549961) is an Upper Sco M star showing an Epoch 2 overlapping subtile split (2.94 versus 0.64 mJy). Its small proper motion (26 mas/yr) provides weak astrometric separation from a chance background active galaxy.

Three additional candidate turn-ons were withdrawn after archival NVSS showed pre-existing 1990s detections of 4.4 to 7.9 mJy. One quasar sidelobe and one VLASS Epoch 4.1 tile calibration error were also rejected.

## Open questions

1. Optical spectroscopy of VLASS J2202+0530, VLASS J0006-3322, VLASS J0738+3628, VLASS J0847+2448, and VLASS J1526+3309 will establish spectroscopic redshifts, BPT nuclear classifications, and broad or coronal emission lines.
2. Broadband VLA or ATCA radio spectra from 1 to 18 GHz paired with VLBA parsec-scale imaging will measure spectral turnovers, compactness, and jet expansion across all six sources.
3. Difference-imaging forced photometry on archival ZTF exposures of VLASS J0738+3628 will independently confirm the 2020.0 optical brightening amplitude on its extended host galaxy.

## Reproduce

Run `python3 findings/code/vlass-six-emerging-extragalactic-radio-transients/verify.py` to check all six radio brightening ratios, the six-epoch rise of VLASS J2202+0530, and the mid-infrared shifts from `catalog.csv` and `lightcurves.csv`.
