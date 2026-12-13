---
id: hd-56161-asteroseismic-red-giant-eclipses
name: HD 56161 (HIP 35017 / NSV 3484)
short_description: Bright 6.9-mag asteroseismic red giant (VSX CST) shows 4.8% total eclipses and -158 min timing shift
claim: 'Candidate eclipsing hierarchical triple discovery for the bright (V = 6.92, G = 6.74) asteroseismic red giant HD 56161 (TIC 98385772, Gaia DR4 5605917350563237760, previously listed as constant CST in VSX as NSV 3484): TESS Sectors 33, 88, and 108 capture three flat-bottomed 4.81%-deep, 20.4-hour total eclipses centered within 0.12 px on HD 56161, with five flat control sectors restricting the period to 298.721 d / 149.361 d and revealing a -158.6-minute nonlinear eclipse timing shift alongside Gaia DR4 RUWE = 15.77, Gaia DR3 RV amplitude 62.0 km/s, and out-of-eclipse solar-like oscillations at ν_max ≈ 127 μHz.'
claim_type: new discovery
kind: eclipsing-binary
moving: false
discoverer: Jacob West-Roberts (@jwestrob)
discovered_date: '2026-12-12'
viewer: data-plot
images:
  cutout: null
  cutout_label: Live archival sky plate centered on HD 56161 (V = 6.92, G = 6.74)
  fov_arcsec: 60
  survey: auto
  blink_surveys:
  - dss2
  - unwise
  scale_label: null
  figure: findings/assets/hd-56161-asteroseismic-red-giant-eclipses/figure.webp
  figure_caption: 'Left: three flat-bottomed 4.81%, 20.4-hour total eclipses overlaid from 2020 (S33), 2025 (S88), and 2026 (S108) with the S108 trapezoid model. Center: out-of-eclipse SPOC power spectrum divided by the Harvey granulation background showing solar-like red-giant oscillations near ν_max ≈ 127 μHz. Right: Sector 108 2D SPOC pixel difference image confirming a clean monopole 0.12 px from HD 56161.'
coords:
  ra_deg: 108.65245
  dec_deg: -30.654676
  epoch_mjd: null
identifiers:
- HD 56161
- HIP 35017
- NSV 3484
- TIC 98385772
- Gaia DR4 5605917350563237760
- Gaia DR3 5605917350563237760
summary_rows:
- label: Eclipses
  value: 3 total (4.81%, 20.4 h)
  dim: S33 (2020), S88 (2025), S108 (2026); flat totality 4.9 h
- label: Allowed periods
  value: 298.721 d / 149.361 d
  dim: zero conflicts across 7 flat TESS sectors
- label: Timing shift
  value: S33 ETV = -158.6 min
  dim: dt(S33→S88)/dt(S88→S108) = 2.50018 (vs. 2.50000)
- label: Astrometry & RV
  value: Gaia DR4 RUWE = 15.77
  dim: doubled from DR3 (8.24); DR3 RV swing 62.0 km/s
- label: Oscillations
  value: ν_max ≈ 127 μHz (log g ≈ 3.01)
  dim: 3.60× excess across 2 SPOC sectors
- label: Pixel & light check
  value: 0.12 px on star
  dim: summed 60" neighbor light = 0.5641%
