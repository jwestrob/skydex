---
id: desi-j1054-damped-lyman-alpha-quasar
name: An uncataloged z = 3.69 damped Lyman-alpha quasar
batch_count: null
short_description: A high-redshift quasar with a dense hydrogen absorber missed by DESI's official quasar and absorber catalogs.
claim: J105405+005105 (DESI 39627805591339539) is a previously uncataloged quasar at redshift 3.69 with a dense proximate damped Lyman-alpha hydrogen absorber at redshift 3.6636. DESI's Redrock pipeline and official DR1 quasar catalog misassign it to redshift 0.102, and both DESI DR1 damped Lyman-alpha catalogs omit it.
claim_type: new discovery
kind: damped-lyman-alpha-quasar
moving: false
known_host: false
discoverer: Jacob West-Roberts (@jwestrob)
discovered_date: '2026-12-13'
credit:
  observed_by: DESI Collaboration (DESI DR1), Subaru HSC SSP (DR3), and ZTF
  discovered_by: Jacob West-Roberts (@jwestrob)
  measured_by: "Jacob West-Roberts (@jwestrob), with AI agents (Antigravity / Gemini, Claude, Codex)"
data:
  survey: DESI DR1, Subaru HSC DR3, and ZTF
  release: DESI DR1 (iron) main/dark healpix 27056, Subaru HSC DR3, and ZTF DR22 via SNAD
  usage_rules: Public archive data (NERSC DESI DR1, HSC DR3, SNAD ZTF)
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 12
  survey: legacy
  blink_surveys:
  - legacy
  - ps1
  - unwise
  figure: findings/assets/desi-j1054-damped-lyman-alpha-quasar/figure.webp
  figure_caption: 'Multi-instrument evidence for J105405+005105. A: Subaru HSC DR3 image showing an emerald-green point source caused by complete flux suppression in the blue g band. B: six-year ZTF g-band and r-band light curves showing 0.80 mag optical variability. C: full DESI DR1 spectrum across four nights highlighting the Lyman-limit blackout below 4,260 Angstroms. D: zoom on the damped Lyman-alpha trough and locked metal absorption lines at redshift 3.6636.'
coords:
  ra_deg: 163.521295
  dec_deg: 0.851509
  epoch_mjd: null
identifiers:
- DESI 39627805591339539
- J105405+005105
summary_rows:
- label: Quasar redshift
  value: z_em = 3.69 +/- 0.03
  dim: Weak C IV emission (EW = 3.3 A)
- label: Absorber redshift
  value: z_abs = 3.6636
  dim: Proximate DLA · log N_HI ~ 20.6 +/- 0.15
- label: Lyman-limit cutoff
  value: Zero flux < 4,260 A
  dim: Median -0.02 vs 6.09 continuum
- label: Metal transitions
  value: 12 locked lines
  dim: Si II, O I, C II, Si IV, C IV, Fe II, Al II/III
- label: DESI catalog status
  value: QSO_cat z = 0.1017
  dim: 0 hits in zlya, dla-cnn-gp, dla-toolkit
- label: Variability & imaging
  value: 0.80 mag ZTF (6 yr)
  dim: Green g-dropout point source in HSC DR3
known_check:
  date: '2026-12-13'
  sources:
  - DESI DR1 Official QSO Catalog (QSO_cat_iron_cumulative_v0.fits, 2,182,309 rows)
  - DESI DR1 Lyman-alpha QSO/BAL VAC (qso_cat_dr1_main_dark_healpix_zlya-v0.fits)
  - DESI DR1 DLA-CNN-GP VAC (dla_catalog_cnngp_combine_dr1.fits, 700,847 rows)
  - DESI DR1 DLA-Toolkit VAC (dlacat-dlatoolkit-dr1-main-dark-v1.0.fits, 74,918 rows)
  - DESI DR1 C IV Absorber, Mg II Absorber, and QMassIron VACs
  - SIMBAD, Milliquas v8, SDSS DR16Q, Quaia, FIRST, NVSS, AAVSO VSX, and Skydex
  result: Zero hits in SIMBAD, Milliquas v8, SDSS DR16Q, Quaia, FIRST, NVSS, AAVSO VSX, Skydex, and in DESI's zlya, dla-cnn-gp, dla-toolkit, civ-absorber, mgii-absorber, and qmassiron catalogs. NED holds only an uncertain SDSS DR6 photometric redshift estimate (WISEA J105405.08+005105.4, z_phot = 3.545, n_spectra = 0, Richards et al. 2009) with zero prior spectroscopy. DESI's Redrock pipeline and official QSO_cat_iron_cumulative_v0 catalog both list J105405+005105 at the wrong redshift z = 0.1017 (QSO_MASKBITS = 2). The auxiliary healpix QuasarNET table computed sub-threshold line scores (C_LYA = 0.77, C_CIII = 0.80, C_CIV = 0.04) that fell below DESI's 0.95 catalog acceptance cut.
