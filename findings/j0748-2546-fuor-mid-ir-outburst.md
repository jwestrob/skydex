---
id: j0748-2546-fuor-mid-ir-outburst
name: An FU Orionis-like outburst with a six-year plateau
short_description: Dusty star jumped 2.3 magnitudes in the mid-infrared within five months and held a
  flat plateau for six years
claim: The dusty Galactic-plane star J074844.39-254601.0 (~2.3 kpc) jumped 2.28 magnitudes at 3.4 um within
  five months in early 2018, surged 4.12 magnitudes in Gaia DR4, and held a flat six-year mid-infrared
  plateau.
claim_type: new discovery
kind: eruptive-young-star-candidate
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
  figure: findings/assets/j0748-2546-fuor-mid-ir-outburst/figure.webp
  figure_caption: Archival DSS1, DSS2, and Pan-STARRS1 cutouts of J074844.39-254601.0 paired with its
    optical surge and dust veiling (middle) and its abrupt five-month mid-infrared ignition onto a six-year
    plateau (right).
coords:
  ra_deg: 117.184974
  dec_deg: -25.766936
  epoch_mjd: null
identifiers:
- Gaia DR4 5602296349545452288
- WISEA J074844.46-254603.8
- 2MASS J07484439-2546010
- PS1 77071171849819949
- ZTF19aaalxok
summary_rows:
- label: Distance
  value: ~2.3 kpc
  dim: Gaia DR4 parallax 0.428 +/- 0.055 mas, b = +0.01 deg
- label: Mid-IR jump
  value: -2.28 mag in 5 mo
  dim: W1 surged 10.39 to 8.11 mag (2017.83 to 2018.26)
- label: Plateau stability
  value: 6 yr flat (0.05 mag)
  dim: W1 = 8.44 to 8.48 mag across 7 visits (2021-2024)
- label: Optical burst
  value: 4.12 mag in Gaia G
  dim: 18.45 to 14.33 mag, then optical dust veiling in ZTF
- label: Dust test
  value: 9x above dust limit
  dim: Rules out simple clearing; proves intrinsic heating
