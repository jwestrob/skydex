---
id: desi-three-redrock-missed-bal-quasars
name: Three broad absorption line quasars missed by Redrock
batch_count: 3
short_description: Three variable broad absorption line quasars misread as galaxies by Redrock, one absent from every QSO catalog.
claim: Three variable broad absorption line quasars in DESI DR1 were misclassified as galaxies by DESI's Redrock pipeline and have zero listings in SIMBAD, Milliquas v8, SDSS DR16Q, or Quaia. J152806+375441 is an iron curtain FeLoBAL quasar absent from every DESI quasar catalog, while QuasarNET-rescued J090627-051320 and J160918+081154 are characterized here as extreme low ionization and iron-bearing outflows that created twelve false positive entries in DESI's automated DLA catalog.
claim_type: new discovery and characterization
kind: bal-quasar
moving: false
known_host: false
discoverer: Jacob West-Roberts (@jwestrob)
discovered_date: '2026-12-13'
credit:
  observed_by: DESI Collaboration (DESI DR1), Legacy Survey DR10, and ZTF
  discovered_by: Jacob West-Roberts (@jwestrob)
  measured_by: "Jacob West-Roberts (@jwestrob), with AI agents (Antigravity / Gemini, Claude, Codex)"
data:
  survey: DESI DR1 (iron) and ZTF
  release: DESI DR1 public healpix coadd, cframe, Redrock, QuasarNET, zlya, and DLA-CNN-GP tables, plus SNAD ZTF
  usage_rules: Public archive data (NERSC DESI DR1, Legacy Survey, SNAD ZTF)
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 12
  survey: legacy
  blink_surveys:
  - legacy
  - ps1
  - unwise
  figure: findings/assets/desi-three-redrock-missed-bal-quasars/figure.webp
  figure_caption: 'Three broad absorption line quasars misclassified as galaxies by DESI Redrock. Left: Legacy Survey DR10 cutouts showing point-source hosts inside the 1.5 arcsecond DESI fiber. Right: multi-exposure DESI DR1 spectra (individual nights in teal and orange, coadd in black) with marked broad absorption troughs and emission lines for J090627-051320 (LoBAL, z = 2.615), J160918+081154 (high-velocity FeLoBAL, z = 2.131), and J152806+375441 (iron-curtain FeLoBAL absent from all DESI quasar catalogs, z ~ 1.56).'
coords:
  ra_deg: 136.615411
  dec_deg: -5.22247
  epoch_mjd: null
identifiers:
- DESI 39627660283875962
- J090627-051320
- DESI 39627987552834929
- J160918+081154
- DESI 39633039935932535
- J152806+375441
summary_rows:
- label: J152806+375441
  value: z ~ 1.56 FeLoBAL (uncataloged)
  dim: 0 hits in DESI QSO_cat, zlya, and external catalogs
- label: J090627-051320
  value: z = 2.615 100%-black LoBAL
  dim: Redrock galaxy z = 0.48 · ZTF 0.71 mag · 8 fake DLAs
- label: J160918+081154
  value: z = 2.131 -10,000 km/s FeLoBAL
  dim: Redrock galaxy z = 1.16 · BI_CIV 10,694 · 4 fake DLAs
- label: Exposure proof
  value: 8/8 cframe exposures
  dim: Up to 11.4 months baseline (r = 0.93 to 0.996)
- label: External catalogs
  value: 0 hits in SIMBAD/Milliquas
  dim: Also absent from SDSS DR16Q, Quaia, FIRST, NVSS
- label: DESI afterburners
  value: 1 missed · 2 rescued by QN
  dim: QSO_cat & zlya list J0906 and J1609; J1528 omitted
known_check:
  date: '2026-12-13'
  sources:
  - DESI DR1 Official QSO Catalog (QSO_cat_iron_cumulative_v0.fits, 2,182,309 rows)
  - DESI DR1 Lyman-alpha QSO/BAL VAC (qso_cat_dr1_main_dark_healpix_zlya-v0.fits)
  - DESI DR1 DLA-CNN-GP (700,847 rows), DLA-Toolkit, C IV Absorber, Mg II Absorber, and QMassIron VACs
  - SIMBAD, Milliquas v8, SDSS DR16Q, Quaia, FIRST, NVSS, AAVSO VSX, and Skydex
  result: All three objects have zero matches in SIMBAD, Milliquas v8, SDSS DR16Q, Quaia, FIRST, NVSS, AAVSO VSX, and Skydex, and all three were misclassified as GALAXY (ZWARN = 0) by DESI Redrock. J152806+375441 is completely absent from DESI's official QSO_cat_iron_cumulative_v0 catalog and every DESI VAC (sub-threshold QuasarNET C_CIV = 0.910 < 0.95). J090627-051320 and J160918+081154 were rescued by DESI's QuasarNET afterburner and appear in QSO_cat and zlya with high C IV balnicity indices (BI_CIV = 8,058 and 10,694 km/s), while generating 12 spurious DLA/sub-DLA entries in DESI's dla-cnn-gp catalog.
