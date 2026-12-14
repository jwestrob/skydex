---
id: vlass-j1828-4043-radio-synchrotron-transient
name: An optically quiet radio blast wave in a spiral galaxy
batch_count: null
short_description: Quiescent spiral galaxy brightened 11-fold at 3 GHz, decayed over five years, and
  simultaneously rose at 1.4-1.7 GHz
claim: VLASS J1828+4043 rose more than 11-fold at 3 GHz in a quiescent spiral galaxy with flat
  optical and mid-infrared baselines, then decayed steadily from 3.97 to 1.18 mJy across 2020 to
  2025 while ASKAP lower-frequency emission brightened from 2.39 to 4.03 mJy.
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
  figure: findings/assets/vlass-j1828-4043-radio-synchrotron-transient/figure.webp
  figure_caption: Legacy DR10 optical cutout of spiral host SDSS J182817.73+404331.1 and four raw
    VLASS 3 GHz cutouts from 2017 to 2025 (top), paired with the multi-frequency VLASS and ASKAP
    radio light curve and flat 10-year NEOWISE baseline (bottom).
coords:
  ra_deg: 277.073885
  dec_deg: 40.725302
  epoch_mjd: null
identifiers:
- VLASS J1828+4043
- VLASS2QLCIR J182817.73+404331.0
- SDSS J182817.73+404331.1
- Gaia DR3 2111089675682030592
summary_rows:
- label: VLASS 3 GHz curve
  value: "<0.36 -> 3.97 -> 2.55 -> 1.18 mJy"
  dim: 2017 to 2025 across four epochs (>11.1x turn-on)
- label: ASKAP 1.4-1.7 GHz
  value: 2.39 -> 4.03 mJy
  dim: Rising at lower frequency as 3 GHz decays
- label: Host galaxy
  value: Quiescent spiral
  dim: SDSS photo-z = 0.0775 (~350 Mpc), r = 18.02
- label: Optical and MIR
  value: Flat over 10 yr
  dim: 2,845 ZTF epochs and 20 NEOWISE visits (W1-W2 = +0.22)
- label: Tile stability
  value: E4/E3 RMS = 1.10x
  dim: Verified clean raw FITS pixels across all epochs
- label: Peak luminosity
  value: ~5.8e29 erg/s/Hz
  dim: 3 GHz estimate assuming photo-z distance
reproduce:
  command: python3 findings/code/vlass-j1828-4043-radio-synchrotron-transient/verify.py
  files:
  - path: findings/code/vlass-j1828-4043-radio-synchrotron-transient/verify.py
    label: Standard-library verification script for radio turn-on, decay, ASKAP rise, and flat baselines
  - path: findings/code/vlass-j1828-4043-radio-synchrotron-transient/catalog.csv
    label: Host properties and four-epoch VLASS plus ASKAP measurements
  - path: findings/code/vlass-j1828-4043-radio-synchrotron-transient/lightcurves.csv
    label: Combined VLASS, ASKAP, NEOWISE, and ZTF light curves
  data_inputs: Public CADC VLASS Quick Look Epochs 1.1 through 4.1, ASKAP RACS-mid and RACS-high,
    SDSS DR16, Legacy Survey DR10, IRSA NEOWISE, and ZTF photometry.
data:
  survey: VLASS Quick Look, ASKAP RACS, NEOWISE, ZTF, SDSS
  release: CIRADA VLASS1QLv3.1/2QLv2, CADC VLASS E1-E4.1, RACS-mid/high
  usage_rules: Public NRAO, CADC, CSIRO ASKAP, IRSA, SDSS, and ZTF archival data.
known_check:
  date: "2026-12-14"
  sources:
  - SIMBAD
  - NED
  - OpenAlex
  - VizieR radio transient catalogs
  - Skydex index
  result: Zero radio transient or active galaxy reports across SIMBAD, OpenAlex, VizieR, and Skydex;
    only the quiescent host galaxy SDSS J182817.73+404331.1 is cataloged.
reported_to: "not yet"
viewer_data:
  export_pill: ">11x 3-GHz radio turn-on and 5-year decay in a quiet spiral while ASKAP 1.4-1.7 GHz rises"
  plot:
    mode: timeseries
    title: "VLASS J1828+4043: 3 GHz rise and decay alongside rising 1.4-1.7 GHz ASKAP emission"
    x_label: Year
    y_label: Flux density (mJy)
    invert_y: false
    x_min: 2017.0
    x_max: 2026.5
    y_min: 0.0
    y_max: 4.8
    annotations:
    - x: 2020.68
      y: 4.35
      text: VLASS E2 peak 3.97 mJy (28 sigma)
      align: center
    - x: 2022.05
      y: 4.42
      text: ASKAP 1.66 GHz rises to 4.03 mJy
      align: left
    series:
    - label: VLASS 3.0 GHz detections
      color: "#00838F"
      style: line+points
      points:
      - [2020.6831, 3.97]
      - [2023.1945, 2.55]
      - [2025.7425, 1.18]
    - label: VLASS 3.0 GHz (E1 3-sigma limit)
      color: "#687078"
      style: points
      points:
      - [2017.7616, 0.357]
    - label: ASKAP RACS (1.37 and 1.66 GHz)
      color: "#1BAF7A"
      style: line+points
      points:
      - [2020.9945, 2.39]
      - [2022.05, 4.03]
---

## Evidence

VLASS J1828+4043 is an optically quiet radio transient verified independently by two radio observatories across six epochs and three frequencies. Archival FIRST, NVSS, LOFAR LoTSS DR2, and ASKAP RACS-low all show empty sky at the galaxy position. VLASS Epoch 1 in October 2017 likewise shows empty noise with a three-sigma limit of 0.36 mJy.

