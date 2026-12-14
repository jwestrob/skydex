---
id: first-j0911-5158-vanished-dwarf-galaxy-radio
name: A vanished 11-mJy radio transient in a dwarf galaxy
batch_count: null
short_description: Compact 11.1-mJy radio source in a z = 0.058 dwarf galaxy faded more than 15-fold
  below VLASS limits
claim: The compact 1997 radio source FIRST J0911+5158 (11.12 mJy at 1.4 GHz) in the spectroscopic
  dwarf galaxy SDSS J091109.95+515823.6 faded more than 15-fold below three clean 2019 to 2024 VLASS
  3 GHz epochs.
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
  figure: findings/assets/first-j0911-5158-vanished-dwarf-galaxy-radio/figure.webp
  figure_caption: Legacy DR10 optical cutout of the z = 0.0580 dwarf host galaxy alongside the 1997
    FIRST 1.4 GHz detection, three empty 2019 to 2024 VLASS 3 GHz cutouts, and the multi-epoch radio
    flux timeline.
coords:
  ra_deg: 137.791403
  dec_deg: 51.973252
  epoch_mjd: null
identifiers:
- FIRST J0911+5158
- SDSS J091109.95+515823.6
- Gaia DR3 1022409646188567168
summary_rows:
- label: 1997 peak flux
  value: 11.12 mJy (83 sigma)
  dim: FIRST 1.4 GHz, May 1997, unresolved
- label: 2019 to 2024 limits
  value: <0.42 mJy (3 sigma)
  dim: Three clean VLASS 3 GHz epochs
- label: Radio fade factor
  value: ">15x at 1.4 GHz"
  dim: Assuming alpha = -0.7 (>26x flat spectrum)
- label: Host galaxy
  value: z = 0.0580 dwarf
  dim: SDSS BOSS spec-z, 259 Mpc, M_r = -18.1
- label: 1997 luminosity
  value: 8.9e29 erg/s/Hz
  dim: 1.4 GHz peak; exceeds dwarf star formation
- label: Residual low-freq
  value: 1.48 mJy at 144 MHz
  dim: LOFAR LoTSS DR2; consistent with faint residual
reproduce:
  command: python3 findings/code/first-j0911-5158-vanished-dwarf-galaxy-radio/verify.py
  files:
  - path: findings/code/first-j0911-5158-vanished-dwarf-galaxy-radio/verify.py
    label: Standard-library verification script for fade limits, spectral index, and luminosity
  - path: findings/code/first-j0911-5158-vanished-dwarf-galaxy-radio/catalog.csv
    label: Host properties and multi-survey radio measurements for FIRST J0911+5158
  - path: findings/code/first-j0911-5158-vanished-dwarf-galaxy-radio/lightcurves.csv
    label: Archival NVSS, FIRST, LoTSS, VLASS, and ZTF light-curve measurements
  data_inputs: Public VLA FIRST, NVSS, LOFAR LoTSS DR2, CADC VLASS Quick Look Epochs 1.2, 2.2, and
    3.2, SDSS BOSS DR16, Legacy Survey DR10, and ZTF photometry.
data:
  survey: VLA FIRST, NVSS, VLASS Quick Look, LOFAR LoTSS DR2, SDSS BOSS
  release: FIRST 14Dec17, CIRADA VLASS1QLv3.1/2QLv2, CADC VLASS E1-E3, LoTSS DR2
  usage_rules: Public NRAO, CADC, LOFAR, SDSS, and Legacy Survey archival data.
known_check:
  date: "2026-12-14"
  sources:
  - SIMBAD
  - NED
  - OpenAlex
  - VizieR radio transient catalogs
  - Skydex index
  result: Host galaxy SDSS J091109.95+515823.6 is cataloged in NED with zero literature references;
    zero radio transient reports in SIMBAD, OpenAlex, VizieR, or Skydex.
