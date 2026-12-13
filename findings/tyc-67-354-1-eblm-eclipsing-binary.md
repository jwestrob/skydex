---
id: tyc-67-354-1-eblm-eclipsing-binary
name: TYC 67-354-1 (TIC 374827241)
short_description: Uncataloged 3.581-day low-mass eclipsing binary (~0.21 Msun M4V dwarf) matching Gaia DR4 SB1
claim: 'Candidate eclipsing binary with low-mass companion (EBLM) discovery for the solar-type star TYC 67-354-1 (TIC 374827241, Gaia DR4 3271271569100507904, G = 11.43, d = 298.5 pc): 11 TESS transits across 6.0 years (613 orbits, depth 3.14%, T_14 = 3.48 h) measure P = 3.580669 ± 0.000001 d, matching Gaia DR4''s 30σ SB1 orbit (P = 3.580701 ± 0.000110 d, -0.3σ, m_1 = 1.06 Msun, M_2 ≈ 0.21 Msun) in both period and conjunction phase, localized 0.05 px on target.'
claim_type: new discovery
kind: eclipsing-binary
moving: false
discoverer: Jacob West-Roberts (@jwestrob)
discovered_date: '2026-12-12'
viewer: data-plot
images:
  cutout: null
  cutout_label: Live archival sky plate centered on TYC 67-354-1 (G = 11.43)
  fov_arcsec: 60
  survey: auto
  blink_surveys:
  - dss2
  - legacy
  - unwise
  scale_label: null
  figure: findings/assets/tyc-67-354-1-eblm-eclipsing-binary/figure.webp
  figure_caption: 'Left: 11 TESS transits phase-folded across 613 orbits (6.0 yr) on P = 3.580669 d (matching Gaia DR4 SB1 to -0.3σ), showing a flat-bottomed 3.14% transit consistent with a ~0.21 Msun, ~0.19 Rsun M dwarf. Right: Sector 109 2D SPOC pixel difference image centering 0.05 px on TYC 67-354-1.'
coords:
  ra_deg: 54.790301
  dec_deg: 3.093655
  epoch_mjd: null
identifiers:
- TYC 67-354-1
- TIC 374827241
- Gaia DR4 3271271569100507904
- Gaia DR3 3271271569100507904
summary_rows:
- label: TESS ephemeris
  value: P = 3.580669 d
  dim: 11 transits over 613 orbits (O−C RMS 0.8 min)
- label: Gaia DR4 SB1 match
  value: P = 3.580701 d (-0.3σ)
  dim: K_1 = 25.52 km/s, e = 0.064, conj Δφ = -0.014
- label: Transit shape
  value: depth 3.14% · T_14 = 3.48 h
  dim: T_23 = 2.11 h; phase-0.5 dip 0.10%
- label: Component masses
  value: 1.06 + ~0.21 Msun (M4V)
  dim: Gaia DR4 SB1 m_2,min = 0.206 Msun; R_2 ≈ 0.19 Rsun
- label: Pixel & light check
  value: 0.05 px on star (S109)
  dim: vs. 1.79 px to 36" G=11.5 neighbor
- label: Distance & mag
  value: G = 11.43 · 298.5 pc
  dim: BP − RP = 0.834, RUWE = 0.98
