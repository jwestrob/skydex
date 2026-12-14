---
id: three-extreme-mid-ir-optical-transients
name: Three multi-year optical and mid-infrared transients
batch_count: 3
short_description: 'Three uncataloged sky transients: a 4.8-mag plunge, multi-decade dust clearing, and
  a cooling nuclear mid-IR flare'
claim: 'Three uncataloged transients illustrate distinct multi-year mechanisms: an off-plane 4.81-magnitude
  optical and mid-IR plunge (J1901-2005), a 2.77-magnitude dust clearing at flat W1 (J1834-2151), and
  a 4.5-year cooling nuclear flare absent from MIRONG (J1303+4655).'
claim_type: new discovery
kind: multi-year-transient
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
  figure: findings/assets/three-extreme-mid-ir-optical-transients/figure.webp
  figure_caption: Three-row archival comparison pairing sky cutouts with optical and mid-infrared light
    curves for J190121.18-200501.0 (top), J183424.28-215156.3 (middle), and J130330.86+465506.7 (bottom).
coords:
  ra_deg: 285.338263
  dec_deg: -20.083596
  epoch_mjd: null
identifiers:
- Gaia DR4 4085410790748470272
- Gaia DR4 4091523186338923264
- Gaia DR4 1554148553306326656
- 2MASS J19012117-2005008
- 2MASS J18342426-2151562
- 2MASS J13033090+4655064
- WISEA J190121.17-200500.9
- WISEA J183424.30-215153.6
- WISEA J130330.97+465507.2
summary_rows:
- label: J1901-2005 (lead)
  value: 4.81 mag r / 1.70 W1
  dim: Off-plane (b = -11.1 deg); bluer g-r at minimum
- label: J1834-2151
  value: -2.77 mag r / flat W1
  dim: Multi-decade dust clearing (PS1 19.1 to ZTF 16.4)
- label: J1303+4655
  value: 4.5-yr cooling flare
  dim: W1 -1.47, W2 -1.72 mag in spiral; absent from MIRONG
- label: Diagnostic power
  value: 3 distinct regimes
  dim: Separates luminosity drops, dust clearing, and echoes
- label: Data span
  value: 1950 to 2025
  dim: DSS1/DSS2, 2MASS, AllWISE, PS1, Gaia DR4, ZTF, NEOWISE
- label: Catalog check
  value: 0 prior variable calls
  dim: Clear across SIMBAD variables, VSX, GSA, MIRONG, Skydex
reproduce:
  command: python3 findings/code/three-extreme-mid-ir-optical-transients/verify.py
  files:
  - path: findings/code/three-extreme-mid-ir-optical-transients/verify.py
    label: Verification script validating amplitudes and dust diagnostics for all three objects
  - path: findings/code/three-extreme-mid-ir-optical-transients/catalog.csv
    label: Summary table of coordinates, Gaia DR4 astrometry, amplitudes, and catalog checks
  - path: findings/code/three-extreme-mid-ir-optical-transients/photometry.csv
    label: Combined 2MASS, AllWISE, PS1, NEOWISE, and ZTF light curves for all three targets
  data_inputs: Public ESA Gaia DR4 TAP, SNAD ZTF v3, IRSA Gator NEOWISE, AllWISE, 2MASS, MAST Pan-STARRS
    DR2, Legacy Survey DR10, and STScI DSS1/DSS2.
known_check:
  date: '2026-12-13'
  sources:
  - SIMBAD
  - AAVSO VSX
  - ESA Gaia DR4 Science Alerts
  - MIRONG (VizieR J/ApJS/252/32)
  - ALeRCE ZTF
  - Skydex index
  result: Zero variable or transient catalog matches for all three sources; J1303+4655 is cataloged only
    as host galaxy 2MASS J13033090+4655064 and is confirmed absent from MIRONG.