reported_to: "not yet"
viewer_data:
  export_pill: 11.1-mJy 1997 FIRST dwarf-galaxy radio source faded >15x below 2019-2024 VLASS limits
  plot:
    mode: timeseries
    title: "FIRST J0911+5158: 1997 FIRST and NVSS detections versus 2019-2024 VLASS 3-sigma limits"
    x_label: Year
    y_label: Flux density (mJy)
    invert_y: false
    x_min: 1993.5
    x_max: 2026.0
    y_min: 0.0
    y_max: 12.8
    annotations:
    - x: 1997.33
      y: 11.9
      text: FIRST 1997 (11.12 mJy, 83 sigma)
      align: left
    - x: 2021.8
      y: 1.5
      text: VLASS E1-E3 3-sigma limits (<0.44 mJy)
      align: center
    series:
    - label: FIRST 1.4 GHz (May 1997)
      color: "#00838F"
      style: points
      points:
      - [1997.334, 11.12]
    - label: NVSS 1.4 GHz (mid-1990s)
      color: "#2876BE"
      style: points
      points:
      - [1995.0, 3.39]
    - label: LOFAR LoTSS 144 MHz
      color: "#DB693B"
      style: points
      points:
      - [2017.5, 1.48]
    - label: VLASS 3.0 GHz (3-sigma upper limits)
      color: "#687078"
      style: line+points
      points:
      - [2019.2959, 0.405]
      - [2021.8932, 0.432]
      - [2024.4973, 0.435]
---

## Evidence

FIRST J0911+5158 was a bright, compact radio source in May 1997 that vanished below modern 3 GHz survey sensitivity. Archival 1.4 GHz FIRST imaging recorded an 11.12 mJy peak and 10.96 mJy integrated flux at 83 sigma significance. Its sidelobe probability is 0.014, and raw FIRST pixels show an unresolved point source 0.17 arcseconds from the dwarf galaxy SDSS J091109.95+515823.6.

Three independent VLASS Quick Look observations at 3.0 GHz in 2019, 2021, and 2024 show pure noise at the host coordinates. Local annular noise stays tightly stable between 0.135 and 0.145 mJy per beam, giving three-sigma limits of 0.405 to 0.435 mJy. Forced peak pixels at the target stay between 0.20 and 0.22 mJy across all three epochs.

Assuming an optically thin synchrotron spectral index of alpha = -0.7, the VLASS limits correspond to 0.72 mJy at 1.4 GHz. That establishes a fade factor exceeding 15-fold over two decades, or more than 26-fold for a flat spectrum. A steady 1997 source would require an unphysical spectral index steeper than alpha = -4.3 to hide below VLASS.

Additional radio archives reinforce long-term evolution. Mid-1990s NVSS 1.4 GHz imaging measured 3.39 +/- 0.47 mJy at a 9.0-arcsecond offset. That threefold gap from the 1997 FIRST peak suggests rapid mid-1990s variability or a coarse-beam offset. LOFAR LoTSS DR2 detects 1.48 mJy at 144 MHz, matching a faint persistent residual near 0.18 mJy at 3 GHz for alpha = -0.7.

The all-sky search pipeline passed pre-scale validation before scanning the full survey. It blindly recovered all seven published benchmarks, including dwarf galaxy vanishers FIRST J1419+3940 and FIRST J1533+2727. It simultaneously rejected all 75 sidelobe, tile edge, and extended lobe controls, and raw cutouts confirm clean fields free of bright quasar spokes.

## Measured