In September 2020, VLASS Epoch 2 detected a crisp 3.97 mJy point source at 28.3 sigma significance, establishing a turn-on exceeding 11.1-fold. The 3 GHz flux then decayed smoothly through 2.55 mJy in March 2023 to 1.18 mJy in September 2025. Local tile noise held steady across every epoch, with an Epoch 4.1 to Epoch 3 RMS ratio of 1.10, and raw FITS cutouts show clean fields free of sidelobes.

Independent Australian SKA Pathfinder imaging confirms the transient and reveals opposite lower-frequency evolution. ASKAP RACS-mid detected 2.39 mJy peak flux at 1.37 GHz in December 2020 at 11.4 sigma significance, shortly after the 3 GHz peak. One year later in January 2022, ASKAP RACS-high rose to 4.03 mJy at 1.66 GHz at 15.1 sigma significance while 3 GHz emission was already fading.

Optical and mid-infrared archives show a completely calm host galaxy throughout the entire event. Twenty NEOWISE visits from 2014 through 2024 stay flat at W1 = 14.88 mag and W2 = 14.67 mag, giving quiescent galaxy color W1 - W2 = +0.21 mag. The total W1 range across ten years is only 0.18 mag, and 2,845 ZTF optical epochs stay steady near r = 19.19 mag with 0.039 mag seasonal scatter.

## Measured

| Survey | Frequency | Observation date | Peak flux or 3-sigma limit | RMS noise | Signal-to-noise | Radio offset |
|---|---|---|---:|---:|---:|---:|
| VLASS E1.1 | 3.00 GHz | 2017-10-05 | <0.357 mJy | 0.119 mJy | 2.4 | — |
| VLASS E2.1 | 3.00 GHz | 2020-09-07 | 3.97 mJy | 0.140 mJy | 28.3 | 0.49 arcsec |
| ASKAP RACS-mid | 1.37 GHz | 2020-12-29 | 2.39 mJy | 0.210 mJy | 11.4 | 1.1 arcsec |
| ASKAP RACS-high | 1.66 GHz | 2022-01 | 4.03 mJy | 0.267 mJy | 15.1 | 1.2 arcsec |
| VLASS E3.1 | 3.00 GHz | 2023-03-12 | 2.55 mJy | 0.128 mJy | 19.9 | 0.26 arcsec |
| VLASS E4.1 | 3.00 GHz | 2025-09-28 | 1.18 mJy | 0.138 mJy | 8.5 | 0.63 arcsec |

The host spiral galaxy SDSS J182817.73+404331.1 has apparent magnitude r = 18.02 and SDSS photometric redshift z_phot = 0.0775. Measured VLASS radio centroids sit 0.26 to 0.63 arcseconds from the SDSS catalog position, while the CIRADA Epoch 2 catalog matches SDSS at 0.12 arcseconds. All radio, NEOWISE, and ZTF measurements live in `findings/code/vlass-j1828-4043-radio-synchrotron-transient/catalog.csv` and `lightcurves.csv`.

## Inferred

Assuming the SDSS photometric redshift corresponds to a luminosity distance near 350 Mpc, the 3.97 mJy peak represents a 3 GHz luminosity near 5.8 x 10^29 erg/s/Hz. This distance and luminosity estimate depends on the photometric redshift until an optical spectrum confirms the exact distance.

Lower-frequency emission rising from 1.37 to 1.66 GHz while 3 GHz flux fades matches an expanding synchrotron self-absorbed blast wave whose spectral peak drifts downward over time. The sparse epochs are separated by months to years, so direct fitting of the self-absorption turnover awaits contemporaneous broadband radio measurements.

Calm mid-infrared color (W1 - W2 = +0.21) and flat 10-year optical and infrared baselines argue strongly against an unobscured active galactic nucleus. At 350 Mpc, the 0.26 to 0.63 arcsecond VLASS offsets correspond to projected separations under 0.7 kpc. Both a dust-obscured nuclear tidal disruption event and a luminous core-collapse supernova in the inner spiral disk fit the current measurements equally well.

## Confidence

High that VLASS J1828+4043 is a genuine multi-frequency extragalactic radio transient confirmed independently by the VLA and ASKAP across six epochs. Distinguishing between a dust-obscured tidal disruption event and an inner-disk radio supernova is a judgment call awaiting host spectroscopy and milliarcsecond localization.

## Left out

The Epoch 1 forced peak pixel value (0.28 mJy, 2.4 sigma) is reported strictly as a three-sigma upper limit of 0.357 mJy. In the broader parent survey, two major artifact modes were caught and removed before finalizing candidates. One rejected spike came from a 1.45-Jy quasar sidelobe 4.4 arcminutes away. The second was a VLASS Epoch 4.1 tile calibration glitch where noise and flux dropped sixfold together.

## Open questions

1. Broadband VLA observations from 1 to 18 GHz while the source sits near 1 mJy will measure the instantaneous synchrotron spectrum and blast-wave energy.
2. An optical host spectrum will provide a spectroscopic redshift and test for nuclear emission lines or host star formation diagnostics.
3. Very Long Baseline Interferometry with the VLBA or EVN will pinpoint the radio source to milliarcsecond precision, separating a nuclear tidal disruption event from an off-nuclear spiral-arm supernova.

## Reproduce

Run `python3 findings/code/vlass-j1828-4043-radio-synchrotron-transient/verify.py` to validate the 11.1-fold turn-on, smooth three-epoch decay, rising ASKAP flux, luminosity estimate, and flat NEOWISE and ZTF baselines from `catalog.csv` and `lightcurves.csv`.