reproduce:
  command: python3 findings/code/desi-three-redrock-missed-bal-quasars/verify.py
  files:
  - path: findings/code/desi-three-redrock-missed-bal-quasars/verify.py
    label: Public NERSC DESI DR1 verification of Redrock errors, QuasarNET scores, and trough depths
  - path: findings/code/desi-three-redrock-missed-bal-quasars/catalog.csv
    label: Derived catalog with redshifts, outflow velocities, ZTF variability, and DESI VAC audit
  data_inputs: Public DESI DR1 (iron) healpix coadd, cframe, redrock, qso_qn, QSO_cat, zlya, and dla-cnn-gp files via NERSC HTTPS, plus SNAD ZTF.
reported_to: not yet
viewer_data:
  plot:
    mode: spectrum
    title: 'J090627-051320 (z = 2.615): 100%-black broad absorption troughs'
    x_label: Observed wavelength (Angstrom)
    y_label: Flux (1e-17 erg/s/cm^2/A)
    series:
    - label: DESI DR1 coadd (4 exposures, 20 A median bins)
      color: '#DB693B'
      style: line
      points:
      - - 3690.0
        - 0.789
      - - 3710.0
        - 0.38
      - - 3730.0
        - 0.547
      - - 3750.0
        - 2.471
      - - 3770.0
        - 3.507
      - - 3790.0
        - 4.272
      - - 3810.0
        - 3.307
      - - 3830.0
        - 2.958
      - - 3850.0
        - 3.215
      - - 3870.0
        - 3.391
      - - 3890.0
        - 1.861
      - - 3910.0
        - 4.219
      - - 3930.0
        - 2.912
      - - 3950.0
        - 2.787
      - - 3970.0
        - 2.915
      - - 3990.0
        - 2.984
      - - 4010.0
        - 2.847
      - - 4030.0
        - 1.072
      - - 4050.0
        - 1.034
      - - 4070.0
        - 0.906
      - - 4090.0
        - 0.653
      - - 4110.0
        - 0.485
      - - 4130.0
        - 0.548
      - - 4150.0
        - 0.251
      - - 4170.0
        - 0.493
      - - 4190.0
        - 0.636
      - - 4210.0
        - 1.166
      - - 4230.0
        - 1.206
      - - 4250.0
        - 0.807
      - - 4270.0
        - 0.375
      - - 4290.0
        - 0.53
      - - 4310.0
        - 4.663
      - - 4330.0
        - 0.396
      - - 4350.0
        - 3.043
      - - 4370.0
        - 2.34
      - - 4390.0
        - 8.115
      - - 4410.0
        - 8.238
      - - 4430.0
        - 7.725
      - - 4450.0
        - 0.993
      - - 4470.0
        - 6.69
      - - 4490.0
        - 6.743
      - - 4510.0
        - 5.819
      - - 4530.0
        - 2.633
      - - 4550.0
        - 4.833
      - - 4570.0
        - 3.477
      - - 4590.0
        - 2.72
      - - 4610.0
        - 2.836
      - - 4630.0
        - 3.045
      - - 4650.0
        - 2.459
      - - 4670.0
        - 2.449
      - - 4690.0
        - 2.022
      - - 4710.0
        - 2.215
      - - 4730.0
        - 1.889
      - - 4750.0
        - 1.39
      - - 4770.0
        - 1.169
      - - 4790.0
        - 0.232
      - - 4810.0
        - 0.608
      - - 4830.0
        - 0.81
      - - 4850.0
        - 2.159
      - - 4870.0
        - 4.683
      - - 4890.0
        - 4.797
      - - 4910.0
        - 4.855
      - - 4930.0
        - 5.032
      - - 4950.0
        - 4.818
      - - 4970.0
        - 5.251
      - - 4990.0
        - 2.618
      - - 5010.0
        - 0.838
      - - 5030.0
        - 0.888
      - - 5050.0
        - 3.449
      - - 5070.0
        - 3.061
      - - 5090.0
        - 2.912
      - - 5110.0
        - 2.861
      - - 5130.0
        - 1.973
      - - 5150.0
        - 1.246
      - - 5170.0
        - 1.169
      - - 5190.0
        - 1.271
      - - 5210.0
        - 0.847
      - - 5230.0
        - 0.73
      - - 5250.0
        - 0.83
      - - 5270.0
        - 0.788
      - - 5290.0
        - 0.519
      - - 5310.0
        - 0.484
      - - 5330.0
        - 0.337
      - - 5350.0
        - 0.485
      - - 5370.0
        - 3.433
      - - 5390.0
        - 4.039
      - - 5410.0
        - 4.022
      - - 5430.0
        - 4.202
      - - 5450.0
        - 4.261
      - - 5470.0
        - 3.986
      - - 5490.0
        - 4.098
      - - 5510.0
        - 1.866
      - - 5530.0
        - 5.005
      - - 5550.0
        - 0.285
      - - 5570.0
        - 0.096
      - - 5590.0
        - 4.86
      - - 5610.0
        - 4.715
      - - 5630.0
        - 4.618
      - - 5650.0
        - 4.38
      - - 5670.0
        - 4.467
      - - 5690.0
        - 4.212
      - - 5710.0
        - 4.334
      - - 5730.0
        - 3.948
      - - 5750.0
        - 4.051
      - - 5770.0
        - 4.077
      - - 5790.0
        - 4.413
      - - 5810.0
        - 4.499
      - - 5830.0
        - 4.542
      - - 5850.0
        - 4.578
      - - 5870.0
        - 4.557
      - - 5890.0
        - 4.337
      - - 5910.0
        - 4.539
      - - 5930.0
        - 4.497
      - - 5950.0
        - 4.569
      - - 5970.0
        - 4.411
      - - 5990.0
        - 3.396
      - - 6010.0
        - 4.437
      - - 6030.0
        - 4.632
      - - 6050.0
        - 4.458
      - - 6070.0
        - 4.291
      - - 6090.0
        - 4.387
      - - 6110.0
        - 4.3
      - - 6130.0
        - 4.406
      - - 6150.0
        - 4.391
      - - 6170.0
        - 4.329
      - - 6190.0
        - 4.197
      - - 6210.0
        - 4.239
      - - 6230.0
        - 3.935
      - - 6250.0
        - 3.976
      - - 6270.0
        - 3.917
      - - 6290.0
        - 3.916
      - - 6310.0
        - 3.755
      - - 6330.0
        - 3.705
      - - 6350.0
        - 2.69
      - - 6370.0
        - 2.42
      - - 6390.0
        - 1.871
      - - 6410.0
        - 2.607
      - - 6430.0
        - 3.541
      - - 6450.0
        - 4.249
      - - 6470.0
        - 4.276
      - - 6490.0
        - 3.992
      - - 6510.0
        - 4.233
      - - 6530.0
        - 4.222
      - - 6550.0
        - 4.272
      - - 6570.0
        - 4.601
      - - 6590.0
        - 4.405
      - - 6610.0
        - 4.532
      - - 6630.0
        - 4.519
      - - 6650.0
        - 2.147
      - - 6670.0
        - 3.795
      - - 6690.0
        - 3.983
      - - 6710.0
        - 5.203
      - - 6730.0
        - 5.142
      - - 6750.0
        - 5.202
      - - 6770.0
        - 5.157
      - - 6790.0
        - 5.378
      - - 6810.0
        - 5.41
      - - 6830.0
        - 5.463
      - - 6850.0
        - 5.392
      - - 6870.0
        - 5.199
      - - 6890.0
        - 5.302
      - - 6910.0
        - 5.297
      - - 6930.0
        - 5.147
      - - 6950.0
        - 4.996
      - - 6970.0
        - 4.616
      - - 6990.0
        - 4.549
      - - 7010.0
        - 4.545
      - - 7030.0
        - 4.474
      - - 7050.0
        - 4.312
      - - 7070.0
        - 3.771
      - - 7090.0
        - 3.717
      - - 7110.0
        - 3.929
      - - 7130.0
        - 3.966
      - - 7150.0
        - 4.261
      - - 7170.0
        - 4.34
      - - 7190.0
        - 4.276
      - - 7210.0
        - 4.257
      - - 7230.0
        - 4.351
      - - 7250.0
        - 4.184
      - - 7270.0
        - 4.225
      - - 7290.0
        - 4.227
      - - 7310.0
        - 4.302
      - - 7330.0
        - 4.345
      - - 7350.0
        - 4.22
      - - 7370.0
        - 4.303
      - - 7390.0
        - 4.399
      - - 7410.0
        - 4.465
      - - 7430.0
        - 4.502
      - - 7450.0
        - 4.502
      - - 7470.0
        - 4.529
      - - 7490.0
        - 4.278
      - - 7510.0
        - 4.335
      - - 7530.0
        - 4.139
      - - 7550.0
        - 4.251
      - - 7570.0
        - 4.11
      - - 7590.0
        - 3.996
      - - 7610.0
        - 3.897
      - - 7630.0
        - 3.936
      - - 7650.0
        - 3.912
      - - 7670.0
        - 3.905
      - - 7690.0
        - 3.862
      - - 7710.0
        - 3.836
      - - 7730.0
        - 3.835
      - - 7750.0
        - 3.806
      - - 7770.0
        - 3.723
      - - 7790.0
        - 3.745
      - - 7810.0
        - 3.831
      - - 7830.0
        - 3.768
      - - 7850.0
        - 3.745
      - - 7870.0
        - 3.712
      - - 7890.0
        - 3.688
      - - 7910.0
        - 3.635
      - - 7930.0
        - 3.769
      - - 7950.0
        - 3.592
      - - 7970.0
        - 3.675
      - - 7990.0
        - 3.669
      - - 8010.0
        - 3.626
      - - 8030.0
        - 3.58
      - - 8050.0
        - 3.475
      - - 8070.0
        - 3.476
      - - 8090.0
        - 3.487
      - - 8110.0
        - 3.522
      - - 8130.0
        - 3.556
      - - 8150.0
        - 3.45
      - - 8170.0
        - 3.518
      - - 8190.0
        - 3.556
      - - 8210.0
        - 3.482
      - - 8230.0
        - 3.517
      - - 8250.0
        - 3.548
      - - 8270.0
        - 3.514
      - - 8290.0
        - 3.488
      - - 8310.0
        - 3.525
      - - 8330.0
        - 3.617
      - - 8350.0
        - 3.688
      - - 8370.0
        - 3.643
      - - 8390.0
        - 3.571
      - - 8410.0
        - 3.523
      - - 8430.0
        - 3.608
      - - 8450.0
        - 3.558
      - - 8470.0
        - 3.601
      - - 8490.0
        - 3.534
      - - 8510.0
        - 3.557
      - - 8530.0
        - 3.388
      - - 8550.0
        - 3.524
      - - 8570.0
        - 3.475
      - - 8590.0
        - 3.571
      - - 8610.0
        - 3.501
      - - 8630.0
        - 3.537
      - - 8650.0
        - 3.515
      - - 8670.0
        - 3.726
      - - 8690.0
        - 3.592
      - - 8710.0
        - 3.696
      - - 8730.0
        - 3.7
      - - 8750.0
        - 3.742
      - - 8770.0
        - 3.669
      - - 8790.0
        - 3.736
      - - 8810.0
        - 3.656
      - - 8830.0
        - 3.783
      - - 8850.0
        - 3.641
      - - 8870.0
        - 3.602
      - - 8890.0
        - 3.594
      - - 8910.0
        - 3.654
      - - 8930.0
        - 3.594
      - - 8950.0
        - 3.611
      - - 8970.0
        - 3.613
      - - 8990.0
        - 3.61
      - - 9010.0
        - 3.555
      - - 9030.0
        - 3.52
      - - 9050.0
        - 3.62
      - - 9070.0
        - 3.535
      - - 9090.0
        - 3.426
      - - 9110.0
        - 3.445
      - - 9130.0
        - 3.466
      - - 9150.0
        - 3.452
      - - 9170.0
        - 3.409
      - - 9190.0
        - 3.393
      - - 9210.0
        - 3.356
      - - 9230.0
        - 3.331
      - - 9250.0
        - 3.275
      - - 9270.0
        - 3.385
      - - 9290.0
        - 3.255
      - - 9310.0
        - 2.976
      - - 9330.0
        - 3.128
      - - 9350.0
        - 3.238
      - - 9370.0
        - 3.238
      - - 9390.0
        - 3.224