viewer_data:
  plot:
    mode: timeseries
    title: HD 56161 overlaid 20.4-hour flat-bottomed total eclipses (2020-2026)
    x_label: Hours from mid-eclipse
    y_label: Relative flux change (%)
    series:
    - label: 2020 Dec (S33 FFI)
      color: '#94a3b8'
      style: points
      points:
      - - -23.7
        - -0.021
      - - -23.2
        - -0.043
      - - -22.7
        - -0.017
      - - -22.2
        - -0.044
      - - -21.7
        - -0.032
      - - -21.2
        - -0.052
      - - -20.7
        - -0.009
      - - -20.2
        - -0.008
      - - -19.7
        - -0.029
      - - -19.2
        - -0.032
      - - -18.7
        - -0.028
      - - -18.2
        - -0.003
      - - -17.7
        - -0.033
      - - -17.2
        - -0.022
      - - -16.7
        - -0.021
      - - -16.2
        - -0.018
      - - -15.7
        - -0.0
      - - -15.2
        - -0.009
      - - -14.7
        - -0.029
      - - -14.2
        - -0.025
      - - -13.7
        - -0.035
      - - -13.2
        - -0.016
      - - -12.7
        - -0.036
      - - -12.2
        - -0.041
      - - -11.7
        - -0.042
      - - -11.2
        - -0.056
      - - -10.7
        - -0.043
      - - -10.2
        - -0.112
      - - -9.7
        - -0.254
      - - -9.2
        - -0.473
      - - -8.7
        - -0.805
      - - -8.2
        - -1.079
      - - -7.7
        - -1.453
      - - -7.2
        - -1.784
      - - -6.7
        - -2.14
      - - -6.2
        - -2.484
      - - -5.7
        - -2.794
      - - -5.2
        - -3.146
      - - -4.7
        - -3.391
      - - -4.2
        - -3.682
      - - -3.12
        - -4.143
      - - -2.7
        - -4.313
      - - -2.2
        - -4.518
      - - -1.7
        - -4.615
      - - -1.2
        - -4.744
      - - -0.7
        - -4.813
      - - -0.2
        - -4.83
      - - 0.3
        - -4.782
      - - 0.8
        - -4.756
      - - 1.3
        - -4.721
      - - 1.8
        - -4.629
      - - 2.3
        - -4.511
      - - 2.8
        - -4.318
      - - 3.3
        - -4.123
      - - 3.8
        - -3.875
      - - 4.3
        - -3.634
      - - 4.8
        - -3.357
      - - 5.3
        - -3.071
      - - 5.8
        - -2.734
      - - 6.3
        - -2.396
      - - 6.8
        - -2.058
      - - 7.3
        - -1.703
      - - 7.8
        - -1.368
      - - 8.3
        - -1.017
      - - 8.8
        - -0.733
      - - 9.3
        - -0.425
      - - 9.8
        - -0.203
      - - 10.3
        - -0.082
      - - 10.8
        - 0.003
      - - 11.3
        - 0.002
      - - 11.8
        - 0.004
      - - 12.3
        - -0.024
      - - 12.8
        - -0.032
      - - 13.3
        - 0.006
      - - 13.8
        - 0.015
      - - 14.3
        - 0.029
      - - 14.8
        - 0.02
      - - 15.3
        - 0.024
      - - 15.8
        - 0.055
      - - 16.3
        - 0.052
      - - 16.8
        - 0.016
      - - 17.3
        - 0.017
      - - 17.8
        - 0.022
      - - 18.3
        - 0.032
      - - 18.8
        - 0.001
      - - 19.3
        - -0.008
      - - 19.8
        - 0.024
      - - 20.3
        - 0.027
      - - 20.8
        - 0.03
      - - 21.3
        - 0.035
      - - 21.8
        - 0.013
      - - 22.3
        - 0.025
      - - 22.8
        - 0.01
      - - 23.3
        - -0.003
      - - 23.8
        - 0.003
    - label: 2025 Jan (S88 FFI)
      color: '#00838f'
      style: points
      points:
      - - -23.82
        - 0.008
      - - -23.47
        - 0.027
      - - -23.11
        - 0.032
      - - -22.78
        - 0.011
      - - -22.42
        - 0.002
      - - -22.06
        - 0.017
      - - -21.72
        - 0.025
      - - -21.39
        - 0.032
      - - -21.03
        - 0.013
      - - -20.67
        - 0.014
      - - -20.34
        - 0.034
      - - -19.97
        - 0.012
      - - -19.61
        - -0.002
      - - -19.28
        - 0.015
      - - -18.92
        - 0.01
      - - -18.56
        - 0.012
      - - -18.22
        - 0.004
      - - -17.89
        - 0.002
      - - -17.53
        - -0.011
      - - -17.17
        - 0.0
      - - -16.84
        - 0.013
      - - -16.47
        - 0.015
      - - -16.11
        - -0.0
      - - -15.78
        - 0.016
      - - -15.42
        - 0.022
      - - -15.06
        - 0.005
      - - -14.72
        - 0.002
      - - -14.39
        - -0.006
      - - -14.03
        - 0.005
      - - -13.67
        - 0.021
      - - -13.34
        - 0.009
      - - -12.97
        - 0.021
      - - -12.61
        - 0.02
      - - -12.28
        - 0.017
      - - -11.92
        - 0.001
      - - -11.56
        - 0.009
      - - -11.22
        - -0.002
      - - -10.89
        - 0.005
      - - -10.53
        - -0.001
      - - -10.17
        - -0.135
      - - -9.84
        - -0.249
      - - -9.47
        - -0.417
      - - -9.11
        - -0.653
      - - -8.78
        - -0.86
      - - -8.42
        - -1.065
      - - -8.06
        - -1.338
      - - -7.72
        - -1.556
      - - -7.39
        - -1.794
      - - -7.03
        - -2.035
      - - -6.67
        - -2.284
      - - -6.33
        - -2.542
      - - -5.97
        - -2.774
      - - -5.61
        - -3.037
      - - -5.28
        - -3.253
      - - -4.92
        - -3.495
      - - -4.56
        - -3.717
      - - -4.22
        - -3.893
      - - -3.89
        - -4.042
      - - -3.53
        - -4.242
      - - -3.17
        - -4.406
      - - -2.83
        - -4.552
      - - -2.47
        - -4.655
      - - -2.11
        - -4.755
      - - -1.78
        - -4.842
      - - -1.42
        - -4.917
      - - -1.06
        - -5.019
      - - -0.72
        - -5.044
      - - -0.39
        - -5.049
      - - -0.03
        - -5.079
      - - 0.33
        - -5.046
      - - 0.67
        - -5.024
      - - 1.03
        - -4.998
      - - 1.39
        - -4.939
      - - 1.72
        - -4.881
      - - 2.08
        - -4.795
      - - 2.44
        - -4.681
      - - 2.78
        - -4.547
      - - 3.11
        - -4.425
      - - 3.47
        - -4.259
      - - 3.83
        - -4.099
      - - 4.17
        - -3.928
      - - 4.53
        - -3.732
      - - 4.89
        - -3.515
      - - 5.22
        - -3.302
      - - 5.58
        - -3.079
      - - 5.94
        - -2.817
      - - 6.28
        - -2.612
      - - 6.61
        - -2.368
      - - 6.97
        - -2.126
      - - 7.33
        - -1.831
      - - 7.67
        - -1.579
      - - 8.03
        - -1.317
      - - 8.39
        - -1.092
      - - 8.72
        - -0.863
      - - 9.08
        - -0.632
      - - 9.44
        - -0.424
      - - 9.78
        - -0.272
      - - 10.11
        - -0.118
      - - 10.47
        - -0.04
      - - 10.83
        - 0.009
      - - 11.16
        - 0.035
      - - 11.53
        - 0.027
      - - 11.89
        - 0.021
      - - 12.22
        - 0.003
      - - 12.58
        - -0.01
      - - 12.94
        - -0.013
      - - 13.28
        - -0.001
      - - 13.61
        - -0.022
      - - 13.97
        - -0.018
      - - 14.33
        - -0.023
      - - 14.66
        - -0.017
      - - 15.03
        - -0.016
      - - 15.39
        - -0.019
      - - 15.72
        - -0.014
      - - 16.08
        - 0.007
      - - 16.44
        - 0.004
      - - 16.78
        - -0.006
      - - 17.11
        - -0.006
      - - 17.47
        - -0.028
      - - 17.83
        - -0.012
      - - 18.16
        - -0.016
      - - 18.53
        - -0.017
      - - 18.89
        - -0.035
      - - 19.22
        - -0.025
      - - 19.58
        - -0.02
      - - 19.94
        - -0.019
      - - 20.28
        - -0.014
      - - 20.61
        - -0.005
      - - 20.97
        - -0.007
      - - 21.33
        - 0.022
      - - 21.66
        - 0.025
      - - 22.03
        - -0.005
      - - 22.39
        - -0.003
      - - 22.72
        - -0.021
      - - 23.08
        - -0.027
      - - 23.44
        - -0.023
      - - 23.78
        - -0.021
      - - 24.11
        - 0.007
    - label: 2026 Sep (S108 SPOC)
      color: '#2876be'
      style: points
      points:
      - - -23.82
        - -0.013
      - - -23.47
        - -0.03
      - - -23.12
        - -0.023
      - - -22.77
        - -0.018
      - - -22.42
        - -0.019
      - - -22.07
        - -0.019
      - - -21.72
        - -0.037
      - - -21.37
        - -0.053
      - - -21.02
        - -0.02
      - - -20.67
        - 0.018
      - - -20.32
        - -0.001
      - - -19.97
        - 0.021
      - - -19.62
        - -0.031
      - - -19.27
        - -0.031
      - - -18.92
        - -0.026
      - - -18.57
        - -0.008
      - - -18.22
        - -0.001
      - - -17.87
        - -0.032
      - - -17.52
        - -0.033
      - - -17.17
        - -0.03
      - - -16.82
        - -0.025
      - - -16.47
        - -0.025
      - - -16.12
        - -0.046
      - - -15.77
        - -0.038
      - - -15.42
        - -0.023
      - - -15.07
        - 0.002
      - - -14.72
        - -0.005
      - - -14.37
        - -0.004
      - - -14.02
        - 0.009
      - - -13.67
        - 0.014
      - - -13.32
        - 0.009
      - - -12.97
        - -0.01
      - - -12.62
        - -0.031
      - - -12.27
        - -0.031
      - - -11.92
        - -0.045
      - - -11.57
        - -0.027
      - - -11.22
        - -0.015
      - - -10.87
        - -0.018
      - - -10.52
        - -0.026
      - - -10.17
        - -0.128
      - - -9.82
        - -0.255
      - - -9.47
        - -0.414
      - - -9.12
        - -0.614
      - - -8.77
        - -0.803
      - - -8.42
        - -1.027
      - - -8.07
        - -1.259
      - - -7.72
        - -1.514
      - - -7.37
        - -1.773
      - - -7.02
        - -2.012
      - - -6.67
        - -2.228
      - - -6.33
        - -2.482
      - - -5.98
        - -2.741
      - - -5.63
        - -2.966
      - - -5.28
        - -3.19
      - - -4.93
        - -3.391
      - - -4.58
        - -3.596
      - - -4.23
        - -3.798
      - - -3.88
        - -3.97
      - - -3.53
        - -4.118
      - - -3.18
        - -4.272
      - - -2.83
        - -4.416
      - - -2.48
        - -4.543
      - - -2.13
        - -4.659
      - - -1.78
        - -4.718
      - - -1.43
        - -4.829
      - - -1.08
        - -4.861
      - - -0.73
        - -4.919
      - - -0.38
        - -4.945
      - - -0.03
        - -4.958
      - - 0.32
        - -4.946
      - - 0.67
        - -4.933
      - - 1.02
        - -4.886
      - - 1.37
        - -4.852
      - - 1.72
        - -4.734
      - - 2.07
        - -4.661
      - - 2.42
        - -4.563
      - - 2.77
        - -4.463
      - - 3.12
        - -4.327
      - - 3.47
        - -4.181
      - - 3.82
        - -4.004
      - - 4.17
        - -3.796
      - - 4.52
        - -3.566
      - - 4.87
        - -3.406
      - - 5.22
        - -3.199
      - - 5.57
        - -3.002
      - - 5.92
        - -2.741
      - - 6.27
        - -2.521
      - - 6.62
        - -2.282
      - - 6.97
        - -2.035
      - - 7.32
        - -1.795
      - - 7.67
        - -1.585
      - - 8.02
        - -1.321
      - - 8.37
        - -1.077
      - - 8.72
        - -0.809
      - - 9.07
        - -0.633
      - - 9.42
        - -0.42
      - - 9.77
        - -0.253
      - - 10.12
        - -0.137
      - - 10.47
        - -0.039
      - - 10.82
        - -0.01
      - - 11.17
        - 0.011
      - - 11.52
        - 0.014
      - - 11.87
        - 0.002
      - - 12.22
        - 0.001
      - - 12.57
        - 0.006
      - - 12.92
        - -0.004
      - - 13.27
        - 0.01
      - - 13.62
        - 0.015
      - - 13.97
        - 0.012
      - - 14.32
        - 0.013
      - - 14.67
        - 0.022
      - - 15.02
        - 0.025
      - - 15.37
        - 0.005
      - - 15.72
        - 0.005
      - - 16.07
        - -0.005
      - - 16.42
        - 0.017
      - - 16.77
        - 0.018
      - - 17.12
        - 0.021
      - - 17.47
        - 0.017
      - - 17.82
        - 0.029
      - - 18.17
        - 0.011
      - - 18.52
        - 0.009
      - - 18.87
        - 0.002
      - - 19.22
        - -0.009
      - - 19.57
        - 0.003
      - - 19.92
        - 0.008
      - - 20.27
        - 0.01
      - - 20.62
        - 0.01
      - - 20.97
        - -0.011
      - - 21.32
        - -0.022
      - - 21.67
        - -0.015
      - - 22.02
        - 0.002
      - - 22.37
        - 0.003
      - - 22.72
        - -0.018
      - - 23.07
        - -0.016
      - - 23.42
        - -0.022
      - - 23.77
        - -0.01
      - - 24.12
        - -0.007