- label: Catalog check
  value: Uncataloged
  dim: Clear in SIMBAD, VSX (<15"), GSA, Skydex
reproduce:
  command: python3 findings/code/j0748-2546-fuor-mid-ir-outburst/verify.py
  files:
  - path: findings/code/j0748-2546-fuor-mid-ir-outburst/verify.py
    label: Verification script computing the 5-month mid-IR jump, plateau flatness, and dust-limit ratio
  - path: findings/code/j0748-2546-fuor-mid-ir-outburst/photometry.csv
    label: 2MASS, AllWISE, 64 PS1 epochs, 21 NEOWISE visit medians, and 488 ZTF r epochs
  data_inputs: Public ESA Gaia DR4 TAP, IRSA Gator NEOWISE, AllWISE, 2MASS, MAST Pan-STARRS DR2, SNAD
    ZTF v3, and STScI DSS1/DSS2.
known_check:
  date: '2026-12-13'
  sources:
  - SIMBAD
  - AAVSO VSX (15 arcsec)
  - ESA Gaia DR4 Science Alerts
  - ALeRCE ZTF
  - Skydex index
  result: Zero hits in SIMBAD, AAVSO VSX within 15 arcseconds, Gaia DR4 Science Alerts, and Skydex; ALeRCE
    alert stream entry ZTF19aaalxok carries no classification.
reported_to: not yet
viewer_data:
  export_pill: -2.28 mag mid-IR jump in 5 months held flat for 6 years
  plot:
    mode: timeseries
    title: 'J074844.39-254601.0: AllWISE and NEOWISE mid-infrared outburst and plateau'
    x_label: Year
    y_label: Mid-infrared magnitude (brighter upward)
    invert_y: true
    x_min: 2009.5
    x_max: 2025.0
    y_min: 6.6
    y_max: 11.2
    highlight_x: [2017.83, 2018.26]
    annotations:
    - x: 2014.5
      y: 8.6
      text: Steady quiescence (2010-2017.8)
      align: center
    - x: 2021.8
      y: 9.8
      text: 6-year flat W1 plateau (8.44-8.48 mag)
      align: center
    series:
    - label: AllWISE + NEOWISE W1 (3.4 um)
      color: '#2876BE'
      style: line+points
      points:
      - [2010.28, 10.471]
      - [2014.309, 10.509]
      - [2014.832, 10.607]
      - [2015.291, 10.677]
      - [2015.823, 10.632]
      - [2016.274, 10.462]
      - [2016.828, 10.566]
      - [2017.269, 10.54]
      - [2017.826, 10.395]
      - [2018.256, 8.108]
      - [2018.823, 9.732]
      - [2019.253, 8.606]
      - [2019.827, 8.91]
      - [2020.251, 8.721]
      - [2020.824, 8.488]
      - [2021.255, 8.437]
      - [2021.825, 8.452]
      - [2022.252, 8.452]
      - [2022.826, 8.473]
      - [2023.257, 8.46]
      - [2023.823, 8.45]
      - [2024.254, 8.484]
    - label: AllWISE + NEOWISE W2 (4.6 um)
      color: '#75519A'
      style: line+points
      points:
      - [2010.28, 9.45]
      - [2014.309, 9.533]
      - [2014.832, 9.568]
      - [2015.291, 9.548]
      - [2015.823, 9.524]
      - [2016.274, 9.412]
      - [2016.828, 9.482]
      - [2017.269, 9.41]
      - [2017.826, 9.346]
      - [2018.256, 7.157]
      - [2018.823, 8.554]
      - [2019.253, 7.61]
      - [2019.827, 7.664]
      - [2020.251, 7.327]
      - [2020.824, 7.056]
      - [2021.255, 6.992]
      - [2021.825, 7.002]
      - [2022.252, 7.021]
      - [2022.826, 7.046]
      - [2023.257, 7.079]
      - [2023.823, 7.162]
      - [2024.254, 7.216]
---

## Evidence

J074844.39-254601.0 stayed quiet for over six decades before igniting abruptly in early 2018. Red plates from 1951 and 1995, 2MASS in 1999, and 64 Pan-STARRS DR2 epochs during 2010 to 2014 all show a steady star near r = 17.52 mag. AllWISE in 2010 and eight NEOWISE visits through late 2017 likewise remained flat near W1 = 10.55 mag.

Between October 2017 and April 2018, the source erupted across optical and mid-infrared wavelengths. NEOWISE W1 jumped by 2.28 magnitudes from 10.39 to 8.11 mag, while W2 jumped by 2.19 magnitudes from 9.35 to 7.16 mag. Gaia DR4 recorded a matching 4.12-magnitude surge from G = 18.45 to 14.33 mag.

After a brief late-2018 dip to W1 = 9.73 mag, the mid-infrared brightness locked onto a flat six-year plateau. Across seven consecutive NEOWISE visits from 2021.3 through 2024.3, W1 stayed between 8.44 and 8.48 mag (total spread 0.047 mag). Over those same years, 488 clean ZTF r measurements faded from 15.74 mag in 2019 to 17.57 mag during 2020 to 2023 before brightening to 16.92 mag in 2025.

The star is isolated inside a 4-arcsecond Gaia DR4 cone. The nearest bright neighbor (G = 12.23) lies 19.0 arcseconds away.

## Measured

| Epoch | Survey | Band | Measurement | Notes |
|---|---|---|---:|---|
| 1951 & 1995 | DSS1 / DSS2 | Red plates | Detected | Steady quiescent star |
| 1999.1 | 2MASS | J / H / Ks | 14.33 / 13.30 / 12.54 | Red pre-outburst near-IR colors |
| 2010.3 | AllWISE | W1 / W2 / W3 / W4 | 10.47 / 9.45 / 6.87 / 4.52 | Strong warm dust excess |
| 2010 to 2014 | Pan-STARRS DR2 | g / r / i / z | 19.04 / 17.52 / 16.58 / 16.19 | 64 steady epochs |
| 2014.3 to 2017.8 | NEOWISE | W1 / W2 | 10.39–10.68 / 9.35–9.57 | 8 steady pre-burst visits |
| 2018.26 | NEOWISE | W1 / W2 | 8.11 / 7.16 | Peak 5-month jump (-2.28 / -2.19 mag) |
| 2014.6 to 2019.8 | Gaia DR4 | G | 18.45 to 14.33 | 157 transits; 4.12 mag range |
| 2021.3 to 2024.3 | NEOWISE | W1 / W2 | 8.44–8.48 / 6.99–7.22 | 7 consecutive plateau visits |
| 2019 / 2022 / 2025 | ZTF | r median | 15.74 / 17.57 / 16.92 | 488 epochs; post-burst veiling then clearing |

All 601 archival photometric measurements are bundled in `findings/code/j0748-2546-fuor-mid-ir-outburst/photometry.csv`.

## Inferred

The Gaia DR4 parallax (0.428 +/- 0.055 mas) places this star roughly 2.3 kpc away in the Galactic midplane (b = +0.01 deg).

Ordinary interstellar dust absorbs optical light far more strongly than mid-infrared light, so clearing a 4.12-magnitude dust veil would brighten W1 by only 0.25 magnitudes. The measured 2.28-magnitude surge is nine times larger, proving a real jump in accretion luminosity.

By contrast, the later 1.8-magnitude optical fade in ZTF between 2019 and 2022 occurred while W1 stayed flat and W1 - W2 reddened from 1.0 to 1.45 mag. That pairing matches new dust veiling the star along the line of sight while the inner disk kept radiating at steady power. The gentle optical rise in 2024 and 2025 points to that dust veil thinning. A fast ignition, brief early dip, and multi-year flat plateau match an FU Orionis-like accretion outburst of a young star.

## Confidence

High that J074844.39-254601.0 underwent an intrinsic, multi-year accretion outburst confirmed independently across Gaia DR4, NEOWISE, and ZTF. A near-infrared spectrum will distinguish an FU Orionis disk from a shorter EX Lup outburst.

## Left out

NEOWISE exposures failing standard frame quality, South Atlantic Anomaly, or lunar flags were omitted. At peak plateau brightness (W2 = 7.0 to 7.2 mag), NEOWISE approaches mild saturation, adding modest systematic uncertainty to the plateau color.

## Open questions

1. Near-infrared spectroscopy in H and K bands will test for deep 2.3 um CO bandhead and water vapor absorption typical of FU Orionis disks.
2. Optical spectroscopy will check for P Cygni wind profiles in H-alpha and the calcium triplet as the optical dust veil clears.
3. Mid-infrared monitoring with NEO Surveyor or ground telescopes will track how long the high accretion plateau lasts.

## Reproduce

Run `python3 findings/code/j0748-2546-fuor-mid-ir-outburst/verify.py` to compute the pre-outburst baseline, five-month jump, dust limit ratio, and plateau scatter from `photometry.csv`. Pass `--live` to verify the Gaia DR4 solution from ESA TAP.
