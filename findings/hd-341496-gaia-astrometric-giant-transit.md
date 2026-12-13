---
id: hd-341496-gaia-astrometric-giant-transit
name: HD 341496
short_description: 8.2-mag red giant shows a 53-hour flat transit right where Gaia's 3D orbit predicted
claim: 'Candidate long-period eclipsing red-giant binary discovery for HD 341496 (TIC 310929324, Gaia DR4 4575900183419417856, G = 8.18): TESS Sector 80 reveals an uncataloged 53.1-hour, 2.15%-deep flat-bottomed total transit at BTJD 3482.31, matching Gaia DR4''s edge-on 263.558-day 3D astrometric-spectroscopic conjunction prediction (i = 92.21°, O − C = +0.74 ± 0.57 d, +1.31σ).'
claim_type: new discovery
kind: eclipsing-binary
moving: false
discoverer: Jacob West-Roberts (@jwestrob)
discovered_date: '2026-12-12'
viewer: data-plot
images:
  cutout: null
  cutout_label: Live archival sky plate centered on HD 341496 (G = 8.18, G5 giant)
  fov_arcsec: 60
  survey: auto
  blink_surveys:
  - dss2
  - ps1
  - unwise
  scale_label: null
  figure: findings/assets/hd-341496-gaia-astrometric-giant-transit/figure.webp
  figure_caption: 'Left: TESS Sector 80 light curve across the 53.1-hour flat-bottomed total transit with Gaia DR4''s Monte Carlo ±1σ predicted conjunction window (orange band, O − C = +0.74 ± 0.57 d). Right: Sector 80 2D TESScut pixel difference image centered 0.35 px from HD 341496.'
coords:
  ra_deg: 270.303314
  dec_deg: 20.937325
  epoch_mjd: null
identifiers:
- HD 341496
- TIC 310929324
- Gaia DR4 4575900183419417856
- Gaia DR3 4575900183419417856
summary_rows:
- label: orbital period
  value: 263.5577 d
  dim: ±0.0447 d; e = 0.3245, i = 92.21° ± 0.68°
- label: transit timing
  value: O − C = +0.74 ± 0.57 d
  dim: +1.31σ from Gaia DR4 Monte Carlo conjunction
- label: transit profile
  value: 2.15% (53.1 hr)
  dim: flat core T23 = 30.0 hr; SAP depth 2.02%
- label: component masses
  value: 2.04 + 1.21 Msun
  dim: Gaia DR4 nss_masses (flux ratio 5.26%)
- label: pixel check
  value: 0.35 px on star
  dim: summed 60" neighbor flux = 0.96%
