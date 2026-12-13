---
id: tyc-2844-2018-1-eclipsing-hierarchical-triple
name: TYC 2844-2018-1 (TIC 396557064)
short_description: Eccentric 18.37-day eclipsing pair showing -6.06 hr apsidal precession inside Gaia DR4's 984-day orbit
claim: 'Candidate eclipsing hierarchical triple discovery for the nearby (125.8 pc, G = 11.51) K dwarf TYC 2844-2018-1 (TIC 396557064, Gaia DR4 340257518328698496): TESS Sectors 18, 58, and 85 reveal seven complete eclipses (5.59% primary, 3.34% secondary) of an eccentric (e_in ≈ 0.16) 18.37426-day inner binary centered within 0.14 px on the star, solving Gaia DR4''s under-luminous 0.94 Msun companion (flux ratio 12.6%) on its 405σ edge-on 984.04-day outer orbit as a pair of ~0.47 Msun M dwarfs; over 4.98 years, the secondary eclipse shifts by -6.06 hours (323σ rapid 3-body apsidal precession) alongside a -67-minute primary timing shift.'
claim_type: new discovery
kind: eclipsing-binary
moving: false
discoverer: Jacob West-Roberts (@jwestrob)
discovered_date: '2026-12-12'
viewer: data-plot
images:
  cutout: null
  cutout_label: Live archival sky plate centered on TYC 2844-2018-1 (G = 11.51)
  fov_arcsec: 60
  survey: auto
  blink_surveys:
  - dss2
  - legacy
  - unwise
  scale_label: null
  figure: findings/assets/tyc-2844-2018-1-eclipsing-hierarchical-triple/figure.webp
  figure_caption: 'Left: secondary eclipse aligned on the preceding primary eclipse in 2019 (S18, blue) versus 2024 (S85, orange), showing a direct -6.06-hour (323σ) apsidal shift over 5.0 years. Center: primary (3.20 h) versus wider secondary (4.37 h) profiles demonstrating inner eccentricity (e_in ≈ 0.16). Right: Sector 58 2D TESS-SPOC pixel difference image (0.15 px).'
coords:
  ra_deg: 39.36891
  dec_deg: 43.482397
  epoch_mjd: null
identifiers:
- TYC 2844-2018-1
- Cl* NGC 1039 W 1977
- ASASSN-V J023728.54+432856.6
- TIC 396557064
- Gaia DR4 340257518328698496
- Gaia DR3 340257518328698496
summary_rows:
- label: Inner eclipses
  value: P_in = 18.37426 d (e ≈ 0.16)
  dim: 7 complete eclipses (5.6% / 3.3%) across S18, S58, S85
- label: Apsidal precession
  value: -6.06 hr in 5.0 yr (323σ)
  dim: 'dt(P→S): 8.7893 d (2019) → 8.5369 d (2024)'
- label: Primary ETV
  value: -67.2 → -74.1 min (S58)
  dim: single-orbit ΔP = -6.92 ± 0.37 min
- label: Gaia DR4 outer orbit
  value: P = 984.04 d · i = 90.91°
  dim: e = 0.2809, Orbital sig = 405, SB1 K_1 = 14.3 km/s
- label: Mass & light match
  value: 0.83 + 0.94 Msun (12.6% light)
  dim: 0.94 Msun secondary resolved as an M-dwarf binary
- label: Pixel & light check
  value: 0.16 px (S58) / 0.14 px (S85)
  dim: summed 42" Gaia neighbor light = 0.92%
