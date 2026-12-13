---
id: hd-133981-naked-eye-heartbeat-binary
name: HD 133981 (HR 5628)
short_description: Naked-eye B8 debris-disk star confirmed as an eccentric 11.42-day pulsating heartbeat binary
claim: 'Candidate pulsating heartbeat binary identification for the naked-eye (V = 6.02, G = 6.02) B8 IV debris-disk star HD 133981 (TIC 403198068, Gaia DR4 5795134814851010304): seven years of TESS photometry (9 sectors, 221 orbits) show a repeating 0.92% peak-to-peak tidal brightening pulse peaking at phase +0.005 on Gaia DR4''s independent 11.423211-day, e = 0.4608 astrometric-spectroscopic orbit (fixed-orbit Kumar tidal model R² = 0.949), accompanied by an independent non-harmonic 2.741-day gravity-mode pulsation.'
claim_type: new discovery
kind: heartbeat-binary
moving: false
discoverer: Jacob West-Roberts (@jwestrob)
discovered_date: '2026-12-12'
viewer: data-plot
images:
  cutout: null
  cutout_label: Live archival sky plate centered on HD 133981 (V = 6.02, B8 IV)
  fov_arcsec: 60
  survey: auto
  blink_surveys:
  - dss2
  - unwise
  scale_label: null
  figure: findings/assets/hd-133981-naked-eye-heartbeat-binary/figure.webp
  figure_caption: 'Left: seven-year TESS SPOC phase-folded light curve on the fixed Gaia DR4 ephemeris comparing 2019–2023 (gray) and 2025–2026 (blue) against the fixed-orbit Kumar (1995) tidal curve (orange, R² = 0.949). Right: 10-harmonic orbital Fourier comb and the independent 2.741-day non-harmonic pulsation.'
coords:
  ra_deg: 228.141348
  dec_deg: -72.77068
  epoch_mjd: null
identifiers:
- HD 133981
- HR 5628
- HIP 74421
- TIC 403198068
- Gaia DR4 5795134814851010304
- Gaia DR3 5795134814851010304
summary_rows:
- label: orbital period
  value: 11.423211 d
  dim: ±0.000098 d (Gaia DR4 AstroSpectroSB1)
- label: eccentricity
  value: e = 0.4608
  dim: DR4 ±0.0028; free TESS Kumar fit e = 0.451
- label: heartbeat pulse
  value: 0.92% ptp
  dim: peaks at DR4 phase +0.005; fixed-orbit R² = 0.949
- label: split-half check
  value: r = 0.9742
  dim: 2019–2023 (0.94%) vs. 2025–2026 (0.93%)
- label: component masses
  value: 3.44 + 2.08 Msun
  dim: Gaia DR4 nss_masses (flux ratio 6.56%)
- label: free pulsation
  value: P = 2.7407 d
  dim: f / f_orb = 4.168; 360 ppm non-harmonic g-mode