reported_to: not yet
viewer_data:
  export_pill: Three uncataloged multi-year optical and mid-IR transients (led by J1901-2005)
  plot:
    mode: timeseries
    title: 'Lead target J190121.18-200501.0: Synchronous 4.8-mag optical and 1.7-mag mid-IR cycle'
    x_label: Year
    y_label: Magnitude (optical r and mid-IR W1/W2, brighter upward)
    invert_y: true
    x_min: 2009.0
    x_max: 2026.2
    y_min: 10.0
    y_max: 20.8
    highlight_x: [2022.0, 2024.0]
    annotations:
    - x: 2015.5
      y: 14.2
      text: Lead target J1901-2005 (b = -11.1 deg)
      align: center
    - x: 2023.0
      y: 13.6
      text: '2022-23 plunge: 4.8 mag optical + 1.7 mag W1'
      align: center
    series:
    - label: Pan-STARRS1 r (2009-2014)
      color: '#5B656E'
      style: points
      points:
      - [2009.4883, 17.646]
      - [2010.4633, 16.791]
      - [2011.5772, 16.828]
      - [2012.6748, 17.215]
      - [2013.5363, 17.86]
      - [2013.655, 17.72]
    - label: ZTF r (25-day medians, 818 obs)
      color: '#DB693B'
      style: line+points
      points:
      - [2018.3658, 16.41]
      - [2018.4614, 16.326]
      - [2018.5503, 15.764]
      - [2018.5887, 16.246]
      - [2018.669, 15.898]
      - [2019.298, 15.572]
      - [2019.4101, 16.95]
      - [2019.4949, 16.212]
      - [2019.5331, 16.305]
      - [2019.6397, 16.188]
      - [2019.6616, 16.35]
      - [2019.7257, 15.787]
      - [2019.8214, 16.251]
      - [2019.8748, 18.888]
      - [2020.2852, 16.75]
      - [2020.3616, 16.3]
      - [2020.4423, 15.828]
      - [2020.5161, 16.801]
      - [2020.6717, 16.738]
      - [2020.8112, 16.618]
      - [2020.8714, 15.644]
      - [2021.2914, 16.16]
      - [2021.3625, 16.576]
      - [2021.4445, 15.991]
      - [2021.51, 16.426]
      - [2021.6137, 16.112]
      - [2021.6985, 15.904]
      - [2021.7695, 16.166]
      - [2021.8652, 16.3]
      - [2022.2823, 17.977]
      - [2022.3671, 18.635]
      - [2022.4463, 18.09]
      - [2022.5314, 17.253]
      - [2022.6214, 17.755]
      - [2022.6568, 17.496]
      - [2022.7387, 18.269]
      - [2022.8591, 16.959]
      - [2022.8809, 17.379]
      - [2023.3009, 19.359]
      - [2023.3693, 19.258]
      - [2023.4116, 19.004]
      - [2023.502, 19.271]
      - [2023.5603, 18.987]
      - [2023.626, 18.815]
      - [2023.7108, 19.604]
      - [2023.7845, 19.848]
      - [2023.8598, 19.532]
      - [2024.2619, 19.235]
      - [2024.3629, 18.702]
      - [2024.4382, 18.096]
      - [2024.5216, 16.962]
      - [2024.5831, 17.973]
      - [2024.6609, 16.684]
      - [2024.7088, 16.915]
      - [2024.7839, 17.786]
      - [2025.2722, 18.007]
      - [2025.3595, 16.625]
      - [2025.4388, 16.914]
      - [2025.5346, 16.742]
      - [2025.5961, 16.788]
      - [2025.6657, 17.218]
      - [2025.7546, 17.432]
      - [2025.7969, 17.316]
    - label: AllWISE + NEOWISE W1 (3.4 um)
      color: '#2876BE'
      style: line+points
      points:
      - [2010.28, 11.361]
      - [2014.762, 12.465]
      - [2015.253, 12.527]
      - [2015.744, 12.408]
      - [2016.258, 12.063]
      - [2016.727, 11.766]
      - [2017.255, 11.269]
      - [2017.714, 11.031]
      - [2018.252, 11.154]
      - [2018.701, 11.024]
      - [2019.257, 11.148]
      - [2019.707, 11.05]
      - [2020.255, 11.383]
      - [2020.703, 11.106]
      - [2021.251, 11.236]
      - [2021.7, 11.328]
      - [2022.256, 11.359]
      - [2022.706, 11.59]
      - [2023.253, 12.155]
      - [2023.703, 12.717]
      - [2024.258, 12.497]
    - label: AllWISE + NEOWISE W2 (4.6 um)
      color: '#75519A'
      style: line+points
      points:
      - [2010.28, 10.741]
      - [2014.762, 11.694]
      - [2015.253, 11.761]
      - [2015.744, 11.695]
      - [2016.258, 11.349]
      - [2016.727, 11.038]
      - [2017.255, 10.623]
      - [2017.714, 10.44]
      - [2018.252, 10.558]
      - [2018.701, 10.476]
      - [2019.257, 10.586]
      - [2019.707, 10.527]
      - [2020.255, 10.825]
      - [2020.703, 10.536]
      - [2021.251, 10.647]
      - [2021.7, 10.787]
      - [2022.256, 10.732]
      - [2022.706, 10.874]
      - [2023.253, 11.346]
      - [2023.703, 11.864]
      - [2024.258, 11.737]
---

## Evidence

Pairing 15-year optical light curves with 10-year NEOWISE trajectories cleanly separates three distinct mechanisms among uncataloged sky transients. Ordinary interstellar dust absorbs optical light far more strongly than mid-infrared light, changing 3.4 um brightness by only about 6 percent of an optical shift. Three uncataloged discoveries verified across DSS1, DSS2, Pan-STARRS DR2, Gaia DR4, ZTF, and NEOWISE span all three regimes.

**1. Off-plane synchronized plunge (`J190121.18-200501.0`, lead target).** This star lies well below the Galactic plane (b = -11.1 deg), outside thin disk star-forming clouds. It held a bright plateau during 2017 to 2021 near r = 15.8 and W1 = 11.02 mag. Across 2022 and 2023, it plunged by 4.81 magnitudes in ZTF r and 1.70 magnitudes in NEOWISE W1 before rebounding to r = 16.9 mag by 2025. At minimum, optical g - r turned bluer (1.77 to 1.23 mag) while W1 - W2 reddened (0.52 to 0.85 mag). The mid-infrared swing exceeds standard interstellar dust by sixfold.

