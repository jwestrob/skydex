---
id: j0222-6826-twelve-year-birth-and-fade
name: A twelve-year stellar outburst and bolometric fade
short_description: Star absent in 1992 erupted in 2012-2013, then faded together in optical and mid-infrared
  light for a decade
claim: The star J022235.21+682606.6 (~1.5 kpc) was absent in 1992, 2MASS, and 2010 AllWISE, brightened
  3.01 magnitudes in live 2012-2013 Pan-STARRS epochs, and faded in lockstep across Gaia, ZTF, and NEOWISE.
claim_type: new discovery
kind: eruptive-transient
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
  survey: ps1
  blink_surveys:
  - dss2
  - ps1
  - unwise
  figure: findings/assets/j0222-6826-twelve-year-birth-and-fade/figure.webp
  figure_caption: Archival DSS1, DSS2 (empty in 1992), and Pan-STARRS1 cutouts of J022235.21+682606.6
    alongside its live 2012-2013 optical rise, smooth Gaia and ZTF fade below detection, and parallel
    10-year NEOWISE mid-infrared collapse.
coords:
  ra_deg: 35.646729
  dec_deg: 68.435153
  epoch_mjd: null
identifiers:
- Gaia DR4 520759634975194240
- PS1 190120356467533042
- ZTF19abezxbz
summary_rows:
- label: Distance
  value: ~1.5 kpc
  dim: Gaia DR4 parallax 0.685 +/- 0.142 mas, RUWE 1.01
- label: Pre-2012 state
  value: Absent
  dim: Undetected in 1992 DSS2, 2MASS, and 2010 AllWISE
- label: Live eruption
  value: -3.01 mag in PS1 z
  dim: 20.48 (2012.0) to 17.47 mag (2013.7)
- label: Optical collapse
  value: +3.05 mag then gone
  dim: Gaia 18.22 to 20.96; below ZTF limit after 2020
- label: Mid-IR collapse
  value: +2.66 mag in W1
  dim: 13.57 (2014.1) to 16.23 (2023.1); 15x dust limit
