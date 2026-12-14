---
id: gaia-dr4-three-eccentric-underluminous-binaries
name: Three eccentric binaries with faint companions
batch_count: 3
short_description: Three eccentric Gaia DR4 binaries with companions 15 to 23 times fainter than single
  main-sequence stars.
claim: Three eccentric Gaia DR4 binaries with concordant astrometric and radial-velocity orbits sit inside
  the 150-day white-dwarf circularization desert and host companions 15 to 23 times fainter than single
  main-sequence stars of the same mass. Infrared and ultraviolet observations will separate cool white
  dwarfs from compact unresolved M-dwarf inner pairs.
claim_type: new discovery
kind: underluminous-binary
moving: false
known_host: true
discoverer: Jacob West-Roberts (@jwestrob)
discovered_date: '2026-12-13'
credit:
  observed_by: ESA Gaia Mission (DR4), ZTF, and ROSAT archival X-ray catalog
  discovered_by: Jacob West-Roberts (@jwestrob)
  measured_by: "Jacob West-Roberts (@jwestrob), with AI agents (Antigravity / Gemini, Claude, Codex)"
data:
  survey: Gaia DR4 NSS and ZTF
  release: Gaia DR4 nss_two_body_orbit, nss_masses, and gaia_source
  usage_rules: Public archive data (ESA Gaia Archive, IRSA ZTF, and VizieR)
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: ps1
  blink_surveys:
  - dss2
  - ps1
  - unwise
  figure: findings/assets/gaia-dr4-three-eccentric-underluminous-binaries/figure.webp
  figure_caption: 'Three eccentric Gaia DR4 binaries hosting underluminous companions. Left: orbital period
    versus eccentricity comparing the three systems (teal) against 243 curated Gaia DR4 white-dwarf primaries
    (open gray circles), zero of which occupy the shaded 150-day circularization desert. Right: companion
    G-band flux ratio versus dynamical mass compared against single main-sequence dwarfs (gray), equal-mass
    M+M inner pairs (dashed orange), and cool white dwarfs (shaded teal).'
coords:
  ra_deg: 111.190748
  dec_deg: 44.25644
  epoch_mjd: null
identifiers:
- TYC 2969-920-1
- Gaia DR4 973285704338999040
- HD 132375 B
- '** HJ 243B'
- Gaia DR4 1293268258314305024
- TYC 2483-762-1
- Gaia DR4 709225479983962752
summary_rows:
- label: TYC 2969-920-1 (lead)
  value: P = 72.41 d, e = 0.350
  dim: m2 = 0.727 Msun, flux ratio 0.0195 (15x fainter than K3V)
- label: HD 132375 B
  value: P = 4.971 d, e = 0.431
  dim: m2 = 0.565 Msun, flux ratio 0.0217 (22x faint); ROSAT X-ray
- label: TYC 2483-762-1
  value: P = 33.57 d, e = 0.409
  dim: m2 = 0.485 Msun, flux ratio 0.0022 (cool WD flux regime)
- label: WD primary desert
  value: 0 of 243 WD primaries
  dim: None breach P < 150 d, e - 3 sigma > 0.15
- label: Gaia concordance
  value: Astrometry + RVS SB1
  dim: Same spacecraft, independent astrometric and RV channels
- label: Decisive test
  value: K-band excess + UV
  dim: Splits compact M+M inner binaries from cool white dwarfs
known_check:
  date: '2026-12-13'
  sources:
  - SIMBAD
  - Gaia DR4 NSS two-body orbits and nss_masses
  - ROSAT All-Sky Survey / Zickgraf et al. (2003)
  - arXiv and OpenAlex
  - Skydex findings index
  result: Zero prior dedicated binary, triple, or white-dwarf papers for all three systems. TYC 2969-920-1
    and TYC 2483-762-1 carry only generic survey entries, while HD 132375 B appears only in visual-double
    catalogs (HJ 243B) and as ROSAT X-ray counterpart [ZEH2003] RX J1457.1+3529 2.