viewer_data:
  plot:
    mode: timeseries
    title: TYC 2844-2018-1 secondary eclipse apsidal shift (2019 vs. 2024)
    x_label: Days elapsed after preceding primary eclipse
    y_label: Relative flux change (%)
    series:
    - label: '2019 (S18): +8.789 d after primary'
      color: '#2876be'
      style: line
      points:
      - - 8.2115
        - -0.063
      - - 8.2323
        - -0.043
      - - 8.2531
        - -0.089
      - - 8.274
        - -0.018
      - - 8.2948
        - 0.015
      - - 8.3156
        - 0.045
      - - 8.3365
        - -0.058
      - - 8.3573
        - -0.035
      - - 8.3781
        - 0.031
      - - 8.399
        - 0.021
      - - 8.4198
        - 0.009
      - - 8.4406
        - 0.017
      - - 8.4615
        - 0.017
      - - 8.4823
        - 0.015
      - - 8.5031
        - 0.021
      - - 8.524
        - -0.009
      - - 8.5448
        - 0.089
      - - 8.5656
        - -0.003
      - - 8.5865
        - -0.017
      - - 8.6073
        - -0.051
      - - 8.6281
        - 0.002
      - - 8.649
        - 0.031
      - - 8.6698
        - 0.061
      - - 8.6906
        - -0.079
      - - 8.7115
        - -0.609
      - - 8.7323
        - -1.48
      - - 8.7531
        - -2.522
      - - 8.774
        - -3.169
      - - 8.7948
        - -3.316
      - - 8.8156
        - -2.813
      - - 8.8365
        - -1.975
      - - 8.8573
        - -0.964
      - - 8.8781
        - -0.157
      - - 8.899
        - 0.054
      - - 8.9406
        - 0.056
      - - 8.9615
        - -0.035
      - - 8.9823
        - -0.048
      - - 9.0031
        - -0.014
      - - 9.024
        - -0.005
      - - 9.0448
        - 0.0
      - - 9.0656
        - 0.07
      - - 9.0865
        - 0.165
    - label: '2024 (S85): +8.537 d after primary'
      color: '#db693b'
      style: points
      points:
      - - 8.2015
        - -0.185
      - - 8.2062
        - 0.084
      - - 8.2108
        - -0.114
      - - 8.2154
        - 0.136
      - - 8.22
        - -0.023
      - - 8.2247
        - 0.039
      - - 8.2293
        - -0.022
      - - 8.2339
        - -0.092
      - - 8.2386
        - 0.105
      - - 8.2432
        - 0.247
      - - 8.2478
        - 0.136
      - - 8.2524
        - -0.192
      - - 8.2571
        - 0.028
      - - 8.2617
        - -0.096
      - - 8.2663
        - -0.108
      - - 8.271
        - 0.002
      - - 8.2756
        - 0.131
      - - 8.2802
        - 0.12
      - - 8.2849
        - 0.186
      - - 8.2895
        - 0.116
      - - 8.2941
        - 0.079
      - - 8.2988
        - 0.054
      - - 8.3034
        - 0.272
      - - 8.308
        - 0.105
      - - 8.3126
        - 0.31
      - - 8.3173
        - -0.134
      - - 8.3219
        - -0.02
      - - 8.3265
        - 0.101
      - - 8.3312
        - -0.055
      - - 8.3358
        - 0.216
      - - 8.3404
        - -0.01
      - - 8.345
        - -0.003
      - - 8.3497
        - 0.209
      - - 8.3543
        - 0.092
      - - 8.3589
        - -0.052
      - - 8.3636
        - 0.07
      - - 8.3682
        - -0.087
      - - 8.3728
        - 0.039
      - - 8.3774
        - 0.042
      - - 8.3821
        - 0.087
      - - 8.3867
        - -0.014
      - - 8.3913
        - 0.13
      - - 8.396
        - -0.002
      - - 8.4006
        - 0.02
      - - 8.4052
        - 0.227
      - - 8.4099
        - -0.006
      - - 8.4145
        - -0.055
      - - 8.4191
        - 0.178
      - - 8.4238
        - -0.044
      - - 8.4284
        - -0.108
      - - 8.433
        - 0.078
      - - 8.4376
        - 0.138
      - - 8.4423
        - 0.032
      - - 8.4469
        - -0.145
      - - 8.4515
        - -0.091
      - - 8.4561
        - -0.264
      - - 8.4608
        - -0.473
      - - 8.4654
        - -0.769
      - - 8.47
        - -1.025
      - - 8.4747
        - -1.452
      - - 8.4793
        - -1.437
      - - 8.4839
        - -1.266
      - - 8.4886
        - -1.924
      - - 8.4932
        - -1.941
      - - 8.4978
        - -2.326
      - - 8.5024
        - -2.594
      - - 8.5071
        - -2.725
      - - 8.5117
        - -2.699
      - - 8.5163
        - -2.909
      - - 8.521
        - -3.019
      - - 8.5256
        - -3.149
      - - 8.5302
        - -3.101
      - - 8.5349
        - -3.084
      - - 8.5395
        - -3.233
      - - 8.5441
        - -3.228
      - - 8.5488
        - -3.176
      - - 8.5534
        - -2.962
      - - 8.558
        - -2.778
      - - 8.5626
        - -2.693
      - - 8.5673
        - -2.689
      - - 8.5719
        - -2.549
      - - 8.5765
        - -2.215
      - - 8.5811
        - -1.883
      - - 8.5858
        - -1.721
      - - 8.5904
        - -1.628
      - - 8.595
        - -1.272
      - - 8.5997
        - -1.295
      - - 8.6043
        - -0.856
      - - 8.6089
        - -0.516
      - - 8.6136
        - -0.47
      - - 8.6182
        - -0.478
      - - 8.6228
        - 0.035
      - - 8.6274
        - -0.071
      - - 8.6321
        - 0.084
      - - 8.6367
        - -0.008
      - - 8.6413
        - 0.058
      - - 8.646
        - 0.151
      - - 8.6506
        - 0.185
      - - 8.6552
        - -0.14
      - - 8.6599
        - 0.032
      - - 8.6645
        - 0.167
      - - 8.6691
        - 0.194
      - - 8.6738
        - 0.142
      - - 8.6784
        - -0.129
      - - 8.683
        - -0.109
      - - 8.6876
        - 0.091
      - - 8.6923
        - -0.057
      - - 8.6969
        - 0.32
      - - 8.7015
        - 0.018
      - - 8.7061
        - 0.11
      - - 8.7108
        - 0.302
      - - 8.7154
        - -0.118
      - - 8.72
        - -0.089
      - - 8.7247
        - 0.013
      - - 8.7293
        - 0.273
      - - 8.7339
        - 0.009
      - - 8.7386
        - 0.128
      - - 8.7432
        - 0.007
      - - 8.7478
        - 0.071
      - - 8.7524
        - 0.014
      - - 8.7571
        - 0.219
      - - 8.7617
        - 0.206
      - - 8.7663
        - 0.117
      - - 8.771
        - 0.036
      - - 8.7756
        - 0.006
      - - 8.7802
        - -0.008
      - - 8.7849
        - 0.299
      - - 8.7895
        - 0.22
      - - 8.7941
        - 0.06
      - - 8.7988
        - 0.261
      - - 8.8034
        - 0.189
      - - 8.808
        - -0.074
      - - 8.8126
        - 0.248
      - - 8.8173
        - 0.126
      - - 8.8219
        - -0.198
      - - 8.8265
        - 0.025
      - - 8.8311
        - 0.13
      - - 8.8358
        - 0.117
      - - 8.8404
        - -0.166
      - - 8.845
        - 0.032
      - - 8.8497
        - 0.343
      - - 8.8543
        - 0.186
      - - 8.8589
        - -0.044
      - - 8.8636
        - 0.115
      - - 8.8682
        - 0.029
      - - 8.8728
        - 0.305
      - - 8.8774
        - 0.065
      - - 8.8821
        - 0.038
      - - 8.8867
        - 0.044
      - - 8.8913
        - -0.01
      - - 8.896
        - 0.067
      - - 8.9006
        - 0.233
      - - 8.9052
        - 0.08
      - - 8.9099
        - -0.178
      - - 8.9145
        - 0.164
      - - 8.9191
        - 0.049
      - - 8.9237
        - 0.204
      - - 8.9284
        - 0.22
      - - 8.933
        - -0.033
      - - 8.9376
        - 0.054
      - - 8.9423
        - 0.098
      - - 8.9469
        - 0.009
      - - 8.9515
        - -0.07
      - - 8.9561
        - 0.068
      - - 8.9608
        - 0.11
      - - 8.9654
        - 0.039
      - - 8.97
        - 0.046
      - - 8.9747
        - 0.046
      - - 8.9793
        - 0.352
      - - 8.9839
        - 0.059
      - - 8.9886
        - 0.237
      - - 8.9932
        - 0.135
      - - 8.9978
        - 0.171
      - - 9.0024
        - 0.213
      - - 9.0071
        - 0.075
      - - 9.0117
        - 0.116
      - - 9.0163
        - 0.231
      - - 9.021
        - 0.021
      - - 9.0256
        - 0.123
      - - 9.0302
        - 0.105
      - - 9.0349
        - -0.017
      - - 9.0395
        - -0.106
      - - 9.0441
        - -0.033
      - - 9.0487
        - 0.318
      - - 9.0534
        - 0.101
      - - 9.058
        - 0.394
      - - 9.0626
        - 0.185
      - - 9.0673
        - -0.08
      - - 9.0719
        - 0.012
      - - 9.0765
        - 0.121
      - - 9.0811
        - -0.089
      - - 9.0858
        - 0.178
      - - 9.0904
        - 0.055
      - - 9.095
        - 0.118
      - - 9.0997
        - -0.029
