---
id: tess-four-eclipsing-binaries-gaia-dr4
name: Four TESS eclipsing binaries verified with Gaia DR4
batch_count: 4
short_description: Three newly identified 2025 TESS eclipsing binaries and one planet candidate resolved as an M-dwarf star.
claim: Four stellar eclipsing binaries verified in 2025 TESS light curves originate directly on their target stars at subpixel precision. Three systems are newly identified across eleven binary and variable catalogs, while the fourth resolves planet candidate CTOI 409883914.01 as a 0.256 solar mass M-dwarf companion.
claim_type: new discovery
kind: eclipsing-binary
moving: false
known_host: true
discoverer: Jacob West-Roberts (@jwestrob)
discovered_date: '2026-12-13'
credit:
  observed_by: NASA TESS Mission (SPOC 2-minute cadence) and ESA Gaia Mission (DR4)
  discovered_by: Jacob West-Roberts (@jwestrob)
  measured_by: "Jacob West-Roberts (@jwestrob), with AI agents (Antigravity / Gemini, Claude, Codex)"
data:
  survey: TESS SPOC and Gaia DR4
  release: TESS Sectors 87-97 (2025 public SPOC light curves and target pixel files) and Gaia DR4 NSS
  usage_rules: Public archive data (STScI AWS S3 and ESA Gaia Archive)
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: dss2
  blink_surveys:
  - dss2
  - unwise
  figure: findings/assets/tess-four-eclipsing-binaries-gaia-dr4/figure.webp
  figure_caption: 'Four 2025 TESS eclipsing binaries verified with Gaia DR4 orbits and pixel centroids. Left: zoomed TESS light curves showing detrended flux in teal over raw aperture flux in gray, plus a six-sector phase fold for TIC 453098720. Right: 11x11 pixel difference stamps showing each eclipse centroid (teal star) aligned with the Gaia target position (black cross).'
coords:
  ra_deg: 121.028079
  dec_deg: -74.400749
  epoch_mjd: null
identifiers:
- TIC 272470779
- Gaia DR4 5214004569797926528
- UCAC4 078-009327
- TIC 272384235
- Gaia DR4 6046270035197485440
- UCAC4 321-089751
- TIC 453098720
- Gaia DR4 5264344923698128512
- UCAC4 096-014406
- TIC 409883914
- CTOI 409883914.01
- Gaia DR4 6420685806389634560
summary_rows:
- label: TIC 272470779
  value: P = 65.83 d, e = 0.52
  dim: 22.3% depth · 0.51 Msun companion · 0.12σ Gaia match
- label: TIC 272384235
  value: P = 31.96 d, e = 0.34
  dim: 4.02% flat 10.6 h eclipse · Gaia SB1 M2 >= 0.28 Msun
- label: TIC 453098720
  value: P = 3.380 d (40 eclipses)
  dim: 13.3% primary + 1.2% secondary · Prot = 3.357 d spots
- label: TIC 409883914
  value: P = 22.695 d (CTOI resolved)
  dim: 3.26% grazing transit · Gaia M2 = 0.256 Msun M dwarf
- label: Pixel localization
  value: 0.001 to 0.294 px
  dim: All 4 on target with 0 blend-capable Gaia neighbors
- label: Catalog check
  value: 3 new + 1 CTOI resolved
  dim: Checked 11 EB, variable, planet, and Gaia catalogs
known_check:
  date: '2026-12-13'
  sources:
  - Prsa et al. (2022) TESS Eclipsing Binary Catalog (J/ApJS/258/16)
  - AAVSO VSX
  - ExoFOP-TESS TOI and CTOI tables
  - Gaia DR3 and DR4 vari_eclipsing_binary
  - ASAS-SN Variable Stars
  - GCVS
  - Kostov et al. (2022)
  - SB9
  - SIMBAD
  - Skydex
  result: TIC 272470779, TIC 272384235, and TIC 453098720 have zero matches across all eleven checked binary, variable, and planet catalogs. TIC 272384235 carries a generic SIMBAD spectroscopic binary flag from Gaia, with zero published eclipses. TIC 409883914 appears on ExoFOP as unpromoted planet candidate CTOI 409883914.01 (Montalto 2022) and is resolved here as a grazing M-dwarf binary.