reproduce:
  command: python3 findings/code/gaia-dr4-three-eccentric-underluminous-binaries/verify.py
  files:
  - path: findings/code/gaia-dr4-three-eccentric-underluminous-binaries/verify.py
    label: Verification script auditing the 243-star WD desert, HD 132375 B stability/GR precession, and
      optional live Gaia DR4 TAP masses
  - path: findings/code/gaia-dr4-three-eccentric-underluminous-binaries/catalog.csv
    label: Full Gaia DR4 astrometric, RVS, mass, and flux-ratio table for the three eccentric underluminous
      binaries
  - path: findings/code/gaia-dr4-three-eccentric-underluminous-binaries/wd_primaries_background.csv
    label: Period and eccentricity table for all 243 Gaia DR4 white-dwarf primaries defining the circularization
      desert
  data_inputs: Public Gaia DR4 nss_two_body_orbit, nss_masses, and gaia_source tables via ESA TAP, plus
    public ZTF photometry via IRSA.
reported_to: not yet
viewer_data:
  export_pill: 3 eccentric underluminous binaries inside the 150-day WD desert
  plot:
    mode: scatter
    title: Three underluminous binaries vs 243 Gaia DR4 white-dwarf primaries
    x_label: Orbital period (days, log scale)
    y_label: Orbital eccentricity
    x_log: true
    series:
    - label: 243 Gaia DR4 white-dwarf primaries
      color: '#94A3B8'
      style: points
      points:
      - - 672.45
        - 0.1701
      - - 936.92
        - 0.1883
      - - 65.85
        - 0.1343
      - - 1281.49
        - 0.4146
      - - 135.82
        - 0.1526
      - - 1532.91
        - 0.1359
      - - 2071.02
        - 0.0514
      - - 28.36
        - 0.095
      - - 1607.74
        - 0.272
      - - 1830.47
        - 0.1135
      - - 108.98
        - 0.0475
      - - 262.34
        - 0.2149
      - - 1757.97
        - 0.584
      - - 207.7
        - 0.1318
      - - 243.78
        - 0.1418
      - - 1154.46
        - 0.205
      - - 914.27
        - 0.0958
      - - 323.38
        - 0.2139
      - - 1283.58
        - 0.1445
      - - 265.05
        - 0.0923
      - - 592.03
        - 0.0251
      - - 618.05
        - 0.1023
      - - 1434.71
        - 0.4579
      - - 899.03
        - 0.1841
      - - 1005.77
        - 0.0775
      - - 416.42
        - 0.0781
      - - 115.24
        - 0.1137
      - - 566.51
        - 0.1077
      - - 283.74
        - 0.1866
      - - 1014.75
        - 0.098
      - - 648.82
        - 0.0814
      - - 434.73
        - 0.0654
      - - 380.28
        - 0.0751
      - - 1309.48
        - 0.0633
      - - 274.27
        - 0.031
      - - 85.38
        - 0.113
      - - 152.43
        - 0.0698
      - - 2536.9
        - 0.4814
      - - 734.82
        - 0.3859
      - - 22.23
        - 0.1925
      - - 955.1
        - 0.2056
      - - 609.47
        - 0.0217
      - - 1037.61
        - 0.1375
      - - 503.7
        - 0.2528
      - - 1347.33
        - 0.0991
      - - 257.63
        - 0.1181
      - - 738.62
        - 0.1056
      - - 1595.5
        - 0.067
      - - 748.44
        - 0.1986
      - - 1140.78
        - 0.0008
      - - 1427.31
        - 0.0903
      - - 1704.45
        - 0.0008
      - - 305.46
        - 0.0103
      - - 44.45
        - 0.0114
      - - 689.57
        - 0.0506
      - - 1105.92
        - 0.286
      - - 320.88
        - 0.2568
      - - 45.52
        - 0.0236
      - - 273.77
        - 0.1571
      - - 162.99
        - 0.0503
      - - 234.61
        - 0.3704
      - - 115.04
        - 0.0422
      - - 1120.49
        - 0.0733
      - - 658.98
        - 0.0264
      - - 224.26
        - 0.2286
      - - 260.87
        - 0.081
      - - 255.94
        - 0.0891
      - - 442.21
        - 0.036
      - - 57.68
        - 0.0914
      - - 108.65
        - 0.1554
      - - 417.03
        - 0.1525
      - - 495.75
        - 0.1499
      - - 48.61
        - 0.062
      - - 1347.34
        - 0.1855
      - - 11.87
        - 0.1442
      - - 12.83
        - 0.1442
      - - 289.52
        - 0.202
      - - 87.49
        - 0.0273
      - - 1247.64
        - 0.3951
      - - 1317.43
        - 0.3274
      - - 1081.03
        - 0.1043
      - - 510.05
        - 0.0594
      - - 983.66
        - 0.0231
      - - 246.63
        - 0.0492
      - - 679.2
        - 0.1837
      - - 996.42
        - 0.0076
      - - 928.54
        - 0.2897
      - - 710.23
        - 0.1026
      - - 112.9
        - 0.0371
      - - 75.69
        - 0.0721
      - - 1934.8
        - 0.0627
      - - 1025.52
        - 0.0402
      - - 741.07
        - 0.0391
      - - 12.62
        - 0.1299
      - - 464.31
        - 0.1623
      - - 272.65
        - 0.0553
      - - 196.16
        - 0.0641
      - - 26.12
        - 0.1213
      - - 145.17
        - 0.1009
      - - 1784.63
        - 0.2657
      - - 25.74
        - 0.1486
      - - 1275.23
        - 0.0798
      - - 79.05
        - 0.0314
      - - 1409.68
        - 0.0266
      - - 199.44
        - 0.2808
      - - 1618.07
        - 0.26
      - - 164.72
        - 0.1623
      - - 2411.6
        - 0.0608
      - - 16.67
        - 0.1871
      - - 797.26
        - 0.0545
      - - 1310.68
        - 0.0445
      - - 680.85
        - 0.0919
      - - 1586.99
        - 0.204
      - - 245.72
        - 0.3793
      - - 237.77
        - 0.0
      - - 1120.45
        - 0.0887
      - - 401.39
        - 0.0905
      - - 1831.77
        - 0.6112
      - - 920.77
        - 0.0607
      - - 719.45
        - 0.0994
      - - 214.78
        - 0.1982
      - - 842.01
        - 0.0281
      - - 1251.77
        - 0.2426
      - - 1009.03
        - 0.0472
      - - 69.89
        - 0.141
      - - 228.53
        - 0.0992
      - - 663.03
        - 0.1902
      - - 179.95
        - 0.3441
      - - 483.03
        - 0.4673
      - - 87.16
        - 0.1168
      - - 462.45
        - 0.1544
      - - 1181.13
        - 0.0104
      - - 800.14
        - 0.0852
      - - 566.88
        - 0.0773
      - - 247.68
        - 0.1693
      - - 1433.64
        - 0.1661
      - - 1791.52
        - 0.0796
      - - 1751.23
        - 0.162
      - - 472.81
        - 0.0277
      - - 397.55
        - 0.1268
      - - 1315.65
        - 0.0786
      - - 417.78
        - 0.1191
      - - 1207.59
        - 0.0929
      - - 436.17
        - 0.1704
      - - 1678.1
        - 0.2156
      - - 370.92
        - 0.0039
      - - 1001.47
        - 0.1575
      - - 236.82
        - 0.0352
      - - 414.58
        - 0.3084
      - - 36.13
        - 0.0476
      - - 1200.36
        - 0.0575
      - - 889.58
        - 0.1048
      - - 408.58
        - 0.2141
      - - 600.13
        - 0.001
      - - 1274.17
        - 0.0354
      - - 1409.09
        - 0.1707
      - - 14.0
        - 0.0488
      - - 620.1
        - 0.0345
      - - 1649.99
        - 0.1219
      - - 1441.77
        - 0.043
      - - 1073.52
        - 0.0251
      - - 1470.32
        - 0.115
      - - 77.64
        - 0.0227
      - - 513.22
        - 0.0985
      - - 311.64
        - 0.0816
      - - 400.39
        - 0.0608
      - - 1180.55
        - 0.3249
      - - 257.95
        - 0.1053
      - - 584.79
        - 0.1608
      - - 196.71
        - 0.1342
      - - 143.89
        - 0.1014
      - - 210.81
        - 0.0099
      - - 464.37
        - 0.0766
      - - 690.24
        - 0.0405
      - - 206.53
        - 0.1802
      - - 1463.66
        - 0.0636
      - - 627.79
        - 0.1077
      - - 127.2
        - 0.0367
      - - 76.84
        - 0.0065
      - - 503.17
        - 0.139
      - - 69.58
        - 0.1076
      - - 1529.93
        - 0.0346
      - - 701.75
        - 0.1579
      - - 103.91
        - 0.0247
      - - 163.16
        - 0.08
      - - 481.44
        - 0.219
      - - 1519.54
        - 0.3504
      - - 818.65
        - 0.0563
      - - 2036.53
        - 0.1513
      - - 70.55
        - 0.1004
      - - 702.27
        - 0.0059
      - - 929.32
        - 0.0042
      - - 331.54
        - 0.1529
      - - 69.19
        - 0.1037
      - - 522.42
        - 0.1906
      - - 226.55
        - 0.1483
      - - 810.83
        - 0.1752
      - - 254.82
        - 0.3149
      - - 491.65
        - 0.0844
      - - 1928.61
        - 0.1202
      - - 124.3
        - 0.061
      - - 699.56
        - 0.0191
      - - 1513.5
        - 0.2079
      - - 1092.49
        - 0.0698
      - - 469.88
        - 0.0688
      - - 81.23
        - 0.0573
      - - 1849.78
        - 0.1126
      - - 22.38
        - 0.0359
      - - 1603.79
        - 0.2908
      - - 474.78
        - 0.2286
      - - 288.11
        - 0.1756
      - - 2185.6
        - 0.0673
      - - 219.58
        - 0.0732
      - - 215.2
        - 0.1667
      - - 1945.84
        - 0.1004
      - - 763.46
        - 0.0783
      - - 802.48
        - 0.0435
      - - 1467.1
        - 0.1212
      - - 115.3
        - 0.05
      - - 1330.9
        - 0.1361
      - - 64.71
        - 0.1446
      - - 207.25
        - 0.0984
      - - 632.87
        - 0.0212
      - - 104.44
        - 0.0211
      - - 172.78
        - 0.0297
      - - 971.47
        - 0.0542
      - - 633.48
        - 0.0552
      - - 129.79
        - 0.0789
      - - 338.35
        - 0.2324
      - - 116.13
        - 0.0652
      - - 53.22
        - 0.2759
      - - 176.87
        - 0.0214
      - - 18.23
        - 0.1058
      - - 1223.57
        - 0.1762
      - - 73.32
        - 0.1622
      - - 2329.52
        - 0.7596
      - - 211.84
        - 0.1152
      - - 508.47
        - 0.0152
      - - 1723.46
        - 0.042
      - - 1493.27
        - 0.3193
      - - 197.76
        - 0.0596
      - - 1056.86
        - 0.025
      - - 43.59
        - 0.2114
    - label: Three eccentric underluminous binaries
      color: '#00838F'
      style: points
      points:
      - - 72.41
        - 0.3504
      - - 4.971
        - 0.4306
      - - 33.57
        - 0.4088
