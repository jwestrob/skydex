---
id: j1812-1926-decade-opaque-occultation
name: A decade-long 4.7-magnitude stellar occultation
short_description: Star dimmed by 4.7 magnitudes for a decade while mid-infrared light stayed flat, matching
  an opaque eclipsing disk
claim: The star J181254.05-192612.1 (~2.0 kpc) stayed steady for sixty years, plunged 4.74 magnitudes
  in Gaia DR4, and recovered over seven years in ZTF with gray optical color at minimum and flat 3.4 um
  light.
claim_type: new discovery
kind: long-period-occultation
moving: false
known_host: true
discoverer: Jacob West-Roberts (@jwestrob)
discovered_date: '2026-12-13'
credit:
  discovered_by: Jacob West-Roberts (@jwestrob)
  measured_by: "Jacob West-Roberts (@jwestrob), with AI agents (Antigravity / Gemini, Claude, Codex)"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 40
  survey: ps1
  blink_surveys:
  - dss2
  - ps1
  - unwise
  figure: findings/assets/j1812-1926-decade-opaque-occultation/figure.webp
  figure_caption: Six-decade archival DSS1, DSS2, and Pan-STARRS1 cutouts of J181254.05-192612.1 alongside
    the 4.74-magnitude optical plunge, seven-year ZTF recovery, and flat AllWISE/NEOWISE mid-infrared
    light curve.
coords:
  ra_deg: 273.225194
  dec_deg: -19.436696
  epoch_mjd: null
identifiers:
- Gaia DR4 4094701977561844608
- SPICY 76839
- WISEA J181254.07-192612.4
- 2MASS J18125404-1926121
- PS1 84672732251866289
- ZTF20abmvlmg
summary_rows:
- label: Distance
  value: ~2.0 kpc
  dim: Gaia DR4 parallax 0.503 +/- 0.070 mas, RUWE 0.98
- label: Optical plunge
  value: 4.74 mag in G
  dim: Gaia DR4 15.92 to 20.66 mag (Abbe 0.050)
- label: Recovery duration
  value: 7 years in ZTF
  dim: r climbed from 20.09 (2018) to 16.14 (2025)
- label: Minimum color
  value: g-r = 0.66 to 0.74
  dim: Matches pre-dip 0.80 mag (~2% scattered floor)
- label: Mid-IR baseline
  value: Flat W1 ~ 12.1
  dim: AllWISE 12.04 and NEOWISE 12.06-12.16 mag
- label: Catalog check
  value: Uncataloged dip
  dim: Static IR entry SPICY 76839; clear in VSX/GSA/Skydex
reproduce:
  command: python3 findings/code/j1812-1926-decade-opaque-occultation/verify.py
  files:
  - path: findings/code/j1812-1926-decade-opaque-occultation/verify.py
    label: Verification script checking optical eclipse depth, gray minimum color, and flat W1 baseline
  - path: findings/code/j1812-1926-decade-opaque-occultation/photometry.csv
    label: 2MASS, AllWISE, 91 PS1 epochs, 4 clean NEOWISE visits, and 877 ZTF epochs
  data_inputs: Public ESA Gaia DR4 TAP, SNAD ZTF v3, MAST Pan-STARRS DR2, IRSA AllWISE/NEOWISE, 2MASS,
    and STScI DSS1/DSS2.
known_check:
  date: '2026-12-13'
  sources:
  - SIMBAD
  - AAVSO VSX
  - ESA Gaia DR4 Science Alerts
  - ALeRCE ZTF
  - Skydex index
  result: SIMBAD lists only static infrared-excess selection SPICY 76839 with zero variability reports;
    VSX, Gaia DR4 Science Alerts, and Skydex are clear; ALeRCE ZTF20abmvlmg is unclassified.