viewer_data:
  plot:
    mode: phase
    title: HD 133981 TESS heartbeat folded on Gaia DR4 orbit (P = 11.4232 d)
    x_label: Orbital phase relative to Gaia DR4 periastron
    y_label: Relative TESS flux change (%)
    series:
    - label: 2019–2023 (4 sectors)
      color: '#94a3b8'
      style: points
      points:
      - - -0.495
        - 0.0379
      - - -0.485
        - 0.0411
      - - -0.475
        - 0.0357
      - - -0.465
        - 0.0331
      - - -0.455
        - 0.034
      - - -0.445
        - 0.03
      - - -0.435
        - 0.0384
      - - -0.425
        - 0.0533
      - - -0.415
        - 0.062
      - - -0.405
        - 0.061
      - - -0.395
        - 0.0541
      - - -0.385
        - 0.0419
      - - -0.375
        - 0.0323
      - - -0.365
        - 0.0274
      - - -0.355
        - 0.0178
      - - -0.345
        - 0.0132
      - - -0.335
        - 0.0144
      - - -0.325
        - 0.0116
      - - -0.315
        - 0.0064
      - - -0.305
        - 0.0013
      - - -0.295
        - -0.0019
      - - -0.285
        - -0.0175
      - - -0.275
        - -0.0153
      - - -0.265
        - -0.0133
      - - -0.255
        - -0.0009
      - - -0.245
        - 0.0066
      - - -0.235
        - 0.0098
      - - -0.225
        - 0.0025
      - - -0.215
        - 0.0005
      - - -0.205
        - -0.011
      - - -0.195
        - -0.0191
      - - -0.185
        - -0.0246
      - - -0.175
        - -0.0288
      - - -0.165
        - -0.0289
      - - -0.155
        - -0.0259
      - - -0.145
        - -0.0367
      - - -0.135
        - -0.0552
      - - -0.125
        - -0.0821
      - - -0.115
        - -0.111
      - - -0.105
        - -0.1387
      - - -0.095
        - -0.1506
      - - -0.085
        - -0.1539
      - - -0.075
        - -0.1426
      - - -0.065
        - -0.1037
      - - -0.055
        - -0.0429
      - - -0.045
        - 0.0714
      - - -0.035
        - 0.2323
      - - -0.025
        - 0.4261
      - - -0.015
        - 0.6181
      - - -0.005
        - 0.7537
      - - 0.005
        - 0.7833
      - - 0.015
        - 0.7062
      - - 0.025
        - 0.5558
      - - 0.035
        - 0.3727
      - - 0.045
        - 0.1951
      - - 0.055
        - 0.0717
      - - 0.065
        - -0.019
      - - 0.075
        - -0.0762
      - - 0.085
        - -0.1054
      - - 0.095
        - -0.1211
      - - 0.105
        - -0.1302
      - - 0.115
        - -0.1315
      - - 0.125
        - -0.1267
      - - 0.135
        - -0.1263
      - - 0.145
        - -0.1207
      - - 0.155
        - -0.1093
      - - 0.165
        - -0.0964
      - - 0.175
        - -0.0785
      - - 0.185
        - -0.0685
      - - 0.195
        - -0.0609
      - - 0.205
        - -0.0524
      - - 0.215
        - -0.0451
      - - 0.225
        - -0.0372
      - - 0.235
        - -0.0286
      - - 0.245
        - -0.0272
      - - 0.255
        - -0.024
      - - 0.265
        - -0.0165
      - - 0.275
        - -0.0115
      - - 0.285
        - -0.0051
      - - 0.295
        - 0.0065
      - - 0.305
        - 0.019
      - - 0.315
        - 0.0258
      - - 0.325
        - 0.03
      - - 0.335
        - 0.039
      - - 0.345
        - 0.0435
      - - 0.355
        - 0.0377
      - - 0.365
        - 0.0339
      - - 0.375
        - 0.0319
      - - 0.385
        - 0.0339
      - - 0.395
        - 0.038
      - - 0.405
        - 0.0388
      - - 0.415
        - 0.0405
      - - 0.425
        - 0.0414
      - - 0.435
        - 0.0361
      - - 0.445
        - 0.0254
      - - 0.455
        - 0.014
      - - 0.465
        - 0.0055
      - - 0.475
        - 0.0109
      - - 0.485
        - 0.022
      - - 0.495
        - 0.0307
    - label: 2025–2026 (5 sectors)
      color: '#2876be'
      style: points
      points:
      - - -0.495
        - 0.011
      - - -0.485
        - 0.0203
      - - -0.475
        - 0.0126
      - - -0.465
        - 0.0094
      - - -0.455
        - 0.0164
      - - -0.445
        - 0.0284
      - - -0.435
        - 0.0422
      - - -0.425
        - 0.0588
      - - -0.415
        - 0.0671
      - - -0.405
        - 0.0636
      - - -0.395
        - 0.0607
      - - -0.385
        - 0.0521
      - - -0.375
        - 0.0434
      - - -0.365
        - 0.0418
      - - -0.355
        - 0.0464
      - - -0.345
        - 0.05
      - - -0.335
        - 0.0452
      - - -0.325
        - 0.0394
      - - -0.315
        - 0.0227
      - - -0.305
        - 0.0091
      - - -0.295
        - -0.0104
      - - -0.285
        - -0.0179
      - - -0.275
        - -0.0252
      - - -0.265
        - -0.0214
      - - -0.255
        - -0.0167
      - - -0.245
        - -0.0098
      - - -0.235
        - -0.0023
      - - -0.225
        - -0.0122
      - - -0.215
        - -0.0184
      - - -0.205
        - -0.0275
      - - -0.195
        - -0.039
      - - -0.185
        - -0.0335
      - - -0.175
        - -0.0273
      - - -0.165
        - -0.0265
      - - -0.155
        - -0.028
      - - -0.145
        - -0.0421
      - - -0.135
        - -0.0799
      - - -0.125
        - -0.1019
      - - -0.115
        - -0.1404
      - - -0.105
        - -0.2001
      - - -0.095
        - -0.2242
      - - -0.085
        - -0.227
      - - -0.075
        - -0.222
      - - -0.065
        - -0.1994
      - - -0.055
        - -0.1472
      - - -0.045
        - -0.0547
      - - -0.035
        - 0.093
      - - -0.025
        - 0.272
      - - -0.015
        - 0.4545
      - - -0.005
        - 0.6236
      - - 0.005
        - 0.7007
      - - 0.015
        - 0.6833
      - - 0.025
        - 0.5646
      - - 0.035
        - 0.3812
      - - 0.045
        - 0.2229
      - - 0.055
        - 0.0795
      - - 0.065
        - -0.0077
      - - 0.075
        - -0.0738
      - - 0.085
        - -0.0962
      - - 0.095
        - -0.1113
      - - 0.105
        - -0.1264
      - - 0.115
        - -0.1322
      - - 0.125
        - -0.1322
      - - 0.135
        - -0.118
      - - 0.145
        - -0.1198
      - - 0.155
        - -0.1272
      - - 0.165
        - -0.1275
      - - 0.175
        - -0.1092
      - - 0.185
        - -0.0727
      - - 0.195
        - -0.0508
      - - 0.205
        - -0.0351
      - - 0.215
        - -0.0238
      - - 0.225
        - -0.024
      - - 0.235
        - -0.021
      - - 0.245
        - -0.0153
      - - 0.255
        - -0.0132
      - - 0.265
        - -0.0079
      - - 0.275
        - 0.0055
      - - 0.285
        - 0.0242
      - - 0.295
        - 0.0357
      - - 0.305
        - 0.0362
      - - 0.315
        - 0.0369
      - - 0.325
        - 0.0383
      - - 0.335
        - 0.0365
      - - 0.345
        - 0.0401
      - - 0.355
        - 0.0426
      - - 0.365
        - 0.0517
      - - 0.375
        - 0.0498
      - - 0.385
        - 0.0491
      - - 0.395
        - 0.0477
      - - 0.405
        - 0.0486
      - - 0.415
        - 0.0421
      - - 0.425
        - 0.0367
      - - 0.435
        - 0.0177
      - - 0.445
        - 0.0054
      - - 0.455
        - 0.0009
      - - 0.465
        - -0.0022
      - - 0.475
        - -0.0115
      - - 0.485
        - -0.0186
      - - 0.495
        - 0.0007
    - label: Fixed-Gaia DR4 Kumar tidal model
      color: '#db693b'
      style: line
      points:
      - - -0.495
        - 0.0408
      - - -0.485
        - 0.0409
      - - -0.475
        - 0.041
      - - -0.465
        - 0.041
      - - -0.455
        - 0.0411
      - - -0.445
        - 0.0411
      - - -0.435
        - 0.0411
      - - -0.425
        - 0.041
      - - -0.415
        - 0.0409
      - - -0.405
        - 0.0408
      - - -0.395
        - 0.0406
      - - -0.385
        - 0.0404
      - - -0.375
        - 0.0401
      - - -0.365
        - 0.0397
      - - -0.355
        - 0.0393
      - - -0.345
        - 0.0387
      - - -0.335
        - 0.038
      - - -0.325
        - 0.0372
      - - -0.315
        - 0.0361
      - - -0.305
        - 0.0349
      - - -0.295
        - 0.0335
      - - -0.285
        - 0.0317
      - - -0.275
        - 0.0296
      - - -0.265
        - 0.0271
      - - -0.255
        - 0.0242
      - - -0.245
        - 0.0206
      - - -0.235
        - 0.0164
      - - -0.225
        - 0.0115
      - - -0.215
        - 0.0055
      - - -0.205
        - -0.0015
      - - -0.195
        - -0.0099
      - - -0.185
        - -0.0197
      - - -0.175
        - -0.0314
      - - -0.165
        - -0.045
      - - -0.155
        - -0.0609
      - - -0.145
        - -0.0792
      - - -0.135
        - -0.0999
      - - -0.125
        - -0.1227
      - - -0.115
        - -0.1468
      - - -0.105
        - -0.1704
      - - -0.095
        - -0.1907
      - - -0.085
        - -0.2024
      - - -0.075
        - -0.1979
      - - -0.065
        - -0.1668
      - - -0.055
        - -0.0973
      - - -0.045
        - 0.0202
      - - -0.035
        - 0.1859
      - - -0.025
        - 0.3816
      - - -0.015
        - 0.5668
      - - -0.005
        - 0.6891
      - - 0.005
        - 0.7078
      - - 0.015
        - 0.618
      - - 0.025
        - 0.4531
      - - 0.035
        - 0.2636
      - - 0.045
        - 0.0927
      - - 0.055
        - -0.0369
      - - 0.065
        - -0.1209
      - - 0.075
        - -0.1661
      - - 0.085
        - -0.1828
      - - 0.095
        - -0.181
      - - 0.105
        - -0.1682
      - - 0.115
        - -0.15
      - - 0.125
        - -0.1297
      - - 0.135
        - -0.1095
      - - 0.145
        - -0.0904
      - - 0.155
        - -0.0731
      - - 0.165
        - -0.0576
      - - 0.175
        - -0.044
      - - 0.185
        - -0.0322
      - - 0.195
        - -0.022
      - - 0.205
        - -0.0132
      - - 0.215
        - -0.0056
      - - 0.225
        - 0.0008
      - - 0.235
        - 0.0064
      - - 0.245
        - 0.0112
      - - 0.255
        - 0.0153
      - - 0.265
        - 0.0188
      - - 0.275
        - 0.0218
      - - 0.285
        - 0.0244
      - - 0.295
        - 0.0267
      - - 0.305
        - 0.0286
      - - 0.315
        - 0.0303
      - - 0.325
        - 0.0317
      - - 0.335
        - 0.033
      - - 0.345
        - 0.0341
      - - 0.355
        - 0.035
      - - 0.365
        - 0.0358
      - - 0.375
        - 0.0365
      - - 0.385
        - 0.0372
      - - 0.395
        - 0.0377
      - - 0.405
        - 0.0382
      - - 0.415
        - 0.0386
      - - 0.425
        - 0.039
      - - 0.435
        - 0.0394
      - - 0.445
        - 0.0396
      - - 0.455
        - 0.0399
      - - 0.465
        - 0.0401
      - - 0.475
        - 0.0403
      - - 0.485
        - 0.0405
      - - 0.495
        - 0.0407
