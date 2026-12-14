---
id: j0821-2348-changing-look-agn-xray
name: A newly awakened active galaxy with X-ray emission
short_description: Quiet galaxy brightened twelvefold for seven years alongside a 14-year mid-infrared
  rise and eROSITA X-ray emission
claim: The quiet galaxy J082124.39+234800.7 brightened twelvefold in optical light between 2014 and 2018,
  stayed bright for seven years in ZTF, rose steadily in mid-infrared light for 14 years, and appeared
  as a bright 2020 eROSITA X-ray source.
claim_type: new discovery
kind: changing-look-agn
moving: false
known_host: false
discoverer: Jacob West-Roberts (@jwestrob)
discovered_date: '2026-12-13'
credit:
  discovered_by: Jacob West-Roberts (@jwestrob)
  measured_by: "Jacob West-Roberts (@jwestrob), with AI agents (Antigravity / Gemini, Claude, Codex)"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 40
  survey: legacy
  blink_surveys:
  - dss2
  - ps1
  - legacy
  - unwise
  figure: findings/assets/j0821-2348-changing-look-agn-xray/figure.webp
  figure_caption: DSS2, Pan-STARRS1, and Legacy DR10 cutouts of J082124.39+234800.7 showing the appearance
    of a bright blue nucleus, alongside the 12x optical turn-on (middle) and 14-year monotonic mid-infrared
    rise (right).
coords:
  ra_deg: 125.351638
  dec_deg: 23.8002
  epoch_mjd: null
identifiers:
- Gaia DR4 678958600634951424
- 1eRASS J082124.5+234803
- WISEA J082124.38+234801.0
- SDSS J082124.39+234800.8
- PS1 136561253517890953
- ZTF18aafadki
summary_rows:
- label: Optical jump
  value: -2.69 mag (12x flux)
  dim: SDSS/PS1 r ~ 20.9 to ZTF r = 18.23 mag
- label: Active plateau
  value: 7 years in ZTF
  dim: 1,181 clean observations across 2018-2025
- label: Mid-IR rise
  value: -1.14 mag over 14 yr
  dim: AllWISE 15.19 to NEOWISE 14.05 mag (monotonic)
- label: X-ray source
  value: 1eRASS J082124.5+234803
  dim: DET_LIKE = 29.0, flux 3.76e-13 erg/s/cm2
- label: Astrometry
  value: Extragalactic
  dim: Zero proper motion (0.11 mas/yr), b = +29.7 deg
- label: Catalog check
  value: Uncataloged AGN
  dim: Clear in SIMBAD, Milliquas, VSX, GSA, Skydex
reproduce:
  command: python3 findings/code/j0821-2348-changing-look-agn-xray/verify.py
  files:
  - path: findings/code/j0821-2348-changing-look-agn-xray/verify.py
    label: Verification script computing the 12x optical turn-on, 14-year mid-IR rise, and dust-limit
      ratio
  - path: findings/code/j0821-2348-changing-look-agn-xray/photometry.csv
    label: SDSS, AllWISE, 57 PS1 epochs, 20 NEOWISE visit medians, and 1,181 ZTF detections
  data_inputs: Public ESA Gaia DR4 TAP, SDSS DR16, MAST Pan-STARRS DR2, SNAD ZTF v3, IRSA AllWISE/NEOWISE,
    eROSITA eRASS1, and Legacy Survey DR10.
known_check:
  date: '2026-12-13'
  sources:
  - SIMBAD
  - Milliquas
  - AAVSO VSX
  - ESA Gaia DR4 Science Alerts
  - ALeRCE ZTF
  - Skydex index
  result: Absent from SIMBAD, Milliquas, VSX, Gaia DR4 Science Alerts, and Skydex; ALeRCE ZTF18aafadki
    is unclassified.