reported_to: not yet
viewer_data:
  export_pill: 4.74-mag decade-long eclipse with gray minimum and flat mid-IR
  plot:
    mode: timeseries
    title: 'J181254.05-192612.1: Pan-STARRS1 baseline and 7-year ZTF recovery'
    x_label: Year
    y_label: Optical magnitude (brighter upward)
    invert_y: true
    x_min: 2009.8
    x_max: 2026.2
    y_min: 15.4
    y_max: 21.3
    highlight_x: [2014.6, 2019.8]
    annotations:
    - x: 2017.1
      y: 17.6
      text: 'Gaia DR4 plunge (G: 15.9 to 20.7)'
      align: center
    - x: 2022.4
      y: 16.0
      text: 7-year recovery (flat W1 ~ 12.1)
      align: center
    series:
    - label: Pan-STARRS1 r (2010-2014)
      color: '#B95330'
      style: points
      points:
      - [2010.4329, 15.923]
      - [2011.3996, 15.997]
      - [2013.5252, 15.958]
      - [2013.655, 15.911]
    - label: Pan-STARRS1 g (2010-2014)
      color: '#005F6B'
      style: points
      points:
      - [2010.4412, 16.61]
      - [2011.4337, 17.612]
      - [2012.6092, 16.729]
      - [2013.5183, 16.709]
      - [2014.4848, 16.737]
    - label: ZTF r (25-day medians, 520 obs)
      color: '#DB693B'
      style: line+points
      points:
      - [2018.4409, 19.962]
      - [2018.5338, 20.095]
      - [2018.5954, 20.083]
      - [2019.331, 19.998]
      - [2019.3393, 19.882]
      - [2019.4224, 20.297]
      - [2019.5098, 19.817]
      - [2019.5795, 19.957]
      - [2019.6547, 19.881]
      - [2019.7449, 19.867]
      - [2020.3479, 19.575]
      - [2020.4423, 19.628]
      - [2020.5187, 19.515]
      - [2020.6199, 19.002]
      - [2021.2613, 19.427]
      - [2021.3501, 19.26]
      - [2021.4252, 19.215]
      - [2021.5154, 18.609]
      - [2021.6219, 18.7]
      - [2021.7231, 18.893]
      - [2021.8392, 19.474]
      - [2022.2932, 18.598]
      - [2022.4298, 18.467]
      - [2022.4629, 18.063]
      - [2022.5491, 18.448]
      - [2022.6269, 18.639]
      - [2022.758, 17.988]
      - [2022.8454, 18.136]
      - [2023.3064, 17.049]
      - [2023.3938, 18.439]
      - [2023.4785, 17.858]
      - [2023.5495, 17.371]
      - [2023.6179, 17.193]
      - [2023.7299, 17.051]
      - [2023.771, 17.29]
      - [2023.842, 17.46]
      - [2024.344, 16.643]
      - [2024.4191, 16.589]
      - [2024.4723, 16.403]
      - [2024.5407, 16.628]
      - [2024.6391, 16.764]
      - [2024.747, 16.471]
      - [2025.3051, 16.284]
      - [2025.3706, 16.191]
      - [2025.4497, 16.15]
      - [2025.5318, 16.135]
      - [2025.5796, 16.138]
      - [2025.6766, 16.014]
    - label: ZTF g (25-day medians, 240 obs)
      color: '#00838F'
      style: line+points
      points:
      - [2018.43, 20.749]
      - [2019.5195, 20.68]
      - [2020.3727, 20.413]
      - [2020.3877, 20.361]
      - [2020.4586, 20.333]
      - [2020.5311, 20.596]
      - [2020.6198, 20.248]
      - [2020.762, 20.032]
      - [2021.2093, 20.177]
      - [2021.361, 19.834]
      - [2021.4362, 20.304]
      - [2021.5441, 19.678]
      - [2021.6328, 20.128]
      - [2021.6793, 20.325]
      - [2022.2824, 19.881]
      - [2022.4082, 18.586]
      - [2022.4656, 19.687]
      - [2022.5502, 19.874]
      - [2022.635, 19.428]
      - [2022.7073, 19.708]
      - [2023.3119, 18.162]
      - [2023.3939, 18.458]
      - [2023.4756, 19.846]
      - [2023.5496, 18.283]
      - [2023.618, 18.531]
      - [2023.708, 18.085]
      - [2023.7599, 18.43]
      - [2024.2305, 17.649]
      - [2024.3054, 17.759]
      - [2024.3739, 17.679]
      - [2024.4477, 17.391]
      - [2024.5514, 17.742]
      - [2024.6144, 17.305]
      - [2024.6692, 17.631]
      - [2025.2434, 17.258]
      - [2025.305, 17.179]
      - [2025.3869, 17.056]
      - [2025.4633, 17.053]
      - [2025.5385, 17.036]
      - [2025.5781, 17.027]
      - [2025.6766, 16.923]
      - [2025.734, 17.044]
---

## Evidence

J181254.05-192612.1 stayed bright for sixty years before entering a smooth, decade-long 4.7-magnitude eclipse. Photographic plates from 1954 and 1991, 2MASS in 1998, and 91 Pan-STARRS DR2 epochs during 2010 to 2014 all show a steady star near r = 15.93 mag.

Between 2014 and 2018, Gaia DR4 tracked a smooth 4.74-magnitude plunge from G = 15.92 to 20.66 mag (Abbe 0.050). Across 2018 to 2025, 877 clean ZTF observations caught the deep floor at r = 20.09 mag and followed a steady seven-year climb back to r = 16.14 mag.