**2. Multi-decade dust clearing (`J183424.28-215156.3`).** This star stayed faint on the 1996 DSS2 plate, red in 2MASS (J - K = 1.89), and faint across 66 Pan-STARRS DR2 epochs near r = 19.12 mag. It then brightened smoothly by 2.77 magnitudes in Gaia DR4 (Abbe 0.051) onto a steady 2018 to 2025 ZTF plateau near r = 16.4 mag. One brief reddened dip interrupted the plateau in 2021. Across the entire 14-year span from AllWISE to 2024 NEOWISE, W1 stayed near 11.5 mag, matching pure dust clearing along the line of sight.

**3. Cooling nuclear mid-infrared flare (`J130330.86+465506.7`).** Centered on the edge-on spiral galaxy `2MASS J13033090+4655064` (b = +70.1 deg), this nucleus surged in late 2015 by 1.47 magnitudes in W1 and 1.72 magnitudes in W2. Gaia DR4 recorded a matching 2.99-magnitude optical excursion during 2015 and 2016. Over the next 4.5 years, the mid-infrared echo returned smoothly to baseline by 2020. As it faded, W1 - W2 reddened steadily from 0.65 to 1.07 mag, tracking cooling nuclear dust. Direct catalog queries confirm it is absent from the published MIRONG outburst catalog (`J/ApJS/252/32`).

## Measured

| Target | Gaia DR4 ID | Position (deg) | Gal b (deg) | Parallax (mas) | Optical swing | Mid-IR W1 swing | Catalog status |
|---|---|---|---:|---:|---|---|---|
| J1901-2005 | `4085410790748470272` | 285.3383, -20.0836 | -11.11 | 0.167 +/- 0.051 | r: 15.42 to 20.23 (4.81) | 11.02 to 12.72 (1.70) | Clear (VSX/SIMBAD/GSA) |
| J1834-2151 | `4091523186338923264` | 278.6012, -21.8656 | -6.23 | 0.156 +/- 0.079 | r: 19.12 to 16.35 (-2.77) | 11.22 to 11.76 (flat) | Clear (VSX/SIMBAD/GSA) |
| J1303+4655 | `1554148553306326656` | 195.8786, +46.9185 | +70.07 | -0.409 +/- 0.481 | G: 19.01 to 21.99 (2.99) | 14.85 to 13.38 (-1.47) | Host galaxy only; absent from MIRONG |

Complete archival light curves (3,443 rows) and summary parameters are bundled in `findings/code/three-extreme-mid-ir-optical-transients/photometry.csv` and `catalog.csv`.

## Inferred

**J1901-2005.** The Gaia DR4 parallax places this star roughly 6 kpc away and 1.2 kpc below the Galactic midplane. Strong warm dust emission (W3 = 9.16, W4 = 8.20) and bluer optical light at minimum accompany its 1.7-magnitude mid-infrared cycle. Those signatures match an evolved dusty carbon star (DY Per or R CrB type) or a dusty symbiotic binary.

**J1834-2151.** Steady mid-infrared emission paired with a 2.8-magnitude optical emergence and a reddened 2021 dip indicates a dusty giant or evolved binary emerging from decades of circumstellar obscuration.

**J1303+4655.** This edge-on spiral nucleus showed a sharp mid-infrared jump, a 4.5-year smooth decay, and steadily reddening W1 - W2 color. Together, those features match nuclear dust heated by an obscured tidal disruption event, accretion flare, or nuclear supernova.

## Confidence

High that all three events are genuine, uncataloged multi-year astrophysical transients confirmed across multiple independent archives. Optical and infrared spectroscopy will establish exact classifications.

## Left out

Near J1834-2151, two faint unrelated Gaia DR4 stars sit 0.80 and 1.50 arcseconds away at G = 19.82 and 20.62 mag. Both are more than three magnitudes fainter than the bright plateau. Across all three targets, NEOWISE exposures failing standard quality, lunar, or South Atlantic Anomaly checks were excluded.

## Open questions

1. Optical and near-infrared spectra of J1901-2005 and J1834-2151 will test for carbon molecule bands, emission lines, and dust composition.
2. Optical spectroscopy of the nucleus of `2MASS J13033090+4655064` will measure host redshift, nuclear emission line ratios, and any lingering coronal lines from the 2015 flare.
3. Archival ATLAS forced photometry across 2015 to 2018 will pin down the emergence curve of J1834-2151 and the optical peak date of J1303+4655.

## Reproduce

Run `python3 findings/code/three-extreme-mid-ir-optical-transients/verify.py` to validate all three targets from `catalog.csv` and `photometry.csv`. Pass `--live` to verify all three Gaia DR4 records directly from ESA TAP.
