---
id: desi-thirteen-strong-lens-candidates
name: Thirteen strong lens candidates in DESI DR1
batch_count: 13
short_description: Thirteen massive passive galaxies with repeating background emission lines confirmed in individual DESI exposures.
claim: Thirteen previously unreported spectroscopic strong gravitational lens candidates appear in DESI DR1 behind massive passive elliptical galaxies. Each system exhibits two to four narrow background emission lines at a higher redshift that repeat across individual spectrograph exposures and pass a local sky residual test.
claim_type: new discovery
kind: strong-lens-candidate
moving: false
known_host: true
discoverer: Jacob West-Roberts (@jwestrob)
discovered_date: '2026-12-13'
credit:
  observed_by: DESI Collaboration (DESI Data Release 1, iron)
  discovered_by: Jacob West-Roberts (@jwestrob)
  measured_by: "Jacob West-Roberts (@jwestrob), with AI agents (Antigravity / Gemini, Claude, Codex)"
data:
  survey: DESI DR1 (iron)
  release: DESI DR1 public healpix coadd and individual-exposure cframe spectra, Legacy Survey DR10, Subaru HSC DR3
  usage_rules: Public archive data (NERSC DESI DR1, Legacy Survey, HSC DR3)
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 12
  survey: legacy
  blink_surveys:
  - legacy
  - dss2
  - unwise
  figure: findings/assets/desi-thirteen-strong-lens-candidates/figure.webp
  figure_caption: Four showcase Tier-1 strong gravitational lens candidates from the thirteen-object DESI DR1 sample (J2316+0643, J1213-0017 in Subaru HSC DR3, J0954+3824 with a blue arc along its predicted Einstein ring, and J1028-0846). Left panels show optical cutouts with the 1.5 arcsecond DESI fiber (white dotted) and predicted Einstein radius (cyan dashed). Right panels overlay individual exposure spectra in color against the black coadd.
coords:
  ra_deg: 349.154581
  dec_deg: 6.726177
  epoch_mjd: null
identifiers:
- DESI 39627576636871738
- J102852-084612
- DESI 39627953373450421
- J231637+064334
- DESI 39633562860783983
- J102453+823756
- DESI 39627781763498251
- J121302-001755
- DESI 39632950945382719
- J123558+333143
- DESI 39633560419697307
- J105042+820345
- DESI 39628516286795226
- J081652+314332
- DESI 39633048345510927
- J095410+382414
- DESI 39627456549750379
- J041319-134500
- DESI 39628511333321662
- J091322+313344
- DESI 39628226363921942
- J073947+183533
- DESI 39627600338881211
- J093317-074538
- DESI 39628440931929811
- J232330+280501
summary_rows:
- label: Sample size
  value: 13 Tier-1 candidates
  dim: 2-4 locked optical lines per galaxy
- label: Flagship J2316+0643
  value: z = 0.168 -> 0.764
  dim: 4/4 lines in 3/3 exposures over 2 nights
- label: HSC J1213-0017
  value: z = 0.288 -> 0.674
  dim: Isolated HSC DR3 elliptical · 7/7 exposures
- label: Arc J0954+3824
  value: z = 0.408 -> 0.587
  dim: Blue arc on 0.6" predicted ring · 7/7 exposures
- label: Blind controls
  value: SLACS J1618 + GAMA 583469
  dim: Both archival lenses recovered blindly
- label: Prior catalogs
  value: 0 hits in 14 archives
  dim: Absent from DESI SL VAC, 12 VizieR catalogs, MAST
known_check:
  date: '2026-12-13'
  sources:
  - DESI DR1 Strong Lensing VAC (v1, 2,176 objects)
  - 12 VizieR strong-lens catalogs (SLACS, BELLS, BELLS GALLERY, S4TM, GAMA Holwerda+ 2015, Knabel+ 2020, SuGOHI I-VIII, Huang+ 2021, Stein+ 2022, Storfer+ 2024)
  - MAST CAOM TAP (HST, JWST, Euclid)
  - SIMBAD
  - Skydex
  result: Zero matches for all thirteen candidates across the DESI Strong Lensing VAC, twelve VizieR lens catalogs, MAST space-telescope archives, and Skydex. Only J121302-001755 appears in SIMBAD as an ordinary SDSS galaxy, with zero entries in GAMA or SuGOHI lens lists.
