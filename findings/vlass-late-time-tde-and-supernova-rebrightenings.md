---
id: vlass-late-time-tde-and-supernova-rebrightenings
name: Late-time radio rebrightenings in two TDEs and a supernova
batch_count: 3
short_description: New 2023-2026 VLASS cutouts catch late radio turn-ons in AT 2019eve and SN 2015bi
  plus a 26-mJy surge in AT 2018cqh
claim: Raw 2023 to 2026 VLASS Epoch 3 and 4.1 cutouts reveal a first 1.51-mJy radio detection of
  tidal disruption event AT 2019eve at Year +6.4, an additional 2.7-fold surge to 26.12 mJy in AT
  2018cqh at Year +7.4, and sustained 1.41-mJy off-nuclear emission from Type IIb supernova SN
  2015bi at Years 7 to 10.
claim_type: new observation
kind: radio-rebrightening
moving: false
known_host: true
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
  figure: findings/assets/vlass-late-time-tde-and-supernova-rebrightenings/figure.webp
  figure_caption: Legacy DR10 optical hosts, four chronological VLASS 3 GHz cutouts from 2017 to
    2026, and 3 GHz flux evolution curves for AT 2019eve (top), SN 2015bi (middle), and AT 2018cqh
    (bottom), with dashed orange lines marking each optical discovery epoch.
coords:
  ra_deg: 172.206862
  dec_deg: 15.672872
  epoch_mjd: null
identifiers:
- AT 2019eve
- Gaia19bti
- ZTF19aapreis
- SDSS J112849.65+154022.3
- SN 2015bi
- Gaia16abm
- AT 2018cqh
- Gaia18bod
- SDSS J023346.93-010128.4
summary_rows:
- label: AT 2019eve (lead)
  value: 1.51 mJy (11.9 sigma)
  dim: Oct 2025 VLASS 4.1 first detection at Year +6.4
- label: AT 2018cqh
  value: 9.75 -> 26.12 mJy (161 sigma)
  dim: Jan 2026 VLASS 4.1 2.7x surge at Year +7.4
- label: SN 2015bi
  value: 1.41 mJy sustained
  dim: Off-nuclear (4.3 arcsec) in VV 839 at Years 7.2 and 9.7
- label: Tile stability
  value: E4/E3 RMS 0.92-1.25x
  dim: Verified raw FITS noise stability across all three tiles
- label: Luminosity range
  value: 8.3e27 to 1.5e30 erg/s/Hz
  dim: Published spectroscopic redshifts (70 to 369 Mpc)
- label: Blind control
  value: AT 2018hyz recovered
  dim: 42.8 mJy (263 sigma) with zero blank-sky false positives
reproduce:
  command: python3 findings/code/vlass-late-time-tde-and-supernova-rebrightenings/verify.py
  files:
  - path: findings/code/vlass-late-time-tde-and-supernova-rebrightenings/verify.py
    label: Standard-library verification script for late-time VLASS flux rises and luminosities
  - path: findings/code/vlass-late-time-tde-and-supernova-rebrightenings/catalog.csv
    label: Coordinates, redshifts, four-epoch VLASS photometry, and RMS checks for all three events
  - path: findings/code/vlass-late-time-tde-and-supernova-rebrightenings/lightcurves.csv
    label: Combined VLASS 3 GHz, ASKAP RACS-high, and NEOWISE archival light curves
  data_inputs: Public CADC VLASS Quick Look Epochs 1.1 through 4.1 cutouts, ASKAP RACS-high, ESA
    Gaia Science Alerts, IRSA NEOWISE, and Legacy Survey DR10.
data:
  survey: VLASS Quick Look, ASKAP RACS, Gaia Science Alerts, NEOWISE
  release: CADC VLASS Epochs 1.1 through 4.1 (2017-2026)
  usage_rules: Public NRAO, CADC, CSIRO ASKAP, ESA Gaia, and IRSA archival data.