viewer_data:
  plot:
    mode: phase
    title: TYC 67-354-1 phase-folded TESS M-dwarf transits
    x_label: Hours from mid-transit (P = 3.58068 d)
    y_label: Relative flux change (%)
    series:
    - label: TESS Sector 31
      color: '#00838f'
      style: points
      points:
      - - -4.923
        - 0.063
      - - -4.79
        - 0.02
      - - -4.657
        - -0.033
      - - -4.514
        - 0.002
      - - -4.366
        - 0.013
      - - -4.223
        - -0.007
      - - -4.09
        - 0.025
      - - -3.957
        - -0.013
      - - -3.814
        - 0.0
      - - -3.666
        - 0.114
      - - -3.523
        - 0.013
      - - -3.39
        - 0.137
      - - -3.257
        - 0.071
      - - -3.114
        - 0.024
      - - -2.966
        - 0.088
      - - -2.823
        - -0.009
      - - -2.69
        - 0.079
      - - -2.557
        - -0.052
      - - -2.414
        - 0.05
      - - -2.266
        - -0.028
      - - -2.123
        - -0.004
      - - -1.99
        - 0.122
      - - -1.857
        - 0.005
      - - -1.714
        - -0.151
      - - -1.566
        - -0.719
      - - -1.423
        - -1.444
      - - -1.29
        - -2.158
      - - -1.157
        - -2.766
      - - -1.014
        - -2.867
      - - -0.866
        - -3.039
      - - -0.723
        - -3.113
      - - -0.59
        - -3.093
      - - -0.457
        - -3.2
      - - -0.314
        - -3.226
      - - -0.166
        - -3.193
      - - -0.023
        - -3.23
      - - 0.11
        - -3.201
      - - 0.244
        - -3.13
      - - 0.385
        - -3.075
      - - 0.534
        - -3.039
      - - 0.677
        - -3.036
      - - 0.812
        - -2.915
      - - 0.944
        - -2.944
      - - 1.084
        - -2.803
      - - 1.233
        - -2.284
      - - 1.377
        - -1.651
      - - 1.51
        - -0.99
      - - 1.643
        - -0.43
      - - 1.786
        - -0.022
      - - 1.933
        - 0.112
      - - 2.078
        - 0.081
      - - 2.211
        - 0.043
      - - 2.344
        - -0.022
      - - 2.485
        - 0.075
      - - 2.633
        - -0.019
      - - 2.777
        - 0.005
      - - 2.911
        - 0.029
      - - 3.044
        - 0.098
      - - 3.184
        - 0.054
      - - 3.333
        - -0.007
      - - 3.477
        - -0.065
      - - 3.611
        - -0.017
      - - 3.744
        - 0.075
      - - 3.884
        - 0.059
      - - 4.033
        - 0.031
      - - 4.177
        - 0.101
      - - 4.311
        - 0.043
      - - 4.444
        - 0.038
      - - 4.584
        - 0.112
      - - 4.733
        - 0.064
      - - 4.877
        - 0.081
    - label: TESS Sector 109
      color: '#2876be'
      style: points
      points:
      - - -4.924
        - 0.05
      - - -4.791
        - 0.001
      - - -4.658
        - 0.119
      - - -4.514
        - -0.003
      - - -4.366
        - -0.043
      - - -4.225
        - -0.011
      - - -4.091
        - 0.021
      - - -3.961
        - 0.084
      - - -3.814
        - 0.067
      - - -3.666
        - 0.106
      - - -3.525
        - 0.018
      - - -3.391
        - -0.083
      - - -3.258
        - 0.114
      - - -3.114
        - 0.108
      - - -2.965
        - 0.051
      - - -2.825
        - 0.132
      - - -2.691
        - 0.087
      - - -2.558
        - -0.012
      - - -2.414
        - 0.077
      - - -2.265
        - 0.124
      - - -2.125
        - 0.123
      - - -1.991
        - 0.083
      - - -1.861
        - 0.003
      - - -1.711
        - -0.028
      - - -1.565
        - -0.698
      - - -1.425
        - -1.393
      - - -1.291
        - -2.072
      - - -1.158
        - -2.529
      - - -1.016
        - -3.003
      - - -0.865
        - -3.038
      - - -0.722
        - -2.994
      - - -0.591
        - -3.046
      - - -0.458
        - -3.053
      - - -0.314
        - -3.147
      - - -0.165
        - -3.113
      - - -0.025
        - -3.066
      - - 0.108
        - -3.053
      - - 0.242
        - -3.225
      - - 0.386
        - -3.16
      - - 0.535
        - -3.085
      - - 0.675
        - -3.199
      - - 0.809
        - -2.938
      - - 0.942
        - -2.864
      - - 1.086
        - -2.796
      - - 1.235
        - -2.397
      - - 1.375
        - -1.675
      - - 1.509
        - -0.975
      - - 1.641
        - -0.505
      - - 1.787
        - 0.131
      - - 1.929
        - 0.091
      - - 2.076
        - 0.043
      - - 2.21
        - 0.07
      - - 2.342
        - 0.123
      - - 2.486
        - -0.02
      - - 2.635
        - 0.108
      - - 2.776
        - 0.069
      - - 2.906
        - 0.12
      - - 3.04
        - 0.192
      - - 3.186
        - 0.1
      - - 3.334
        - 0.165
      - - 3.472
        - 0.139
      - - 3.612
        - 0.041
      - - 3.741
        - 0.081
      - - 3.887
        - 0.111
      - - 4.035
        - 0.237
      - - 4.176
        - 0.059
      - - 4.309
        - 0.232
      - - 4.44
        - 0.033
      - - 4.586
        - 0.14
      - - 4.735
        - 0.226
      - - 4.876
        - 0.028