reproduce:
  command: python3 findings/code/tyc-2844-2018-1-eclipsing-hierarchical-triple/analyze.py
  files:
  - path: findings/code/tyc-2844-2018-1-eclipsing-hierarchical-triple/analyze.py
    label: End-to-end Gaia DR4 outer orbit/masses, S18/S58/S85 eclipse fits, apsidal shift, ETVs, and 2D TPF localization
  - path: findings/code/tyc-2844-2018-1-eclipsing-hierarchical-triple/results.json
    label: Machine-readable eclipse timings, apsidal precession, 3-body theory comparison, and TPF checks
  - path: findings/code/tyc-2844-2018-1-eclipsing-hierarchical-triple/eclipses.csv
    label: All 7 fitted complete primary and secondary eclipses across 2019-2024
  - path: findings/code/tyc-2844-2018-1-eclipsing-hierarchical-triple/secondary_apsidal_shift.csv
    label: Secondary eclipse profiles relative to preceding primary in S18 vs. S85
  repo: null
  data_inputs: Public ESA Gaia DR4 TAP and NASA MAST TESS-SPOC light curves + TPFs (Sectors 18, 58, and 85).
credit:
  observed_by: NASA TESS (TESS-SPOC); ESA Gaia (DPAC)
  measured_by: Jacob West-Roberts (@jwestrob), with Antigravity (Google DeepMind) as analysis agent
  found_by: Gaia DPAC published the DR4 984-day outer orbit and masses; Jacob West-Roberts discovered the uncataloged 18.37-day eclipses, rapid apsidal precession, and primary ETVs in TESS