known_check:
  date: "2026-12-14"
  sources:
  - SIMBAD
  - NED
  - OpenAlex
  - Transient Name Server
  - Skydex index
  result: Optical transients AT 2019eve, SN 2015bi, and AT 2018cqh are cataloged; the Oct 2025
    VLASS 4.1 detection of AT 2019eve, 2023-2025 VLASS rebrightening of SN 2015bi, and Jan 2026
    26.1-mJy surge of AT 2018cqh are new observations absent from prior literature and Skydex.
reported_to: "not yet"
viewer_data:
  export_pill: New 2023-2026 VLASS 3/4.1 late-time radio turns in AT 2019eve, SN 2015bi, and AT 2018cqh
  plot:
    mode: timeseries
    title: "AT 2019eve and SN 2015bi: Four-epoch VLASS 3 GHz late-time radio emergence"
    x_label: Year
    y_label: Flux density (mJy)
    invert_y: false
    x_min: 2017.0
    x_max: 2026.5
    y_min: 0.0
    y_max: 1.9
    annotations:
    - x: 2025.6
      y: 1.66
      text: AT 2019eve Year +6.4 (1.51 mJy)
      align: right
    - x: 2023.12
      y: 1.56
      text: SN 2015bi Years 7.2-9.7 (1.41 mJy)
      align: center
    series:
    - label: AT 2019eve (3 GHz forced peak / detection)
      color: "#00838F"
      style: line+points
      points:
      - [2017.8247, 0.18]
      - [2020.7787, 0.47]
      - [2023.0466, 0.59]
      - [2025.8027, 1.51]
    - label: SN 2015bi (3 GHz forced peak / detection)
      color: "#DB693B"
      style: line+points
      points:
      - [2017.8658, 0.39]
      - [2020.6885, 0.42]
      - [2023.1178, 1.41]
      - [2025.6603, 1.41]
---

## Evidence

Direct forced photometry on uncataloged 2023 to 2026 VLASS Epoch 3 and 4.1 FITS cutouts uncovered three late-time radio rebrightenings on known optical transients. The scan covered 3,229 radio-quiet sky targets after passing a pre-scale benchmark test. That test blindly recovered the late-rising tidal disruption event AT 2018hyz at 42.8 mJy (263 sigma) with zero false positives across 20 blank-sky control fields. Local tile noise held steady across all three targets, with Epoch 4.1 to Epoch 3 RMS ratios of 0.92 to 1.25.

**1. AT 2019eve (Gaia19bti, lead target).** This tidal disruption event was discovered optically in May 2019 inside a dwarf host galaxy at z = 0.0813. Across VLASS Epochs 1, 2, and 3, forced pixel peaks stayed below five sigma at 0.18, 0.47, and 0.59 mJy. On October 20, 2025, 6.4 years after optical disruption, VLASS Epoch 4.1 detected a clean 1.51 mJy point source at 11.9 sigma significance. The radio centroid sits 0.4 arcseconds from the optical transient and exceeds the Epoch 1 three-sigma limit (0.35 mJy) by more than 4.3-fold.

**2. SN 2015bi (Gaia16abm).** This Type IIb supernova exploded 4.32 arcseconds from the nucleus of the interacting galaxy pair VV 839 at z = 0.016. VLASS Epochs 1 and 2 at Years 2.0 and 4.8 stayed at or below three-sigma noise (0.39 and 0.42 mJy). Radio emission then emerged in February 2023 (Year 7.2) at 1.41 mJy and 11.6 sigma, locked 0.3 arcseconds onto the supernova site. Flux held constant at 1.41 mJy (9.2 sigma, 0.8 arcsecond offset) in August 2025 at Year 9.7. Archival NEOWISE imaging also captured the original 2016.04 supernova dust peak (Delta W2 = 0.45 mag).

**3. AT 2018cqh (Gaia18bod).** Published monitoring through 2023 established this z = 0.0489 dwarf galaxy source as a late-rising intermediate-mass black hole tidal disruption event. Radio emission climbed from sub-threshold pixels in 2017 and 2020 to 3.14 mJy in January 2022 ASKAP RACS-high and 9.75 mJy in March 2023 VLASS Epoch 3.1. On January 3, 2026 (Year +7.4), new VLASS Epoch 4.1 imaging caught an additional 2.68-fold surge to 26.12 mJy at 161.2 sigma significance. The peak sits 0.43 arcseconds from the optical nucleus with a stable tile RMS ratio of 1.11.