reproduce:
  command: python3 findings/code/hd-133981-naked-eye-heartbeat-binary/analyze.py
  files:
  - path: findings/code/hd-133981-naked-eye-heartbeat-binary/analyze.py
    label: End-to-end Gaia DR4 + 9-sector TESS analysis, Kumar fit, harmonics, and controls
  - path: findings/code/hd-133981-naked-eye-heartbeat-binary/results.json
    label: Machine-readable summary of all measured values and control outcomes
  - path: findings/code/hd-133981-naked-eye-heartbeat-binary/phase_curve.csv
    label: 100-bin phase-folded TESS curves (full, early, late, SAP, fixed-Gaia model)
  - path: findings/code/hd-133981-naked-eye-heartbeat-binary/harmonics.csv
    label: Orbital Fourier harmonic amplitudes (N = 1–12)
  repo: null
  data_inputs: Public NASA MAST TESS SPOC 2-minute light curves (Sectors 12, 39, 65, 66, 93, 99, 100, 101, 102) and ESA Gaia DR4 TAP (gaia_source, nss_two_body_orbit, nss_masses).
credit:
  observed_by: NASA TESS (SPOC); ESA Gaia (DPAC)
  measured_by: Jacob West-Roberts (@jwestrob), with Antigravity (Google DeepMind) as analysis agent
  found_by: Gaia DPAC published the DR4 orbital solution; Jacob West-Roberts identified the heartbeat brightening pulse, fixed-orbit tidal match, and independent g-mode pulsation in TESS photometry