data:
  survey: TESS; Gaia
  release: TESS-SPOC HLSP (Sectors 18, 58, 85); Gaia DR4
  usage_rules: Public NASA MAST and ESA Gaia archive products; no proprietary data used.
known_check:
  date: '2026-12-12'
  sources:
  - SIMBAD (Cl* NGC 1039 W 1977, otype SB*; foreground star at 125.8 pc)
  - AAVSO VSX & ASAS-SN (ASASSN-V J023728.54+432856.6, classified ROT at P = 10.633 d from K-dwarf starspot rotation; no eclipses listed)
  - Gaia DR4 gaia_source, nss_two_body_orbit, nss_masses, vari_eclipsing_binary, vari_classifier_result (classified SOLARLIKE; absent from vari_eclipsing_binary)
  - Prsa+2022, Gaia DR3 EBs, IJspeert+2024, Fetherolf+2023, ZTFVar, Czavalinga+2023, ExoFOP-TESS TOI/CTOI, Zenodo API, OpenAlex/arXiv, Skydex index (0 hits)
  result: Known as a Gaia DR3/DR4 984-day SB1/astrometric binary and listed in VSX/ASAS-SN as a 10.63-day rotational variable (ROT, matching Gaia SOLARLIKE), with no prior eclipsing-binary, 18.37-day period, or triple-precession report found on 2026-12-12.
reported_to: not yet
---

## Evidence
- **Uncataloged eccentric inner eclipsing binary:** Across three TESS-SPOC sectors spanning `4.98` years (`S18` 2019, `S58` 2022, `S85` 2024), TYC 2844-2018-1 exhibits seven complete eclipses (`5.59%` primary, `T_14 = 3.20 hr`; `3.34%` secondary, `T_14 = 4.37 hr`) plus an egress-clipped secondary at `BTJD 3612.80` (the S58 secondary falls cleanly inside the `BTJD 2896.06–2896.99` downlink gap). The `1.37×` duration asymmetry (`e sin ω ≈ +0.154`) and off-half secondary phase (`e cos ω ≈ -0.0340 → -0.0556`) confirm an eccentric inner orbit (`e_in ≈ 0.16`, `P_in ≈ 18.37426 d`).
- **Direct 323σ rapid 3-body apsidal precession:** Measuring the elapsed time from primary to secondary eclipse yields `Δt(P → S) = 8.78930 d` in 2019 (`S18`) versus `8.53689 d` in 2024 (`S85`) — a shift of **`-6.058 hours` (`-363.5 ± 1.13 min`, `323σ`)** in `4.98` years. The implied apsidal precession rate (`dω/dt ≈ 1.61°/yr`) matches the order of magnitude of the analytic three-body quadrupole rate (`0.99°/yr`) driven by Gaia DR4's `0.83 Msun` outer star on its `984.04 d` orbit.
- **Large nonlinear primary ETVs:** Relative to the linear ephemeris connecting `S18 (k = 0)` and `S85 (k = 99)`, both `S58` primaries arrive `-67.2 min` (`k = 59`) and `-74.1 min` (`k = 60`) early, with the single-orbit S58 primary spacing (`18.369455 d`) running `-6.92 ± 0.37 min` shorter than the 5-year mean (`18.7σ` intra-sector period variation), proving strong physical three-body dynamical coupling far larger than light-travel time alone (`±9.1 min`).
- **Resolving Gaia DR4's under-luminous `0.94 Msun` companion:** Gaia DR4's `405σ` edge-on `Orbital` (`P = 984.037 ± 0.611 d`, `i = 90.91° ± 0.10°`, `e = 0.2809`) + `SB1` (`K_1 = 14.32 km/s`) solution derives `m_1 = 0.830 Msun` and `m_2 = 0.940 Msun` (`m_2 > m_1`), yet an optical flux ratio of only `12.55% ± 2.46%`. Splitting `0.94 Msun` into an inner pair of `~0.47 Msun` M dwarfs naturally produces both the `~12.6%` optical flux ratio and diluted `~5.6% / 3.3%` eclipses.
- **2D pixel monopoles & neighbor light budget:** TESS-SPOC Target Pixel File difference images localize the eclipses cleanly onto TYC 2844-2018-1 in both Sector 58 (`0.155 px`, `+78.2 / -2.9 e⁻/s`) and Sector 85 (`0.137 px`, `+94.1 / -2.9 e⁻/s`). All Gaia DR4 neighbors within `42"` sum to only `0.92%` of TYC 2844-2018-1's light (`6×` fainter than the primary eclipses).

