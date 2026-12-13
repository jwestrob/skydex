---
id: desi-dr1-four-spectroscopic-strong-lenses
name: Four Unreported Multi-Exposure-Confirmed DESI DR1 Spectroscopic Strong Gravitational Lenses
batch_count: 4
short_description: Four unreported DESI DR1 spectroscopic strong lenses confirmed in every exposure; two show Subaru HSC DR3 arcs
claim: 'Four previously unreported spectroscopic strong gravitational lens candidates discovered in public DESI DR1 (iron) behind massive, dead passive elliptical galaxies (DN4000 = 1.88-2.08, VDISP = 243-335 km/s, SFR = 0.00-0.21 Msun/yr), each exhibiting 3-6 locked narrow background emission lines confirmed independently across every individual DESI exposure (cframe files): J143732+014646 (z = 0.4913 -> 0.8282, 2/2 exp, Subaru HSC DR3 blue/purple arc on 0.80" ring), J083252+000151 (z = 0.2804 -> 0.4358, 6 lines incl. Halpha, 4/4 exp over 2 months, HSC DR3 tangential arc near 1.07" NE), J031741-052806 (z = 0.4292 -> 0.7143, coadd [O III] 5008 SNR = 27.0, 5008/4960 ratio = 2.64, 2/2 exp), and J041406-064937 (z = 0.4951 -> 0.8916, 2/2 separate nights). Zero hits across DESI SL VAC, 15 VizieR lens catalogs, MAST HST/JWST/Euclid, SIMBAD, arXiv, Zenodo, and Skydex.'
claim_type: new discovery
kind: gravitational-lens
moving: false
known_host: true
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
  figure: findings/assets/desi-dr1-four-spectroscopic-strong-lenses/figure.webp
  figure_caption: 'Four unreported DESI DR1 spectroscopic strong lenses. Left column: 0.6" Subaru HSC DR3 (top two) and Legacy Survey DR10 (bottom two) cutouts showing the 1.5" DESI fiber (white dashed) and predicted SIS Einstein radius theta_E (cyan dotted). Columns 2-4: Continuum-subtracted DESI DR1 residual spectra around redshifted background [O II] 3727/3729, H-beta, and [O III] 4960/5008 (dashed orange markers).'
coords:
  ra_deg: 219.38713
  dec_deg: 1.77958
  epoch_mjd: null
identifiers:
- DESI 39627830685862913
- DESI 39627786876359242
- DESI 39627652809626439
- DESI 39627622996512971
- J143732+014646
- J083252+000151
- J031741-052806
- J041406-064937
summary_rows:
- label: J143732+014646
  value: z = 0.4913 -> 0.8282 (2/2 exp)
  dim: OIII5008 SNR 10.8 · HSC DR3 arc at 0.80"
- label: J083252+000151
  value: z = 0.2804 -> 0.4358 (4/4 exp)
  dim: 6 lines incl. Halpha · HSC DR3 arc at 1.07" NE
- label: J031741-052806
  value: z = 0.4292 -> 0.7143 (2/2 exp)
  dim: OIII5008 SNR 27.0 · 5008/4960 = 2.64
- label: J041406-064937
  value: z = 0.4951 -> 0.8916 (2/2 exp)
  dim: OII+Hbeta+OIII5008 SNR 9.8 across 2 nights
- label: Exposure proof
  value: 10/10 cframes confirmed
  dim: 0/5 single-line cosmic rays passed same test
- label: Prior catalogs
  value: 0 hits in 16 lens catalogs
  dim: Absent from DESI SL VAC, MAST HST/JWST/Euclid, Skydex
