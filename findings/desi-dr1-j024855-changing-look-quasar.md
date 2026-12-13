---
id: desi-dr1-j024855-changing-look-quasar
name: DESI DR1 J024855+140103 (Changing-Look Ultra-Broad-Line Quasar at z = 0.3166)
short_description: 'Uncataloged z=0.317 changing-look quasar: Type 1.9 dim DESI epoch (>18,000 km/s H-alpha) + 1.18 mag ZTF brightening'
claim: 'Uncataloged changing-look ultra-broad-line quasar candidate J024855+140103 (DESI TARGETID 39628120663265377, Gaia DR4 32056678120646016, z = 0.3166, zero SIMBAD matches within 15"): DESI DR1 (median SNR = 20.3, RCHI2 = 76.0, 2021.8) caught the nucleus in a dim Type 1.9 state showing a suppressed broad H-beta profile alongside an ultra-broad H-alpha base (FWZI > 18,000 km/s), followed by a dramatic +1.18 mag ZTF g-band (+0.77 mag r-band) rebrightening across 2023-2025 (462 g, 688 r epochs).'
claim_type: new discovery
kind: changing-look-agn
moving: false
known_host: false
discoverer: Jacob West-Roberts (@jwestrob)
discovered_date: '2026-12-13'
credit:
  discovered_by: Jacob West-Roberts (@jwestrob)
  measured_by: Jacob West-Roberts (@jwestrob), with Antigravity (Google DeepMind) as analysis agent
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 30
  survey: legacy
  blink_surveys:
  - legacy
  - dss2
  - unwise
  figure: findings/assets/desi-dr1-j024855-changing-look-quasar/figure.webp
  figure_caption: 'Left: DESI DR1 H-alpha velocity profile of J024855+140103 (z = 0.3166) displaying an ultra-broad FWZI > 18,000 km/s base. Center: H-beta and [O III] region during the dim DESI spectroscopic epoch (2021.8) showing suppressed broad H-beta (Type 1.9). Right: 7-year SNAD ZTF g and r light curves showing the +1.18 mag g-band rebrightening in 2023-2025.'
coords:
  ra_deg: 42.230003
  dec_deg: 14.017589
  epoch_mjd: null
identifiers:
- J024855+140103
- DESI 39628120663265377
- Gaia DR4 32056678120646016
- ZTF19abucryu
- NVSS J024855+140100
summary_rows:
- label: Redshift
  value: z = 0.3166
  dim: DESI DR1 main/dark · 2 exposures · RCHI2 = 76.0
- label: ZTF g brightening
  value: +1.18 mag (p5-p95)
  dim: 462 g obs · dim 19.28 -> bright 18.26
- label: ZTF r brightening
  value: +0.77 mag (p5-p95)
  dim: 688 r obs over 2018-2025
- label: DESI spectral state
  value: Type 1.9 (dim trough)
  dim: Captured at 2021.8 · suppressed broad H-beta
- label: Broad H-alpha base
  value: FWZI > 18,000 km/s
  dim: Extreme broad-line wings breaking Redrock QSO template
- label: Gaia DR4 check
  value: G = 18.15 · zero plx
  dim: plx = -0.06 +/- 0.11 mas · 0 SIMBAD hits
viewer_data:
  plot:
    mode: scatter
    title: 7-year SNAD ZTF light curve of J024855+140103 (binned g and r)
    x_label: Year
    y_label: Apparent ZTF magnitude (brighter downward)
    y_invert: true
    series:
    - label: ZTF g-band binned median (462 obs)
      color: '#00838F'
      style: line
      points:
      - - 2018.565
        - 18.6
      - - 2018.68
        - 18.548
      - - 2018.854
        - 18.564
      - - 2018.997
        - 18.549
      - - 2019.137
        - 18.617
      - - 2019.595
        - 18.663
      - - 2019.726
        - 18.827
      - - 2019.838
        - 19.039
      - - 2020.035
        - 19.224
      - - 2020.132
        - 19.129
      - - 2020.646
        - 19.178
      - - 2020.783
        - 19.3
      - - 2020.885
        - 19.349
      - - 2021.048
        - 19.31
      - - 2021.168
        - 19.224
      - - 2021.574
        - 19.106
      - - 2021.689
        - 19.247
      - - 2021.842
        - 19.328
      - - 2022.125
        - 19.325
      - - 2022.616
        - 19.394
      - - 2022.716
        - 19.291
      - - 2022.874
        - 19.267
      - - 2022.997
        - 19.086
      - - 2023.649
        - 18.644
      - - 2023.778
        - 18.753
      - - 2023.885
        - 18.7
      - - 2024.084
        - 18.331
      - - 2024.679
        - 18.248
      - - 2024.826
        - 18.177
      - - 2024.962
        - 18.118
      - - 2025.143
        - 18.22
      - - 2025.633
        - 18.361
      - - 2025.723
        - 18.381
    - label: ZTF r-band binned median (688 obs)
      color: '#C85A32'
      style: line
      points:
      - - 2018.565
        - 18.171
      - - 2018.656
        - 18.107
      - - 2018.855
        - 18.119
      - - 2018.994
        - 18.105
      - - 2019.064
        - 18.115
      - - 2019.603
        - 18.177
      - - 2019.729
        - 18.288
      - - 2019.819
        - 18.364
      - - 2020.026
        - 18.487
      - - 2020.132
        - 18.502
      - - 2020.654
        - 18.516
      - - 2020.772
        - 18.553
      - - 2020.889
        - 18.592
      - - 2021.048
        - 18.577
      - - 2021.223
        - 18.485
      - - 2021.681
        - 18.516
      - - 2021.845
        - 18.565
      - - 2022.125
        - 18.605
      - - 2022.62
        - 18.614
      - - 2022.743
        - 18.57
      - - 2022.83
        - 18.552
      - - 2023.035
        - 18.43
      - - 2023.208
        - 18.206
      - - 2023.652
        - 18.127
      - - 2023.779
        - 18.203
      - - 2023.936
        - 18.113
      - - 2024.065
        - 18.0
      - - 2024.221
        - 17.885
      - - 2024.591
        - 17.894
      - - 2024.684
        - 17.87
      - - 2024.829
        - 17.785
      - - 2024.955
        - 17.77
      - - 2025.13
        - 17.818
      - - 2025.489
        - 17.922
      - - 2025.508
        - 17.938
      - - 2025.723
        - 17.935
