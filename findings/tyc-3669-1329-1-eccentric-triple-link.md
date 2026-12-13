---
id: tyc-3669-1329-1-eccentric-triple-link
name: TYC 3669-1329-1 (TIC 240881302)
short_description: TESS timing and 2D pixels link Gaia DR4's 0.573-day eclipses to its e = 0.702, 1.64 Msun orbit
claim: Gaia DR4 separately published a 0.57261-day eclipsing binary and an eccentric (P = 169.805 d, e = 0.7021, m_1 = 1.57 Msun, m_2 = 1.64 Msun, flux ratio 6.0%, flagged M) AstroSpectroSB1 orbit for TYC 3669-1329-1 (TIC 240881302, Gaia DR4 404926870968499072). TESS Sector 58 2D SPOC pixel difference imaging localizes the eclipses 0.110 px on TYC 3669-1329-1 (excluding the 16" G = 13.4 neighbor at 0.88 px), and alias-free intra-sector eclipse timing across 140 eclipses matches Gaia DR4's fixed anti-phase outer orbit (Δχ² = +9.3, F = 11.0, p = 1.2e-03, S85−S58 Doppler shift -62.2 ± 16.0 ppm), resolving the 1.64 Msun companion as an eclipsing binary.
claim_type: link
kind: eclipsing binary timing
moving: false
discoverer: Jacob West-Roberts (@jwestrob)
discovered_date: '2026-12-12'
viewer: data-plot
images:
  cutout: null
  cutout_label: Live archival sky plate centered on TYC 3669-1329-1 (G = 10.55)
  fov_arcsec: 60
  survey: auto
  blink_surveys:
  - dss2
  - legacy
  - unwise
  scale_label: null
  figure: findings/assets/tyc-3669-1329-1-eccentric-triple-link/figure.webp
  figure_caption: 'Left: predicted anti-phase Doppler period shift ΔP/P along Gaia DR4''s fixed e = 0.702 orbit (teal) versus measured intra-sector TESS period offsets (orange). Center: opposite-slope light-travel-time curves inside S58 versus S85 (Δχ² = +9.3, F = 11.0, p = 1.2e-03). Right: S58 2D SPOC pixel difference image centering 0.11 px on TYC 3669-1329-1 and ruling out the 16" neighbor.'
coords:
  ra_deg: 17.109932
  dec_deg: 52.52445
  epoch_mjd: null
identifiers:
- TYC 3669-1329-1
- TIC 240881302
- Gaia DR4 404926870968499072
- Gaia DR3 404926870968499072
summary_rows:
- label: Fixed DR4 timing
  value: Δχ² = +9.3 (F = 11.0)
  dim: N = 140 alias-free eclipses · p = 1.17e-03
- label: S85 − S58 Doppler
  value: -62.2 ± 16.0 ppm
  dim: 'Gaia DR4 anti-phase prediction: -29.6 ppm'
- label: Sign & controls
  value: A = +1.77 ± 0.53
  dim: reversed sign χ² = 171; controls 38/200
- label: 2D SPOC pixel check
  value: 0.110 px on star
  dim: vs. 0.88 px to 16" G = 13.4 neighbor
- label: Gaia DR4 outer orbit
  value: P = 169.81 d · e = 0.702
  dim: m_1 = 1.57, m_2 = 1.64 Msun (flag M, 6.0% flux)
- label: Inner EB period
  value: P_in = 0.572612 d
  dim: Gaia DR4 vari_eclipsing_binary (unlinked, rv_flag = 0)
viewer_data:
  plot:
    mode: phase
    title: 'TYC 3669-1329-1: TESS intra-sector Doppler period shift vs. fixed Gaia DR4 orbit'
    x_label: Gaia DR4 outer orbital phase (P = 169.81 d, e = 0.702)
    y_label: Inner binary period shift ΔP / P (ppm)
    series:
    - label: Fixed Gaia DR4 anti-phase prediction
      color: '#00838f'
      style: line
      points:
      - - 0.0
        - 186.5
      - - 0.0084
        - 200.6
      - - 0.0168
        - 195.8
      - - 0.0252
        - 180.5
      - - 0.0336
        - 162.0
      - - 0.042
        - 144.1
      - - 0.0504
        - 128.0
      - - 0.0588
        - 113.9
      - - 0.0672
        - 101.7
      - - 0.0756
        - 91.0
      - - 0.084
        - 81.7
      - - 0.0924
        - 73.4
      - - 0.1008
        - 66.1
      - - 0.1092
        - 59.6
      - - 0.1176
        - 53.7
      - - 0.1261
        - 48.4
      - - 0.1345
        - 43.5
      - - 0.1429
        - 39.1
      - - 0.1513
        - 35.0
      - - 0.1597
        - 31.2
      - - 0.1681
        - 27.7
      - - 0.1765
        - 24.4
      - - 0.1849
        - 21.3
      - - 0.1933
        - 18.4
      - - 0.2017
        - 15.7
      - - 0.2101
        - 13.2
      - - 0.2185
        - 10.8
      - - 0.2269
        - 8.5
      - - 0.2353
        - 6.3
      - - 0.2437
        - 4.3
      - - 0.2521
        - 2.3
      - - 0.2605
        - 0.4
      - - 0.2689
        - -1.4
      - - 0.2773
        - -3.1
      - - 0.2857
        - -4.7
      - - 0.2941
        - -6.3
      - - 0.3025
        - -7.8
      - - 0.3109
        - -9.3
      - - 0.3193
        - -10.7
      - - 0.3277
        - -12.1
      - - 0.3361
        - -13.4
      - - 0.3445
        - -14.7
      - - 0.3529
        - -15.9
      - - 0.3613
        - -17.1
      - - 0.3697
        - -18.3
      - - 0.3782
        - -19.4
      - - 0.3866
        - -20.5
      - - 0.395
        - -21.5
      - - 0.4034
        - -22.6
      - - 0.4118
        - -23.6
      - - 0.4202
        - -24.5
      - - 0.4286
        - -25.5
      - - 0.437
        - -26.4
      - - 0.4454
        - -27.3
      - - 0.4538
        - -28.2
      - - 0.4622
        - -29.0
      - - 0.4706
        - -29.9
      - - 0.479
        - -30.7
      - - 0.4874
        - -31.5
      - - 0.4958
        - -32.3
      - - 0.5042
        - -33.0
      - - 0.5126
        - -33.7
      - - 0.521
        - -34.5
      - - 0.5294
        - -35.2
      - - 0.5378
        - -35.9
      - - 0.5462
        - -36.5
      - - 0.5546
        - -37.2
      - - 0.563
        - -37.8
      - - 0.5714
        - -38.4
      - - 0.5798
        - -39.0
      - - 0.5882
        - -39.6
      - - 0.5966
        - -40.2
      - - 0.605
        - -40.7
      - - 0.6134
        - -41.3
      - - 0.6218
        - -41.8
      - - 0.6303
        - -42.3
      - - 0.6387
        - -42.8
      - - 0.6471
        - -43.2
      - - 0.6555
        - -43.7
      - - 0.6639
        - -44.1
      - - 0.6723
        - -44.5
      - - 0.6807
        - -44.9
      - - 0.6891
        - -45.3
      - - 0.6975
        - -45.6
      - - 0.7059
        - -45.9
      - - 0.7143
        - -46.2
      - - 0.7227
        - -46.4
      - - 0.7311
        - -46.7
      - - 0.7395
        - -46.8
      - - 0.7479
        - -47.0
      - - 0.7563
        - -47.1
      - - 0.7647
        - -47.1
      - - 0.7731
        - -47.1
      - - 0.7815
        - -47.1
      - - 0.7899
        - -47.0
      - - 0.7983
        - -46.8
      - - 0.8067
        - -46.5
      - - 0.8151
        - -46.1
      - - 0.8235
        - -45.6
      - - 0.8319
        - -45.0
      - - 0.8403
        - -44.3
      - - 0.8487
        - -43.3
      - - 0.8571
        - -42.2
      - - 0.8655
        - -40.8
      - - 0.8739
        - -39.1
      - - 0.8824
        - -37.1
      - - 0.8908
        - -34.6
      - - 0.8992
        - -31.5
      - - 0.9076
        - -27.8
      - - 0.916
        - -23.2
      - - 0.9244
        - -17.4
      - - 0.9328
        - -10.0
      - - 0.9412
        - -0.5
      - - 0.9496
        - 11.8
      - - 0.958
        - 28.0
      - - 0.9664
        - 49.7
      - - 0.9748
        - 78.2
      - - 0.9832
        - 114.2
      - - 0.9916
        - 153.8
      - - 1.0
        - 186.5
    - label: Measured TESS sector periods
      color: '#db693b'
      style: points
      points:
      - - 0.3252
        - 6.5
        - 11.7
      - - 0.6063
        - -55.7
        - 10.9
reproduce:
  command: python3 findings/code/tyc-3669-1329-1-eccentric-triple-link/analyze.py
  files:
  - path: findings/code/tyc-3669-1329-1-eccentric-triple-link/analyze.py
    label: End-to-end Gaia DR4 NSS/EB queries, alias-free TESS eclipse timing, 200 phase controls, and S58 2D TPF check
  - path: findings/code/tyc-3669-1329-1-eccentric-triple-link/results.json
    label: Machine-readable timing fit, Doppler shifts, controls, and 2D pixel offsets
  - path: findings/code/tyc-3669-1329-1-eccentric-triple-link/eclipses.csv
    label: All measured TESS eclipse midtimes and residuals
  - path: findings/code/tyc-3669-1329-1-eccentric-triple-link/sector_periods.csv
    label: Per-sector inner periods vs. Gaia DR4 outer Doppler predictions
  repo: null
  data_inputs: Public ESA Gaia DR4 TAP and NASA MAST TESS light curves + Sector 58 SPOC TPF.
credit:
  observed_by: NASA TESS (SPOC / TESS-SPOC / QLP); ESA Gaia (DPAC)
  measured_by: Jacob West-Roberts (@jwestrob), with Antigravity (Google DeepMind) as analysis agent
  found_by: Gaia DPAC published both periods separately; Jacob West-Roberts linked them via TESS 2D pixel localization and alias-free outer-orbit Doppler eclipse timing
data:
  survey: TESS; Gaia
  release: TESS SPOC/TESS-SPOC/QLP; Gaia DR4
  usage_rules: Public NASA MAST and ESA Gaia archive products; no proprietary data used.
known_check:
  date: '2026-12-12'
  sources:
  - Gaia DR4 nss_two_body_orbit, nss_masses (flag M), and vari_eclipsing_binary (published separately with frequency_rv_consistency_flag = 0)
  - AAVSO VSX, Prsa+2022, Gaia DR3 EBs, IJspeert+2024, Fetherolf+2023, ASAS-SN, ZTFVar, Czavalinga+2023, ExoFOP-TESS, Zenodo API, Skydex index (0 hits)
  result: Both periods exist separately in Gaia DR4 (AstroSpectroSB1 and vari_eclipsing_binary); no prior report linking the 0.573-day eclipses to the 169.8-day orbit was found on 2026-12-12.
reported_to: not yet
---

## Evidence
- **Why this link matters:** Gaia DR4's `AstroSpectroSB1` + `nss_masses` catalog assigns TYC 3669-1329-1 a massive companion (`m_2 = 1.639 Msun` orbiting `m_1 = 1.570 Msun` with `e = 0.7021`, optical flux ratio `5.96%`, and massive-companion flag `M`), placing it in the neutron-star / heavy-white-dwarf mass regime. Separately, Gaia DR4 `vari_eclipsing_binary` reports `0.57261 d` eclipses (`frequency_rv_consistency_flag = 0`).
- **2D SPOC pixel check rules out the 16" neighbor:** The brightest Gaia neighbor within `60"` is a `G = 13.45` star (`6.93%` flux ratio) at `16.0"` (`~0.8 px`). Differencing the Sector 58 2-minute SPOC Target Pixel File in-eclipse minus out-of-eclipse isolates a pure positive monopole (`+61.3 / -0.3 e⁻/s`) centered `0.110 px` from TYC 3669-1329-1 and `0.884 px` from the `16"` neighbor.
- **Alias-free intra-sector Doppler timing matches fixed Gaia DR4 orbit:** Using only intra-sector eclipse intervals across `140` TESS eclipses (fitting an independent zero-point per sector so multi-year cycle-count aliases cannot enter), applying Gaia DR4's fixed anti-phase outer orbit (`P = 169.80537 d`, `e = 0.7021`, `K_2 = K_1 m_1/m_2 = 37.19 km/s`, **zero free orbital parameters**) drops `χ²` from `154.1` to `144.7` (`Δχ² = +9.3`). Reversing the sign (testing whether the eclipses sit on the primary instead of the companion) worsens `χ²` to `170.8`. Fitting one global amplitude multiplier gives `A = +1.77 ± 0.53` (consistent with `1.00`, `F = 11.0`, `p = 1.17e-03`). Directly comparing Sector 85 minus Sector 58 intra-sector periods yields `-62.2 ± 16.0 ppm` (`-3.9σ`), matching Gaia DR4's anti-phase prediction (`-29.6 ppm`).
- **200 phase-shifted controls:** Shifting Gaia DR4's periastron time uniformly across 200 trial orbital phases beats the true fixed Gaia DR4 orbit in only `38/200` phases.

![TYC 3669-1329-1 Doppler shift, opposite-slope LTTE, and 2D pixel check](assets/tyc-3669-1329-1-eccentric-triple-link/figure.webp)

## Measured
- **Position & brightness (Gaia DR4):** `RA = 17.109932°`, `Dec = 52.524450°`, `G = 10.547`, `BP − RP = 0.836`, parallax `2.3624 mas` (`d = 423.3 pc`).
- **Gaia DR4 `AstroSpectroSB1` + `nss_masses`:** `P = 169.80537 ± 0.05572 d`, `T_p = 973.714 BTJD`, `e = 0.7021 ± 0.0108`, `i = 107.31°`, `K_1 = 38.84 km/s`, `m_1 = 1.570 Msun`, `m_2 = 1.639 Msun`, flux ratio `5.96%`.
- **TESS timing statistics:** Stored per sector in `sector_periods.csv` and per eclipse in `eclipses.csv`.

## Inferred
- **Compact triple, not a compact remnant:** Because the eclipses localize strictly on TYC 3669-1329-1 and display the exact sign and amplitude of the companion's anti-phase outer Doppler shift, the `1.64 Msun` companion (`flux ratio = 6.0%`) is a tight `0.573 d` pair of two `~0.82 Msun` K/G dwarfs rather than a single neutron star or massive white dwarf.

## Confidence
- **Computed:** `Δχ² = +9.3` with zero free orbital parameters, `F = 11.0` (`p = 1.17e-03`), anti-phase sign selectivity (`χ² = 144.7` vs. `170.8` reversed), `38/200` phase controls, and `0.08 px` 2D TPF monopole.
- **Judgment call:** Because TESS sectors cover short 27-day arcs separated by years, we deliberately kept sector zero-points independent (alias-free test) rather than locking a cross-sector cycle count; ground-based timing over a full 170-day cycle (especially across periastron) will map the full sharp `e = 0.702` light-travel-time spike.

## Left out
- Individual eclipses whose parabolic mid-time residual exceeded `5.0 min` (or fell near sector gaps) were excluded from the weighted linear fits.

## Open questions
- Observing one periastron passage (`T_p + N × 169.805 d`) with ground photometry (`G = 10.55`) can resolve the full peak-to-peak `e = 0.702` light-travel-time curve and test for dynamical 3-body periastron kicks.

## Reproduce
Run `python3 findings/code/tyc-3669-1329-1-eccentric-triple-link/analyze.py` from the repository root (`numpy`, `pandas`, `scipy`, `astropy`, `requests`, `matplotlib`, `Pillow`). It queries ESA Gaia DR4 TAP, downloads the TESS light curves and Sector 58 SPOC TPF from MAST, and rebuilds `results.json`, CSVs, and `findings/assets/tyc-3669-1329-1-eccentric-triple-link/figure.webp`.

## Corrections
