---
id: gaia-dr4-six-eccentric-heartbeat-binaries
name: Six extreme-eccentricity heartbeat and eclipsing binaries
batch_count: 6
short_description: Six newly detected eccentric Gaia DR4 binaries showing repeating tidal heartbeats or
  eclipses in TESS light curves.
claim: Six previously unreported Gaia DR4 binaries with eccentricities above 0.80 produce repeating tidal
  pulses or eclipses in TESS photometry at their Gaia periastron times. Four systems display tidal heartbeats,
  including an evolved subgiant and a candidate 60th-harmonic tidal pulsator, and two produce repeating
  eclipses.
claim_type: new discovery
kind: heartbeat-binary
moving: false
known_host: true
discoverer: Jacob West-Roberts (@jwestrob)
discovered_date: '2026-12-13'
credit:
  observed_by: ESA Gaia Mission (DR4) and NASA TESS Mission (SPOC and TESS-SPOC)
  discovered_by: Jacob West-Roberts (@jwestrob)
  measured_by: "Jacob West-Roberts (@jwestrob), with AI agents (Antigravity / Gemini, Claude, Codex)"
data:
  survey: Gaia DR4 NSS and TESS
  release: Gaia DR4 nss_two_body_orbit and public TESS SPOC / TESS-SPOC light curves (Sectors 1 to 90)
  usage_rules: Public archive data (ESA Gaia Archive and STScI AWS S3)
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: dss2
  blink_surveys:
  - dss2
  - unwise
  figure: findings/assets/gaia-dr4-six-eccentric-heartbeat-binaries/figure.webp
  figure_caption: Phase-folded raw TESS light curves for all six newly identified Gaia DR4 eccentric binaries
    centered on Gaia periastron (dashed line). Teal curves trace binned median tidal heartbeats with fitted
    Kumar equilibrium-tide models in black; orange curves trace repeating chord and long-period eclipses.
coords:
  ra_deg: 163.66883
  dec_deg: -41.74887
  epoch_mjd: null
identifiers:
- CD-41 6214
- TIC 158406087
- Gaia DR4 5390050335756327040
- CD-30 6294
- TIC 56413089
- Gaia DR4 5643495084591536640
- TYC 4487-1607-1
- TIC 401293617
- Gaia DR4 2228018171749047936
- TYC 4443-534-1
- TIC 394120110
- Gaia DR4 2265260932683470976
- TYC 661-526-1
- TIC 59002595
- Gaia DR4 36929370059190656
- CD-61 1574
- TIC 349055915
- Gaia DR4 5287097942445445888
summary_rows:
- label: CD-41 6214 (lead)
  value: P = 39.54 d, e = 0.815
  dim: +7.4 ppt pulse across 4 cycles; candidate 60th-harmonic TEO
- label: CD-30 6294
  value: P = 49.64 d, e = 0.866
  dim: -1.4 / +1.0 ppt bipolar heartbeat across 4 cycles; G = 9.24
- label: TYC 4487-1607-1
  value: P = 66.79 d, e = 0.801
  dim: +3.1 / -3.2 ppt asymmetric heartbeat across 4 cycles
- label: TYC 4443-534-1
  value: P = 139.8 d, e = 0.819
  dim: -15 ppt evolved subgiant heartbeat across 6 cycles
- label: TYC 661-526-1
  value: P = 22.48 d, e = 0.816
  dim: -70 ppt chord transit (4/4) + +5 ppt tidal wing (5 cycles)
- label: CD-61 1574
  value: P = 226.03 d, e = 0.804
  dim: -98 ppt eclipses (6/6 over 7 yr); refines Gaia period 10x