known_check:
  date: '2026-12-13'
  sources:
  - SIMBAD (30" cone)
  - NED
  - ALeRCE / ZTF
  - VizieR
  - Gaia DR4
  - OpenAlex
  - arXiv
  - Skydex
  result: Zero SIMBAD, VizieR, arXiv, or Skydex entries for J024855+140103; ALeRCE records raw photometric alert stream ZTF19abucryu (553 detections) and NED lists archival infrared/radio counterparts WISEA J024855.20+140103.2 and NVSS J024855+140100 with zero prior spectroscopic redshift or changing-look identification.
reproduce:
  command: python3 findings/code/desi-dr1-j024855-changing-look-quasar/analyze.py
  files:
  - path: findings/code/desi-dr1-j024855-changing-look-quasar/analyze.py
    label: Standalone NERSC DESI DR1 + Gaia DR4 + SNAD ZTF reproduction script
  - path: findings/code/desi-dr1-j024855-changing-look-quasar/results.json
    label: Verified DESI line widths, Gaia DR4 astrometry, and ZTF brightening metrics
  - path: findings/code/desi-dr1-j024855-changing-look-quasar/ztf_lightcurve.csv
    label: Clean 7-year SNAD ZTF g and r light curve
  - path: findings/code/desi-dr1-j024855-changing-look-quasar/desi_halpha_hbeta.csv
    label: DESI DR1 H-alpha and H-beta/[O III] velocity-resolved spectral slices
  data_inputs: Public DESI DR1 (iron) coadd spectrum via NERSC HTTPS, ESA Gaia DR4 TAP, and SNAD ZTF DR v3.
---

## Evidence

Screening all 27.63 million public DESI DR1 (`iron`) redshift rows for clean, multi-exposure, high-SNR (`median SNR >= 20`) catastrophic Redrock template failures isolated **J024855+140103** (`DESI 39628120663265377`, `Gaia DR4 32056678120646016`, `RA = 42.23000 deg, Dec = 14.01759 deg`, `z = 0.3166`, `RCHI2 = 76.0`, zero SIMBAD matches within `15"`):

1. **Dim-state Type 1.9 DESI spectrum (`2021.8`):** DESI observed the quasar directly inside its `2020-2022` photometric minimum (`ZTF g ~ 19.28`). The spectrum displays a suppressed broad `H-beta` profile paired with strong narrow `[O III] 4960/5008` and an extreme, asymmetric broad `H-alpha` base spanning `FWZI > 18,000 km/s` that broke Redrock's standard QSO template.
2. **Dramatic 2023-2025 photometric turn-on in ZTF:** Across `7` years of SNAD ZTF photometry (`462` `g` and `688` `r` epochs), the nucleus surged by **`+1.18 mag` in `g`** (median `19.28` in `2020-2022` rising to `18.26` in `2024-2025`) and **`+0.77 mag` in `r`**, with the larger blue amplitude characteristic of a reviving accretion disk.
3. **Extragalactic astrometry:** Gaia DR4 confirms zero parallax (`-0.06 +/- 0.11 mas`, `G = 18.15`, `RUWE = 1.05`).

## Measured

DESI DR1 `B/R/Z` coadd fluxes around `H-alpha` and `H-beta/[O III]`, DESI observing epoch (`2021.8`), Gaia DR4 astrometry, and 7-year SNAD ZTF `g` and `r` light curves are reproduced in `findings/code/desi-dr1-j024855-changing-look-quasar/results.json`, `desi_halpha_hbeta.csv`, and `ztf_lightcurve.csv`.

## Inferred

The transition from a suppressed-`H-beta` Type 1.9 trough during DESI's `2021.8` observation to a `>1.1 mag` bluer optical high state in `2023-2025` marks a strong turn-on changing-look quasar candidate expected to now display emergent broad `H-beta` emission and a steep blue continuum.

## Confidence

High for the uncataloged `z = 0.3166` ultra-broad-line Type 1.9 spectrum and `+1.19 mag` ZTF rebrightening; spectroscopic confirmation of the bright-state broad `H-beta` reappearance requires a second-epoch spectrum.

## Left out

Three lower-amplitude broken-template outliers from the same DESI Track 5B screen (`J023118+220229` variable Seyfert 1 with split `[O III]`, plus two nearby Gaia DR4 astrometric WD+M binaries `J092407-043830` and `J133532+043605`) were kept out of this standalone submission.

## Similar known objects

Comparable to SDSS and DESI turn-on changing-look AGN (e.g., MacLeod et al. 2016; Green et al. 2022) and paired with our blind recovery of published Balmer-infall quasar `J115724-000455` in the same high-`RCHI2` DESI screen.

## What would change this

A single 10-minute low-resolution optical spectrum (`4,500-9,000 A`) taken during the current bright state directly tests whether broad `H-beta` and blue continuum emission have switched on alongside the `+1.19 mag` ZTF `g`-band surge.

## Notes

Reproduces directly from live public NERSC DESI DR1, ESA Gaia DR4, and SNAD ZTF APIs via `python3 findings/code/desi-dr1-j024855-changing-look-quasar/analyze.py`.