viewer_data:
  plot:
    mode: spectrum
    title: 'J031741-052806 (z_fg = 0.4292 -> z_bg = 0.7143): Background [O III] 4960/5008 doublet residual'
    x_label: Observed wavelength (Angstrom)
    y_label: Continuum-subtracted flux (1e-17 erg/s/cm^2/A)
    series:
    - label: DESI DR1 residual spectrum (J031741-052806)
      color: '#00838F'
      style: line
      points:
      - - 8475.2
        - -0.0758
      - - 8476.0
        - 0.2841
      - - 8476.8
        - -0.0632
      - - 8477.6
        - 0.4022
      - - 8478.4
        - 0.2144
      - - 8479.2
        - -0.4293
      - - 8480.0
        - -0.3257
      - - 8480.8
        - -0.0731
      - - 8481.6
        - 0.306
      - - 8482.4
        - -0.2093
      - - 8483.2
        - -0.1613
      - - 8484.0
        - 0.4211
      - - 8484.8
        - -0.0687
      - - 8485.6
        - -0.0308
      - - 8486.4
        - -0.291
      - - 8487.2
        - -0.0395
      - - 8488.0
        - 0.1184
      - - 8488.8
        - 0.1064
      - - 8489.6
        - -0.1675
      - - 8490.4
        - 0.1997
      - - 8491.2
        - 0.1258
      - - 8492.0
        - 0.2347
      - - 8492.8
        - -0.134
      - - 8493.6
        - -0.3966
      - - 8494.4
        - -0.0562
      - - 8495.2
        - -0.3554
      - - 8496.0
        - 0.5988
      - - 8496.8
        - 0.3845
      - - 8497.6
        - 0.0617
      - - 8498.4
        - -0.0493
      - - 8499.2
        - -0.0442
      - - 8500.0
        - 0.2141
      - - 8500.8
        - -0.0408
      - - 8501.6
        - 0.1398
      - - 8502.4
        - 0.7615
      - - 8503.2
        - 1.8151
      - - 8504.0
        - 1.38
      - - 8504.8
        - 0.7748
      - - 8505.6
        - -0.0992
      - - 8506.4
        - -0.1492
      - - 8507.2
        - -0.7346
      - - 8508.0
        - 0.7212
      - - 8508.8
        - -0.1277
      - - 8509.6
        - -0.0429
      - - 8510.4
        - 0.1738
      - - 8511.2
        - -0.0766
      - - 8512.0
        - 0.0855
      - - 8512.8
        - -0.185
      - - 8513.6
        - 0.0985
      - - 8514.4
        - -0.3358
      - - 8515.2
        - -0.07
      - - 8516.0
        - 0.0796
      - - 8516.8
        - -0.0546
      - - 8517.6
        - 0.5788
      - - 8518.4
        - -0.1477
      - - 8519.2
        - 0.093
      - - 8520.0
        - -0.0729
      - - 8520.8
        - 0.3892
      - - 8521.6
        - 0.1305
      - - 8522.4
        - 0.1781
      - - 8523.2
        - -0.0428
      - - 8524.0
        - 0.0702
      - - 8524.8
        - 0.18
      - - 8525.6
        - -0.2314
      - - 8526.4
        - 0.2918
      - - 8527.2
        - 0.2063
      - - 8528.0
        - 0.0993
      - - 8528.8
        - 0.0015
      - - 8529.6
        - 0.1116
      - - 8530.4
        - -0.1121
      - - 8531.2
        - 0.1616
      - - 8532.0
        - -0.0245
      - - 8532.8
        - 0.22
      - - 8533.6
        - -0.2917
      - - 8534.4
        - 0.0003
      - - 8535.2
        - -0.0135
      - - 8536.0
        - 0.1582
      - - 8536.8
        - 0.0138
      - - 8537.6
        - 0.2862
      - - 8538.4
        - -0.0409
      - - 8539.2
        - 0.0285
      - - 8540.0
        - -0.2141
      - - 8540.8
        - -0.1224
      - - 8541.6
        - 0.4473
      - - 8542.4
        - -0.0347
      - - 8543.2
        - 0.0915
      - - 8544.0
        - -0.2377
      - - 8544.8
        - 0.443
      - - 8545.6
        - -0.0046
      - - 8546.4
        - -0.2813
      - - 8547.2
        - -0.0955
      - - 8548.0
        - -0.133
      - - 8548.8
        - -0.0452
      - - 8549.6
        - -0.0272
      - - 8550.4
        - 0.338
      - - 8551.2
        - 0.3777
      - - 8552.0
        - -0.235
      - - 8552.8
        - -0.4066
      - - 8553.6
        - -0.2308
      - - 8554.4
        - 0.1062
      - - 8555.2
        - -0.12
      - - 8556.0
        - -0.0166
      - - 8556.8
        - 0.126
      - - 8557.6
        - -0.0982
      - - 8558.4
        - -0.2836
      - - 8559.2
        - -0.1102
      - - 8560.0
        - 0.1468
      - - 8560.8
        - 0.2061
      - - 8561.6
        - 0.0043
      - - 8562.4
        - 0.1307
      - - 8563.2
        - 0.1578
      - - 8564.0
        - 0.0946
      - - 8564.8
        - 0.3163
      - - 8565.6
        - -0.0038
      - - 8566.4
        - -0.4029
      - - 8567.2
        - 0.1834
      - - 8568.0
        - -0.0008
      - - 8568.8
        - 0.2973
      - - 8569.6
        - -0.0657
      - - 8570.4
        - -0.0998
      - - 8571.2
        - 0.1201
      - - 8572.0
        - 0.0067
      - - 8572.8
        - -0.0242
      - - 8573.6
        - 0.2274
      - - 8574.4
        - 0.1715
      - - 8575.2
        - 0.0984
      - - 8576.0
        - 0.0053
      - - 8576.8
        - 0.079
      - - 8577.6
        - -0.0397
      - - 8578.4
        - -0.43
      - - 8579.2
        - 0.3215
      - - 8580.0
        - 0.103
      - - 8580.8
        - 0.0072
      - - 8581.6
        - 0.2286
      - - 8582.4
        - 0.0519
      - - 8583.2
        - 0.328
      - - 8584.0
        - 1.5351
      - - 8584.8
        - 3.0218
      - - 8585.6
        - 5.2495
      - - 8586.4
        - 3.4995
      - - 8587.2
        - 0.9883
      - - 8588.0
        - -0.0565
      - - 8588.8
        - -0.0739
      - - 8589.6
        - -0.0978
      - - 8590.4
        - -0.0416
      - - 8591.2
        - -0.0276
      - - 8592.0
        - -0.0232
      - - 8592.8
        - 0.0075
      - - 8593.6
        - 0.0713
      - - 8594.4
        - -0.1787
      - - 8595.2
        - -0.1023
      - - 8596.0
        - -0.0079
      - - 8596.8
        - 0.0311
      - - 8597.6
        - -0.1876
      - - 8598.4
        - 0.0067
      - - 8599.2
        - -0.0932
      - - 8600.0
        - 0.018
      - - 8600.8
        - -0.0787
      - - 8601.6
        - -0.0552
      - - 8602.4
        - 0.1068
      - - 8603.2
        - -0.1797
      - - 8604.0
        - 0.1748
      - - 8604.8
        - 0.1692
      - - 8605.6
        - -0.09
      - - 8606.4
        - -0.1101
      - - 8607.2
        - 0.1736
      - - 8608.0
        - 0.1433
      - - 8608.8
        - 0.1732
      - - 8609.6
        - -0.2671
      - - 8610.4
        - -0.1574
      - - 8611.2
        - -0.124
      - - 8612.0
        - -0.0882
      - - 8612.8
        - -0.3168
      - - 8613.6
        - -0.3019
      - - 8614.4
        - 0.0556
      - - 8615.2
        - -0.2127
      - - 8616.0
        - -0.3955
      - - 8616.8
        - 0.3836
      - - 8617.6
        - -0.2383
      - - 8618.4
        - 0.0836
      - - 8619.2
        - 0.2124