reproduce:
  command: python3 findings/code/desi-j1054-damped-lyman-alpha-quasar/verify.py
  files:
  - path: findings/code/desi-j1054-damped-lyman-alpha-quasar/verify.py
    label: Public NERSC DESI DR1 verification of Lyman-limit cutoff, metal lines, and Redrock/QN status
  - path: findings/code/desi-j1054-damped-lyman-alpha-quasar/catalog.csv
    label: Measured wavelengths, redshifts, and peak depths for all 14 locked absorption features
  data_inputs: Public DESI DR1 (iron) main/dark healpix 27056 coadd, redrock, qso_qn, and individual cframe files via NERSC HTTPS, plus Subaru HSC DR3 and SNAD ZTF.
reported_to: not yet
viewer_data:
  plot:
    mode: spectrum
    title: 'J105405+005105 (z_em = 3.69, z_abs = 3.6636): Lyman-limit blackout and proximate DLA'
    x_label: Observed wavelength (Angstrom)
    y_label: Flux (1e-17 erg/s/cm^2/A)
    series:
    - label: DESI DR1 coadd (5 exposures, 20 A median bins)
      color: '#00838F'
      style: line
      points:
      - - 3690.0
        - 0.349
      - - 3710.0
        - -0.208
      - - 3730.0
        - 0.106
      - - 3750.0
        - 0.119
      - - 3770.0
        - -0.189
      - - 3790.0
        - 0.029
      - - 3810.0
        - -0.179
      - - 3830.0
        - -0.083
      - - 3850.0
        - 0.052
      - - 3870.0
        - -0.033
      - - 3890.0
        - -0.096
      - - 3910.0
        - -0.026
      - - 3930.0
        - -0.111
      - - 3950.0
        - -0.034
      - - 3970.0
        - -0.0
      - - 3990.0
        - -0.037
      - - 4010.0
        - -0.028
      - - 4030.0
        - 0.132
      - - 4050.0
        - -0.251
      - - 4070.0
        - -0.017
      - - 4090.0
        - -0.069
      - - 4110.0
        - 0.101
      - - 4130.0
        - 0.054
      - - 4150.0
        - 0.034
      - - 4170.0
        - 0.061
      - - 4190.0
        - -0.131
      - - 4210.0
        - 0.171
      - - 4230.0
        - 0.156
      - - 4250.0
        - 0.107
      - - 4270.0
        - -0.039
      - - 4290.0
        - -0.045
      - - 4310.0
        - 0.458
      - - 4330.0
        - 0.96
      - - 4350.0
        - 0.594
      - - 4370.0
        - 0.586
      - - 4390.0
        - 2.428
      - - 4410.0
        - 1.584
      - - 4430.0
        - 0.699
      - - 4450.0
        - 2.268
      - - 4470.0
        - 3.609
      - - 4490.0
        - 4.068
      - - 4510.0
        - 3.118
      - - 4530.0
        - 0.471
      - - 4550.0
        - 1.145
      - - 4570.0
        - 1.427
      - - 4590.0
        - 5.503
      - - 4610.0
        - 2.667
      - - 4630.0
        - 3.175
      - - 4650.0
        - 5.563
      - - 4670.0
        - 6.699
      - - 4690.0
        - 2.918
      - - 4710.0
        - 4.874
      - - 4730.0
        - 4.608
      - - 4750.0
        - 3.316
      - - 4770.0
        - 1.597
      - - 4790.0
        - 0.386
      - - 4810.0
        - 4.201
      - - 4830.0
        - 3.654
      - - 4850.0
        - 2.762
      - - 4870.0
        - 6.459
      - - 4890.0
        - 6.449
      - - 4910.0
        - 5.654
      - - 4930.0
        - 5.187
      - - 4950.0
        - 6.662
      - - 4970.0
        - 6.393
      - - 4990.0
        - 6.336
      - - 5010.0
        - 5.805
      - - 5030.0
        - 4.745
      - - 5050.0
        - 4.078
      - - 5070.0
        - 5.455
      - - 5090.0
        - 6.525
      - - 5110.0
        - 1.977
      - - 5130.0
        - 5.196
      - - 5150.0
        - 1.891
      - - 5170.0
        - 4.171
      - - 5190.0
        - 4.741
      - - 5210.0
        - 3.877
      - - 5230.0
        - 4.682
      - - 5250.0
        - 4.708
      - - 5270.0
        - 3.729
      - - 5290.0
        - 2.573
      - - 5310.0
        - 4.162
      - - 5330.0
        - 2.978
      - - 5350.0
        - 5.391
      - - 5370.0
        - 2.745
      - - 5390.0
        - 4.914
      - - 5410.0
        - 6.106
      - - 5430.0
        - 4.547
      - - 5450.0
        - 4.339
      - - 5470.0
        - 3.343
      - - 5490.0
        - 4.258
      - - 5510.0
        - 4.414
      - - 5530.0
        - 6.994
      - - 5550.0
        - 1.592
      - - 5570.0
        - 2.25
      - - 5590.0
        - 3.453
      - - 5610.0
        - 2.95
      - - 5630.0
        - 0.75
      - - 5650.0
        - 0.706
      - - 5670.0
        - 0.177
      - - 5690.0
        - 3.183
      - - 5710.0
        - 5.122
      - - 5730.0
        - 6.49
      - - 5750.0
        - 6.633
      - - 5770.0
        - 6.844
      - - 5790.0
        - 6.214
      - - 5810.0
        - 6.983
      - - 5830.0
        - 7.104
      - - 5850.0
        - 7.136
      - - 5870.0
        - 6.705
      - - 5890.0
        - 6.059
      - - 5910.0
        - 6.131
      - - 5930.0
        - 6.086
      - - 5950.0
        - 5.958
      - - 5970.0
        - 6.375
      - - 5990.0
        - 6.606
      - - 6010.0
        - 6.781
      - - 6030.0
        - 6.794
      - - 6050.0
        - 6.644
      - - 6070.0
        - 6.811
      - - 6090.0
        - 5.539
      - - 6110.0
        - 6.38
      - - 6130.0
        - 6.573
      - - 6150.0
        - 6.638
      - - 6170.0
        - 6.852
      - - 6190.0
        - 6.815
      - - 6210.0
        - 6.451
      - - 6230.0
        - 4.741
      - - 6250.0
        - 6.584
      - - 6270.0
        - 6.253
      - - 6290.0
        - 6.601
      - - 6310.0
        - 6.917
      - - 6330.0
        - 6.894
      - - 6350.0
        - 7.061
      - - 6370.0
        - 6.772
      - - 6390.0
        - 6.675
      - - 6410.0
        - 5.916
      - - 6430.0
        - 6.543
      - - 6450.0
        - 6.828
      - - 6470.0
        - 6.602
      - - 6490.0
        - 6.248
      - - 6510.0
        - 5.502
      - - 6530.0
        - 5.184
      - - 6550.0
        - 4.801
      - - 6570.0
        - 5.072
      - - 6590.0
        - 5.265
      - - 6610.0
        - 5.315
      - - 6630.0
        - 5.329
      - - 6650.0
        - 5.47
      - - 6670.0
        - 5.809
      - - 6690.0
        - 5.823
      - - 6710.0
        - 5.851
      - - 6730.0
        - 5.721
      - - 6750.0
        - 5.885
      - - 6770.0
        - 5.505
      - - 6790.0
        - 4.509
      - - 6810.0
        - 5.393
      - - 6830.0
        - 5.963
      - - 6850.0
        - 6.145
      - - 6870.0
        - 6.122
      - - 6890.0
        - 6.249
      - - 6910.0
        - 6.251
      - - 6930.0
        - 6.385
      - - 6950.0
        - 6.517
      - - 6970.0
        - 6.2
      - - 6990.0
        - 6.537
      - - 7010.0
        - 6.553
      - - 7030.0
        - 6.588
      - - 7050.0
        - 6.645
      - - 7070.0
        - 6.357
      - - 7090.0
        - 6.471
      - - 7110.0
        - 6.518
      - - 7130.0
        - 6.491
      - - 7150.0
        - 6.52
      - - 7170.0
        - 6.375
      - - 7190.0
        - 6.034
      - - 7210.0
        - 5.909
      - - 7230.0
        - 1.186
      - - 7250.0
        - 5.704
      - - 7270.0
        - 5.723
      - - 7290.0
        - 5.733
      - - 7310.0
        - 5.807
      - - 7330.0
        - 5.664
      - - 7350.0
        - 5.78
      - - 7370.0
        - 5.836
      - - 7390.0
        - 5.698
      - - 7410.0
        - 5.699
      - - 7430.0
        - 5.761
      - - 7450.0
        - 5.773
      - - 7470.0
        - 5.72
      - - 7490.0
        - 5.726
      - - 7510.0
        - 5.758
      - - 7530.0
        - 5.702
      - - 7550.0
        - 5.694
      - - 7570.0
        - 5.692
      - - 7590.0
        - 5.706
      - - 7610.0
        - 5.668
      - - 7630.0
        - 5.505
      - - 7650.0
        - 5.696
      - - 7670.0
        - 5.718
      - - 7690.0
        - 5.59
      - - 7710.0
        - 5.759
      - - 7730.0
        - 5.684
      - - 7750.0
        - 5.8
      - - 7770.0
        - 5.726
      - - 7790.0
        - 5.517
      - - 7810.0
        - 5.572
      - - 7830.0
        - 5.675
      - - 7850.0
        - 5.672
      - - 7870.0
        - 5.591
      - - 7890.0
        - 5.689
      - - 7910.0
        - 5.737
      - - 7930.0
        - 5.703
      - - 7950.0
        - 5.692
      - - 7970.0
        - 5.609
      - - 7990.0
        - 5.629
      - - 8010.0
        - 5.55
      - - 8030.0
        - 5.599
      - - 8050.0
        - 5.597
      - - 8070.0
        - 5.607
      - - 8090.0
        - 5.592
      - - 8110.0
        - 5.58
      - - 8130.0
        - 5.602
      - - 8150.0
        - 5.622
      - - 8170.0
        - 5.552
      - - 8190.0
        - 5.591
      - - 8210.0
        - 5.555
      - - 8230.0
        - 5.487
      - - 8250.0
        - 5.528
      - - 8270.0
        - 5.564
      - - 8290.0
        - 5.582
      - - 8310.0
        - 5.506
      - - 8330.0
        - 5.546
      - - 8350.0
        - 5.54
      - - 8370.0
        - 5.601
      - - 8390.0
        - 5.542
      - - 8410.0
        - 5.655
      - - 8430.0
        - 5.622
      - - 8450.0
        - 5.703
      - - 8470.0
        - 5.6
      - - 8490.0
        - 5.698
      - - 8510.0
        - 5.742
      - - 8530.0
        - 5.772
      - - 8550.0
        - 5.87
      - - 8570.0
        - 5.843
      - - 8590.0
        - 5.874
      - - 8610.0
        - 5.785
      - - 8630.0
        - 5.926
      - - 8650.0
        - 5.633
      - - 8670.0
        - 5.718
      - - 8690.0
        - 5.667
      - - 8710.0
        - 5.676
      - - 8730.0
        - 5.663
      - - 8750.0
        - 5.704
      - - 8770.0
        - 5.761
      - - 8790.0
        - 5.759
      - - 8810.0
        - 5.611
      - - 8830.0
        - 5.728
      - - 8850.0
        - 5.568
      - - 8870.0
        - 5.488
      - - 8890.0
        - 5.598
      - - 8910.0
        - 5.56
      - - 8930.0
        - 5.459
      - - 8950.0
        - 5.384
      - - 8970.0
        - 5.228
      - - 8990.0
        - 5.132
      - - 9010.0
        - 4.917
      - - 9030.0
        - 4.893
      - - 9050.0
        - 4.895
      - - 9070.0
        - 4.874
      - - 9090.0
        - 4.834
      - - 9110.0
        - 4.734
      - - 9130.0
        - 4.754
      - - 9150.0
        - 4.612
      - - 9170.0
        - 4.661
      - - 9190.0
        - 4.649
      - - 9210.0
        - 4.621
      - - 9230.0
        - 4.586
      - - 9250.0
        - 4.582
      - - 9270.0
        - 4.614
      - - 9290.0
        - 4.527
      - - 9310.0
        - 4.482
      - - 9330.0
        - 4.626
      - - 9350.0
        - 4.505
      - - 9370.0
        - 4.524
      - - 9390.0
        - 4.596