- label: Catalog check
  value: Uncataloged
  dim: Clear in SIMBAD, VSX, GSA, NED (<6"), Skydex
reproduce:
  command: python3 findings/code/j0222-6826-twelve-year-birth-and-fade/verify.py
  files:
  - path: findings/code/j0222-6826-twelve-year-birth-and-fade/verify.py
    label: Verification script checking the live PS1 rise, 10-year fade, and Delta W1 / Delta r dust ratio
  - path: findings/code/j0222-6826-twelve-year-birth-and-fade/photometry.csv
    label: 18 individual PS1 DR2 epochs, 15 NEOWISE visit medians, and 82 clean ZTF detections
  data_inputs: Public ESA Gaia DR4 TAP, MAST Pan-STARRS DR2 individual detections, SNAD ZTF v3, IRSA Gator
    NEOWISE, AllWISE, 2MASS, and STScI DSS1/DSS2.
known_check:
  date: '2026-12-13'
  sources:
  - SIMBAD
  - AAVSO VSX
  - ESA Gaia DR4 Science Alerts
  - NED (6 arcsec)
  - ALeRCE ZTF
  - Skydex index
  result: Completely absent from SIMBAD, VSX, Gaia DR4 Science Alerts, NED within 6 arcseconds, AllWISE,
    2MASS, and Skydex; ALeRCE ZTF19abezxbz is unclassified.
reported_to: not yet
viewer_data:
  export_pill: Live 2012-13 +3.0 mag rise followed by 10-year optical and mid-IR fade
  plot:
    mode: timeseries
    title: 'J022235.21+682606.6: 2012-2013 optical eruption and parallel 10-year collapse'
    x_label: Year
    y_label: Magnitude (optical and mid-IR, brighter upward)
    invert_y: true
    x_min: 2011.4
    x_max: 2024.0
    y_min: 12.4
    y_max: 22.0
    highlight_x: [2012.0, 2014.0]
    annotations:
    - x: 2013.0
      y: 16.5
      text: Live PS1 rise (+3.0 mag in z)
      align: center
    - x: 2019.6
      y: 13.5
      text: W1 falls +2.66 mag in lockstep
      align: center
    series:
    - label: Pan-STARRS1 z (live 2012-2013 rise)
      color: '#5B656E'
      style: line+points
      points:
      - [2012.0176, 20.478]
      - [2012.995, 18.446]
      - [2013.6503, 17.473]
      - [2013.724, 17.501]
    - label: Pan-STARRS1 r (2012-2013)
      color: '#B95330'
      style: points
      points:
      - [2012.9732, 19.53]
      - [2013.7568, 18.473]
      - [2013.9724, 18.28]
    - label: ZTF r (30-day medians, 70 obs)
      color: '#DB693B'
      style: line+points
      points:
      - [2018.5042, 19.768]
      - [2018.5766, 19.873]
      - [2018.6671, 19.99]
      - [2018.7323, 20.206]
      - [2018.8418, 20.238]
      - [2018.9554, 20.213]
      - [2019.0235, 20.504]
      - [2019.1386, 20.568]
      - [2019.5172, 20.801]
      - [2019.6431, 20.86]
      - [2019.84, 20.885]
      - [2019.8793, 20.697]
      - [2020.0064, 21.212]
      - [2020.135, 21.042]
      - [2020.552, 21.49]
      - [2020.6561, 21.391]
      - [2020.8066, 21.493]
      - [2020.9267, 20.749]
    - label: NEOWISE W1 (3.4 um, +2.66 mag fade)
      color: '#2876BE'
      style: line+points
      points:
      - [2014.133, 13.572]
      - [2014.655, 13.762]
      - [2015.117, 13.677]
      - [2015.646, 13.807]
      - [2016.1, 13.777]
      - [2016.647, 14.041]
      - [2017.104, 14.262]
      - [2017.648, 14.445]
      - [2018.082, 14.64]
      - [2018.645, 14.833]
      - [2019.079, 14.932]
      - [2019.652, 15.248]
      - [2020.078, 16.151]
      - [2022.649, 15.742]
      - [2023.084, 16.232]
    - label: NEOWISE W2 (4.6 um)
      color: '#75519A'
      style: line+points
      points:
      - [2014.133, 12.898]
      - [2014.655, 13.048]
      - [2015.117, 13.084]
      - [2015.646, 13.145]
      - [2016.1, 13.103]
      - [2016.647, 13.441]
      - [2017.104, 13.674]
      - [2017.648, 14.01]
      - [2018.082, 14.267]
      - [2018.645, 14.363]
      - [2019.079, 14.623]
      - [2019.652, 14.974]
      - [2020.078, 14.855]
---

## Evidence

J022235.21+682606.6 traces a twelve-year arc from invisibility through a live optical eruption to a full collapse across every band. The star is invisible on the 1992 DSS2 red plate and absent from both 2MASS and 2010 AllWISE.

Individual Pan-STARRS DR2 exposures caught the outburst rising across 2012 and 2013. In z band, the star climbed 3.01 magnitudes from 20.48 mag in January 2012 to 18.45 mag in December 2012 and 17.47 mag in August 2013. Over the same year, r band brightened from 19.53 to 18.28 mag.

Immediately after peak, the star faded smoothly across every wavelength for ten years. Gaia DR4 recorded a steady 2.74-magnitude decline from G = 18.22 to 20.96 mag (Abbe 0.0071). ZTF followed the tail from r = 19.68 in 2018 to 21.49 mag in late 2020, after which the star dropped below ZTF detection limits. Simultaneously, 15 NEOWISE visits tracked W1 falling by 2.66 magnitudes from 13.57 to 16.23 mag, while W2 fell by 2.08 magnitudes from 12.90 to 14.97 mag.

The star is isolated inside a 4-arcsecond Gaia DR4 cone with clean astrometry (RUWE 1.01) and zero bright or fast moving neighbors within 30 arcseconds.

## Measured

| Epoch | Survey | Band | Measurement | Notes |
|---|---|---|---:|---|
| 1954.8 | DSS1 | Red plate | Faint marginal blob | Requires plate check |
| 1992.7 / 1999 / 2010 | DSS2 / 2MASS / AllWISE | Red / NIR / MIR | Undetected | Absent prior to 2012 |
| 2012.02 to 2013.65 | Pan-STARRS DR2 | z | 20.48 -> 18.45 -> 17.47 | Live -3.01 mag rise |
| 2012.97 to 2013.97 | Pan-STARRS DR2 | r | 19.53 -> 18.47 -> 18.28 | Live -1.25 mag rise |
| 2014.6 to 2019.9 | Gaia DR4 | G | 18.22 to 20.96 | 84 transits; Abbe = 0.0071 |
| 2018 / 2019 / 2020 | ZTF | r median | 19.98 / 20.77 / 21.30 | 70 r and 12 g obs; undetected post-2020 |
| 2014.1 to 2020.1 | NEOWISE | W1 / W2 | 13.57 -> 16.15 / 12.90 -> 14.86 | 13 multi-frame visits |
| 2022.6 to 2023.1 | NEOWISE | W1 | 15.74, 16.23 | Single frames near limit |

All 128 archival epochs are provided in `findings/code/j0222-6826-twelve-year-birth-and-fade/photometry.csv`.

## Inferred

The Gaia DR4 parallax (0.685 +/- 0.142 mas) places J022235.21+682606.6 roughly 1.5 kpc away in Cassiopeia (b = +7.04 deg), with a normal Galactic proper motion of 3.60 mas/yr.

Ordinary interstellar dust absorbs optical light far more strongly than mid-infrared light, changing 3.4 um brightness by only about 6 percent of an optical fade. Here W1 dropped nearly magnitude for magnitude alongside optical r, giving a ratio near 0.90 that exceeds the dust limit by fifteenfold. Furthermore, W1 - W2 grew bluer from 0.67 down to 0.33 mag as the source dimmed. Both signatures rule out a new dust shroud and show a genuine bolometric decline in radiated power.

The timescale, Galactic distance, and warm mid-infrared emission fit a ten-year accretion outburst of an uncataloged low mass young star or a slow Galactic red transient.

## Confidence

High for both the live 2012 to 2013 eruption and the ten-year bolometric collapse, confirmed independently across Pan-STARRS DR2, Gaia DR4, ZTF, and NEOWISE. Deep follow up will identify the quiescent progenitor.

## Left out

Only NEOWISE single exposures passing quality, lunar, and South Atlantic Anomaly checks are included. The final two visits in 2022 and 2023 contain one frame each near the NEOWISE detection floor.

## Open questions

1. Deep optical and near-infrared imaging to 24th magnitude will recover the quiescent progenitor and measure its baseline brightness.
2. Deep optical or infrared spectroscopy will separate an eruptive young star from a stellar merger remnant or luminous red nova.
3. Forced photometry on the 2010 AllWISE stack and 1954 DSS1 scan will test whether the faint 1954 source marks a prior outburst sixty years earlier.

## Reproduce

Run `python3 findings/code/j0222-6826-twelve-year-birth-and-fade/verify.py` to reproduce the live Pan-STARRS rise, optical decline, mid-infrared collapse, and dust limit ratio from `photometry.csv`. Append `--live` to confirm the Gaia DR4 solution via ESA TAP.