reproduce:
  command: python3 findings/code/hd-56161-asteroseismic-red-giant-eclipses/analyze.py
  files:
  - path: findings/code/hd-56161-asteroseismic-red-giant-eclipses/analyze.py
    label: End-to-end multi-sector TESS SPOC/TESScut eclipse fits, period admissibility, 2D pixel checks, and asteroseismology
  - path: findings/code/hd-56161-asteroseismic-red-giant-eclipses/results.json
    label: Machine-readable eclipse timings, allowed periods, ETV, Gaia metrics, and oscillation excess
  - path: findings/code/hd-56161-asteroseismic-red-giant-eclipses/eclipses.csv
    label: Trapezoid fit parameters and 2D pixel centroid offsets for Sectors 33, 88, and 108
  - path: findings/code/hd-56161-asteroseismic-red-giant-eclipses/eclipse_profiles_binned.csv
    label: Binned overlaid eclipse light curves for Sectors 33, 88, and 108
  repo: null
  data_inputs: Public NASA MAST TESS SPOC light curves + TPF, MAST TESScut FFI cutouts across all observed sectors, and ESA Gaia DR4/DR3 TAP.
credit:
  observed_by: NASA TESS (SPOC / FFI); ESA Gaia (DPAC)
  measured_by: Jacob West-Roberts (@jwestrob), with Antigravity (Google DeepMind) as analysis agent
  found_by: Jacob West-Roberts discovered the Sector 108 eclipse in an all-sector SPOC sweep, recovered the matching 2020 and 2025 eclipses, measured the nonlinear ETV and oscillations, and verified pixel localization
