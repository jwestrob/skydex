---
id: desi-dr1-five-misclassified-bal-quasars
name: Five High-SNR Extreme FeLoBAL and z = 3.45 BAL Quasars Misclassified as Galaxies in DESI DR1
batch_count: 5
short_description: Five high-SNR (26-58) DESI DR1 FeLoBAL & z=3.45 BAL quasars misclassified as z=0.3-1.65 galaxies; redshifts repaired
claim: 'Five high-SNR (median SNR = 26-58) extreme overlapping-trough FeLoBAL and far-north z = 3.45 P-Cygni BAL quasars whose deep, saturated Fe II, Mg II, and C IV absorption walls shattered DESI DR1 Redrock''s templates (RCHI2 = 76-186) and caused every object to be misclassified as a z = 0.30-1.65 galaxy: J002808+064732 (z_abs = 1.5954), J205633+032813 (z_abs = 2.3740), J104712+823251 (Dec +82.5 deg, z_em = 3.45, -5,800 km/s C IV BAL trough, ZTF 0.55 mag variable), J020453+210749 (z_abs = 2.0613, 8 locked saturated lines), and J154937+005104 (dual absorbers z_abs = 2.1395 & 1.7286, ZTF 0.40 mag variable). All five have zero Gaia DR4 parallax and zero prior spectroscopic BAL characterizations.'
claim_type: new discovery
kind: bal-quasar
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
  fov_arcsec: 12
  survey: legacy
  blink_surveys:
  - legacy
  - dss2
  - unwise
  figure: findings/assets/desi-dr1-five-misclassified-bal-quasars/figure.webp
  figure_caption: Legacy Survey DR10 cutouts (2" scale bar) and calibrated DESI DR1 spectra of all five misclassified extreme BAL quasars, annotated with the locked Fe II, Mg II, Ly-alpha, Si IV, C IV BAL, and C III] features used to repair every Redrock galaxy redshift.
coords:
  ra_deg: 7.034329
  dec_deg: 6.792328
  epoch_mjd: null
identifiers:
- J002808+064732
- J205633+032813
- J104712+823251
- J020453+210749
- J154937+005104
- DESI 39627947665003201
- DESI 39627874537314897
- DESI 39633562080642005
- DESI 39628287651089027
- DESI 39627806828662458
- Gaia DR4 2747871388231957120
- Gaia DR4 1731431957039379072
- Gaia DR4 1134339556235502976
- Gaia DR4 94471413448304640
- Gaia DR4 4410699832656119808
summary_rows:
- label: J002808+064732
  value: 'z_abs = 1.5954 (RR: G 0.437)'
  dim: SNR 58 · RCHI2 186 · saturated Mg II & Fe II wall
- label: J205633+032813
  value: 'z_abs = 2.3740 (RR: G 0.741)'
  dim: SNR 41 · 7 Fe II + 100% black Mg II · ZTF 0.29m
- label: J104712+823251
  value: 'z_em = 3.45 (RR: G 0.564)'
  dim: Dec +82.5 deg · -5,800 km/s C IV BAL · ZTF 0.55m
- label: J020453+210749
  value: 'z_abs = 2.0613 (RR: G 0.304)'
  dim: SNR 54 · RCHI2 186 · 8 locked Fe II / Mg II lines
- label: J154937+005104
  value: z_abs = 2.140 & 1.729
  dim: SNR 43 · dual absorber + 2.5" neighbor · ZTF 0.40m
- label: Astrometry
  value: 5/5 Gaia DR4 zero parallax
  dim: RUWE 0.89-1.01 · 3 uncataloged, 2 phot-only QSO
viewer_data:
  plot:
    mode: spectrum
    title: 'J104712+823251 (Dec +82.5 deg): Repaired z_em = 3.45 P-Cygni C IV BAL quasar'
    x_label: Observed wavelength (Angstrom)
    y_label: Flux (1e-17 erg/s/cm^2/A)
    series:
    - label: DESI DR1 spectrum (J104712+823251, z_em = 3.45)
      color: '#171B1F'
      style: line
      points:
      - - 3720.0
        - 0.343
      - - 3742.4
        - -0.127
      - - 3765.6
        - 0.251
      - - 3788.8
        - 0.315
      - - 3812.0
        - 0.321
      - - 3835.2
        - -0.068
      - - 3858.4
        - 0.721
      - - 3881.6
        - -0.031
      - - 3904.8
        - 0.304
      - - 3927.2
        - 0.258
      - - 3950.4
        - 0.067
      - - 3973.6
        - 0.126
      - - 3996.8
        - 0.151
      - - 4020.0
        - 0.29
      - - 4043.2
        - 0.306
      - - 4066.4
        - 0.358
      - - 4089.6
        - 0.651
      - - 4112.8
        - 0.599
      - - 4135.2
        - 0.709
      - - 4158.4
        - 2.55
      - - 4181.6
        - 1.252
      - - 4204.8
        - 0.169
      - - 4228.0
        - 0.126
      - - 4251.2
        - 0.103
      - - 4274.4
        - 3.796
      - - 4297.6
        - 0.772
      - - 4320.0
        - 2.444
      - - 4343.2
        - 4.083
      - - 4366.4
        - 2.001
      - - 4389.6
        - 0.494
      - - 4412.8
        - 0.179
      - - 4436.0
        - 0.084
      - - 4459.2
        - 0.187
      - - 4482.4
        - 0.263
      - - 4505.6
        - 0.882
      - - 4528.0
        - 10.742
      - - 4551.2
        - 5.254
      - - 4574.4
        - 4.281
      - - 4597.6
        - 1.668
      - - 4620.8
        - 1.127
      - - 4644.0
        - 5.227
      - - 4667.2
        - 4.042
      - - 4690.4
        - 3.862
      - - 4713.6
        - 6.474
      - - 4736.0
        - 0.86
      - - 4759.2
        - 4.701
      - - 4782.4
        - 5.14
      - - 4805.6
        - 2.789
      - - 4828.8
        - 4.586
      - - 4852.0
        - 1.75
      - - 4875.2
        - 2.283
      - - 4898.4
        - 5.561
      - - 4920.8
        - 4.261
      - - 4944.0
        - 5.6
      - - 4967.2
        - 3.481
      - - 4990.4
        - 2.074
      - - 5013.6
        - 4.868
      - - 5036.8
        - 0.039
      - - 5060.0
        - 2.4
      - - 5083.2
        - 4.934
      - - 5106.4
        - 4.359
      - - 5128.8
        - 6.467
      - - 5152.0
        - 5.714
      - - 5175.2
        - 2.984
      - - 5198.4
        - 0.385
      - - 5221.6
        - 1.603
      - - 5244.8
        - 1.286
      - - 5268.0
        - 1.995
      - - 5291.2
        - 0.208
      - - 5314.4
        - 4.941
      - - 5336.8
        - 2.622
      - - 5360.0
        - 1.623
      - - 5383.2
        - 1.651
      - - 5406.4
        - 3.896
      - - 5429.6
        - 18.311
      - - 5452.8
        - 11.261
      - - 5476.0
        - 8.484
      - - 5499.2
        - 8.058
      - - 5521.6
        - 8.305
      - - 5544.8
        - 7.499
      - - 5568.0
        - 6.864
      - - 5591.2
        - 6.342
      - - 5614.4
        - 6.024
      - - 5637.6
        - 6.204
      - - 5660.8
        - 5.952
      - - 5684.0
        - 6.405
      - - 5707.2
        - 6.569
      - - 5729.6
        - 6.294
      - - 5752.8
        - 5.688
      - - 5776.0
        - 4.303
      - - 5799.2
        - 3.87
      - - 5822.4
        - 6.002
      - - 5845.6
        - 6.317
      - - 5868.8
        - 5.852
      - - 5892.0
        - 4.894
      - - 5914.4
        - 5.656
      - - 5937.6
        - 5.03
      - - 5960.8
        - 3.852
      - - 5984.0
        - 1.654
      - - 6007.2
        - 3.62
      - - 6030.4
        - 0.366
      - - 6053.6
        - 0.396
      - - 6076.8
        - 3.712
      - - 6100.0
        - 4.037
      - - 6122.4
        - 7.508
      - - 6145.6
        - 6.873
      - - 6168.8
        - 5.91
      - - 6192.0
        - 5.568
      - - 6215.2
        - 5.397
      - - 6238.4
        - 5.351
      - - 6261.6
        - 5.141
      - - 6284.8
        - 5.046
      - - 6308.0
        - 5.038
      - - 6330.4
        - 4.76
      - - 6353.6
        - 4.445
      - - 6376.8
        - 4.982
      - - 6400.0
        - 4.978
      - - 6423.2
        - 4.809
      - - 6446.4
        - 4.942
      - - 6469.6
        - 5.165
      - - 6492.8
        - 4.96
      - - 6515.2
        - 5.168
      - - 6538.4
        - 5.241
      - - 6561.6
        - 5.135
      - - 6584.8
        - 1.979
      - - 6608.0
        - 0.12
      - - 6631.2
        - 0.161
      - - 6654.4
        - 0.157
      - - 6677.6
        - 0.575
      - - 6700.8
        - 0.418
      - - 6723.2
        - 0.339
      - - 6746.4
        - 0.21
      - - 6769.6
        - 11.77
      - - 6792.8
        - 9.157
      - - 6816.0
        - 7.202
      - - 6839.2
        - 6.378
      - - 6862.4
        - 5.998
      - - 6885.6
        - 5.666
      - - 6908.8
        - 5.509
      - - 6931.2
        - 4.462
      - - 6954.4
        - 5.174
      - - 6977.6
        - 5.234
      - - 7000.8
        - 5.183
      - - 7024.0
        - 5.037
      - - 7047.2
        - 5.003
      - - 7070.4
        - 5.031
      - - 7093.6
        - 5.043
      - - 7116.0
        - 5.365
      - - 7139.2
        - 5.123
      - - 7162.4
        - 5.116
      - - 7185.6
        - 5.031
      - - 7208.8
        - 5.006
      - - 7232.0
        - 5.02
      - - 7255.2
        - 4.996
      - - 7278.4
        - 4.877
      - - 7301.6
        - 4.905
      - - 7324.0
        - 4.6
      - - 7347.2
        - 4.515
      - - 7370.4
        - 4.593
      - - 7393.6
        - 4.413
      - - 7416.8
        - 4.3
      - - 7440.0
        - 4.256
      - - 7463.2
        - 4.309
      - - 7486.4
        - 4.469
      - - 7509.6
        - 4.414
      - - 7532.0
        - 4.492
      - - 7555.2
        - 4.35
      - - 7578.4
        - 4.3
      - - 7601.6
        - 4.082
      - - 7624.8
        - 4.45
      - - 7648.0
        - 4.26
      - - 7671.2
        - 4.452
      - - 7694.4
        - 4.312
      - - 7716.8
        - 4.396
      - - 7740.0
        - 4.206
      - - 7763.2
        - 4.239
      - - 7786.4
        - 4.159
      - - 7809.6
        - 4.405
      - - 7832.8
        - 3.927
      - - 7856.0
        - 4.662
      - - 7879.2
        - 4.15
      - - 7902.4
        - 4.102
      - - 7924.8
        - 4.107
      - - 7948.0
        - 3.977
      - - 7971.2
        - 3.854
      - - 7994.4
        - 4.032
      - - 8017.6
        - 3.325
      - - 8040.8
        - 3.571
      - - 8064.0
        - 3.761
      - - 8087.2
        - 3.756
      - - 8109.6
        - 4.119
      - - 8132.8
        - 4.37
      - - 8156.0
        - 4.426
      - - 8179.2
        - 4.335
      - - 8202.4
        - 4.58
      - - 8225.6
        - 4.586
      - - 8248.8
        - 5.2
      - - 8272.0
        - 5.793
      - - 8295.2
        - 6.338
      - - 8317.6
        - 6.587
      - - 8340.8
        - 6.665
      - - 8364.0
        - 5.866
      - - 8387.2
        - 5.284
      - - 8410.4
        - 4.842
      - - 8433.6
        - 4.851
      - - 8456.8
        - 4.251
      - - 8480.0
        - 4.063
      - - 8503.2
        - 4.105
      - - 8525.6
        - 3.88
      - - 8548.8
        - 3.745
      - - 8572.0
        - 3.641
      - - 8595.2
        - 3.562
      - - 8618.4
        - 3.613
      - - 8641.6
        - 3.471
      - - 8664.8
        - 3.632
      - - 8688.0
        - 3.309
      - - 8710.4
        - 3.421
      - - 8733.6
        - 3.519
      - - 8756.8
        - 3.549
      - - 8780.0
        - 3.78
      - - 8803.2
        - 3.483
      - - 8826.4
        - 4.243
      - - 8849.6
        - 3.596
      - - 8872.8
        - 3.498
      - - 8896.0
        - 3.445
      - - 8918.4
        - 3.77
      - - 8941.6
        - 3.486
      - - 8964.8
        - 3.545
      - - 8988.0
        - 3.6
      - - 9011.2
        - 3.496
      - - 9034.4
        - 3.507
      - - 9057.6
        - 3.569
      - - 9080.8
        - 3.505
      - - 9104.0
        - 3.761
      - - 9126.4
        - 3.495
      - - 9149.6
        - 3.55
      - - 9172.8
        - 3.435
      - - 9196.0
        - 3.355
      - - 9219.2
        - 3.39
      - - 9242.4
        - 3.308
      - - 9265.6
        - 3.303
      - - 9288.8
        - 3.316
      - - 9311.2
        - 3.445
      - - 9334.4
        - 3.334
      - - 9357.6
        - 3.294
      - - 9380.8
        - 3.463
      - - 9404.0
        - 3.233
      - - 9427.2
        - 3.202
      - - 9450.4
        - 3.269
      - - 9473.6
        - 3.232
      - - 9496.8
        - 3.116
      - - 9519.2
        - 3.295
      - - 9542.4
        - 3.21
      - - 9565.6
        - 3.334
      - - 9588.8
        - 3.09
      - - 9612.0
        - 3.237
      - - 9635.2
        - 3.212
      - - 9658.4
        - 3.185
      - - 9681.6
        - 3.249
      - - 9704.8
        - 3.614
known_check:
  date: '2026-12-13'
  sources:
  - SIMBAD (15"-30" cone)
  - VizieR BAL/QSO catalogs
  - Gaia DR4
  - SNAD ZTF
  - OpenAlex
  - arXiv
  - Skydex
  result: Three targets (J002808+064732, J205633+032813, J104712+823251) have zero SIMBAD or VizieR entries; J020453+210749 and J154937+005104 have only generic photometric AGN tags with zero prior spectroscopic BAL characterization or true redshifts. Zero Skydex hits across all five.
reproduce:
  command: python3 findings/code/desi-dr1-five-misclassified-bal-quasars/analyze.py
  files:
  - path: findings/code/desi-dr1-five-misclassified-bal-quasars/analyze.py
    label: Standalone NERSC DESI DR1 + Gaia DR4 + SNAD ZTF + Legacy DR10 script
  - path: findings/code/desi-dr1-five-misclassified-bal-quasars/results.json
    label: Verified DESI SNR, absorption trough depths, Gaia DR4 astrometry, and ZTF stats
  - path: findings/code/desi-dr1-five-misclassified-bal-quasars/bal_quasars.csv
    label: Summary table of the five misclassified DESI DR1 BAL quasars
  data_inputs: Public DESI DR1 (iron) coadd spectra via NERSC HTTPS, ESA Gaia DR4 TAP, SNAD ZTF DR v3, and Legacy Survey DR10.
---

## Evidence

Scanning all 27.63 million public DESI DR1 (`iron`) spectra for clean, multi-exposure, high-SNR (`median SNR >= 20`, clean `B/R/Z` arm stitching) catastrophic Redrock failures (`RCHI2 = 76-186`) uncovered **five spectroscopically uncharacterized extreme overlapping-trough FeLoBAL and high-redshift P-Cygni BAL quasars**, every one of which Redrock misclassified as a `z = 0.30-1.65` galaxy:

| J2000 Name | DESI TARGETID | RA, Dec (deg) | Redrock Label (`RCHI2`) | Repaired Redshift | `SNR` (`N_exp`) | Gaia DR4 `G` (`plx` mas) | ZTF Variability |
|---|---|---:|---|---|---:|---|---|
| **J002808+064732** | `DESI 39627947665003201` | `7.0343, 6.7923` | `GALAXY z=0.437` (`186`) | **z_abs = 1.5954** | `57.8` (`5`) | `17.98` (`plx=+0.11`) | `outside/sparse` |
| **J205633+032813** | `DESI 39627874537314897` | `314.1382, 3.4705` | `GALAXY z=0.741` (`76`) | **z_abs = 2.3740** | `40.4` (`2`) | `18.16` (`plx=+0.06`) | `g:0.28m (483)` |
| **J104712+823251** | `DESI 39633562080642005` | `161.8010, 82.5475` | `GALAXY z=0.564` (`100`) | **z_em = 3.45** | `25.9` (`3`) | `19.39` (`plx=-0.04`) | `g:0.59m (391)` |
| **J020453+210749** | `DESI 39628287651089027` | `31.2214, 21.1303` | `GALAXY z=0.304` (`186`) | **z_abs = 2.0613** | `54.1` (`2`) | `17.55` (`plx=+0.03`) | `g:0.20m (649)` |
| **J154937+005104** | `DESI 39627806828662458` | `237.4077, 0.8512` | `GALAXY z=1.652` (`103`) | **z_abs = 2.1395 & 1.7286** | `42.9` (`2`) | `18.10` (`plx=-0.08`) | `g:0.40m (322)` |

- **Overlapping-trough iron-curtain FeLoBALs (`J002808+064732`, `J205633+032813`, `J020453+210749`, `J154937+005104`):** Deep saturated absorption in `Fe II` (`2344, 2374, 2383, 2587, 2600 A`), `95-100%` black `Mg II 2796/2804` doublets, `Mg I 2853`, and shortward `Fe II / C IV` absorption walls completely suppress the blue continuum, mimicking a red galaxy break to Redrock. Locking 7-8 atomic resonance transitions repairs every redshift (`z_abs = 1.5954, 2.3740, 2.0613`, and dual systems `2.1395 & 1.7286` in `J154937+005104`, which also shows a `2.5"` blue neighbor in Legacy DR10).
- **Far-north `z_em = 3.45` P-Cygni BAL quasar (`J104712+823251`, `Dec +82.5 deg`):** Displays broad `Ly-alpha` (`5428 A`), `Si IV` (`6126 A`), `C III]` (`8346 A`), and a `99.6%`-deep `C IV` broad absorption trough blueshifted by `-5,800 km/s` (`6640 A`), paired with `0.55 mag` ZTF `g`-band (`0.42 mag` `r`-band) quasar variability.

## Measured

Calibrated DESI DR1 `B/R/Z` coadd spectra, median pixel SNRs (`26.2-58.2`), saturated trough depths (`94-100%`), Gaia DR4 zero-parallax point-source astrometry (`RUWE = 0.89-1.01`), and SNAD ZTF multi-year variability amplitudes (`0.19-0.55 mag`) are reproduced in `findings/code/desi-dr1-five-misclassified-bal-quasars/results.json` and `bal_quasars.csv`.

## Inferred

Because all five objects failed Redrock classification as `GALAXY` entries with `z_err` errors of `Delta z = 0.5-2.9`, they are systematically omitted from standard DESI quasar and BAL catalogs (`QSO_CAT`) despite high signal-to-noise spectra probing some of the highest-column-density quasar outflows in the DR1 archive.

## Confidence

Very high: all five repaired redshifts are locked simultaneously by multiple saturated atomic resonance lines (`Fe II`, `Mg II`, `Ly-alpha`, `Si IV`, `C IV`, `C III]`) across multi-exposure `SNR = 26-58` spectra, backed by zero Gaia DR4 parallax and ZTF AGN variability.

## Left out

Benchmark known extreme systems blindly recovered by the same high-`RCHI2` screen (including famous FeLoBAL `QSO J0844+0503` at `RCHI2 = 1,190`, AM CVn `SDSS J0804+1616`, magnetic/polluted white dwarfs `GALEX J0842-0222` / `GALEX J1038-0036` / `Ton 368`, and CVs `PHL 1445` / `NZ Boo` / `QZ Vir`) were excluded as prior discoveries.

## Similar known objects

Physically analogous to prototype overlapping-trough FeLoBAL quasars such as `QSO J0844+0503` and `FBQS J1151+3822` (Hall et al. 2002; Choi et al. 2022), which similarly evade standard automated QSO template pipelines.

## What would change this

Near-infrared spectroscopy (`J/H/K`) covering rest-frame `[O III] 5008` and `H-beta` will measure exact systemic emission redshifts and outflow velocities relative to the host galaxy, and follow-up optical spectroscopy of `J154937+005104`'s `2.5"` blue neighbor will test whether it is a lensed image or associated companion.

## Notes

Reproduces directly from live public NERSC DESI DR1, ESA Gaia DR4, SNAD ZTF, and Legacy Survey DR10 APIs via `python3 findings/code/desi-dr1-five-misclassified-bal-quasars/analyze.py`.