reproduce:
  command: python3 findings/code/desi-thirteen-strong-lens-candidates/verify.py
  files:
  - path: findings/code/desi-thirteen-strong-lens-candidates/verify.py
    label: Public NERSC DESI DR1 coadd verification script for showcase lens candidates
  - path: findings/code/desi-thirteen-strong-lens-candidates/catalog.csv
    label: Complete 13-object Tier-1 candidate catalog with redshifts, velocity dispersions, and exposure counts
  data_inputs: Public DESI DR1 (iron) coadd and cframe spectra via NERSC HTTPS (data.desi.lbl.gov/public/dr1/), Legacy Survey DR10, and Subaru HSC DR3.
reported_to: not yet
viewer_data:
  plot:
    mode: spectrum
    title: 'J231637+064334 (z = 0.168 -> 0.764): Background H-beta and [O III] lines'
    x_label: Observed wavelength (Angstrom)
    y_label: Flux (1e-17 erg/s/cm^2/A)
    series:
    - label: DESI DR1 coadd spectrum (3 exposures)
      color: '#00838F'
      style: line
      points:
      - - 8540.0
        - 5.979
      - - 8541.6
        - 6.343
      - - 8543.2
        - 6.683
      - - 8544.8
        - 6.473
      - - 8546.4
        - 6.525
      - - 8548.0
        - 6.772
      - - 8549.6
        - 6.88
      - - 8551.2
        - 6.702
      - - 8552.8
        - 6.132
      - - 8554.4
        - 6.32
      - - 8556.0
        - 6.897
      - - 8557.6
        - 6.022
      - - 8559.2
        - 6.777
      - - 8560.8
        - 6.139
      - - 8562.4
        - 6.365
      - - 8564.0
        - 6.767
      - - 8565.6
        - 6.196
      - - 8567.2
        - 6.581
      - - 8568.8
        - 6.478
      - - 8570.4
        - 7.084
      - - 8572.0
        - 7.295
      - - 8573.6
        - 6.882
      - - 8575.2
        - 6.768
      - - 8576.8
        - 7.478
      - - 8578.4
        - 8.724
      - - 8580.0
        - 6.927
      - - 8581.6
        - 7.122
      - - 8583.2
        - 6.583
      - - 8584.8
        - 6.212
      - - 8586.4
        - 6.481
      - - 8588.0
        - 6.833
      - - 8589.6
        - 7.106
      - - 8591.2
        - 6.799
      - - 8592.8
        - 6.237
      - - 8594.4
        - 5.954
      - - 8596.0
        - 6.232
      - - 8597.6
        - 6.729
      - - 8599.2
        - 5.816
      - - 8600.8
        - 7.119
      - - 8602.4
        - 6.637
      - - 8604.0
        - 6.03
      - - 8605.6
        - 7.23
      - - 8607.2
        - 6.599
      - - 8608.8
        - 6.104
      - - 8610.4
        - 7.083
      - - 8612.0
        - 6.132
      - - 8613.6
        - 6.91
      - - 8615.2
        - 7.068
      - - 8616.8
        - 6.958
      - - 8618.4
        - 6.411
      - - 8620.0
        - 6.251
      - - 8621.6
        - 5.961
      - - 8623.2
        - 6.197
      - - 8624.8
        - 6.55
      - - 8626.4
        - 6.129
      - - 8628.0
        - 6.766
      - - 8629.6
        - 6.507
      - - 8631.2
        - 6.964
      - - 8632.8
        - 6.71
      - - 8634.4
        - 6.976
      - - 8636.0
        - 7.361
      - - 8637.6
        - 7.28
      - - 8639.2
        - 7.006
      - - 8640.8
        - 7.323
      - - 8642.4
        - 6.042
      - - 8644.0
        - 6.562
      - - 8645.6
        - 6.518
      - - 8647.2
        - 7.946
      - - 8648.8
        - 6.96
      - - 8650.4
        - 7.429
      - - 8652.0
        - 6.096
      - - 8653.6
        - 7.104
      - - 8655.2
        - 5.724
      - - 8656.8
        - 5.967
      - - 8658.4
        - 6.338
      - - 8660.0
        - 6.993
      - - 8661.6
        - 5.904
      - - 8663.2
        - 5.924
      - - 8664.8
        - 7.147
      - - 8666.4
        - 6.666
      - - 8668.0
        - 6.281
      - - 8669.6
        - 5.946
      - - 8671.2
        - 5.882
      - - 8672.8
        - 7.596
      - - 8674.4
        - 6.372
      - - 8676.0
        - 7.081
      - - 8677.6
        - 7.297
      - - 8679.2
        - 7.22
      - - 8680.8
        - 7.485
      - - 8682.4
        - 7.235
      - - 8684.0
        - 6.624
      - - 8685.6
        - 6.236
      - - 8687.2
        - 6.868
      - - 8688.8
        - 7.358
      - - 8690.4
        - 6.687
      - - 8692.0
        - 6.268
      - - 8693.6
        - 6.642
      - - 8695.2
        - 6.941
      - - 8696.8
        - 7.305
      - - 8698.4
        - 7.087
      - - 8700.0
        - 6.621
      - - 8701.6
        - 6.79
      - - 8703.2
        - 6.338
      - - 8704.8
        - 6.816
      - - 8706.4
        - 7.579
      - - 8708.0
        - 6.596
      - - 8709.6
        - 7.185
      - - 8711.2
        - 6.274
      - - 8712.8
        - 7.121
      - - 8714.4
        - 7.13
      - - 8716.0
        - 7.606
      - - 8717.6
        - 7.055
      - - 8719.2
        - 6.534
      - - 8720.8
        - 7.292
      - - 8722.4
        - 7.633
      - - 8724.0
        - 7.268
      - - 8725.6
        - 7.04
      - - 8727.2
        - 6.882
      - - 8728.8
        - 6.391
      - - 8730.4
        - 7.088
      - - 8732.0
        - 6.895
      - - 8733.6
        - 6.618
      - - 8735.2
        - 6.794
      - - 8736.8
        - 6.923
      - - 8738.4
        - 6.906
      - - 8740.0
        - 6.501
      - - 8741.6
        - 6.597
      - - 8743.2
        - 6.648
      - - 8744.8
        - 6.86
      - - 8746.4
        - 7.166
      - - 8748.0
        - 7.406
      - - 8749.6
        - 9.485
      - - 8751.2
        - 7.984
      - - 8752.8
        - 6.712
      - - 8754.4
        - 6.256
      - - 8756.0
        - 6.877
      - - 8757.6
        - 7.018
      - - 8759.2
        - 7.227
      - - 8760.8
        - 6.436
      - - 8762.4
        - 7.333
      - - 8764.0
        - 5.217
      - - 8765.6
        - 6.773
      - - 8767.2
        - 6.876
      - - 8768.8
        - 8.38
      - - 8770.4
        - 6.1
      - - 8772.0
        - 6.725
      - - 8773.6
        - 6.163
      - - 8775.2
        - 6.602
      - - 8776.8
        - 7.766
      - - 8778.4
        - 7.18
      - - 8780.0
        - 5.221
      - - 8781.6
        - 6.783
      - - 8783.2
        - 6.264
      - - 8784.8
        - 6.684
      - - 8786.4
        - 7.104
      - - 8788.0
        - 7.23
      - - 8789.6
        - 7.013
      - - 8791.2
        - 6.471
      - - 8792.8
        - 6.385
      - - 8794.4
        - 7.515
      - - 8796.0
        - 6.846
      - - 8797.6
        - 6.933
      - - 8799.2
        - 7.038
      - - 8800.8
        - 7.129
      - - 8802.4
        - 6.244
      - - 8804.0
        - 6.426
      - - 8805.6
        - 6.772
      - - 8807.2
        - 6.878
      - - 8808.8
        - 7.19
      - - 8810.4
        - 7.008
      - - 8812.0
        - 7.271
      - - 8813.6
        - 7.263
      - - 8815.2
        - 6.538
      - - 8816.8
        - 7.354
      - - 8818.4
        - 6.907
      - - 8820.0
        - 7.233
      - - 8821.6
        - 8.006
      - - 8823.2
        - 6.556
      - - 8824.8
        - 7.073
      - - 8826.4
        - 7.381
      - - 8828.0
        - 6.081
      - - 8829.6
        - 8.226
      - - 8831.2
        - 6.923
      - - 8832.8
        - 8.195
      - - 8834.4
        - 15.486
      - - 8836.0
        - 11.759
      - - 8837.6
        - 8.72
      - - 8839.2
        - 8.569
      - - 8840.8
        - 6.968
      - - 8842.4
        - 6.45
      - - 8844.0
        - 7.159
      - - 8845.6
        - 6.928
      - - 8847.2
        - 6.623
      - - 8848.8
        - 6.861
      - - 8850.4
        - 6.836
      - - 8852.0
        - 7.504
      - - 8853.6
        - 6.313
      - - 8855.2
        - 6.779
      - - 8856.8
        - 6.68
      - - 8858.4
        - 6.644
      - - 8860.0
        - 7.186
      - - 8861.6
        - 6.804
      - - 8863.2
        - 6.238
      - - 8864.8
        - 6.454
      - - 8866.4
        - 7.322
      - - 8868.0
        - 6.013
      - - 8869.6
        - 4.898
      - - 8871.2
        - 6.651
      - - 8872.8
        - 6.677
      - - 8874.4
        - 6.602
      - - 8876.0
        - 6.152
      - - 8877.6
        - 6.371
      - - 8879.2
        - 6.492
      - - 8880.8
        - 6.543
      - - 8882.4
        - 6.177
      - - 8884.0
        - 6.655
      - - 8885.6
        - 6.099
      - - 8887.2
        - 4.656
      - - 8888.8
        - 6.772