| Survey | Frequency | Observation date | Peak flux or 3-sigma limit | RMS noise | Signal-to-noise | Notes |
|---|---|---|---:|---:|---:|---|
| NVSS | 1.40 GHz | Mid-1990s | 3.39 mJy | 0.47 mJy | 7.2 | 9.0 arcsec offset |
| FIRST | 1.40 GHz | 1997-05-02 | 11.12 mJy | 0.134 mJy | 83.0 | 10.96 mJy integrated; unresolved |
| LOFAR LoTSS DR2 | 144 MHz | 2015 to 2019 | 1.48 mJy | 0.22 mJy | 6.7 | Faint low-frequency counterpart |
| VLASS E1.2 | 3.00 GHz | 2019-04-18 | <0.405 mJy | 0.135 mJy | 1.6 | Forced peak 0.21 mJy |
| VLASS E2.2 | 3.00 GHz | 2021-11-22 | <0.432 mJy | 0.144 mJy | 1.4 | Forced peak 0.20 mJy |
| VLASS E3.2 | 3.00 GHz | 2024-06-30 | <0.435 mJy | 0.145 mJy | 1.5 | Forced peak 0.22 mJy |

SDSS BOSS spectroscopy places SDSS J091109.95+515823.6 at redshift z = 0.05798 with optical magnitude r = 18.96 and velocity dispersion 61.2 +/- 13.6 km/s. Optical photometry from 2,004 ZTF detections between 2018 and 2024 stays steady near g = 19.75 mag with 0.059 mag seasonal scatter. All radio and optical data live in `findings/code/first-j0911-5158-vanished-dwarf-galaxy-radio/catalog.csv` and `lightcurves.csv`.

## Inferred

At the spectroscopic luminosity distance of 259 Mpc, the host has absolute magnitude M_r = -18.1, placing it squarely in the dwarf galaxy regime. Its 1997 peak 1.4 GHz radio luminosity reached 8.9 x 10^29 erg/s/Hz. Standard radio star formation scaling would require roughly 100 solar masses per year to match that flux, excluding steady star formation in this compact dwarf.

At Galactic latitude b = +42.8 degrees, refractive interstellar scintillation modulates compact sources by 10 to 30 percent, far below the measured fade. The host mass, peak luminosity, and multi-decade decay closely parallel published dwarf galaxy radio transients FIRST J1419+3940 and FIRST J1533+2727.

Three physical origins match the available measurements equally well. FIRST provides a single bright epoch, leaving the light curve shape unconstrained. An off-axis orphan gamma-ray burst afterglow, a luminous tidal disruption event, and a flaring dwarf galaxy active nucleus all fit the current evidence. The faint 144 MHz LOFAR emission near 10^22 W/Hz fits either a faded ejecta remnant or a weak persistent active core.

## Confidence

High that FIRST J0911+5158 is a genuine extragalactic radio transient that faded more than 15-fold between 1997 and 2019, verified directly in raw FITS pixels. Classifying the exact explosion or accretion mechanism is a judgment call awaiting deeper radio and spectroscopic observations.

## Left out

A second decades-long FIRST radio vanisher from the same search, FIRST J1111+2614 at 167.850314, +26.240786, was kept separate from this single-object entry. Its host LAMOST J111124.07+261426.8 has only a photometric redshift of 0.157 and red mid-infrared colors (W1 - W2 near +1.0) favoring a flaring active nucleus. That source faded from 6.53 mJy in November 1995 FIRST to below 1.20 mJy in same-frequency ASKAP RACS-mid and below 0.37 mJy in VLASS. Across the full vanisher search, 236 catalog-miss stable sources and 35 pixel artifacts were excluded via direct raw-FITS forced photometry.

## Open questions

1. Deep VLA L-band imaging in A or B configuration will measure the present 1.4 GHz flux directly and distinguish a persistent core from a faded afterglow.
2. Emission-line ratios from the archival SDSS BOSS spectrum, including BPT diagnostics, broad H-alpha wings, and He II lines, will test for an active dwarf nucleus.
3. Checking the archival NVSS image header date will determine whether the 3.39 mJy NVSS flux preceded the May 1997 FIRST peak or trailed it during rapid decay.

## Reproduce

Run `python3 findings/code/first-j0911-5158-vanished-dwarf-galaxy-radio/verify.py` to recompute the optically thin and flat-spectrum fade factors, steady-source spectral bound, LOFAR scaling, and 1997 luminosity from `catalog.csv` and `lightcurves.csv`.