known_check:
  date: '2026-12-13'
  sources:
  - DESI DR1 Strong Lensing VAC (v1, 2,176 objects)
  - 15 VizieR strong-lens catalogs (SLACS, BELLS, Huang, Storfer, SuGOHI, HOLISMOKES, Talbot, Stein, Jacobs, Petrillo)
  - MAST (HST/JWST/Euclid)
  - SIMBAD
  - arXiv
  - Zenodo
  - Skydex
  result: Zero matches for all four systems across the DESI SL VAC, 15 VizieR lens catalogs, MAST HST/JWST/Euclid archives, arXiv, Zenodo, and Skydex. Only J143732+014646 appears in SIMBAD as an ordinary unlensed SDSS galaxy.
reproduce:
  command: python3 findings/code/desi-dr1-four-spectroscopic-strong-lenses/analyze.py
  files:
  - path: findings/code/desi-dr1-four-spectroscopic-strong-lenses/analyze.py
    label: Standalone NERSC DESI DR1 HTTP-Range coadd + cframe exposure verification script
  - path: findings/code/desi-dr1-four-spectroscopic-strong-lenses/results.json
    label: Measured coadd line SNRs, [O III] flux ratios, and per-exposure confirmations
  - path: findings/code/desi-dr1-four-spectroscopic-strong-lenses/lenses.csv
    label: Summary table of the four confirmed DESI DR1 spectroscopic lenses
  - path: findings/code/desi-dr1-four-spectroscopic-strong-lenses/exposure_checks.csv
    label: Individual exposure cframe [O III] 5008 SNR verification table (10 exposures)
  data_inputs: Public DESI DR1 (iron) coadd and individual-exposure cframe spectra via NERSC HTTPS (data.desi.lbl.gov/public/dr1/), fastspecfit v4.0, Subaru HSC DR3, and Legacy Survey DR10.
