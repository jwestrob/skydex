---
id: vlass-two-proper-motion-locked-stellar-flares
name: Two proper-motion-locked stellar radio flares in VLASS
batch_count: 2
short_description: Active binary BD-16 20 erupted to 24.0 mJy and M5V dwarf G 7-34 flared at 1.75
  mJy, both locked to Gaia proper motion
claim: Raw VLASS 3 GHz cutouts capture a 24.04-mJy October 2025 superflare from the 121-pc Gaia DR4
  active binary BD-16 20 and a 1.75-mJy January 2023 burst from the 14.6-pc M5V dwarf G 7-34, both
  astrometrically locked to Gaia proper-motion trajectories.
claim_type: new discovery
kind: stellar-radio-flare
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
  figure: findings/assets/vlass-two-proper-motion-locked-stellar-flares/figure.webp
  figure_caption: Four chronological VLASS 3 GHz cutouts for BD-16 20 and G 7-34 contrasting static
    J2016 coordinates (dashed circles) against Gaia proper-motion positions at each epoch (orange
    crosshairs), paired with eight-year flux histories and Galactic radio transient phase space.
coords:
  ra_deg: 3.032093
  dec_deg: -15.842626
  epoch_mjd: null
identifiers:
- BD-16 20
- Gaia DR4 2416398323566982144
- VLASS1QLCIR J001207.71-155033.4
- G 7-34
- 1eRASS J041718.6+084914
- WISEA J041718.62+084918.1
summary_rows:
- label: BD-16 20 (lead)
  value: 24.04 mJy (166 sigma)
  dim: Oct 2025 VLASS 4.1 superflare; 5.6x active baseline, 24x E2 min
- label: BD-16 20 orbit
  value: P = 2.532 d at 121.4 pc
  dim: Gaia DR4 NSS K0IVe active binary; <0.62 arcsec PM lock
- label: G 7-34 burst
  value: 1.75 mJy (11.2 sigma)
  dim: Jan 2023 VLASS 3.1 flare on 14.59-pc M5V dwarf
- label: G 7-34 PM lock
  value: 1.68 -> 0.40 arcsec
  dim: 400 mas/yr Gaia motion snaps 2.83 arcsec onto radio peak
- label: Peak luminosities
  value: 4.2e17 & 4.5e14 erg/s/Hz
  dim: Coronal flare regime for RS CVn and M-dwarf stars
- label: Tile stability
  value: E4/E3 RMS 1.04 & 0.88x
  dim: Verified clean local noise across all four epochs
reproduce:
  command: python3 findings/code/vlass-two-proper-motion-locked-stellar-flares/verify.py
  files:
  - path: findings/code/vlass-two-proper-motion-locked-stellar-flares/verify.py
    label: Standard-library verification script for flare contrasts, luminosities, and PM motion
  - path: findings/code/vlass-two-proper-motion-locked-stellar-flares/catalog.csv
    label: Gaia astrometry, orbital data, and four-epoch VLASS measurements for both stars
  - path: findings/code/vlass-two-proper-motion-locked-stellar-flares/lightcurves.csv
    label: Multi-epoch VLASS and ASKAP 1.4-3.0 GHz measurements
  data_inputs: Public CADC VLASS Quick Look Epochs 1.1 through 4.1 cutouts, ASKAP RACS-mid and
    RACS-high, ESA Gaia DR3/DR4 astrometry and NSS orbits, and eROSITA eRASS1.
data:
  survey: VLASS Quick Look, ASKAP RACS, Gaia DR3/DR4, eROSITA eRASS1
  release: CADC VLASS E1-E4.1, Gaia DR4 NSS, eRASS1 Main
  usage_rules: Public NRAO, CADC, CSIRO ASKAP, ESA Gaia, and MPE eROSITA archival data.
known_check:
  date: "2026-12-14"
  sources:
  - SIMBAD
  - OpenAlex
  - Gaia DR4 NSS
  - eROSITA eRASS1
  - Skydex index
  result: Host stars BD-16 20 and G 7-34 are cataloged stellar objects; neither the Oct 2025 24-mJy
    VLASS 4.1 superflare on BD-16 20 nor the Jan 2023 VLASS 3.1 burst on G 7-34 appears in prior
    radio-flare literature or Skydex.
reported_to: "not yet"
viewer_data:
  export_pill: Proper-motion-locked VLASS flares on BD-16 20 (24.0 mJy) and M5V dwarf G 7-34 (1.75 mJy)
  plot:
    mode: timeseries
    title: "BD-16 20 and G 7-34: Eight-year VLASS 3 GHz stellar flare light curves"
    x_label: Year
    y_label: Flux density (mJy)
    invert_y: false
    x_min: 2017.0
    x_max: 2026.5
    y_min: 0.0
    y_max: 27.5
    annotations:
    - x: 2025.6
      y: 25.4
      text: BD-16 20 Oct 2025 superflare (24.04 mJy)
      align: right
    - x: 2023.07
      y: 3.1
      text: G 7-34 Jan 2023 burst (1.75 mJy, 0.40 arcsec PM lock)
      align: center
    series:
    - label: BD-16 20 (VLASS 3.0 GHz, 121.4 pc)
      color: "#00838F"
      style: line+points
      points:
      - [2017.8658, 4.14]
      - [2020.806, 1.0]
      - [2023.2329, 4.3]
      - [2025.7671, 24.04]
    - label: G 7-34 (VLASS 3.0 GHz, 14.59 pc)
      color: "#1BAF7A"
      style: line+points
      points:
      - [2017.7973, 0.28]
      - [2020.6311, 0.27]
      - [2023.0685, 1.75]
      - [2025.9342, 0.46]