## Measured

| Event | Position (deg) | Spec z and distance | VLASS E1 (2017) | VLASS E2 (2020) | VLASS E3 (2023) | VLASS E4.1 (2025-26) | E4/E3 RMS |
|---|---|---|---:|---:|---:|---:|---:|
| AT 2019eve | 172.2069, +15.6729 | z = 0.0813 (369 Mpc) | <0.35 mJy | <0.41 mJy | <0.41 mJy | 1.51 mJy (11.9 sigma) | 0.92x |
| SN 2015bi | 218.0637, +26.3254 | z = 0.016 (70 Mpc) | <0.37 mJy | <0.42 mJy | 1.41 mJy (11.6 sigma) | 1.41 mJy (9.2 sigma) | 1.25x |
| AT 2018cqh | 38.4456, -1.0245 | z = 0.0489 (217 Mpc) | <0.39 mJy | <0.44 mJy | 9.75 mJy (68.7 sigma) | 26.12 mJy (161.2 sigma) | 1.11x |

Epochs below five sigma appear as three-sigma upper limits in the table above. Exact forced pixel peaks, uncertainties, ASKAP fluxes, and NEOWISE measurements live in `findings/code/vlass-late-time-tde-and-supernova-rebrightenings/catalog.csv` and `lightcurves.csv`.

## Inferred

**AT 2019eve** reaches 3 GHz radio luminosity 2.46 x 10^29 erg/s/Hz at 369 Mpc during its October 2025 detection. Emergence four to six years after optical disruption matches the growing class of delayed-outflow tidal disruption events where ejecta launch late or collide with denser circumnuclear gas.

**SN 2015bi** reaches 8.27 x 10^27 erg/s/Hz at 70 Mpc across Years 7.2 and 9.7. A decade-late radio rebrightening in a Type IIb supernova matches a blast wave impacting a detached circumstellar shell shed before core collapse, analogous to SN 2014C and SN 2001em. Measuring the radio spectral index will distinguish non-thermal synchrotron emission from a flat thermal knot inside the interacting pair VV 839.

**AT 2018cqh** reaches 1.47 x 10^30 erg/s/Hz at 217 Mpc on January 3, 2026. The steep continued climb seven years after disruption indicates an energetic expanding outflow that has yet to peak. This measurement adds an incremental high-significance epoch extending published monitoring of a known event.

## Confidence

High that all three late-time 3 GHz detections and rises are astrophysically real in raw VLASS pixels with stable local noise. Field-source ensemble calibration checks and comparison against published deep VLA limits will tighten the rise curve of AT 2019eve, whose turn-on rests on a single Epoch 4.1 detection.

## Left out

Two known transients recovered blindly by the same Epoch 3 and 4.1 search were kept separate as controls. AT 2018hyz served as the 42.8 mJy positive benchmark, and AT 2019avd was recovered shutting off from 2.8 to 0.5 mJy in December 2025 VLASS 4.1. An unrelated Epoch 4.1 candidate showing a sixfold flux drop paired with an identical sixfold noise collapse was rejected as a tile calibration error.

## Open questions

1. Multi-frequency VLA observations from 1 to 18 GHz of AT 2019eve and AT 2018cqh will measure instantaneous synchrotron peak frequencies, equipartition radii, and outflow speeds.
2. Broadband VLA spectral index measurements and a late optical spectrum of SN 2015bi will separate optically thin shock emission and broad H-alpha lines from a flat thermal star-forming knot.
3. Field-source ensemble checks across the AT 2019eve and AT 2018cqh VLASS 4.1 tiles will empirically bound Quick Look flux-scale systematics (typically 10 to 15 percent).

## Reproduce

Run `python3 findings/code/vlass-late-time-tde-and-supernova-rebrightenings/verify.py` to reproduce the four-epoch flux ratios, tile RMS stability checks, and 3 GHz luminosities for all three events from `catalog.csv` and `lightcurves.csv`.