reported_to: not yet
viewer_data:
  export_pill: 12x optical AGN turn-on held 7 years + 14-year mid-IR rise + eROSITA X-rays
  plot:
    mode: timeseries
    title: 'J082124.39+234800.7: Twelvefold optical turn-on and 14-year mid-infrared rise'
    x_label: Year
    y_label: Magnitude (optical r and mid-IR W1/W2, brighter upward)
    invert_y: true
    x_min: 2003.0
    x_max: 2026.2
    y_min: 12.6
    y_max: 21.6
    highlight_x: [2014.3, 2018.2]
    annotations:
    - x: 2008.2
      y: 19.6
      text: Quiescent 2004-2014 (r ~ 20.9)
      align: center
    - x: 2021.5
      y: 17.3
      text: 7-year bright state (r ~ 18.2) + eROSITA X-rays
      align: center
    - x: 2017.5
      y: 13.0
      text: 14-year W1/W2 torus rise (-1.14 mag)
      align: center
    series:
    - label: SDSS + Pan-STARRS1 r (quiescent)
      color: '#5B656E'
      style: points
      points:
      - [2004.0, 20.854]
      - [2010.0222, 21.042]
      - [2010.0986, 20.925]
      - [2011.0801, 20.983]
      - [2012.0649, 20.779]
    - label: ZTF r (45-day medians, 682 obs)
      color: '#DB693B'
      style: line+points
      points:
      - [2018.2953, 18.41]
      - [2018.3939, 18.388]
      - [2018.7096, 18.293]
      - [2018.8846, 18.229]
      - [2019.0568, 18.202]
      - [2019.1363, 18.208]
      - [2019.2918, 18.246]
      - [2019.437, 18.2]
      - [2019.7471, 18.208]
      - [2019.9388, 18.263]
      - [2020.0615, 18.259]
      - [2020.1216, 18.276]
      - [2020.2886, 18.24]
      - [2020.4226, 18.138]
      - [2020.7467, 18.042]
      - [2020.9081, 18.108]
      - [2021.0228, 18.096]
      - [2021.1319, 18.046]
      - [2021.2879, 18.077]
      - [2021.4438, 18.051]
      - [2021.6857, 18.154]
      - [2021.8566, 18.212]
      - [2022.1438, 18.227]
      - [2022.309, 18.23]
      - [2022.4377, 18.245]
      - [2022.6795, 18.33]
      - [2022.8615, 18.302]
      - [2023.0294, 18.262]
      - [2023.1141, 18.28]
      - [2023.2948, 18.244]
      - [2023.437, 18.122]
      - [2023.7035, 18.222]
      - [2023.8376, 18.23]
      - [2024.0013, 18.2]
      - [2024.1137, 18.246]
      - [2024.2996, 18.327]
      - [2024.4527, 18.221]
      - [2024.6864, 18.452]
      - [2024.8616, 18.531]
      - [2024.9789, 18.515]
      - [2025.1347, 18.577]
      - [2025.2687, 18.583]
      - [2025.3509, 18.459]
      - [2025.6925, 18.343]
    - label: AllWISE + NEOWISE W1 (3.4 um)
      color: '#2876BE'
      style: line+points
      points:
      - [2010.28, 15.19]
      - [2014.822, 14.801]
      - [2015.281, 14.756]
      - [2015.813, 14.697]
      - [2016.264, 14.662]
      - [2016.818, 14.491]
      - [2017.251, 14.495]
      - [2017.815, 14.397]
      - [2018.246, 14.39]
      - [2018.812, 14.265]
      - [2019.243, 14.236]
      - [2019.817, 14.195]
      - [2020.24, 14.16]
      - [2020.814, 14.129]
      - [2021.245, 14.092]
      - [2021.811, 14.106]
      - [2022.242, 14.012]
      - [2022.817, 14.058]
      - [2023.248, 14.029]
      - [2023.814, 14.062]
      - [2024.244, 14.05]
    - label: AllWISE + NEOWISE W2 (4.6 um)
      color: '#75519A'
      style: line+points
      points:
      - [2010.28, 14.188]
      - [2014.822, 13.921]
      - [2015.281, 13.921]
      - [2015.813, 13.869]
      - [2016.264, 13.768]
      - [2016.818, 13.675]
      - [2017.251, 13.667]
      - [2017.815, 13.571]
      - [2018.246, 13.503]
      - [2018.812, 13.51]
      - [2019.243, 13.344]
      - [2019.817, 13.359]
      - [2020.24, 13.286]
      - [2020.814, 13.197]
      - [2021.245, 13.213]
      - [2021.811, 13.166]
      - [2022.242, 13.109]
      - [2022.817, 13.132]
      - [2023.248, 13.092]
      - [2023.814, 13.129]
      - [2024.244, 13.067]
---

## Evidence

J082124.39+234800.7 switched from a faint, quiet galaxy into a bright blue active nucleus that has stayed luminous for seven years. Gaia DR4 measures zero parallax and zero proper motion (0.11 mas/yr) at b = +29.7 deg, confirming an isolated extragalactic source.