---

## Evidence

We searched 4,626 clean massive elliptical galaxies with multiple DESI DR1 exposures for hidden background galaxies. For each galaxy, we subtracted a rest frame stellar continuum template and scanned the residuals for locked emission lines. The same blind search recovered two known archival lenses: the Hubble lens SDSS J1618+4353 and the GAMA candidate GAMA 583469.

Thirteen previously unreported systems passed every spectroscopic, exposure, and imaging check. Each candidate shows two to four narrow oxygen and hydrogen lines from a background galaxy inside the 1.5 arcsecond DESI fiber. Every line repeats across separate exposures, ruling out cosmic rays. Each detection also passes a median sky stack built from neighboring fibers on the same spectrograph petal, ruling out atmospheric night sky lines.

- **J231637+064334:** Four background emission lines at redshift 0.7640 appear behind a passive elliptical galaxy at redshift 0.1678. Every line repeats in all three exposures across two nights, reaching 17.9 standard deviations on oxygen [O III] 5008.
- **J121302-001755:** Deep Subaru HSC DR3 imaging reveals an isolated elliptical galaxy at redshift 0.2876. Three background emission lines at redshift 0.6736 repeat cleanly across all seven DESI exposures.
- **J095410+382414:** Legacy Survey DR10 imaging displays a distinct blue arc along the predicted 0.6 arcsecond Einstein ring northeast of the elliptical host. Background oxygen emission repeats across all seven exposures.
- **J041319-134500 and J102852-084612:** J041319-134500 pairs a large predicted 1.3 arcsecond Einstein radius with three lines confirmed in both exposures. J102852-084612 locks four optical emission lines, including H-alpha at 20 standard deviations.