---

## Evidence

An unsupervised search across 12,296 clean DESI DR1 spectra flagged three extreme broad absorption line quasars above the 99.7th percentile of rest frame novelty. Broad absorption line quasars launch dense winds from near their central black holes. These winds carve wide dark troughs across ultraviolet light and routinely break standard template fitters.

DESI's primary Redrock pipeline misclassified all three spectra as ordinary galaxies with zero warning flags. Individual spectrograph exposures reproduce every trough cleanly across multiple nights and baselines up to 11.4 months. Six year ZTF light curves also confirm 0.31 to 0.71 magnitudes of quasar variability.

- **J152806+375441:** Overlapping iron absorption between 5,900 and 7,150 Angstroms suppresses the continuum into an iron curtain alongside deep carbon, aluminum, and magnesium troughs. Both DESI exposures taken 11.4 months apart match with correlation r = 0.996. Redrock classified the spectrum as a redshift 1.548 galaxy, the Mg II afterburner rejected it, and QuasarNET scored C IV at 0.910, below DESI's 0.95 threshold. It is absent from DESI's official 2.18 million quasar catalog and every external quasar catalog checked.
- **J090627-051320:** Four exposures across three nights confirm completely black troughs in Lyman-alpha, nitrogen, silicon, carbon, and aluminum Al III near -2,800 km/s. Broad C III] emission appears at 6,870 Angstroms, and ZTF shows 0.71 magnitudes of optical variability. Redrock misclassified it as a redshift 0.484 galaxy. DESI's QuasarNET afterburner rescued it at redshift 2.615 with a C IV balnicity index of 8,058 km/s. However, DESI's automated DLA-CNN-GP finder mistook its deep troughs for eight spurious hydrogen absorbers, including an unphysical entry at redshift 2.945 behind the quasar.
- **J160918+081154:** Two exposures confirm deep absorption reaching 98 percent below continuum across silicon, carbon, aluminum, iron Fe III and Fe II, and magnesium Mg II. Broad emission peaks lock the systemic redshift to 2.131, matching DESI's QuasarNET and Lyman-alpha catalog value (balnicity index 10,694 km/s). Relative to redshift 2.131, the dark troughs trace a fast -9,200 to -11,900 km/s iron wind. Redrock misclassified it as a redshift 1.161 galaxy. DESI's DLA-CNN-GP catalog also logged four spurious hydrogen absorbers on its troughs, including one at redshift 2.462 behind the quasar.