data:
  survey: TESS; Gaia
  release: TESS SPOC (Sectors 12–102); Gaia DR4
  usage_rules: Public NASA MAST and ESA Gaia archive products; no proprietary data used.
known_check:
  date: '2026-12-12'
  sources:
  - SIMBAD TAP (exact Gaia DR4 coords; classified only as `*`, 28 refs, no SB*/EB*/V* class)
  - AAVSO VSX, GCVS, Gaia DR3 EBs, Gaia DR4 vari_eclipsing_binary & vari_classifier_result (0 hits)
  - 'TESS EB and heartbeat catalogs: Prsa+2022, IJspeert+2021, IJspeert+2024, Kolaczek-Szymanski+2021, Li+2024, Solanki+2025 (0 hits)'
  - 'Fetherolf+2023 TESS periodic variables (J/ApJS/268/4): lists only Sector 12 harmonic aliases P1 = 2.840 d and P2 = 3.794 d (4th and 3rd harmonics of 11.423 d), not the 11.423 d heartbeat orbit'
  - ASAS-SN, Rowan+2022, ZTF (Dec -72.8 deg outside ZTF northern sky), ATLAS, Tokovinin MSC, Kostov+2022/2024, ExoFOP TOI/CTOI, Zenodo API, and Skydex index + code tables (0 hits)
  result: Host star HD 133981 (a known B8 IV debris-disk star) has a Gaia DR4 AstroSpectroSB1 orbit and a Sector 12 harmonic-alias entry in Fetherolf+2023, but no prior report as a heartbeat binary or pulsating heartbeat system was found in the checked catalogs on 2026-12-12.