---

## Evidence

Two newly captured Galactic stellar radio flares lock directly onto their moving host stars across eight years of raw VLASS Quick Look cutouts. Propagating Gaia proper motions to each observation date rules out chance alignment with background radio galaxies.

**1. BD-16 20 (lead target).** Cross-matching VLASS against Gaia DR4 orbital binary solutions links this K0IVe RS CVn active binary at 121.4 pc to persistent variable 3 GHz emission. Its Gaia DR4 orbit (2416398323566982144) has a 2.532-day period and eccentricity 0.146. Across VLASS Epochs 1 through 3, flux varied from 4.14 mJy in 2017 to 1.00 mJy in 2020 and 4.30 mJy in 2023. ASKAP also detected 1.71 and 1.07 mJy. On October 7, 2025, VLASS Epoch 4.1 captured an eruption to 24.04 mJy at 165.6 sigma significance with stable tile noise (RMS ratio 1.04). That superflare stands 5.6-fold above its active Epoch 1 and 3 baseline and 24-fold above its Epoch 2 minimum. Applying its Gaia proper motion (+79.2, -34.1 mas/yr) holds the radio peak within 0.47 to 0.62 arcseconds across all four epochs.

**2. G 7-34 (1eRASS J041718.6+084914).** This nearby M5V dwarf at 14.59 pc was identified in a raw VLASS Epoch 3 and 4.1 scan of 800 high-latitude soft eROSITA X-ray targets. It stayed below three-sigma noise (0.46 mJy) in VLASS Epochs 1, 2, and 4.1. On January 25, 2023, VLASS Epoch 3.1 detected a 1.75 mJy burst at 11.2 sigma significance. Measured against static J2016 coordinates, the radio peak sits 1.68 arcseconds southeast of the star. Propagating its 400 mas/yr Gaia motion (+133.6, -377.3 mas/yr) across 7.07 years shifts the star by 2.83 arcseconds. That correction snaps the radio offset from 1.68 down to 0.40 arcseconds, confirming stellar origin.

## Measured

| Star | Distance and motion | VLASS E1 (2017) | VLASS E2 (2020) | VLASS E3 (2023) | VLASS E4.1 (2025) | PM-corrected offset |
|---|---|---:|---:|---:|---:|---:|
| BD-16 20 | 121.4 pc; 86 mas/yr | 4.14 mJy (32 sigma) | 1.00 mJy (5.7 sigma) | 4.30 mJy (30 sigma) | 24.04 mJy (166 sigma) | 0.47 to 0.62 arcsec |
| G 7-34 | 14.59 pc; 400 mas/yr | <0.41 mJy | <0.46 mJy | 1.75 mJy (11.2 sigma) | <0.40 mJy | 0.40 arcsec (1.68 static) |

BD-16 20 has Gaia G = 8.95 mag, BP - RP = 1.30, and parallax 8.24 mas. G 7-34 has G = 12.23 mag, BP - RP = 3.13, parallax 68.56 mas, and soft eROSITA X-ray counterpart 1eRASS J041718.6+084914. Exact epoch dates, RMS values, and ASKAP fluxes live in `findings/code/vlass-two-proper-motion-locked-stellar-flares/catalog.csv` and `lightcurves.csv`.

## Inferred

At Gaia parallax distances, the peak 3 GHz spectral luminosities reach 4.24 x 10^17 erg/s/Hz for BD-16 20 and 4.46 x 10^14 erg/s/Hz for G 7-34. Both luminosities sit cleanly in stellar coronal flare regimes, three to six orders of magnitude below Galactic X-ray binaries and novae recovered as blind controls (MAXI J1820+070 and RS Ophiuchi).

In BD-16 20, tidal synchronization across the 2.532-day binary orbit sustains intense dynamo activity driving chronically variable gyrosynchrotron emission and occasional 24-mJy coronal superflares. In G 7-34, the single-epoch 3 GHz burst from an X-ray active M5V dwarf matches coherent electron cyclotron maser emission or an impulsive gyrosynchrotron flare. These VLASS observations record two new flare episodes in established stellar classes with direct proper-motion confirmation across eight years.

## Confidence

High that both flares physically originate from their moving host stars, proven directly by sub-0.62-arcsecond proper-motion astrometry in raw VLASS pixels and verified tile RMS stability. Separating coherent maser bursts from incoherent gyrosynchrotron radiation requires circular polarization data unavailable in Stokes I Quick Look mosaics.

## Left out

A third candidate stellar radio variable from the same search, Upper Sco M3.25 star UCAC4 338-079303 at 142.2 pc, was excluded from this catalog. Its small proper motion (26 mas/yr) gives weak astrometric separation from a chance background radio galaxy. Its VLASS Epoch 2 flux also split between 2.94 mJy in the catalog and 0.64 mJy in an overlapping subtile.

## Open questions

1. Extracting per-pass Stokes V circular polarization from the raw VLA visibilities for BD-16 20 and G 7-34 will separate coherent electron cyclotron maser bursts from gyrosynchrotron flares.
2. Comparing the October 7, 2025 BD-16 20 superflare timestamp against the 2.532-day Gaia DR4 orbital ephemeris will test whether the flare coincided with quadrature or inter-binary magnetic reconnection.
3. Broadband VLA monitoring from 2 to 4 GHz will measure flare duty cycles, frequency drifts, and brightness temperatures for both active stars.

## Reproduce

Run `python3 findings/code/vlass-two-proper-motion-locked-stellar-flares/verify.py` to verify the four-epoch flux contrasts, Gaia parallax luminosities, and 7.07-year proper-motion displacement of G 7-34 from `catalog.csv` and `lightcurves.csv`.