## Measured

| J2000 Name | DESI TARGETID | Redshift (`z_em`) | Outflow Class | Redrock Output | DESI QSO / BAL VAC Status | ZTF Range (mag) | Exposures |
| :--- | :--- | :--- | :--- | :--- | :--- | ---: | ---: |
| **J152806+375441** | `39633039935932535` | `1.56 +/- 0.03` | Iron curtain FeLoBAL | Galaxy `z = 1.548` | Absent from all DESI QSO/BAL catalogs | 0.31 | 2 (11.4 mo) |
| **J090627-051320** | `39627660283875962` | `2.615 +/- 0.02` | 100%-black LoBAL | Galaxy `z = 0.484` | In `QSO_cat` & `zlya` (`BI_CIV = 8,058`); 8 fake DLAs | 0.71 | 4 (3 nights) |
| **J160918+081154** | `39627987552834929` | `2.131 +/- 0.02` | -10,000 km/s FeLoBAL | Galaxy `z = 1.161` | In `QSO_cat` & `zlya` (`BI_CIV = 10,694`); 4 fake DLAs | 0.34 | 2 (1 night) |

Full coordinates, healpix indices, Gaia magnitudes, QuasarNET line confidences, and absorption metrics are stored in `findings/code/desi-three-redrock-missed-bal-quasars/catalog.csv`.