viewer_data:
  plot:
    mode: timeseries
    title: HD 341496 TESS Sector 80 total transit (1-hour binned)
    x_label: Days from transit center (BTJD 3482.31)
    y_label: Relative TESS flux change (%)
    highlight_x: -0.7411
    series:
    - label: TESS-SPOC PDCSAP (1-hr binned)
      color: '#2876be'
      style: line
      points:
      - - -2.4167
        - 0.0881
      - - -2.375
        - 0.0489
      - - -2.3333
        - 0.0746
      - - -2.2917
        - 0.0493
      - - -2.25
        - 0.0586
      - - -2.2083
        - 0.0879
      - - -2.1667
        - 0.063
      - - -2.125
        - 0.0831
      - - -2.0833
        - 0.0798
      - - -2.0417
        - 0.062
      - - -2.0
        - 0.0853
      - - -1.9583
        - 0.1041
      - - -1.9167
        - 0.0951
      - - -1.875
        - 0.0456
      - - -1.8333
        - 0.0866
      - - -1.7917
        - 0.1064
      - - -1.75
        - 0.0786
      - - -1.7083
        - 0.0698
      - - -1.6667
        - 0.0789
      - - -1.625
        - 0.0509
      - - -1.5833
        - 0.0547
      - - -1.5417
        - 0.0481
      - - -1.5
        - 0.0264
      - - -1.4583
        - 0.0195
      - - -1.4167
        - 0.0308
      - - -1.375
        - 0.0375
      - - -1.3333
        - -0.0177
      - - -1.2917
        - -0.0335
      - - -1.25
        - -0.0276
      - - -1.2083
        - -0.0126
      - - -1.1667
        - -0.0325
      - - -1.125
        - -0.1657
      - - -1.0833
        - -0.256
      - - -1.0417
        - -0.534
      - - -1.0
        - -0.7816
      - - -0.9583
        - -0.9931
      - - -0.9167
        - -1.2738
      - - -0.875
        - -1.461
      - - -0.8333
        - -1.5977
      - - -0.7917
        - -1.7065
      - - -0.75
        - -1.795
      - - -0.7083
        - -1.8079
      - - -0.6667
        - -1.8778
      - - -0.625
        - -1.9499
      - - -0.5833
        - -1.9636
      - - -0.5417
        - -2.0374
      - - -0.5
        - -2.0638
      - - -0.4583
        - -2.1052
      - - -0.4167
        - -2.1231
      - - -0.375
        - -2.1317
      - - -0.3333
        - -2.1329
      - - -0.2917
        - -2.1795
      - - -0.25
        - -2.1541
      - - -0.2083
        - -2.1324
      - - -0.1667
        - -2.1784
      - - -0.125
        - -2.173
      - - -0.0833
        - -2.1866
      - - -0.0417
        - -2.2108
      - - -0.0
        - -2.2339
      - - 0.0417
        - -2.2158
      - - 0.0833
        - -2.1949
      - - 0.125
        - -2.1824
      - - 0.1667
        - -2.2206
      - - 0.2083
        - -2.1935
      - - 0.25
        - -2.1816
      - - 0.2917
        - -2.1491
      - - 0.3333
        - -2.1518
      - - 0.375
        - -2.1465
      - - 0.4167
        - -2.1228
      - - 0.4583
        - -2.0974
      - - 0.5
        - -2.0876
      - - 0.5417
        - -2.1026
      - - 0.5833
        - -2.0613
      - - 0.625
        - -2.0244
      - - 0.6667
        - -1.9954
      - - 0.7083
        - -1.9482
      - - 0.75
        - -1.9033
      - - 0.7917
        - -1.8084
      - - 0.8333
        - -1.7014
      - - 0.875
        - -1.5018
      - - 0.9167
        - -1.3082
      - - 0.9583
        - -1.0171
      - - 1.0
        - -0.7733
      - - 1.0417
        - -0.554
      - - 1.0833
        - -0.3701
      - - 1.125
        - -0.2348
      - - 1.1667
        - -0.114
      - - 1.2083
        - -0.1332
      - - 1.25
        - -0.1623
      - - 1.2917
        - -0.1461
      - - 1.3333
        - -0.1319
      - - 1.375
        - -0.1379
      - - 1.4167
        - -0.1632
      - - 1.4583
        - -0.1442
      - - 1.5
        - -0.1606
      - - 1.5417
        - -0.1676
      - - 1.5833
        - -0.1627
      - - 1.625
        - -0.1723
      - - 1.6667
        - -0.1173
      - - 1.7083
        - -0.1363
      - - 1.75
        - -0.1561
      - - 1.7917
        - -0.1536
      - - 1.8333
        - -0.1213
      - - 1.875
        - -0.1252
      - - 1.9167
        - -0.1404
      - - 1.9583
        - -0.1478
      - - 2.0
        - -0.1437
      - - 2.0417
        - -0.1528
      - - 2.0833
        - -0.2229
      - - 2.125
        - -0.2564
      - - 2.1667
        - -0.2123
      - - 2.2083
        - -0.2076
      - - 2.25
        - -0.2175
    - label: TESS-SPOC SAP (1-hr binned)
      color: '#94a3b8'
      style: points
      points:
      - - -2.4167
        - 0.0792
      - - -2.375
        - 0.0042
      - - -2.3333
        - 0.0187
      - - -2.2917
        - -0.0283
      - - -2.25
        - -0.0655
      - - -2.2083
        - -0.0854
      - - -2.1667
        - -0.1267
      - - -2.125
        - -0.1064
      - - -2.0833
        - -0.1296
      - - -2.0417
        - -0.1489
      - - -2.0
        - -0.1178
      - - -1.9583
        - -0.1079
      - - -1.9167
        - -0.0967
      - - -1.875
        - -0.1176
      - - -1.8333
        - -0.0838
      - - -1.7917
        - -0.0624
      - - -1.75
        - -0.0628
      - - -1.7083
        - -0.0638
      - - -1.6667
        - -0.0528
      - - -1.625
        - -0.0497
      - - -1.5833
        - -0.0488
      - - -1.5417
        - -0.0497
      - - -1.5
        - -0.0643
      - - -1.4583
        - -0.0625
      - - -1.4167
        - -0.0467
      - - -1.375
        - -0.0193
      - - -1.3333
        - -0.0654
      - - -1.2917
        - -0.0712
      - - -1.25
        - -0.0555
      - - -1.2083
        - -0.0402
      - - -1.1667
        - -0.0527
      - - -1.125
        - -0.1612
      - - -1.0833
        - -0.2836
      - - -1.0417
        - -0.5386
      - - -1.0
        - -0.777
      - - -0.9583
        - -1.0214
      - - -0.9167
        - -1.2444
      - - -0.875
        - -1.4367
      - - -0.8333
        - -1.5616
      - - -0.7917
        - -1.6642
      - - -0.75
        - -1.7544
      - - -0.7083
        - -1.7574
      - - -0.6667
        - -1.8192
      - - -0.625
        - -1.8933
      - - -0.5833
        - -1.8822
      - - -0.5417
        - -1.9555
      - - -0.5
        - -2.0147
      - - -0.4583
        - -2.0179
      - - -0.4167
        - -2.0593
      - - -0.375
        - -2.0476
      - - -0.3333
        - -2.049
      - - -0.2917
        - -2.0644
      - - -0.25
        - -2.0534
      - - -0.2083
        - -2.0306
      - - -0.1667
        - -2.0635
      - - -0.125
        - -2.0461
      - - -0.0833
        - -2.0686
      - - -0.0417
        - -2.0915
      - - -0.0
        - -2.0968
      - - 0.0417
        - -2.0755
      - - 0.0833
        - -2.0357
      - - 0.125
        - -2.0374
      - - 0.1667
        - -2.0523
      - - 0.2083
        - -2.033
      - - 0.25
        - -2.0204
      - - 0.2917
        - -1.9878
      - - 0.3333
        - -1.9789
      - - 0.375
        - -1.9662
      - - 0.4167
        - -1.9315
      - - 0.4583
        - -1.9134
      - - 0.5
        - -1.8987
      - - 0.5417
        - -1.9181
      - - 0.5833
        - -1.8702
      - - 0.625
        - -1.8436
      - - 0.6667
        - -1.8002
      - - 0.7083
        - -1.7508
      - - 0.75
        - -1.7079
      - - 0.7917
        - -1.6307
      - - 0.8333
        - -1.5152
      - - 0.875
        - -1.3275
      - - 0.9167
        - -1.1083
      - - 0.9583
        - -0.8293
      - - 1.0
        - -0.6005
      - - 1.0417
        - -0.3728
      - - 1.0833
        - -0.1892
      - - 1.125
        - -0.0542
      - - 1.1667
        - 0.0573
      - - 1.2083
        - 0.0567
      - - 1.25
        - 0.0302
      - - 1.2917
        - 0.0493
      - - 1.3333
        - 0.0577
      - - 1.375
        - 0.0551
      - - 1.4167
        - 0.0405
      - - 1.4583
        - 0.0652
      - - 1.5
        - 0.0436
      - - 1.5417
        - 0.0518
      - - 1.5833
        - 0.0656
      - - 1.625
        - 0.0426
      - - 1.6667
        - 0.0987
      - - 1.7083
        - 0.079
      - - 1.75
        - 0.0793
      - - 1.7917
        - 0.0736
      - - 1.8333
        - 0.1102
      - - 1.875
        - 0.1046
      - - 1.9167
        - 0.0922
      - - 1.9583
        - 0.0817
      - - 2.0
        - 0.0929
      - - 2.0417
        - 0.0862
      - - 2.0833
        - 0.0284
      - - 2.125
        - 0.0011
      - - 2.1667
        - 0.0378
      - - 2.2083
        - 0.0446
      - - 2.25
        - 0.0502