---

## Evidence

When a close binary evolves through a shared gas envelope to form a white dwarf, aerodynamic drag rapidly circularizes the orbit. Across 243 curated Gaia DR4 white-dwarf primaries, zero systems sit below 150 days with eccentricity exceeding 0.15 at three standard deviations. That null sets a 95 percent upper limit of 1.2 percent inside the circularization desert.

We screened 2,625 Gaia DR4 stars flagged with candidate underluminous companions against that 150-day desert. Three eccentric systems show strong agreement between Gaia's astrometric orbits (`Orbital` and `OrbitalAlternative`, which share astrometry) and Gaia's separate radial-velocity spectrometer orbits (`SB1`). All three companions emit 15 to 23 times less optical light than a single main-sequence star of the same dynamical mass.

- **TYC 2969-920-1 (lead target):** Astrometry yields a 72.41-day orbit with eccentricity 0.350 ± 0.020, significance 79.1, and goodness of fit -0.46. Thirty-three RVS spectra agree closely at period 72.53 days, eccentricity 0.366 ± 0.023, and velocity amplitude 28.69 km/s. The 0.893 solar mass G host orbits a 0.727 solar mass companion whose optical flux ratio is 0.0195, roughly 15 times fainter than a single K3 dwarf.
- **HD 132375 B (HJ 243B):** RVS spectroscopy across 46 transits measures a 4.9707-day orbit with eccentricity 0.431 ± 0.017 and velocity amplitude 64.21 km/s. Its goodness of fit of 5.48 is borderline. Astrometry agrees at period 4.9708 days, eccentricity 0.455 ± 0.039, and inclination 68.4 degrees. Its 0.565 solar mass companion shows a flux ratio of 0.0217, roughly 22 times fainter than a single K7 or M0 dwarf. This star matches the ROSAT X-ray source `[ZEH2003] RX J1457.1+3529 2`, and 972 ZTF g-band epochs reveal a 2.88-day rotation wave with zero short-period eclipses.
- **TYC 2483-762-1:** Astrometry gives a 33.57-day orbit with eccentricity 0.409 ± 0.066 and goodness of fit -1.43 at 183.9 pc. Twenty-two RVS epochs confirm the orbit at period 33.58 days and eccentricity 0.385 ± 0.030. Its 0.485 solar mass companion around a 0.943 solar mass primary has a flux ratio of 0.0022, roughly 23 times fainter than an M1 dwarf.

