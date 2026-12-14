---
id: j0509-2054-vanishing-binary-companion
name: A binary star companion that vanished in 2017
short_description: Blue star in a wide binary shut off in late 2017, shifting mid-infrared light 0.61
  arcsec onto its steady partner
claim: The blue northwest star in the 1.00-arcsecond binary J050930.66-205436.2 shut off in late 2017,
  dropping the pair's 3.4 um brightness by 1.17 magnitudes while the mid-infrared photocenter jumped 0.61
  arcseconds onto its constant partner.
claim_type: new discovery
kind: vanishing-binary-companion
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
  fov_arcsec: 24
  survey: legacy
  blink_surveys:
  - dss2
  - ps1
  - legacy
  - unwise
  figure: findings/assets/j0509-2054-vanishing-binary-companion/figure.webp
  figure_caption: Archival DSS2, DES DR1, and Legacy DR10 cutouts of the 1.00-arcsecond pair alongside
    the AllWISE and NEOWISE 3.4 um light curve and simultaneous 0.61-arcsecond photocenter jump from Component
    A onto Component B.
coords:
  ra_deg: 77.377744
  dec_deg: -20.910059
  epoch_mjd: null
identifiers:
- Gaia DR4 2962800420831260288
- Gaia DR4 2962800420833120768
- WISEA J050930.66-205436.3
- 2MASS J05093067-2054364
- PS1 82900773778448112
summary_rows:
- label: System
  value: 1.00" wide binary
  dim: Matching Gaia DR4 proper motion at ~1.5 kpc
- label: Shut-off epoch
  value: Late 2017
  dim: Between 2017.68 and 2018.11 NEOWISE visits
- label: Mid-IR drop
  value: +1.17 mag in W1
  dim: 14.51 to 15.68 mag (>30 sigma, held 6+ yr)
- label: Centroid jump
  value: 0.61" (A to B)
  dim: Offset to B dropped from 0.68" to 0.20"
- label: Optical fate
  value: A absent in ZTF
  dim: 346 ZTF epochs track constant Component B