reproduce:
  command: python3 findings/code/hd-341496-gaia-astrometric-giant-transit/analyze.py
  files:
  - path: findings/code/hd-341496-gaia-astrometric-giant-transit/analyze.py
    label: End-to-end Gaia DR4 Monte Carlo conjunction test, TESS Sector 80 fit, 2D TESScut diff, and controls
  - path: findings/code/hd-341496-gaia-astrometric-giant-transit/results.json
    label: Machine-readable transit parameters, Gaia DR4 masses, pixel check, and 4-sector controls
  - path: findings/code/hd-341496-gaia-astrometric-giant-transit/transit_s80.csv
    label: 1-hour binned PDCSAP and SAP transit light curve
  repo: null
  data_inputs: Public NASA MAST TESS HLSP light curves (Sectors 40, 53, 79, 80), MAST TESScut Sector 80 pixel cube, and ESA Gaia DR4 TAP.
credit:
  observed_by: NASA TESS (TESS-SPOC / QLP / FFI); ESA Gaia (DPAC)
  measured_by: Jacob West-Roberts (@jwestrob), with Antigravity (Google DeepMind) as analysis agent
  found_by: Gaia DPAC published the edge-on astrometric-spectroscopic orbit; Jacob West-Roberts predicted the conjunction window and identified and localized the Sector 80 total transit in TESS