![TYC 2844-2018-1 apsidal shift, eccentric profiles, and 2D pixel check](assets/tyc-2844-2018-1-eclipsing-hierarchical-triple/figure.webp)

## Measured
- **Position & brightness (Gaia DR4):** `RA = 39.368910°`, `Dec = 43.482397°`, `G = 11.509`, `BP − RP = 1.315`, parallax `7.9468 mas` (`d = 125.8 pc`).
- **Gaia DR4 outer orbit (`Orbital` + `SB1` + `nss_masses`):** `P = 984.0372 ± 0.6110 d`, `e = 0.2809 ± 0.0043`, `i = 90.908° ± 0.095°`, `K_1 = 14.32 ± 0.55 km/s`, `m_1 = 0.830 Msun`, `m_2 = 0.940` (`[0.883, 0.997] Msun`), optical flux ratio `12.55%`.
- **Complete TESS eclipse timings:** Stored in `eclipses.csv`; `Δt(P → S)` drops from `8.78930 d` (2019) to `8.53689 d` (2024); S58 primary `O − C = -67.2 min` and `-74.1 min`.

## Inferred
- **Compact `K3V + (M1V + M1V)` triple architecture:** The combined mass (`0.94 Msun`), optical light fraction (`12.6%`), and `5.6% / 3.3%` diluted eclipses match an inner eccentric M-dwarf binary orbiting a `0.83 Msun` K dwarf in a `P_out/P_in = 53.6` hierarchical triple. Because the outer inclination is edge-on (`90.91° ± 0.10°`), the system is also a prime candidate for future outer-orbit tertiary eclipses.

## Confidence
- **Computed:** `323σ` primary-to-secondary apsidal shift (`-6.06 hr`), `18.7σ` intra-sector S58 primary period shift (`-6.92 min`), sub-0.16 px TPF localization across two sectors, and `0.92%` summed 42" neighbor flux budget.
- **Judgment call:** Full numerical 3-body photodynamical modeling (solving mutual inclination `i_mut` and exact `M_Ba, M_Bb` masses) is required to fit the `~67 min` nonlinear ETV and `1.6°/yr` precession rate jointly; our analytic quadrupole estimate (`1.0°/yr`) serves as an order-of-magnitude check only.

## Left out
- The egress-only S85 secondary at `BTJD 3612.80` (clipped by a sector data gap ending at `3612.80`) was verified visually but omitted from precision timing fits.

## Open questions
- Will future TESS sectors or ground-based eclipse timings (`G = 11.5`) capture outer-orbit tertiary eclipses at Gaia DR4's `i = 90.91°` conjunctions and yield a full 3D photodynamical solution for the mutual inclination?

## Reproduce
Run `python3 findings/code/tyc-2844-2018-1-eclipsing-hierarchical-triple/analyze.py` from the repository root (`numpy`, `pandas`, `scipy`, `astropy`, `requests`, `matplotlib`, `Pillow`). It fetches ESA Gaia DR4 tables and NASA MAST TESS-SPOC light curves + TPFs for Sectors 18, 58, and 85, rebuilding `results.json`, CSVs, and `findings/assets/tyc-2844-2018-1-eclipsing-hierarchical-triple/figure.webp`.

## Corrections