- label: Catalog check
  value: Uncataloged
  dim: Clear in SIMBAD (<20"), VSX, GSA, ALeRCE, Skydex
reproduce:
  command: python3 findings/code/j0509-2054-vanishing-binary-companion/verify.py
  files:
  - path: findings/code/j0509-2054-vanishing-binary-companion/verify.py
    label: Verification script computing the W1 step drop, centroid jump, and optional live Gaia DR4 query
  - path: findings/code/j0509-2054-vanishing-binary-companion/photometry.csv
    label: AllWISE, 21 NEOWISE visit medians with sky centroids, 91 PS1 epochs, and 346 ZTF epochs
  data_inputs: Public ESA Gaia DR4 TAP, IRSA Gator NEOWISE (neowiser_p1bs_psd), AllWISE, MAST Pan-STARRS
    DR2, SNAD ZTF v3, DES DR1, and Legacy Survey DR10.
known_check:
  date: '2026-12-13'
  sources:
  - SIMBAD (20 arcsec)
  - AAVSO VSX
  - ESA Gaia DR4 Science Alerts
  - ALeRCE ZTF
  - Skydex index
  result: Zero variable, transient, or binary catalog entries within 20 arcseconds; nearest SIMBAD sources
    lie 20.2 and 23.9 arcseconds away.
reported_to: not yet
viewer_data:
  export_pill: '2017.8 binary shut-off: +1.17 mag W1 drop and 0.61" centroid jump onto companion B'
  plot:
    mode: timeseries
    title: 'J050930.66-205436.2: Permanent 2017.8 mid-infrared drop as Component A shut off'
    x_label: Year
    y_label: Mid-infrared magnitude (brighter upward)
    invert_y: true
    x_min: 2009.5
    x_max: 2025.0
    y_min: 13.7
    y_max: 16.2
    highlight_x: [2017.68, 2018.11]
    annotations:
    - x: 2015.8
      y: 14.95
      text: 'Pre-2018: centroid 0.33" from A'
      align: center
    - x: 2021.1
      y: 14.35
      text: 'Post-2018: +1.17 mag drop; centroid jumps 0.61" onto B'
      align: center
    series:
    - label: AllWISE + NEOWISE W1 (3.4 um, 273 frames)
      color: '#2876BE'
      style: line+points
      points:
      - [2010.28, 14.465]
      - [2014.1614, 14.496]
      - [2014.6852, 14.394]
      - [2015.1445, 14.63]
      - [2015.6818, 14.389]
      - [2016.1357, 14.55]
      - [2016.6802, 14.621]
      - [2017.1328, 14.52]
      - [2017.6779, 14.509]
      - [2018.1101, 15.656]
      - [2018.6827, 15.917]
      - [2019.1078, 15.663]
      - [2019.6795, 15.81]
      - [2020.1122, 15.72]
      - [2020.6767, 15.676]
      - [2021.1099, 15.557]
      - [2021.6817, 15.57]
      - [2022.1076, 15.635]
      - [2022.6784, 15.773]
      - [2023.1116, 15.738]
      - [2023.6775, 15.747]
      - [2024.109, 15.632]
    - label: AllWISE + NEOWISE W2 (4.6 um)
      color: '#75519A'
      style: line+points
      points:
      - [2010.28, 14.207]
      - [2014.1614, 14.135]
      - [2014.6852, 14.004]
      - [2015.1445, 14.259]
      - [2015.6818, 14.131]
      - [2016.1357, 14.377]
      - [2016.6802, 14.42]
      - [2017.1328, 14.192]
      - [2017.6779, 14.327]
      - [2018.1101, 15.358]
      - [2018.6827, 15.224]
      - [2019.1078, 15.345]
      - [2019.6795, 15.042]
      - [2020.1122, 15.419]
      - [2020.6767, 15.16]
      - [2021.1099, 15.186]
      - [2021.6817, 14.941]
      - [2022.1076, 15.154]
      - [2022.6784, 14.942]
      - [2023.1116, 14.706]
      - [2023.6775, 15.219]
      - [2024.109, 15.156]
---

## Evidence

Four independent archival measurements show that the northwest star in the binary J050930.66-205436.2 shut off in late 2017. Its southeast partner remained constant across the entire decade.

First, Component A and Component B form a physical binary at high Galactic latitude (b = -31.4 deg). Gaia DR4 resolves the pair 1.003 arcseconds apart with consistent parallaxes and identical proper motions near 7.8 mas/yr.

Second, 273 clean NEOWISE exposures across 21 visits record an abrupt mid-infrared step drop. The blended 3.4 um brightness stayed steady from 2010 AllWISE (14.47 mag) through September 2017 (14.51 mag). Before February 2018, it dropped by 1.17 magnitudes and stayed flat near 15.68 mag through 2024, retaining only 34 percent of its prior flux.

Third, the mid-infrared photocenter jumped directly onto Component B during the exact same visit. Before 2018, the median NEOWISE position sat 0.33 arcseconds from Component A and 0.68 arcseconds from Component B. Immediately after the drop, the centroid moved 0.61 arcseconds southeast to within 0.20 arcseconds of Component B. That shift shows Component A lost over 85 percent of its 3.4 um output while Component B stayed steady.

Fourth, Gaia DR4, ZTF, and optical images confirm Component A faded in optical light as well. Gaia DR4 stopped detecting Component A near late 2017 after 565 observations, compared with 1,219 observations of steady Component B. Across 2018 to 2025, 346 clean ZTF detections track Component B exclusively at steady brightness (r = 18.60 mag). Zoomed DES DR1 and Legacy DR10 images resolve the pair and show the blue northwest component faded in red bands.

## Measured

| Quantity | Component A (vanished) | Component B (constant) | Source |
|---|---:|---:|---|
| Gaia DR4 source ID | `2962800420831260288` | `2962800420833120768` | ESA Gaia DR4 |
| ICRS position (deg) | 77.377744, -20.910059 | 77.377981, -20.910229 | ESA Gaia DR4 |
| Parallax (mas) | 0.834 +/- 0.150 | 0.571 +/- 0.120 | ESA Gaia DR4 |
| Proper motion RA, Dec (mas/yr) | +7.862, +0.385 | +7.774, +0.329 | ESA Gaia DR4 |
| Mean G magnitude / BP-RP | 18.48 / 1.56 | 18.70 / 1.74 | ESA Gaia DR4 |
| Gaia G observations / RUWE | 565 / 1.05 | 1,219 / 1.00 | ESA Gaia DR4 |
| Gaia G range / Abbe index | 17.51 to 19.87 / 1.39 | Constant | ESA Gaia DR4 |

| Epoch window | Band / Metric | Value | Notes |
|---|---|---:|---|
| 2010.3 (AllWISE) | W1 / W2 | 14.465 / 14.207 mag | Blended pair |
| 2014.2 to 2017.7 (105 frames) | NEOWISE W1 median | 14.509 +/- 0.032 mag | Centroid 0.33" from A, 0.68" from B |
| 2018.1 to 2024.1 (168 frames) | NEOWISE W1 median | 15.682 +/- 0.018 mag | Centroid 0.93" from A, 0.20" from B |
| 2018.7 to 2025.8 (346 obs) | ZTF r / g median | 18.60 / 19.89 mag | Centered 0.07" from Component B |

All 21 NEOWISE visit medians with sky centroids, 91 Pan-STARRS DR2 epochs, and 346 ZTF detections are bundled in `findings/code/j0509-2054-vanishing-binary-companion/photometry.csv`.

## Inferred

Combining the two Gaia DR4 parallaxes gives a weighted mean parallax of 0.673 +/- 0.094 mas. That places the binary roughly 1.5 kpc away with a projected separation near 1,500 AU.

Ordinary interstellar dust absorbs optical light far more strongly than mid-infrared light, changing 3.4 um brightness by only about 6 percent of an optical fade. Here Component A lost more than a magnitude at 3.4 um while dropping out of optical detection, pointing to an intrinsic drop in radiated power.

Before shutting off, Component A showed rapid optical swings up to 0.9 magnitudes in one Pan-STARRS night, blue optical light, and warm 3.4 um emission. That behavior matches a magnetic cataclysmic variable entering a deep accretion low state lasting at least seven years, inside a wide triple with Component B. An alternative is a binary companion whose warm circumstellar emission switched off abruptly.

## Confidence

High that Component A physically shut off in late 2017. Four surveys agree on the timing, flux drop, and position, and zero bright or fast moving stars lie within 30 arcseconds. Spectroscopic follow up will establish the physical class of Component A.

## Left out

NEOWISE frames failing standard quality (`qual_frame <= 0`, `qi_fact <= 0`), South Atlantic Anomaly (`saa_sep <= 0`), or lunar checks were dropped. That cut leaves 273 clean single exposures with blend flag `nb = 1`.

## Open questions

1. Deep optical and near-infrared imaging in sharp seeing will measure the current brightness of Component A next to Component B.
2. Optical spectroscopy of both stars will classify Component B and search Component A for a white dwarf continuum, cyclotron features, or low state emission lines.
3. Deep X-ray imaging will test whether faint accretion persists in Component A and check any link to the ROSAT source `1RXS J050929.6-205422` located 20.2 arcseconds away.

## Reproduce

Run `python3 findings/code/j0509-2054-vanishing-binary-companion/verify.py` to recompute the W1 step drop and photocenter jump from `photometry.csv`. Append `--live` to verify both Gaia DR4 entries from ESA TAP.