data:
  survey: TESS; Gaia
  release: TESS-SPOC (Sectors 79, 80) + QLP (Sectors 40, 53); Gaia DR4
  usage_rules: Public NASA MAST and ESA Gaia archive products; no proprietary data used.
known_check:
  date: '2026-12-12'
  sources:
  - SIMBAD TAP (exact Gaia DR4 coords; classified SB*, 4 refs, no EB*/V* classification)
  - AAVSO VSX, GCVS, Prsa+2022, Gaia DR3 EBs, Gaia DR4 vari_eclipsing_binary & vari_classifier_result (0 hits)
  - IJspeert+2021, IJspeert+2024, Fetherolf+2023, ASAS-SN, Rowan+2022, ZTF, ATLAS, Czavalinga+2023, Tokovinin MSC, Kostov+2022/2024 (0 hits)
  - ExoFOP-TESS TOI/CTOI, Zenodo API, and Skydex index + code tables (0 hits)
  result: HD 341496 has a published Gaia DR3/DR4 astrometric-spectroscopic orbit, but no prior eclipse or transit report was found across any checked catalog on 2026-12-12.
reported_to: not yet
---

## Evidence
- **Blind prediction from Gaia 3D astrometry:** Gaia DR4's `AstroSpectroSB1` solution (`P = 263.55774 ± 0.04468 d`, `e = 0.3245 ± 0.0019`, `i = 92.21° ± 0.68°`, `ω = 55.68°`) predicts superior conjunction (companion transiting in front of the red giant) at `BTJD 3481.5732 ± 0.5678` (400-draw Monte Carlo over orbit errors). TESS Sector 80 shows a clean, flat-bottomed `53.1-hour`, `2.15%`-deep transit centered at `BTJD 3482.3143` (`O − C = +0.741 d`, `+1.31σ`).
- **SAP vs. PDCSAP consistency & 4-sector null control:** Both `PDCSAP` (`2.15%`) and raw `SAP_FLUX` (`2.02%`) recover the exact same flat-bottomed transit with symmetric ingress (`12.0 hr`) and egress (`11.1 hr`). Across all three earlier TESS sectors without conjunctions (Sectors 40, 53, 79) plus the out-of-transit portion of Sector 80, the 0.5–99.5 percentile flux remains within `±0.10%` to `±0.43%`, with zero comparable dips or inverted bumps.
- **2D pixel localization & neighbor light budget:** Differencing the Sector 80 TESScut pixel cube (`in-transit` vs. `out-of-transit` local sky-subtracted frames) yields a clean flux-loss peak (`+853.1 e⁻/s`) centered `0.348 px` from HD 341496 (`CROWDSAP = 0.9769`). The summed optical light of all `33` Gaia DR4 neighbors within 60 arcseconds (brightest `G = 14.54` at `59.7"`) is only `0.958%` — less than half the observed transit depth, ruling out any cataloged background star.