For at least a decade, the galaxy stayed faint and steady. SDSS DR16 imaged a quiet extended source near r = 20.85 mag, and 57 Pan-STARRS DR2 epochs during 2010 to 2014 held steady near r = 20.92 mag.

Between 2014 and 2018, the nucleus jumped twelvefold in optical light, brightening 2.69 magnitudes in r and 2.84 magnitudes in g. Gaia DR4 tracked the smooth climb (Abbe 0.0062). From 2018 through 2025, 1,181 clean ZTF measurements held a steady high plateau near r = 18.23 and g = 18.31 mag with low yearly scatter. Legacy DR10 cutouts visually show the faint Pan-STARRS dot replaced by a bright blue nuclear point source.

Mid-infrared and X-ray archives confirm an awakened supermassive black hole. AllWISE in 2010 and 20 NEOWISE visits through 2024 trace a continuous 14-year climb, brightening 1.14 magnitudes in W1 and 1.12 magnitudes in W2. Independently, the 2020 eROSITA eRASS1 catalog detects a bright X-ray counterpart (`1eRASS J082124.5+234803`, likelihood 29.0, flux 3.76e-13 erg/s/cm2).

## Measured

| Epoch | Survey | Band / Metric | Measurement | Notes |
|---|---|---|---:|---|
| ~2004 | SDSS DR16 | g / r / i | 21.06 / 20.85 / 20.55 | Quiescent extended galaxy (`class = 3`) |
| 2010.3 | AllWISE | W1 / W2 / W3 | 15.19 / 14.19 / 11.33 | Pre-turn-on mid-IR level |
| 2010 to 2014 | Pan-STARRS DR2 | g / r / i | 21.11 / 20.92 / 20.57 | 57 steady epochs; g - r = 0.19 |
| 2014.6 to 2019.8 | Gaia DR4 | G | 19.98 to 18.16 | 64 transits; Abbe = 0.0062, RUWE = 0.95 |
| 2014.8 to 2024.2 | NEOWISE | W1 / W2 | 14.80 -> 14.05 / 13.92 -> 13.07 | 20 consecutive rising visits |
| 2018 to 2025 | ZTF | r / g median | 18.23 / 18.31 | 1,181 obs; g - r = 0.08 |
| 2020 | eROSITA eRASS1 | 0.2 to 2.3 keV | 3.76e-13 erg/s/cm2 | `1eRASS J082124.5+234803` (`DET_LIKE = 29.0`) |

All 1,285 photometric measurements are bundled in `findings/code/j0821-2348-changing-look-agn-xray/photometry.csv`.

## Inferred

Ordinary interstellar dust absorbs optical light far more strongly than mid-infrared light, changing 3.4 um brightness by only about 6 percent of an optical shift. Clearing a 2.69-magnitude dust screen would shift W1 by just 0.16 magnitudes and blue g - r by about 1.0 magnitude. Instead, W1 brightened by 1.14 magnitudes (seven times the dust limit) while g - r changed by only 0.11 magnitudes.

These measurements point to an intrinsic accretion turn-on in a changing-look active galaxy. The stable optical plateau with small yearly scatter matches a thermal accretion disk, distinguishing it from a violently flaring blazar jet. Meanwhile, the smooth 14-year mid-infrared rise tracks a parsec-scale dust torus warming slowly around the newly active core. A slight optical dimming in 2024 and 2025 (r = 18.41 and 18.52 mag) suggests the active state is now gently evolving.

## Confidence

High that J082124.39+234800.7 is an uncataloged active galaxy that underwent a twelvefold optical turn-on with mid-infrared heating and X-ray emission. An optical spectrum will measure redshift and confirm broad emission lines.

## Left out

NEOWISE exposures failing standard frame quality, South Atlantic Anomaly, or lunar filters were excluded. A brighter optical state also appears on the 1955 DSS1 plate, indicating the nucleus may undergo multi-decade accretion cycles.

## Open questions

1. An optical spectrum from DESI or a medium aperture telescope will measure redshift, test for broad Balmer lines, and estimate black hole mass.
2. Archival spectroscopic searches will check whether broad lines were weak or absent during the 2004 to 2014 faint state.
3. Continued X-ray and optical monitoring will test whether the mild 2024 to 2025 optical decline propagates into the X-ray corona and dust torus.

## Reproduce

Run `python3 findings/code/j0821-2348-changing-look-agn-xray/verify.py` to compute the twelvefold optical turn-on, 14-year mid-infrared rise, and dust limit test from `photometry.csv`. Append `--live` to verify the Gaia DR4 solution from ESA TAP.