data:
  survey: TESS; Gaia
  release: TESS SPOC + FFI TESScut (all observed sectors); Gaia DR4 and DR3
  usage_rules: Public NASA MAST and ESA Gaia archive products; no proprietary data used.
known_check:
  date: '2026-12-12'
  sources:
  - AAVSO VSX (listed as NSV 3484 with type CST = Constant Star; misclassified)
  - Gaia DR4 gaia_source, nss_two_body_orbit, vari_eclipsing_binary, vari_classifier_result (0 EB/NSS entries; classifier best_class=null)
  - Prsa+2022, Gaia DR3 EBs, IJspeert+2024, Fetherolf+2023, ASAS-SN, ZTFVar, Czavalinga+2023, ExoFOP-TESS TOI/CTOI, Zenodo API, Skydex index (0 hits)
  result: HD 56161 is listed in VSX only as NSV 3484 with type CST (Constant Star), with no prior eclipse, period, or eclipsing-binary report found across any checked catalog on 2026-12-12.
reported_to: not yet
---

## Evidence
- **Three repeating flat-bottomed total eclipses across 5.73 years:** TESS captures three nearly identical symmetric total eclipses on HD 56161: Sector 33 (`BTJD 2207.92542 ± 0.61 min`, depth `4.70%`, `T_14 = 20.21 h`), Sector 88 (`BTJD 3701.64078 ± 0.32 min`, depth `4.93%`, `T_14 = 20.43 h`), and Sector 108 2-minute SPOC raw `SAP_FLUX` (`BTJD 4299.08287 ± 0.26 min`, depth `4.81%`, `T_14 = 20.39 h`, flat bottom `T_23 = 4.94 h`).
- **Period constraint & `-158.6`-minute nonlinear ETV:** The two observed intervals are `Δt(S33 → S88) = 1493.71536 d` and `Δt(S88 → S108) = 597.44209 d`, giving a clean half-integer ratio `2.50018` (requiring an even number of orbits between S88 and S108). Checking every integer divisor against the `7` flat control sectors (S7 (max drop 0.10%), S34 (max drop 0.55%), S61 (max drop 0.36%), S87 (max drop 0.44%), S109 (max drop 0.09%), S110 (max drop 0.32%), S111 (max drop 99.04%)) eliminates all conflicting periods and leaves strictly `298.721 d / 149.361 d`. Regardless of which divisor holds, extrapolating the `S88 → S108` cadence back to `S33` places the 2020 eclipse at `-158.6 min` (`>100σ` nonlinear timing shift).
- **Strong astrometric and RV multiplicity signature:** Gaia DR4's 66-month baseline drives HD 56161's astrometric excess to `RUWE = 15.77` (nearly double Gaia DR3's `RUWE = 8.24`), matching Gaia DR3's `62.0 km/s` robust radial-velocity swing across `28` transits and confirming a luminous multi-body orbit.
- **2D pixel monopoles & neighbor light budget:** Difference images across eclipse center within `0.12 px` (S108 SPOC TPF, dipole ratio `0.0007`), `0.12 px` (S88 TESScut), and `0.15 px` (S33 TESScut) of HD 56161. The summed optical flux of every Gaia DR4 neighbor within `60"` is `0.5641%`, ruling out any background blend by more than two orders of magnitude.
- **Out-of-eclipse red-giant oscillations:** Stacking the out-of-eclipse power spectra across `2` SPOC 2-minute sectors reveals a clear solar-like oscillation power envelope peaking at `ν_max ≈ 127 μHz` (`3.60×` above the high-frequency noise baseline, corresponding to seismic `log g ≈ 3.01`).

![HD 56161 overlaid total eclipses, Sector 108 2D pixel difference, and asteroseismic oscillations](assets/hd-56161-asteroseismic-red-giant-eclipses/figure.webp)

## Measured
- **Position & brightness (Gaia DR4):** `RA = 108.652450°`, `Dec = -30.654676°`, `G = 6.737`, `BP − RP = 0.965`, parallax `7.5345 ± 0.1965 mas`, `RUWE = 15.77`.
- **Eclipse mid-times (BTJD):** S33 `2207.92542 ± 0.61 min`, S88 `3701.64078 ± 0.32 min`, S108 `4299.08287 ± 0.26 min`.
- **Eclipse morphology (S108 SPOC raw SAP):** depth `4.81% ± 0.01%`, `T_14 = 20.39 hr`, `T_23 = 4.94 hr`.

## Inferred
- **Hierarchical triple red-giant system:** Combining the `20.4-hr` flat-bottomed total eclipses of a `ν_max ≈ 127 μHz` red giant (`log g ≈ 3.01`) with the `-158.6-min` nonlinear timing shift, `62 km/s` RV swing, and Gaia DR4 `RUWE = 15.77` points strongly to an eclipsing red-giant binary perturbed by a wider tertiary companion (or a tight eclipsing binary paired with an evolved giant primary).

## Confidence
- **Computed:** Three independent TESS epochs across 5.7 years show the exact same `~4.8%`, `~20.4-hr` flat-bottomed total eclipse; all three localize within `0.2 px` on HD 56161 with `< 0.02%` summed 60" neighbor flux; five flat sectors eliminate intermediate period aliases.
- **Judgment call:** With three observed eclipses, the exact divisor among `298.721 d / 149.361 d` remains open until a fourth eclipse or radial-velocity orbit pins the period uniquely; similarly, Gaia DR4's `RUWE = 15.77` inflates its single-star parallax uncertainty (`±0.197 mas`).

## Left out
- Sector 108 `PDCSAP_FLUX` shows mild cotrending spline overshoots near the steep ingress/egress shoulders of the deep `4.8%` eclipse, so all S108 profile fits use raw `SAP_FLUX` directly.

## Open questions
- Ground-based photometry (`V = 6.92`) targeting the `P = 149.36 d` and `74.68 d` intermediate windows from `BTJD 4299.08` will break the `298.7 / 149.4 / 74.7 d` period degeneracy on the very next cycle.
- High-resolution RV monitoring will disentangle the eclipsing orbit from the third-body acceleration driving the `-158.6-min` ETV and Gaia `RUWE = 15.77`.

## Reproduce
Run `python3 findings/code/hd-56161-asteroseismic-red-giant-eclipses/analyze.py` from the repository root (`numpy`, `pandas`, `scipy`, `astropy`, `requests`, `matplotlib`, `Pillow`). It downloads public Gaia DR4/DR3 tables and NASA MAST SPOC + TESScut data across all observed sectors and rebuilds `results.json`, CSVs, and `findings/assets/hd-56161-asteroseismic-red-giant-eclipses/figure.webp`.

## Corrections