## Measured

| J2000 Name | DESI TARGETID | `z_fg -> z_bg` | `VDISP` (km/s) | Predicted `theta_E` (") | Exposures | Confirmed Background Lines |
| :--- | :--- | :--- | ---: | ---: | ---: | :--- |
| **J102852-084612** | `39627576636871738` | `0.1503 -> 0.2764` | 226 | 0.6 | 2 | H beta (2/2, max 3.5s); [O III] 4960 (2/2, max 4.7s); [O III] 5008 (2/2, max 11.2s); H alpha (2/2, max 20.0s) |
| **J231637+064334** | `39627953373450421` | `0.1678 -> 0.7640` | 197 | 0.8 | 3 | [O II] 3729 (3/3, max 3.6s); H beta (3/3, max 6.0s); [O III] 4960 (3/3, max 8.4s); [O III] 5008 (3/3, max 17.9s) |
| **J102453+823756** | `39633562860783983` | `0.2611 -> 0.3804` | 199 | 0.3 | 17 | H alpha (17/17, max 11.2s); [N II] 6585 (5/17, max 4.2s) |
| **J121302-001755** | `39627781763498251` | `0.2875 -> 0.6736` | 236 | 0.8 | 7 | [O II] 3729 (4/7, max 4.4s); H beta (4/7, max 3.2s); [O III] 5008 (7/7, max 10.4s) |
| **J123558+333143** | `39632950945382719` | `0.2873 -> 0.3569` | 308 | 0.5 | 2 | H beta (2/2, max 5.0s); H alpha (2/2, max 14.6s); [N II] 6585 (2/2, max 4.2s) |
| **J105042+820345** | `39633560419697307` | `0.2961 -> 0.3936` | 306 | 0.6 | 17 | [O III] 5008 (6/17, max 5.3s); H alpha (14/17, max 6.5s) |
| **J081652+314332** | `39628516286795226` | `0.2017 -> 0.3245` | 221 | 0.5 | 12 | H alpha (11/12, max 6.9s); [N II] 6585 (11/12, max 5.9s) |
| **J095410+382414** | `39633048345510927` | `0.4084 -> 0.5866` | 273 | 0.6 | 7 | [O II] 3729 (4/7, max 4.1s); [O III] 5008 (7/7, max 7.9s) |
| **J041319-134500** | `39627456549750379` | `0.2324 -> 0.7868` | 264 | 1.3 | 2 | [O II] 3729 (2/2, max 8.5s); H beta (2/2, max 5.1s); [O III] 5008 (2/2, max 8.5s) |
| **J091322+313344** | `39628511333321662` | `0.4018 -> 0.5569` | 288 | 0.6 | 10 | H beta (4/10, max 4.1s); [O III] 5008 (8/10, max 7.1s) |
| **J073947+183533** | `39628226363921942` | `0.4991 -> 0.8319` | 263 | 0.7 | 19 | [O II] 3729 (7/19, max 3.8s); H beta (3/19, max 3.7s); [O III] 5008 (5/19, max 3.9s) |
| **J093317-074538** | `39627600338881211` | `0.3035 -> 0.6559` | 230 | 0.8 | 2 | [O II] 3729 (2/2, max 5.6s); H beta (2/2, max 11.4s) |
| **J232330+280501** | `39628440931929811` | `0.3960 -> 0.8504` | 254 | 0.9 | 2 | H beta (2/2, max 9.3s); [O III] 5008 (2/2, max 7.6s) |

All thirteen foreground galaxies are passive ellipticals with strong 4000-Angstrom spectral breaks between 1.71 and 2.52 and stellar velocity dispersions from 197 to 308 km/s. Full coordinates, healpix indices, and catalog checks are listed in `findings/code/desi-thirteen-strong-lens-candidates/catalog.csv`.

## Inferred

Assuming a singular isothermal sphere mass profile under flat Lambda-CDM cosmology, the measured velocity dispersions and redshifts predict Einstein radii from 0.3 to 1.3 arcseconds. An Einstein radius sets the angular scale where foreground gravity splits a background galaxy into multiple magnified images. These alignments are strong candidates for multiple image gravitational lensing, because the 1.5 arcsecond DESI fiber encloses both galaxies inside or near that radius.

## Confidence

High that all thirteen systems are genuine two redshift superpositions of a massive elliptical galaxy and a background emission galaxy. Prior Hubble Space Telescope follow-up of similar spectroscopic searches such as SLACS confirmed roughly 60 to 70 percent as multiple image lenses. The remaining fraction consists of singly imaged or seeing blended background alignments.

## Left out

Three lower confidence Tier-2 candidates from the same search were held out of this batch. J132336+470509 relies on a single resolved oxygen doublet at redshift 1.449. J093253-012216 has a companion 3 arcseconds west, and J185454+702616 has a close neighbor that may leak unlensed emission into the fiber. One single line detection with an unphysical doublet flux ratio, J103324-083620, was dropped. Four initial compound lens candidates were also rejected as two cosmic rays, one atmospheric sky residual, and one foreground stellar iron bump.

## Open questions

Space based imaging from Hubble, Euclid, or JWST, or ground based adaptive optics, is required to resolve multiple lensed images and counterimages. Resolved imaging will confirm strong lensing definitively and yield exact enclosed foreground galaxy masses.

## Reproduce

Run `python3 findings/code/desi-thirteen-strong-lens-candidates/verify.py` to stream the public DESI DR1 coadd spectra for the four showcase systems from NERSC. The script measures background emission line signal to noise directly from the raw pixels.