## Measured

| Target | Gaia DR4 Source ID | Coordinates (deg) | d (pc) | Period (d) | Eccentricity (Astro / SB1) | Primary / Companion Mass (Msun) | G Flux Ratio |
| :--- | :--- | :--- | ---: | ---: | :--- | :--- | ---: |
| **TYC 2969-920-1** | `973285704338999040` | `111.1907, +44.2564` | 154.2 | 72.412 ± 0.022 | 0.350 ± 0.020 / 0.366 ± 0.023 | 0.893 / 0.727 [0.690-0.763] | 0.0195 |
| **HD 132375 B** | `1293268258314305024` | `224.2809, +35.4946` | 88.4 | 4.9707 ± 0.0001 | 0.455 ± 0.039 / 0.431 ± 0.017 | 0.641 / 0.565 [0.546-0.584] | 0.0217 |
| **TYC 2483-762-1** | `709225479983962752` | `127.0198, +32.0865` | 183.9 | 33.571 ± 0.009 | 0.409 ± 0.066 / 0.385 ± 0.030 | 0.943 / 0.485 [0.450-0.520] | 0.0022 |

Full Gaia DR4 astrometric and spectroscopic solutions plus the 243-star white-dwarf background table are stored in `findings/code/gaia-dr4-three-eccentric-underluminous-binaries/catalog.csv` and `wd_primaries_background.csv`.