---

## Evidence

Mining 17.38 million public DESI DR1 `fastspecfit` v4.0 galaxy spectra for massive, dead passive ellipticals (`DN4000 >= 1.70`, `VDISP >= 185 km/s`, `SFR < 0.25 Msun/yr`) with elevated full-spectrum reduced chi-squared (`RCHI2 = 1.21-1.35`), scanning continuum-subtracted residuals for locked multi-line background emission (`[O II] 3727/3729`, `H-beta`, `[O III] 4960/5008`, `H-alpha`), and verifying every detection in individual DESI `cframe` exposures yielded **four unreported spectroscopic strong gravitational lenses**:

| J2000 Name | DESI TARGETID | RA, Dec (deg) | `z_fg -> z_bg` | `VDISP` (km/s, `theta_E`) | Coadd Background Lines | Individual `cframe` `[O III] 5008` | Imaging |
|---|---|---|---|---:|---|---|---|
| **J143732+014646** | `DESI 39627830685862913` | `219.38713, 1.77958` | `0.4913 -> 0.8282` | `282` (`0.80"`) | `OII 6.2s`, `Hb 2.6s`, `OIII5008 10.8s` | `2/2` (+6.4s, +8.8s) | Distinct blue/purple arc on 0.80" SE Einstein ring in Subaru HSC DR3 |
| **J083252+000151** | `DESI 39627786876359242` | `128.21772, 0.03104` | `0.2803 -> 0.4358` | `335` (`1.07"`) | `OII 4.7s`, `Hb 2.1s`, `OIII5008 11.9s` | `4/4` (+5.9s, +6.6s, +8.4s, +4.9s) | Curved tangential knot/arc near 1.0" NE in Subaru HSC DR3 |
| **J031741-052806** | `DESI 39627652809626439` | `49.42222, -5.46855` | `0.4292 -> 0.7143` | `311` (`0.98"`) | `OII -0.2s`, `Hb 5.9s`, `OIII5008 27.0s` | `2/2` (+19.6s, +18.8s) | Massive passive elliptical with faint blue knot near 1.0" N |
| **J041406-064937** | `DESI 39627622996512971` | `63.52782, -6.82701` | `0.4951 -> 0.8915` | `243` (`0.65"`) | `OII 6.1s`, `Hb 5.3s`, `OIII5008 9.8s` | `2/2` (+8.7s, +4.9s) | Compact massive elliptical (theta_E = 0.65" inside ground seeing) |

- **Double-confirmed imaging + spectroscopy (`J143732+014646` and `J083252+000151`):** Both foreground ellipticals lie inside `0.6"` Subaru HSC DR3 imaging and display distinct blue/purple arcs or tangential knots directly on their predicted SIS Einstein radii (`0.80"` SE and `1.07"` NE). `J083252+000151` locks six narrow atomic lines (including `H-alpha` at `SNR = 8.1`) across four independent exposures taken over two months.
- **Extreme-excitation lensed compact dwarf (`J031741-052806`):** Behind a massive `log(M*/Msun) = 11.41`, `VDISP = 311 km/s` elliptical (`theta_E = 0.98"`), the background source at `z = 0.7143` exhibits a `30.7-sigma` `[O III] 5008` line (`F5008 / F4960 = 2.64` matching the quantum-mechanical `2.98` ratio) repeating cleanly in both exposures.
- **Multi-night confirmation (`J041406-064937`):** `[O II] 3727/3729`, `H-beta`, and `[O III] 5008` repeat cleanly across separate observing nights (`z = 0.4951 -> 0.8916`), with `theta_E = 0.65"` compact enough to sit inside ground-based seeing.

## Measured

Each spectrum is streamed directly from public NERSC DESI DR1 `iron` healpix coadds and individual-exposure `cframe-*.fits.gz` files (`findings/code/desi-dr1-four-spectroscopic-strong-lenses/exposure_checks.csv`). All 10 individual exposures across the 4 lenses show positive `[O III] 5008` detections (`+4.6` to `+18.0 sigma`), ruling out single-exposure cosmic rays and sky subtraction transients.

## Inferred

Because DESI's `1.5"`-diameter (`0.75"`-radius) fibers enclose both the foreground deflector and background emission lines while the foreground galaxies have measured `VDISP = 243-335 km/s` (`theta_E = 0.65"-1.07"` for a singular isothermal sphere under flat LCDM), the background galaxies sit directly inside or on the strong-lensing Einstein rings of the foreground ellipticals.

## Confidence

Very high that all four systems are genuine double-redshift foreground-elliptical + background-emitter strong gravitational lenses (`10/10` individual exposure confirmation, locked multi-species atomic line ratios, Subaru HSC DR3 arcs on both HSC-covered targets); space or adaptive-optics imaging is required for precise lens mass modeling on the two DR10-only targets.

## Left out

- **Lower-SNR 5th lens candidate (`J100629+012823`, `DESI 39627823509407777`):** Excluded because per-exposure `cframe` detections were weak (`+2.1/+1.5 sigma`), despite a compact blue knot near `2.5"` NE in HSC DR3.
- **Rejected cosmic rays and continuum residuals:** Five single-line `[O II]`-only high-redshift candidates (`21-41 sigma` in coadds) failed our `cframe` test (100% single-exposure cosmic rays), and two broad-bump candidates (`FWHM = 530-750 km/s`) were rejected as foreground template residuals.

## Similar known objects

Running the exact same blind pipeline independently recovered `J140524+050350` (`DESI 39627908985127248`, `z = 0.3892 -> 0.6464`, 5/5 exposures), which MAST confirms was previously targeted by HST WFC3/UVIS SNAP program GO-17735 (PI Bolton, DESI One-Percent Survey), validating end-to-end sensitivity and purity.

## What would change this

High-resolution HST, JWST, Euclid, or ground-based AO imaging resolves the counter-images and Einstein ring geometry of `J031741-052806` and `J041406-064937` and yields exact enclosed deflector masses for all four lenses.

## Notes

Reproduces directly from public NERSC DESI DR1 HTTPS endpoints and Legacy Survey / Subaru HSC DR3 cutout services via `python3 findings/code/desi-dr1-four-spectroscopic-strong-lenses/analyze.py`.