reported_to: not yet
---

## Evidence
- **Zero-free-parameter phase prediction from Gaia DR4:** Folding all 146,307 public TESS SPOC 2-minute cadences (9 sectors spanning 6.91 yr, 220.9 orbits) strictly on Gaia DR4's independent `AstroSpectroSB1` ephemeris (`P = 11.423211 ± 0.000098 d`, `T_p = 936.56453 BTJD`, `e = 0.4608 ± 0.0028`, `ω = 357.71°`, `i = 130.5° ± 10.6°`) places the TESS brightening peak at orbital phase `+0.005` (within ~1.4 hours of periastron).
- **Fixed-orbit equilibrium tide fit:** Evaluating the Kumar, Ao & Quataert (1995) tidal distortion shape at Gaia DR4's fixed `(e, i, ω)` with only a single linear amplitude scale and zero point reproduces the 100-bin folded TESS light curve with `R² = 0.9485` (`RMS = 0.0375%`). Allowing the eccentricity to vary freely on TESS photometry alone yields `e = 0.4511` (`R² = 0.9882`), matching Gaia DR4's spectroscopic eccentricity (`0.4608`).
- **Split-half & raw-aperture replication:** Splitting the 7-year baseline into 2019–2023 (Sectors 12, 39, 65, 66) and 2025–2026 (Sectors 93, 99, 100, 101, 102) gives consistent pulse amplitudes (`0.937%` vs. `0.928%`) with a bin-to-bin Pearson correlation of `r = 0.9742`. Uncorrected `SAP_FLUX` reproduces the same signal (`0.955%` peak-to-peak).
- **Scrambled-period null control:** Folding the same 7-year light curve on 200 non-harmonic control periods between 5 and 25 days produces a median peak-to-peak amplitude of `0.1021%` and maximum `0.6938%`; `0/200` exceed the `0.9239%` real pulse.
- **Blend / neighbor light-budget veto:** Across all `74` Gaia DR4 sources within 60 arcseconds of HD 133981 (brightest `G = 14.10` at `42.1"`), the summed neighbor light is only `0.1559%` of HD 133981 (`median CROWDSAP = 0.9970`), ruling out any cataloged neighbor as the source of the `0.92%` modulation.

![Seven-year TESS heartbeat pulse on Gaia DR4 orbit and Fourier harmonic spectrum](assets/hd-133981-naked-eye-heartbeat-binary/figure.webp)