## Inferred

Gaia astrometry and optical flux ratios fit two distinct physical models for TYC 2969-920-1 and HD 132375 B. Two low-mass red dwarfs together emit far less optical light than one heavier star of equal combined mass.

- **TYC 2969-920-1:** A flux ratio of 0.0195 matches either an unresolved pair of two 0.36 solar mass M dwarfs or a post-interaction 0.73 solar mass white dwarf. An M-dwarf inner pair predicts an optical flux ratio near 0.03 and a 15 percent K-band infrared excess. A cool white dwarf predicts near-zero K-band excess and possible barium enrichment, mirroring eccentric barium-star binaries near 80 to 200 days.
- **HD 132375 B:** Holding eccentricity 0.43 at a 4.97-day period conflicts with the empirical 0.2 Gyr circularization cutoff of Meibom and Mathieu if the system exceeds 1 Gyr in age. Standard Zahn convective equilibrium tides instead predict damping times above 10 Gyr. Its 2.88-day rotation sits between the 2.22-day Hut pseudo-synchronous period and the 4.97-day orbit, matching partial tidal spin-up. A compact hierarchical triple pairing the K4 primary with an unresolved 0.28 + 0.28 solar mass M-dwarf pair is our lead hypothesis. Mardling-Aarseth stability permits an inner period below 0.67 days, and the 68.4-degree inclination prevents inner eclipses. Rapid inner orbital motion would also smear M-dwarf lines out of Gaia spectra, while active M dwarfs naturally explain the ROSAT X-ray emission. The neighboring F7 star HD 132375 A at 1,588 AU projected separation cannot pump eccentricity via Kozai-Lidov oscillations. Its Kozai timescale near 50 billion years exceeds the age of the universe, and general-relativistic precession (18.8 kyr) plus static tides quench it by three millionfold. In addition, star A's Gaia radial velocity (-18.76 km/s) differs by 2.88 km/s from star B's systemic velocity (-21.64 km/s), exceeding the 1.64 km/s escape speed at 1,588 AU.
- **TYC 2483-762-1:** An optical flux ratio of 0.0022 sits far below both a single M1 dwarf (near 0.05) and an equal M-dwarf pair. That faintness favors a cool 0.485 solar mass white dwarf formed through stable mass transfer.