known_check:
  date: '2026-12-13'
  sources:
  - SIMBAD
  - AAVSO VSX
  - Prsa et al. (2022) TESS Eclipsing Binary Catalog (J/ApJS/258/16)
  - Fetherolf et al. (2023) TESS Variability Catalog (J/ApJS/268/4)
  - Gaia DR4 NSS two-body orbits
  - Skydex findings index
  result: Zero prior heartbeat or eclipsing binary reports across all six systems in SIMBAD, VSX, Prsa
    et al. (2022), and Skydex. Fetherolf et al. (2023) logged a 0.659009-day period on CD-41 6214 (matching
    P_orb/60.0008) and a 12.43-day period on CD-61 1574 without identifying either binary's periastron
    heartbeat or eclipses.
reproduce:
  command: python3 findings/code/gaia-dr4-six-eccentric-heartbeat-binaries/verify.py
  files:
  - path: findings/code/gaia-dr4-six-eccentric-heartbeat-binaries/verify.py
    label: Verification script checking phase-folded signals, Roche fractions, and optional live Gaia
      DR4 TAP orbits
  - path: findings/code/gaia-dr4-six-eccentric-heartbeat-binaries/catalog.csv
    label: Full Gaia DR4 orbital, stellar, Roche-lobe, and TESS parameters for all 6 discoveries plus
      2 controls
  - path: findings/code/gaia-dr4-six-eccentric-heartbeat-binaries/phase_curves.csv
    label: Binned phase-folded raw TESS median light curves around Gaia periastron for all 6 systems
  data_inputs: Public Gaia DR4 nss_two_body_orbit and nss_masses tables via ESA TAP and public TESS SPOC
    / TESS-SPOC FITS light curves via STScI AWS S3 (s3://stpubdata).
reported_to: not yet
viewer_data:
  export_pill: 'CD-41 6214: +7.4 ppt tidal pulse locked to Gaia DR4 periastron'
  plot:
    mode: phase
    title: 'Lead system CD-41 6214 (P = 39.54 d, e = 0.815): 4-cycle TESS heartbeat'
    x_label: Hours from Gaia DR4 periastron
    y_label: Relative flux change (ppt)
    y_ref: 0.0
    series:
    - label: Binned TESS median (4 cycles)
      color: '#00838F'
      style: line+points
      points:
      - - -39.24
        - -0.983
      - - -38.02
        - -0.772
      - - -36.79
        - -0.366
      - - -35.57
        - -0.19
      - - -34.34
        - 0.175
      - - -33.11
        - 0.15
      - - -31.89
        - 0.209
      - - -30.66
        - 0.405
      - - -29.43
        - -0.268
      - - -28.21
        - -0.313
      - - -26.98
        - -0.848
      - - -25.75
        - -0.894
      - - -24.53
        - -1.165
      - - -23.3
        - -1.104
      - - -22.07
        - -0.698
      - - -20.85
        - -0.69
      - - -19.62
        - -0.437
      - - -18.4
        - 0.034
      - - -17.17
        - 0.281
      - - -15.94
        - 0.592
      - - -14.72
        - 0.424
      - - -13.49
        - 0.563
      - - -12.26
        - 0.472
      - - -11.04
        - 0.542
      - - -9.81
        - 0.762
      - - -8.58
        - 1.137
      - - -7.36
        - 1.87
      - - -6.13
        - 2.858
      - - -4.91
        - 3.898
      - - -3.68
        - 5.023
      - - -2.45
        - 6.333
      - - -1.23
        - 6.944
      - - 0.0
        - 7.349
      - - 1.23
        - 7.212
      - - 2.45
        - 6.516
      - - 3.68
        - 5.185
      - - 4.91
        - 3.424
      - - 6.13
        - 2.398
      - - 7.36
        - 0.641
      - - 8.58
        - -0.061
      - - 9.81
        - -0.399
      - - 11.04
        - -0.423
      - - 12.26
        - -0.437
      - - 13.49
        - -0.475
      - - 14.72
        - -0.596
      - - 15.94
        - -0.71
      - - 17.17
        - -1.062
      - - 18.4
        - -1.185
      - - 19.62
        - -1.54
      - - 20.85
        - -1.934
      - - 22.07
        - -1.972
      - - 23.3
        - -1.841
      - - 24.53
        - -1.463
      - - 25.75
        - -0.895
      - - 26.98
        - -0.125
      - - 28.21
        - 0.135
      - - 29.43
        - 0.393
      - - 30.66
        - 0.445
      - - 31.89
        - 0.37
      - - 33.11
        - 0.374
      - - 34.34
        - 0.182
      - - 35.57
        - 0.035
      - - 36.79
        - -0.226
      - - 38.02
        - -0.356
      - - 39.24
        - -0.373
    - label: Kumar (1995) equilibrium tide
      color: '#171b1f'
      style: line
      points:
      - - -39.86
        - -0.221
      - - -38.96
        - -0.229
      - - -38.07
        - -0.238
      - - -37.17
        - -0.248
      - - -36.27
        - -0.259
      - - -35.38
        - -0.27
      - - -34.48
        - -0.282
      - - -33.59
        - -0.295
      - - -32.69
        - -0.31
      - - -31.8
        - -0.325
      - - -30.9
        - -0.342
      - - -30.0
        - -0.36
      - - -29.11
        - -0.379
      - - -28.21
        - -0.399
      - - -27.32
        - -0.42
      - - -26.42
        - -0.443
      - - -25.53
        - -0.467
      - - -24.63
        - -0.491
      - - -23.74
        - -0.516
      - - -22.84
        - -0.542
      - - -21.94
        - -0.566
      - - -21.05
        - -0.59
      - - -20.15
        - -0.61
      - - -19.26
        - -0.626
      - - -18.36
        - -0.636
      - - -17.47
        - -0.636
      - - -16.57
        - -0.623
      - - -15.67
        - -0.591
      - - -14.78
        - -0.536
      - - -13.88
        - -0.448
      - - -12.99
        - -0.32
      - - -12.09
        - -0.139
      - - -11.2
        - 0.105
      - - -10.3
        - 0.427
      - - -9.4
        - 0.839
      - - -8.51
        - 1.352
      - - -7.61
        - 1.969
      - - -6.72
        - 2.689
      - - -5.82
        - 3.495
      - - -4.93
        - 4.353
      - - -4.03
        - 5.212
      - - -3.13
        - 6.005
      - - -2.24
        - 6.657
      - - -1.34
        - 7.093
      - - -0.45
        - 7.259
      - - 0.45
        - 7.129
      - - 1.34
        - 6.714
      - - 2.24
        - 6.061
      - - 3.13
        - 5.24
      - - 4.03
        - 4.333
      - - 4.93
        - 3.414
      - - 5.82
        - 2.546
      - - 6.72
        - 1.769
      - - 7.61
        - 1.107
      - - 8.51
        - 0.565
      - - 9.4
        - 0.138
      - - 10.3
        - -0.185
      - - 11.2
        - -0.421
      - - 12.09
        - -0.584
      - - 12.99
        - -0.69
      - - 13.88
        - -0.752
      - - 14.78
        - -0.781
      - - 15.67
        - -0.786
      - - 16.57
        - -0.774
      - - 17.47
        - -0.75
      - - 18.36
        - -0.719
      - - 19.26
        - -0.683
      - - 20.15
        - -0.645
      - - 21.05
        - -0.606
      - - 21.94
        - -0.568
      - - 22.84
        - -0.531
      - - 23.74
        - -0.496
      - - 24.63
        - -0.462
      - - 25.53
        - -0.431
      - - 26.42
        - -0.402
      - - 27.32
        - -0.376
      - - 28.21
        - -0.351
      - - 29.11
        - -0.328
      - - 30.0
        - -0.308
      - - 30.9
        - -0.289
      - - 31.8
        - -0.272
      - - 32.69
        - -0.256
      - - 33.59
        - -0.242
      - - 34.48
        - -0.229
      - - 35.38
        - -0.217
      - - 36.27
        - -0.206
      - - 37.17
        - -0.196
      - - 38.07
        - -0.187
      - - 38.96
        - -0.179
      - - 39.86
        - -0.172
---

## Evidence

When two stars follow a highly elongated orbit, gravity stretches the brighter star briefly at closest approach, called periastron. That tidal distortion alters the star's projected shape and temperature, producing a sharp brightness pulse known as a heartbeat signal. On steep viewing angles, the two stars can also cross in front of one another near closest approach and cause repeating eclipses.

Folding TESS brightness measurements on Gaia DR4 periastron times provides an independent physical test, because Gaia measures these orbits strictly from stellar motion and radial velocities. We screened 3,600 clean Gaia DR4 orbits with eccentricities of at least 0.80 against archival TESS and ZTF light curves. Across 1,749 binaries with valid 500-shift phase tests, raw TESS light-curve and centroid checks confirmed six previously unreported systems across four to six cycles each.

Our screening pipeline passed all 13 calibration checks, including recovery of the in-sample benchmark HD 45618. It also blindly recovered the known heartbeat binary HD 204751 (PMAK V77) out of sample, matching its cataloged orbital period to 0.10 standard deviations.

- **CD-41 6214 (lead system):** Four TESS passages between 2019 and 2025 repeat a single brightening peak of +7.4 parts per thousand at phase +0.0003. A previously logged 0.659009-day TESS period equals the 39.541-day Gaia orbital period divided by 60.0008 (Fetherolf et al. 2023). That integer match flags a candidate 60th-harmonic tidally excited oscillation, with roughly a 10 percent chance of coincidence at the quoted precision.
- **CD-30 6294:** Four TESS passages around this bright F star repeat a bipolar pulse dipping by 1.4 and rising by 1.0 parts per thousand at periastron. The sharp dip falls near the predicted conjunction phase, so short-cadence data can test for a brief grazing transit on top of the tide.
- **TYC 4487-1607-1:** Four TESS cycles display an asymmetric pulse of +3.1 and -3.2 parts per thousand with zero prior literature references. The measured peak and dip closely match the +0.69 to -0.61 shape predicted from Gaia's orbital orientation.
- **TYC 4443-534-1:** Six TESS passages over six years show a deep evolved subgiant heartbeat rising by 4 to 6 and dipping by 13 to 16 parts per thousand. The observed 2.9-to-1 dip and peak ratio matches Gaia's geometric tidal prediction of 2.8 to 1. In Sectors 58 and 74, TESS-SPOC pixel centroids shift by under one standard deviation during periastron, localizing the signal directly to the target star.
- **TYC 661-526-1:** Four covered orbital cycles show identical 70 parts per thousand chord eclipses at phase -0.0087, matching Gaia's predicted conjunction at phase -0.0116. Five covered cycles also show a +5 parts per thousand tidal brightening wing immediately after periastron. Gaia's 81.4-degree inclination gives an impact parameter of 0.74 to 0.84 stellar radii, establishing a full chord transit.
- **CD-61 1574:** Six identical 98 parts per thousand eclipses span seven years of TESS coverage across 42 sectors. Timing all six eclipses refines the orbital period tenfold to 226.032 days, within 0.19 standard deviations of Gaia's spectroscopic period. The eclipse occurs at phase -0.0211, where the stars sit near 1.6 times their closest separation.

## Measured

| Target | Gaia DR4 Source ID | Coordinates (deg) | G (mag) | Period (d) | Eccentricity | Cycles | TESS Signal (ppt) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | :--- |
| **CD-41 6214** | `5390050335756327040` | `163.6688, -41.7489` | 10.36 | 39.5411 ± 0.0026 | 0.8148 ± 0.0084 | 4 | +7.4 / -1.9 heartbeat; P/60.0008 TEO candidate |
| **CD-30 6294** | `5643495084591536640` | `126.9561, -30.5874` | 9.24 | 49.6419 ± 0.0057 | 0.8664 ± 0.0039 | 4 | -1.4 / +1.0 bipolar heartbeat |
| **TYC 4487-1607-1** | `2228018171749047936` | `357.1263, +72.5843` | 9.46 | 66.7889 ± 0.0097 | 0.8013 ± 0.0180 | 4 | +3.1 / -3.2 asymmetric heartbeat |
| **TYC 4443-534-1** | `2265260932683470976` | `287.9513, +74.6046` | 11.24 | 139.8448 ± 0.1346 | 0.8187 ± 0.0141 | 6 | +5 / -15 subgiant heartbeat |
| **TYC 661-526-1** | `36929370059190656` | `57.1643, +12.0123` | 10.37 | 22.4757 ± 0.0022 | 0.8157 ± 0.0330 | 5 | -70 chord transit (4/4) + +5 tidal wing |
| **CD-61 1574** | `5287097942445445888` | `107.3854, -61.5442` | 9.31 | 226.0500 ± 0.0960 | 0.8035 ± 0.0063 | 6 | -98 eclipses (6/6; P_ecl = 226.032 d) |

Full orbital elements, stellar properties, Roche fill fractions, benchmark controls, and binned phase curves are stored in `findings/code/gaia-dr4-six-eccentric-heartbeat-binaries/catalog.csv` and `phase_curves.csv`.

## Inferred

All six stars stay detached at closest approach, filling 17 to 60 percent of their periastron Roche lobes. Primordial orbital eccentricity can survive over stellar lifetimes in every system. TYC 4443-534-1 is a cool evolved subgiant at 5,145 K with a radius of 4.5 to 5.5 solar radii. Its survival at 3.8 to 4.6 stellar radii requires reduced convective tidal viscosity, because the 10.8-day periastron passage is much shorter than the star's convective turnover time.

The nearly pure brightening pulse of CD-41 6214 points to a viewing inclination near or below 40 degrees. On TYC 661-526-1, the 70 parts per thousand eclipse depth implies a radius ratio of at least 0.26, slightly larger than expected for a 0.43 solar mass main-sequence dwarf.

## Confidence

High that all six photometric features are real astrophysical signals tied to their Gaia DR4 orbits. Every signal repeats across four to six TESS cycles at the exact phase predicted independently from astrometry and spectroscopy. Aperture crowding fractions leave nearby field stars too faint to mimic the eclipses. The 60th-harmonic oscillation on CD-41 6214 is a candidate requiring harmonic phase analysis across individual TESS sectors.

## Left out

Two single-event eclipse candidates from the same sweep await a second covered passage. CD-22 2855 (e = 0.895, P = 112.35 d) shows one 154.5 parts per thousand eclipse at conjunction, while its second TESS visit started after predicted egress near a sector edge. Gaia DR4 2033166431962619392 (e = 0.854, P = 605.4 d) shows a 17-exposure color-reddened ZTF eclipse on MJD 58704. Its TESS Sector 81 dips were rejected as earthshine artifacts next to spacecraft gaps. We also removed QLP zero-flux glitches on TYC 7004-914-1 and UCAC4 103-109282, TESS sector-edge ramps, the delta Scuti pulsator V0540 Vel (deferred for pulsation subtraction), and the spotted rotator PM J08564-2241.

## Open questions

1. High-cadence TESS Fourier analysis of CD-41 6214 can test whether its 0.659009-day oscillation stays phase-locked to periastron as a true 60th-harmonic tidally excited mode.
2. Two-minute TESS photometry paired with equilibrium-tide fits can test whether CD-30 6294 has a brief grazing transit and whether TYC 4443-534-1 shows a shallow companion occultation inside its dip.
3. Ground spectroscopy of TYC 661-526-1 will measure its reddened temperature directly and determine whether its outer envelope is radiative or convective.

## Reproduce

Run `python3 findings/code/gaia-dr4-six-eccentric-heartbeat-binaries/verify.py` to check all six phase-folded TESS amplitudes, Roche fill fractions, and the CD-41 6214 harmonic ratio from the bundled tables. Pass `--live` to verify all six orbital solutions directly against the ESA Gaia DR4 TAP archive.