## Measured
- **Position & brightness (Gaia DR4):** `RA = 228.141348°`, `Dec = -72.770680°`, `G = 6.021`, `BP − RP = 0.035`, parallax `3.6502 ± 0.0188 mas`.
- **Gaia DR4 `AstroSpectroSB1` orbit:** `P = 11.423211 ± 0.000098 d`, `T_p = 936.56453 ± 0.00957 BTJD`, `e = 0.4608 ± 0.0028`, `ω = 357.71°`, `i = 130.46° ± 10.63°`, `K_1 = 53.91 ± 8.55 km/s`.
- **TESS heartbeat light curve (`Sectors 12, 39, 65, 66, 93, 99, 100, 101, 102`, `BTJD 1628.46–4151.42`):** Peak brightening `+0.710%` above apastron baseline at Gaia DR4 phase `+0.005`, trough `-0.213%`, total peak-to-peak `0.924%` (`PDCSAP`) and `0.955%` (`SAP`).
- **Residual non-harmonic pulsation:** Subtracting a 12-harmonic orbital Fourier series leaves a coherent oscillation at `P = 2.74067 d` (`f = 0.36487 d⁻¹`, `f / f_orb = 4.1680`) with amplitude `359.7 ppm` overall (`256.0 ppm` in 2019–2023, `460.4 ppm` in 2025–2026).

## Inferred
- **Distance:** `274.0 pc` from inverting the Gaia DR4 parallax (`3.6502 mas`, assuming negligible systematic zero-point offset at `G = 6.02`).
- **Component masses:** Gaia DR4 `nss_masses` derives `m_1 = 3.441` (`[3.365, 3.518] Msun`) and `m_2 = 2.078` (`[1.405, 3.272] Msun`) with optical `G`-band flux ratio `0.0656` (`6.56%`), consistent with an evolved B8 IV primary orbited by a ~2 Msun early-A companion.
- **Physical mechanism:** The sharp brightening peak centered at periastron, flanked by shallow troughs and matched by the Kumar (1995) equilibrium-tide geometry at Gaia DR4's fixed `(e, i, ω)`, indicates tidal distortion (heartbeat variability) in an eccentric intermediate-mass binary with a known infrared-excess debris disk. The persistent non-harmonic `2.741-day` oscillation is consistent with a slowly pulsating B-star (SPB) gravity mode.

## Confidence
- **Computed:** Split-half replication (`r = 0.9742`), fixed-orbit Kumar tidal fit (`R² = 0.9485`), 200-period null control (`0/200` exceed), and Gaia neighbor light budget (`0.1559%` total neighbor flux).
- **Judgment call:** Classification of the residual `2.741-day` signal as an SPB g-mode rather than rotational spot modulation rests on the B8 IV spectral type and amplitude evolution (`256 → 460 ppm`), and remains a candidate classification pending spectroscopic line-profile follow-up.

## Left out
- TESS cadences with `QUALITY != 0` or non-positive flux were excluded; fast 20-second cadence products were not combined with the standard 120-second SPOC time series so every sector receives uniform cadence sampling.
- Full multi-frequency asteroseismic pre-whitening beyond the 12 orbital harmonics and dominant `2.741-day` residual mode was not performed.

## Open questions
- High-resolution multi-epoch optical spectroscopy across periastron (`V = 6.02`, easily accessible to small telescopes) would measure `K_2` directly if the ~6.6% A-type secondary lines can be disentangled, yielding model-independent dynamical masses and testing whether any higher-frequency tidally excited oscillations are present.
- Modeling the stability of the reported infrared-excess debris disk around this `11.42-day`, `e = 0.461` eccentric binary would constrain whether the dust resides in a circumbinary belt.

## Reproduce
Run `python3 findings/code/hd-133981-naked-eye-heartbeat-binary/analyze.py` from the repository root (`numpy`, `scipy`, `pandas`, `astropy`, `requests`, `matplotlib`, `Pillow`). It downloads all 9 public TESS SPOC light curves from MAST and the Gaia DR4 orbit/mass/neighbor tables from ESA TAP, rebuilding `results.json`, `phase_curve.csv`, `harmonics.csv`, and `findings/assets/hd-133981-naked-eye-heartbeat-binary/figure.webp`.

## Corrections