reproduce:
  command: python3 findings/code/tyc-67-354-1-eblm-eclipsing-binary/analyze.py
  files:
  - path: findings/code/tyc-67-354-1-eblm-eclipsing-binary/analyze.py
    label: End-to-end Gaia DR4 SB1 query, multi-sector TESS transit fits, conjunction check, and 2D TPF localization
  - path: findings/code/tyc-67-354-1-eblm-eclipsing-binary/results.json
    label: Machine-readable transit ephemeris, Gaia SB1 comparison, and 2D pixel check
  - path: findings/code/tyc-67-354-1-eblm-eclipsing-binary/transits.csv
    label: All fitted individual transit midtimes, depths, durations, and O-C residuals
  - path: findings/code/tyc-67-354-1-eblm-eclipsing-binary/phased_transit.csv
    label: Binned phase-folded transit profiles per sector
  repo: null
  data_inputs: Public ESA Gaia DR4 TAP and NASA MAST TESS SPOC / HLSP light curves and SPOC TPF.
credit:
  observed_by: NASA TESS (SPOC / FFI); ESA Gaia (DPAC)
  measured_by: Jacob West-Roberts (@jwestrob), with Antigravity (Google DeepMind) as analysis agent
  found_by: Gaia DPAC published the DR4 3.58-day SB1 orbit; Jacob West-Roberts discovered and localized the uncataloged M-dwarf transits in TESS
data:
  survey: TESS; Gaia
  release: TESS SPOC + HLSP; Gaia DR4
  usage_rules: Public NASA MAST and ESA Gaia archive products; no proprietary data used.
known_check:
  date: '2026-12-12'
  sources:
  - Gaia DR4 gaia_source, nss_two_body_orbit (SB1), nss_masses, vari_eclipsing_binary (0 rows), vari_classifier_result (best class SOLARLIKE)
  - AAVSO VSX, Prsa+2022, Gaia DR3 EBs, IJspeert+2024, Fetherolf+2023, ASAS-SN, ZTFVar, Czavalinga+2023 (0 hits)
  - ExoFOP-TESS TOI/CTOI, Zenodo API, and Skydex index + code tables (0 hits)
  result: TYC 67-354-1 has a Gaia DR4 SB1 orbit and is labeled SOLARLIKE in vari_classifier_result (absent from vari_eclipsing_binary); no prior transit, TOI, or eclipsing-binary report was found on 2026-12-12.
reported_to: not yet
---