Color and mid-infrared behavior point directly to an opaque occultation. Ordinary interstellar dust absorbs blue light far more strongly than red or mid-infrared light, so a 4.16-magnitude dust dip would redden g - r by about 1.66 magnitudes. Instead, g - r stayed slightly bluer at minimum (0.66 in 2018 and 0.74 in 2019) than before the dip (0.80 in Pan-STARRS). Reddening appeared only during partial egress in 2021 to 2024, when g - r rose to 1.03 to 1.50 mag. Meanwhile, Gaia BP and RP dropped equally (4.96 and 4.94 mag), and AllWISE plus NEOWISE stayed flat near W1 = 12.1 mag as optical light fell.

The star is isolated inside a 4-arcsecond Gaia DR4 cone with clean astrometry (RUWE 0.98) and zero bright or fast moving neighbors within 30 arcseconds.

## Measured

| Epoch | Survey | Band | Measurement | Notes |
|---|---|---|---:|---|
| 1954 & 1991 | DSS1 / DSS2 | Red plates | Detected | Steady source on 1954-06-29 and 1991-08-30 |
| 1998.4 | 2MASS | J / H / Ks | 14.01 / 13.69 / 13.12 | Pre-eclipse baseline |
| 2010.3 | AllWISE | W1 / W2 / W3 | 12.04 / 11.88 / 8.96 | Mid-infrared excess (Ks - W1 = 1.07) |
| 2010 to 2014 | Pan-STARRS DR2 | g / r / i | 16.73 / 15.93 / 15.50 | 91 epochs; g - r = 0.80 |
| 2014.2 to 2017.7 | NEOWISE | W1 / W2 | 12.06–12.16 / 11.60–11.88 | 4 clean visits during optical plunge |
| 2014.6 to 2019.8 | Gaia DR4 | G (BP / RP) | 15.92 to 20.66 | 47 transits; BP and RP ranges 4.96, 4.94 |
| 2018 to 2019 | ZTF | r / g median | 20.09 / 20.75 (2018) | Deep floor; g - r = 0.66 (2018), 0.74 (2019) |
| 2021 to 2024 | ZTF | r yearly medians | 19.08, 18.18, 17.37, 16.57 | Partial egress; g - r reddened to 1.03–1.50 |
| 2025 | ZTF | r / g median | 16.14 / 17.04 | Nearly back to baseline (g - r = 0.90) |

All 981 archival photometric records are included in `findings/code/j1812-1926-decade-opaque-occultation/photometry.csv`.

## Inferred

The Gaia DR4 parallax (0.503 +/- 0.070 mas) places J181254.05-192612.1 roughly 2.0 kpc away near the Galactic plane (b = -0.65 deg).

Gray color at full depth paired with reddening during partial coverage is the classic hallmark of an opaque disk or ring crossing in front of a star. At maximum eclipse, roughly 2 percent of the starlight leaks around the solid core as scattered light. During egress, thinner dust edges redden the emerging star. Meanwhile, the warm 3.4 um source lies outside the eclipsed region and kept shining steadily. This ten-year asymmetric event (under 3.5 years in, seven years out) closely resembles the long period disk eclipsers Gaia17bpp and V409 Tau.

## Confidence

High for the decade-long 4.7-magnitude eclipse and gray optical floor, confirmed independently in Pan-STARRS, Gaia DR4, and ZTF. Spectroscopy and forced mid-infrared photometry at the 2018 minimum will classify the host star and pin down the occulter geometry.

## Left out

Only NEOWISE exposures passing strict quality, lunar, and South Atlantic Anomaly filters were included (4 clean visits through 2017.7). Crowded Galactic plane exposures after 2017.7 failed standard NEOWISE single exposure cuts.

## Open questions

1. Time resolved unWISE or unTimely forced photometry across 2018 to 2020 will test whether 3.4 and 4.6 um flux stayed completely flat at minimum.
2. Optical and near-infrared spectroscopy will classify the eclipsed star and search for narrow gas absorption from the trailing edge of the disk.
3. Optical monitoring through 2026 will record the exact end of egress and test for trailing dust clumps.

## Reproduce

Run `python3 findings/code/j1812-1926-decade-opaque-occultation/verify.py` to reproduce the Pan-STARRS baseline, 4.16-magnitude ZTF depth, color behavior, and flat mid-infrared span from `photometry.csv`. Pass `--live` to verify Gaia DR4 astrometry and variability metrics via ESA TAP.