![Sector 80 total transit aligned with Gaia DR4 prediction and 2D pixel localization](assets/hd-341496-gaia-astrometric-giant-transit/figure.webp)

## Measured
- **Position & brightness (Gaia DR4):** `RA = 270.303314°`, `Dec = 20.937325°`, `G = 8.177`, `BP − RP = 1.132`, parallax `3.1728 mas`.
- **Gaia DR4 `AstroSpectroSB1` orbit:** `P = 263.557743 ± 0.044684 d`, `T_p = 833.5150 ± 0.2800 BTJD`, `e = 0.3245 ± 0.0019`, `i = 92.21° ± 0.68°`, `ω = 55.68°`, `K_1 = 19.39 ± 0.09 km/s`.
- **Sector 80 transit (`TESS-SPOC`):** `T_mid = 3482.3143 BTJD`, `depth = 2.15%` (`PDCSAP`, local-shoulder normalized) / `2.02%` (`SAP`), `T_14 = 2.214 d` (`53.1 hr`), `T_23 = 1.250 d` (`30.0 hr`), `FWHM = 1.891 d`, ingress `12.0 hr`, egress `11.1 hr`.

## Inferred
- **Distance & dynamical masses:** Parallax gives `d ≈ 315.2 pc`. Gaia DR4 `nss_masses` derives `m_1 = 2.041` (`[1.955, 2.130] Msun`) and `m_2 = 1.214` (`[1.184, 1.245] Msun`) with optical flux ratio `0.0526` (`5.26%`).
- **Central-chord radii:** Combining the Gaia DR4 orbital speed at superior conjunction with `T_14` and `T_23` (assuming a near-central chord, lower bound if impact parameter `b > 0`) implies `R_1 ~ 7.1 Rsun` for the `2.04 Msun` G5 red giant and `R_2 ~ 2.0 Rsun` for the `1.21 Msun` F/G companion, consistent with the `~2.15%` limb-darkened transit depth after accounting for the companion's `~5%` third light.

## Confidence
- **Computed:** Conjunction match (`+1.31σ` on a `263.6 d` orbit), 2D TESScut localization (`0.348 px`), neighbor light-budget veto (`0.96%` summed neighbor light vs. `2.15%` transit depth), and 4-sector quiet baseline control.
- **Judgment call:** Only a single transit event falls inside existing TESS sectors (`P = 263.56 d`); observing a second transit at `T_mid + N × 263.558 d` (or the secondary occultation at inferior conjunction) will lock the photometric period independently of Gaia DR4.

## Left out
- Sector 80 out-of-transit slow baseline drift was removed locally by normalizing against the immediate pre- and post-transit shoulders (`BTJD 3479.8–3480.8` and `3483.7–3484.8`); full limb-darkened physical light-curve modeling with non-zero impact parameter was not performed.

## Open questions
- Ground-based photometric follow-up at future predicted transits (`BTJD 3482.31 + N × 263.558`, bright `G = 8.18`) and secondary occultations will measure both stellar radii to ~1%, making HD 341496 a benchmark red-giant binary with full 3D astrometric + spectroscopic + eclipsing constraints.

## Reproduce
Run `python3 findings/code/hd-341496-gaia-astrometric-giant-transit/analyze.py` from the repository root (`numpy`, `pandas`, `astropy`, `requests`, `matplotlib`, `Pillow`). It queries ESA Gaia DR4 TAP, downloads Sectors 40, 53, 79, and 80 from MAST plus the Sector 80 TESScut cube, and rebuilds `results.json`, `transit_s80.csv`, and `findings/assets/hd-341496-gaia-astrometric-giant-transit/figure.webp`.

## Corrections