## Evidence
- **Multi-year repeating M-dwarf transits:** Across TESS Sectors `31, 109` (`6.01` years, `613` orbital cycles), TYC 67-354-1 exhibits `11` clean, flat-bottomed transits (`median depth = 3.14%`, `T_14 = 3.48 hr`, `T_23 = 2.11 hr`) on a precise linear ephemeris `P = 3.5806690 ± 0.0000006 d` (`O − C RMS = 0.82 min`).
- **Exact match to Gaia DR4 `SB1` period and conjunction phase:** The TESS transit period matches Gaia DR4's `30σ` spectroscopic orbit (`P = 3.580701 ± 0.000110 d`, `K_1 = 25.52 ± 0.86 km/s`, `e = 0.0642`) within `-0.29σ`, and the observed transit epoch lands within `-0.014` orbital phase (`-0.051 d`) of Gaia DR4's propagated spectroscopic conjunction (`superior`). No deep secondary eclipse appears near phase `0.5` (`0.10%` median offset vs. `0.26%` out-of-transit scatter), confirming the low surface brightness of an M-dwarf secondary.
- **2D SPOC pixel monopole rules out the nearby equal-brightness neighbor:** Although a bright `G = 11.54` field star lies `36.2"` away (contributing most of the `91.3%` flux ratio within `42"`), differencing the Sector `109` 2-minute SPOC Target Pixel File in-transit versus out-of-transit isolates a clean positive flux-loss monopole (`+55.8 / -3.7 e⁻/s`) centered `0.048 px` from TYC 67-354-1 and `1.79 px` from that neighbor, proving the transits occur on TYC 67-354-1 itself.

![TYC 67-354-1 phase-folded M-dwarf transits and 2D pixel localization](assets/tyc-67-354-1-eblm-eclipsing-binary/figure.webp)

## Measured
- **Position & astrometry (Gaia DR4):** `RA = 54.790301°`, `Dec = 3.093655°`, `G = 11.430`, `BP − RP = 0.834`, parallax `3.3496 mas` (`d = 298.5 pc`), `RUWE = 0.979`.
- **Gaia DR4 `SB1` + `nss_masses`:** `P = 3.580701 ± 0.000110 d`, `e = 0.0642`, `K_1 = 25.52 ± 0.86 km/s`, `m_1 = 1.061 Msun`, `m_2,min = 0.206 Msun`.
- **TESS transit ephemeris:** `T_0 = 2148.09235 BTJD`, `P = 3.5806690 ± 0.0000006 d`, depth `3.14%`, `T_14 = 3.48 hr`, `T_23 = 2.11 hr`.

## Inferred
- **Benchmark low-mass M4V companion (EBLM):** Because transiting geometry requires `sin i ≈ 1`, the companion mass sits right at Gaia DR4's minimum mass (`M_2 ≈ 0.21 Msun`). Combining the `3.14%` transit depth with a solar-type `1.06 Msun` primary (`R_1 ≈ 1.05 Rsun`) implies `R_2 ≈ 0.19 Rsun`, placing TYC 67-354-1 near the fully convective M-dwarf mass–radius boundary (`~0.21 Msun`, ideal for testing low-mass stellar radius inflation).

## Confidence
- **Computed:** `11` repeating transits over `613` orbits matching Gaia DR4 `SB1` to `-0.29σ` in period and `-0.014` in conjunction phase, plus `0.05 px` Sector `109` SPOC pixel localization excluding the `36"` field star (`1.79 px` away).
- **Judgment call:** Noticeable starspot modulation on the spotted G-dwarf primary causes modest transit-to-transit depth variations (`~3.4–4.6%`); full limb-darkened spot-crossing transit modeling and precision RVs are needed for ~1% radius precision on the M dwarf.

## Left out
- Out-of-transit starspot modulation was removed via a `0.9-day` running median filter prior to fitting individual transits; Gaia DR4 `vari_classifier_result` assigns `Ovr` `prob_ea_eb = 0.746` while selecting `SOLARLIKE` as `best_class_name` and omitting the star from `vari_eclipsing_binary`.

## Open questions
- High-precision radial velocities (`G = 11.43`, `K_1 = 25.5 km/s`) plus multi-band transit photometry will pin the `~0.21 Msun` M dwarf's mass and radius to ~1–2% and measure whether its radius is inflated relative to stellar-evolution models.

## Reproduce
Run `python3 findings/code/tyc-67-354-1-eblm-eclipsing-binary/analyze.py` from the repository root (`numpy`, `pandas`, `scipy`, `astropy`, `requests`, `matplotlib`, `Pillow`). It queries ESA Gaia DR4 TAP, downloads the TESS light curves and SPOC TPF from MAST, and rebuilds `results.json`, CSVs, and `findings/assets/tyc-67-354-1-eblm-eclipsing-binary/figure.webp`.

## Corrections