## Confidence

High that all three systems are genuine eccentric binaries hosting severely underluminous companions, given concordant Gaia astrometric and RVS orbital solutions. On HD 132375 B, the SB1 goodness of fit of 5.48 is borderline and warrants ground radial velocities. Separating cool white dwarfs from tight M-dwarf inner pairs requires infrared, ultraviolet, and spectroscopic measurements.

## Left out

Two additional eccentric candidates from the same catalog were withheld because their companions sit within a factor of two to three of a single M1 dwarf's optical light. These are TYC 2405-566-1 at 84.1 days (flux ratio 0.0099) and BD+35 1543 at 60.8 days (flux ratio 0.0268). We also removed BD+38 1670 (a known twin main-sequence binary misflagged by Gaia's k1_a0 filter) and TYC 6808-737-1 (a published post-common-envelope binary from Yamaguchi et al. 2024). Four apparent eccentric red giants in Gaia DR4's SB2 table were also rejected as sparse-epoch aliasing artifacts, including TYC 4612-21-1, which Gaia's own eclipsing-binary catalog shows is circular at 9.663 days.

## Open questions

1. Calibrated K-band and W1 infrared photometry on TYC 2969-920-1 and HD 132375 B will separate an M+M inner pair from a cool white dwarf. An M+M pair adds 15 to 20 percent infrared excess, whereas a cool white dwarf adds near zero.
2. High-resolution optical spectroscopy of TYC 2969-920-1 can test for barium and s-process enrichment produced by past asymptotic giant branch mass transfer.
3. Photometry of HD 132375 B at 0.3 to 0.67 days can search for rotational signals from tidally locked inner M dwarfs. Multi-epoch radial velocities of HD 132375 A will test whether star A is physically bound and measure the system age.

## Reproduce

Run `python3 findings/code/gaia-dr4-three-eccentric-underluminous-binaries/verify.py` to check the zero-breach 243-star white-dwarf desert, all three Gaia orbits, and the HD 132375 B stability and relativistic precession numbers. Pass `--live` to confirm companion masses and flux ratios directly from ESA Gaia DR4 TAP.