---

## Evidence

An unsupervised outlier search across 12,296 clean DESI DR1 spectra flagged J105405+005105 at the 99.95th percentile of rest frame novelty. Five independent DESI exposures taken across four nights between December 2021 and March 2022 reproduce every absorption feature pixel for pixel.

Three physical signatures identify a distant quasar at redshift 3.69 seen through a dense neutral hydrogen cloud at redshift 3.6636. A cloud this dense near the quasar redshift is called a proximate damped Lyman-alpha absorber.

- **Complete Lyman-limit blackout:** Neutral hydrogen blocks all ultraviolet light shorter than 912 Angstroms in the cloud rest frame. In J105405+005105, observed flux drops to zero below 4,260 Angstroms, with a median of -0.02 against a red continuum of 6.09 in standard flux units. This sharp ultraviolet cutoff leaves the quasar bright in redder bands while erasing its blue g-band light, creating an emerald green point source in Subaru HSC DR3 imaging.
- **Damped Lyman-alpha trough and twelve metal lines:** A broad black hydrogen trough appears at 5,675 Angstroms. Twelve narrow absorption lines from silicon, oxygen, carbon, iron, and aluminum lock onto redshift 3.6636 within 0.4 Angstroms. Neutral oxygen absorption at 6,072.8 Angstroms confirms optically thick neutral gas.
- **Pipeline and catalog omission:** The dense hydrogen cloud erases the quasar's intrinsic Lyman-alpha and nitrogen emission lines. Meanwhile, the carbon C IV emission line is weak at 3.26 Angstroms rest equivalent width. Redrock fitted the flat red continuum as a nearby redshift 0.102 quasar with zero warnings. In the healpix QuasarNET table, C IV scored only 0.038 confidence, leaving every line below DESI's 0.95 catalog threshold. DESI's official QSO catalog therefore retains the wrong redshift of 0.1017 across all three tile entries, and both DESI DR1 damped Lyman-alpha catalogs omit the object.