reproduce:
  command: python3 findings/code/tess-four-eclipsing-binaries-gaia-dr4/verify.py
  files:
  - path: findings/code/tess-four-eclipsing-binaries-gaia-dr4/verify.py
    label: Public STScI S3 light-curve and Gaia DR4 NSS TAP verification script
  - path: findings/code/tess-four-eclipsing-binaries-gaia-dr4/catalog.csv
    label: Full measured TESS, pixel-centroid, Gaia DR4, and AllWISE table (4 systems)
  data_inputs: Public 2025 TESS SPOC 2-minute light curves and target pixel files via STScI AWS S3 (s3://stpubdata) and Gaia DR4 NSS via ESA TAP.
reported_to: not yet
viewer_data:
  plot:
    mode: timeseries
    title: 'TIC 272470779 (Sector 93): 22.3% eclipse in 65.8-day eccentric binary'
    x_label: Hours from eclipse center (BTJD 3847.1216)
    y_label: Normalized TESS flux (PDCSAP)
    y_ref: 1.0
    series:
    - label: TESS Sector 93 detrended flux
      color: '#00838F'
      style: points
      points:
      - - -5.968
        - 1.00223
      - - -5.901
        - 1.00027
      - - -5.834
        - 1.01141
      - - -5.768
        - 1.00208
      - - -5.701
        - 0.99883
      - - -5.634
        - 1.00078
      - - -5.568
        - 1.0033
      - - -5.501
        - 1.00129
      - - -5.434
        - 0.99918
      - - -5.368
        - 1.00367
      - - -5.301
        - 1.00719
      - - -5.234
        - 1.00683
      - - -5.168
        - 1.00005
      - - -5.101
        - 0.99436
      - - -5.034
        - 0.99987
      - - -4.968
        - 1.00323
      - - -4.901
        - 0.99569
      - - -4.834
        - 0.99923
      - - -4.768
        - 1.00115
      - - -4.701
        - 1.00358
      - - -4.634
        - 1.00629
      - - -4.568
        - 1.00643
      - - -4.501
        - 0.99731
      - - -4.434
        - 0.99843
      - - -4.368
        - 1.00394
      - - -4.301
        - 1.00173
      - - -4.234
        - 1.001
      - - -4.168
        - 1.00431
      - - -4.101
        - 0.99995
      - - -4.034
        - 1.00147
      - - -3.968
        - 1.00327
      - - -3.901
        - 0.99603
      - - -3.834
        - 0.99535
      - - -3.768
        - 0.99916
      - - -3.701
        - 1.00691
      - - -3.634
        - 1.00056
      - - -3.568
        - 1.00593
      - - -3.501
        - 1.00395
      - - -3.434
        - 0.99662
      - - -3.368
        - 0.99785
      - - -3.301
        - 1.00473
      - - -3.234
        - 1.00459
      - - -3.168
        - 1.00159
      - - -3.101
        - 1.00044
      - - -3.034
        - 0.99819
      - - -2.968
        - 1.00275
      - - -2.901
        - 0.98792
      - - -2.834
        - 0.97783
      - - -2.768
        - 0.98586
      - - -2.701
        - 0.9782
      - - -2.634
        - 0.9759
      - - -2.568
        - 0.96654
      - - -2.501
        - 0.96372
      - - -2.434
        - 0.95517
      - - -2.368
        - 0.94943
      - - -2.301
        - 0.94369
      - - -2.234
        - 0.93955
      - - -2.168
        - 0.93803
      - - -2.101
        - 0.91733
      - - -2.034
        - 0.91904
      - - -1.968
        - 0.90902
      - - -1.901
        - 0.90221
      - - -1.834
        - 0.89469
      - - -1.768
        - 0.88562
      - - -1.701
        - 0.87448
      - - -1.634
        - 0.87581
      - - -1.568
        - 0.86984
      - - -1.501
        - 0.86052
      - - -1.434
        - 0.85528
      - - -1.368
        - 0.84372
      - - -1.301
        - 0.83668
      - - -1.234
        - 0.83929
      - - -1.168
        - 0.82689
      - - -1.101
        - 0.82035
      - - -1.034
        - 0.81095
      - - -0.968
        - 0.8148
      - - -0.901
        - 0.81238
      - - -0.834
        - 0.79765
      - - -0.768
        - 0.79473
      - - -0.701
        - 0.79196
      - - -0.634
        - 0.79292
      - - -0.568
        - 0.79149
      - - -0.501
        - 0.78199
      - - -0.434
        - 0.78045
      - - -0.368
        - 0.78045
      - - -0.301
        - 0.77865
      - - -0.234
        - 0.77999
      - - -0.168
        - 0.7753
      - - -0.101
        - 0.77493
      - - -0.034
        - 0.77872
      - - 0.032
        - 0.77572
      - - 0.099
        - 0.78141
      - - 0.166
        - 0.77822
      - - 0.232
        - 0.78657
      - - 0.299
        - 0.79279
      - - 0.366
        - 0.79443
      - - 0.432
        - 0.78897
      - - 0.499
        - 0.80679
      - - 0.566
        - 0.81288
      - - 0.632
        - 0.81265
      - - 0.699
        - 0.81878
      - - 0.766
        - 0.81801
      - - 0.832
        - 0.8243
      - - 0.899
        - 0.83218
      - - 0.966
        - 0.84109
      - - 1.032
        - 0.84651
      - - 1.099
        - 0.85464
      - - 1.166
        - 0.86223
      - - 1.232
        - 0.87129
      - - 1.299
        - 0.86788
      - - 1.366
        - 0.8801
      - - 1.432
        - 0.89481
      - - 1.499
        - 0.8889
      - - 1.566
        - 0.89911
      - - 1.632
        - 0.90703
      - - 1.699
        - 0.91907
      - - 1.766
        - 0.92677
      - - 1.832
        - 0.93611
      - - 1.899
        - 0.93665
      - - 1.966
        - 0.94124
      - - 2.032
        - 0.95014
      - - 2.099
        - 0.95826
      - - 2.166
        - 0.96109
      - - 2.232
        - 0.97416
      - - 2.299
        - 0.97511
      - - 2.366
        - 0.98743
      - - 2.432
        - 0.98385
      - - 2.499
        - 0.98893
      - - 2.566
        - 0.99826
      - - 2.632
        - 1.00267
      - - 2.699
        - 1.00019
      - - 2.766
        - 0.99814
      - - 2.832
        - 1.00947
      - - 2.899
        - 0.99871
      - - 2.966
        - 1.00061
      - - 3.032
        - 1.00118
      - - 3.099
        - 1.00025
      - - 3.166
        - 0.99499
      - - 3.232
        - 1.00234
      - - 3.299
        - 1.00789
      - - 3.366
        - 1.00005
      - - 3.432
        - 0.99947
      - - 3.499
        - 0.99259
      - - 3.566
        - 1.00015
      - - 3.632
        - 1.00385
      - - 3.699
        - 1.00619
      - - 3.766
        - 1.00187
      - - 3.832
        - 1.00191
      - - 3.899
        - 1.00274
      - - 3.966
        - 0.99861
      - - 4.032
        - 0.99487
      - - 4.099
        - 0.99559
      - - 4.166
        - 1.00551
      - - 4.232
        - 1.00304
      - - 4.299
        - 1.00567
      - - 4.366
        - 1.00274
      - - 4.432
        - 0.99925
      - - 4.499
        - 1.00155
      - - 4.566
        - 1.00371
      - - 4.632
        - 1.00252
      - - 4.699
        - 1.00144
      - - 4.766
        - 1.00133
      - - 4.832
        - 1.00276
      - - 4.899
        - 1.00553
      - - 4.966
        - 1.00567
      - - 5.032
        - 0.99514
      - - 5.099
        - 1.00046
      - - 5.166
        - 0.99999
      - - 5.232
        - 1.00179
      - - 5.299
        - 1.00764
      - - 5.366
        - 0.99653
      - - 5.432
        - 1.00148
      - - 5.499
        - 1.00341
      - - 5.566
        - 1.0022
      - - 5.632
        - 0.99524
      - - 5.699
        - 0.99815
      - - 5.766
        - 0.99756
      - - 5.832
        - 1.00055
      - - 5.899
        - 1.00179
      - - 5.966
        - 1.00824
---

## Evidence

We searched 103,811 fresh 2025 TESS two minute light curves across Sectors 90 through 97 for deep or asymmetric dimming events. A coincidence filter removed 1,788 spacecraft artifacts shared across multiple stars on the same detector. In a 39-star calibration test, the same pipeline recovered four benchmark dippers and flagged zero of 31 negative controls.

Four stellar eclipsing binaries passed full pixel vetting and eleven external catalog checks. On raw TESS target pixel files, difference images place all four dimming signals directly on their target stars within 0.001 to 0.294 pixels. Every Gaia DR4 neighbor within 35 arcseconds is too faint to produce the observed eclipse depths. AllWISE infrared colors also match bare stellar photospheres.

- **TIC 272470779:** Two deep eclipses in Sectors 88 and 93 occur 131.651 days apart, matching twice its 65.826-day orbital period. The intervening eclipse fell inside an unobserved gap between Sectors 90 and 92. Sectors 87, 89, and 94 show flat baselines. The Gaia DR4 astrometric orbit predicts the Sector 93 eclipse within 0.12 standard deviations over 44 orbits and measures a 0.506 solar mass companion. Rapid motion near closest orbital approach, called periastron, compresses the eclipse duration to 4.37 hours.
- **TIC 272384235:** Sector 91 captures a single 10.60-hour eclipse with a flat bottom and a 4.02 percent depth. Gaia DR4 reports a spectroscopic binary orbit with a 31.960-day period and an eccentricity of 0.337. Slower motion near farthest orbital separation, called apastron, predicts a 12.2-hour central crossing and explains the long duration.
- **TIC 453098720:** Forty primary eclipses span 264 days across Sectors 87 through 96 at a 3.37983-day orbital period. A 1.2 percent secondary eclipse appears near half phase. Starspots rotating slightly faster at 3.357 days create a 6 percent brightness wave that makes raw eclipse depths drift between 11.1 and 14.8 percent. Removing the local spot wave restores a constant 13.28 percent eclipse depth.
- **TIC 409883914:** Two grazing V-shaped dips of 3.26 percent appear in Sectors 93 and 94, separated by 22.6948 days. This spacing refines the earlier 22.6816-day ExoFOP planet candidate period for CTOI 409883914.01. The Gaia DR4 combined astrometric and spectroscopic orbit matches the eclipse timing within 0.63 standard deviations across 128 orbits. That orbit directly measures a companion mass of 0.256 solar masses, or roughly 268 Jupiter masses, identifying a low mass M-dwarf star.

## Measured

| TIC ID | Coordinates (deg) | Status | TESS Period (d) | Depth (%) | Duration (h) | Centroid Offset (px) | Gaia DR4 Orbit & Companion Mass |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | :--- |
| **TIC 272470779** | `121.0281, -74.4007` | Newly identified | 65.8255 | 22.3 | 4.37 | 0.001 | Orbital: P = 65.825 d, e = 0.524, M2 = 0.506 +/- 0.072 Msun |
| **TIC 272384235** | `251.6645, -25.9698` | Newly identified | 31.960 (Gaia) | 4.02 | 10.60 | 0.162 | SB1: P = 31.960 d, e = 0.337, M2 >= 0.284 Msun |
| **TIC 453098720** | `116.1364, -70.8651` | Newly identified | 3.37983 | 13.28 | 2.93 | 0.294 | Short period below Gaia NSS scale; Prot = 3.357 d |
| **TIC 409883914** | `293.7953, -69.1808` | CTOI resolved | 22.6948 | 3.26 | 2.52 | 0.053 | AstroSpectroSB1: P = 22.6955 d, M2 = 0.256 +/- 0.018 Msun |

Full host properties, eclipse epochs, neighbor blend limits, AllWISE colors, and checksums are listed in `findings/code/tess-four-eclipsing-binaries-gaia-dr4/catalog.csv`.

## Inferred

Gaia DR4 orbital solutions place the companions of TIC 272470779, TIC 272384235, and TIC 409883914 in the K-dwarf and M-dwarf stellar mass regime. TIC 272470779 moves at a radial velocity of +116.8 km/s and a tangential speed of 42.6 km/s, placing it in the Galactic thick disk or halo. Its 0.51 solar mass companion provides a rare benchmark for measuring stellar radii free of tidal inflation, because its 65.8-day orbit lies far outside the 10-day tidal circularization limit.

On TIC 453098720, the slight offset between the 3.380-day orbit and the 3.357-day spot rotation implies a 487-day beat timescale. Our six TESS sectors span roughly half of one beat cycle.

## Confidence

High for all four binary identifications and for the stellar disposition of CTOI 409883914.01. Every eclipse appears clearly in raw aperture flux, detrended flux, and pixel difference images. Three of the four orbital periods and phases match independent Gaia DR4 solutions.

## Left out

Eight other target stars from the same sweep were removed during vetting. One bright star, TIC 198011827, showed beating stellar pulsations upon inspection. Seven others appeared in the Prsa et al. (2022) TESS eclipsing binary catalog despite missing entries in AAVSO VSX and Gaia DR4. Five additional candidates failed pixel localization, including TIC 349762699, where a full stamp audit caught a corner pixel blend 7.42 pixels from the target.

## Open questions

High resolution spectroscopy across the 65.8-day orbit of TIC 272470779 can separate spectral lines from both stars and yield direct masses and radii for a thick disk binary. Future TESS sectors can test whether TIC 272384235 shows a shorter secondary eclipse near periastron and whether TIC 453098720 completes a full starspot beat cycle.

## Reproduce

Run `python3 findings/code/tess-four-eclipsing-binaries-gaia-dr4/verify.py` to stream the public TESS light curves from STScI AWS S3. The script remeasures raw and detrended eclipse depths and verifies the Gaia DR4 orbital periods through ESA TAP.