## Inferred

Absorption from Al III, Mg II, and excited iron places J152806+375441 and J160918+081154 in the rare FeLoBAL subclass, which makes up roughly 1 percent of optically selected quasars. In J160918+081154, higher ionization Si IV and Lyman-alpha troughs peak near -11,900 km/s while lower ionization Mg II peaks near -9,200 km/s, pointing to velocity stratification across the wind. In J152806+375441, overlapping iron absorption blends the emission lines and sets a systemic redshift uncertainty near 0.03.

## Confidence

Very high for all three broad absorption line quasar classifications and for the omission of J152806+375441 from published quasar catalogs. The false positive DLA entries flagged in DESI's DLA-CNN-GP table are verified directly against the catalog rows.

## Left out

Two lower redshift active galaxies from the same manifold search were excluded because they belong to different physical classes. J091516-042949 is a broad line disk emitter candidate, and J023810+271646 is a reddened Seyfert galaxy.

## Open questions

Near infrared spectroscopy of rest frame optical oxygen [O III] 5008 and H-beta lines will pin down exact systemic redshifts and black hole masses for all three quasars. Repeat optical spectra over multiyear baselines can also test whether the deep iron and aluminum troughs evolve in velocity or depth.

## Reproduce

Run `python3 findings/code/desi-three-redrock-missed-bal-quasars/verify.py` to stream all three coadd, Redrock, and QuasarNET FITS tables directly from NERSC. The script confirms each Redrock galaxy misclassification and remeasures the deep absorption troughs.