## Measured

| Feature | Rest Wavelength (A) | Predicted at z = 3.6636 (A) | Observed Minimum (A) | Measured Redshift | Peak Depth (%) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| **Lyman-alpha (DLA)** | 1215.67 | 5669.40 | 5675.20 | 3.6684 | 100 |
| **Si II 1260** | 1260.42 | 5878.10 | 5878.40 | 3.6638 | 89.4 |
| **O I 1302** | 1302.17 | 6072.79 | 6072.80 | 3.6636 | 76.9 |
| **Si II 1304** | 1304.37 | 6083.06 | 6083.20 | 3.6637 | 72.5 |
| **Si IV 1393 / 1402** | 1393.76 / 1402.77 | 6499.92 / 6541.96 | 6499.20 / 6541.60 | 3.6631 / 3.6633 | 94.6 / 89.0 |
| **Si II 1526** | 1526.71 | 7119.95 | 7120.00 | 3.6636 | 78.7 |
| **C IV 1548 / 1550** | 1548.20 / 1550.78 | 7220.20 / 7232.22 | 7220.00 / 7232.00 | 3.6635 / 3.6635 | 97.0 / 99.5 |
| **Fe II 1608** | 1608.45 | 7501.17 | 7500.80 | 3.6634 | 38.0 |
| **Al II 1670** | 1670.79 | 7791.88 | 7792.00 | 3.6637 | 84.0 |
| **Al III 1854 / 1862** | 1854.72 / 1862.79 | 8649.65 / 8687.31 | 8649.60 / 8687.20 | 3.6636 / 3.6635 | 36.2 / 20.2 |

Six year ZTF photometry spans 0.80 magnitudes in the g band and 0.52 magnitudes in the r band, matching active quasar accretion variability. The object has Gaia magnitude G = 19.22, parallax 0.13 mas, and zero detections in FIRST or NVSS radio surveys.

## Inferred

Fitting the damping wings and equivalent width of the 5,675-Angstrom trough yields a neutral hydrogen column density of log N_HI = 20.6 +/- 0.15 cm^-2. The uncertainty reflects continuum placement across the Lyman-alpha forest. Weak C IV emission and broad C III] structure place the systemic quasar redshift at 3.69 +/- 0.03, putting the hydrogen cloud within roughly 1,700 km/s of the host galaxy. We classify J105405+005105 conservatively as a proximate damped Lyman-alpha quasar with weak C IV emission, because the dense absorber removes intrinsic Lyman-alpha and nitrogen emission.

## Confidence

Very high for the absorber redshift of 3.6636, the damped hydrogen column density, and the distant quasar identity. Fourteen locked transitions repeat across five exposures on four separate nights, backed by a complete Lyman-limit blackout, a green Subaru HSC g-dropout image, and six years of optical variability.

## Left out

A second distant quasar from the same search, QBQS J025221.09-052425.4, was already listed in Milliquas v8 and is omitted from this entry.

## Open questions

Near infrared spectroscopy of rest frame optical magnesium or hydrogen Balmer lines can measure the systemic quasar redshift to within 100 km/s. That measurement will test whether the dense neutral cloud is infalling toward or outflowing from the host galaxy. High resolution spectroscopy can also measure elemental abundances and metallicity inside the absorber.

## Reproduce

Run `python3 findings/code/desi-j1054-damped-lyman-alpha-quasar/verify.py` to stream the public DESI DR1 coadd, Redrock, and QuasarNET files for healpix 27056 from NERSC. The script verifies the Lyman-limit cutoff and all fourteen locked absorption lines directly.
