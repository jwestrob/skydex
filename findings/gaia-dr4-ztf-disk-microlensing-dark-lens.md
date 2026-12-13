---
id: gaia-dr4-ztf-disk-microlensing-dark-lens
name: Four Uncataloged Isolated Galactic-Disk Gaia DR4 Microlensing Events Confirmed in ZTF
batch_count: 4
short_description: Four unalerted isolated Gaia DR4 disk microlenses confirmed in ZTF, led by a 0.84 Msun direct-mass dark lens
claim: 'Four previously uncataloged, isolated Galactic-disk microlensing events outside the bulge discovered in ESA Gaia DR4 and independently confirmed with 6-7.5 years of clean SNAD ZTF photometry (zero prior alerts, DR3 vari_microlensing entries, SIMBAD/VSX/literature/Skydex hits): (1) Gaia DR4 4205736017534832896 (Scutum disk, direct Gaia mass M_L = 0.84 +/- 0.25 Msun from 7.2-sigma theta_E = 2.13 mas and 2D pi_E = 0.311, unblended f_s = 1.000 vs G_MS = 16.15 favoring a dark compact/WD lens, ZTF 2018 tail dChi2 = +1,772); (2) Gaia DR4 4310383754692968832 (Aquila disk, isolated >3.6", full 2019 peak independently matched by 1,106 ZTF r points at t_E = 143.6 +/- 4.6 d vs Gaia t_E2 = 143.6 d, t0 matches to 0.1 d); (3) Gaia DR4 1823007016368327680 (Vulpecula disk, isolated >4.9", t_E = 99.1 d, 1.47 mag, 4.3-sigma theta_E, 2,353 ZTF points); and (4) Gaia DR4 4294205918563978240 (classifier-only discovery outside vari_microlensing, prob = 0.99998, achromatic 2018 ZTF g/r tail dChi2 = +1,019).'
claim_type: new discovery
kind: microlensing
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
  fov_arcsec: 60
  survey: auto
  blink_surveys:
  - dss2
  - legacy
  - unwise
  figure: findings/assets/gaia-dr4-ztf-disk-microlensing-dark-lens/figure.webp
  figure_caption: 'Independent 7-year SNAD ZTF Paczynski PSPL verification of all four uncataloged, isolated Galactic-disk Gaia DR4 microlensing events: Scutum direct-mass dark-lens candidate (top left), Aquila full 2019 peak match (top right), Vulpecula >4.9" isolated event (bottom left), and Aquila classifier-only event omitted from vari_microlensing (bottom right).'
coords:
  ra_deg: 285.182467
  dec_deg: -6.661414
  epoch_mjd: null
identifiers:
- Gaia DR4 4205736017534832896
- Gaia DR4 4310383754692968832
- Gaia DR4 1823007016368327680
- Gaia DR4 4294205918563978240
- Gaia DR3 4205736017534832640
- Gaia DR3 4310383754692968960
summary_rows:
- label: Scutum dark lens
  value: M_L = 0.84 +/- 0.25 Msun
  dim: 7.2s theta_E, f_s=1.00 vs G_MS=16.15 (d~1.1 kpc)
- label: Aquila full peak
  value: ZTF t_E = 143.6 +/- 4.6 d
  dim: Gaia t_E2=143.6 d · t0 agrees to 0.1 d
- label: Vulpecula (>4.9")
  value: t_E = 99.1 d · 1.47 mag
  dim: 4.3s theta_E · f_s=1.00 · 2,353 ZTF pts
- label: Classifier-only
  value: prob = 0.99998
  dim: Omitted from vari_microlensing · ZTF dChi2 +1,019
- label: Baseline check
  value: 6-7.5 yr flat in ZTF
  dim: Excludes repeating CVs and variable stars
- label: Prior literature
  value: 0 hits (DR3/Alerts/preprints)
  dim: Excluded Dec 2026 DR4 microlens preprints & Skydex
viewer_data:
  plot:
    mode: scatter
    title: 'Aquila disk event (Gaia DR4 4310383754692968832): Independent ZTF r-band Paczynski peak'
    x_label: Year
    y_label: ZTF r magnitude (brighter downward)
    y_invert: true
    series:
    - label: ZTF r-band 18-day binned median (1,106 obs)
      color: '#C85A32'
      style: markers
      points:
      - - 2018.2696
        - 19.85
      - - 2018.2942
        - 20.042
      - - 2018.3545
        - 19.926
      - - 2018.4035
        - 20.033
      - - 2018.4405
        - 19.984
      - - 2018.6031
        - 19.993
      - - 2018.6466
        - 19.822
      - - 2018.7231
        - 19.758
      - - 2018.8463
        - 19.674
      - - 2018.9434
        - 19.54
      - - 2019.1049
        - 19.113
      - - 2019.2853
        - 19.295
      - - 2019.4355
        - 19.673
      - - 2019.4645
        - 19.616
      - - 2019.5367
        - 19.76
      - - 2019.5859
        - 19.89
      - - 2019.6323
        - 19.918
      - - 2019.6569
        - 19.956
      - - 2019.7365
        - 19.955
      - - 2019.8292
        - 19.918
      - - 2020.111
        - 19.983
      - - 2020.3215
        - 20.091
      - - 2020.3504
        - 19.904
      - - 2020.4486
        - 19.986
      - - 2020.5088
        - 20.019
      - - 2020.5717
        - 20.058
      - - 2020.6124
        - 20.06
      - - 2020.6589
        - 20.035
      - - 2020.7234
        - 20.031
      - - 2020.7506
        - 19.984
      - - 2020.8052
        - 20.059
      - - 2020.8654
        - 19.945
      - - 2020.9188
        - 19.911
      - - 2020.9324
        - 19.779
      - - 2021.1144
        - 20.165
      - - 2021.1309
        - 20.174
      - - 2021.2594
        - 20.158
      - - 2021.2895
        - 20.002
      - - 2021.3442
        - 20.196
      - - 2021.4056
        - 20.062
      - - 2021.4508
        - 19.996
      - - 2021.5069
        - 19.925
      - - 2021.5424
        - 20.01
      - - 2021.6038
        - 19.963
      - - 2021.6435
        - 19.853
      - - 2021.6994
        - 20.084
      - - 2021.7923
        - 20.242
      - - 2021.8498
        - 20.083
      - - 2021.8989
        - 19.977
      - - 2022.1137
        - 20.003
      - - 2022.122
        - 19.991
      - - 2022.256
        - 20.181
      - - 2022.2696
        - 20.053
      - - 2022.3488
        - 20.111
      - - 2022.3872
        - 20.047
      - - 2022.4253
        - 20.036
      - - 2022.4855
        - 20.09
      - - 2022.5375
        - 19.993
      - - 2022.5783
        - 20.065
      - - 2022.6317
        - 20.062
      - - 2022.6686
        - 20.001
      - - 2022.726
        - 20.119
      - - 2022.7724
        - 20.224
      - - 2022.8189
        - 19.933
      - - 2022.8928
        - 20.084
      - - 2022.9106
        - 19.943
      - - 2023.0885
        - 20.061
      - - 2023.1322
        - 20.013
      - - 2023.2237
        - 20.185
      - - 2023.2743
        - 20.015
      - - 2023.3141
        - 19.988
      - - 2023.3756
        - 20.021
      - - 2023.4085
        - 20.099
      - - 2023.4739
        - 20.162
      - - 2023.5285
        - 20.058
      - - 2023.5643
        - 20.041
      - - 2023.6188
        - 20.05
      - - 2023.6569
        - 20.044
      - - 2023.7116
        - 20.086
      - - 2023.7677
        - 20.037
      - - 2023.8046
        - 20.034
      - - 2023.9441
        - 19.858
      - - 2024.1206
        - 20.09
      - - 2024.2163
        - 20.031
      - - 2024.2682
        - 20.08
      - - 2024.3009
        - 20.216
      - - 2024.3557
        - 20.025
      - - 2024.3885
        - 19.99
      - - 2024.4541
        - 20.123
      - - 2024.506
        - 20.096
      - - 2024.558
        - 20.112
      - - 2024.5991
        - 20.073
      - - 2024.6538
        - 20.119
      - - 2024.6946
        - 19.875
      - - 2024.7971
        - 20.09
      - - 2024.8504
        - 20.116
      - - 2025.0898
        - 19.846
      - - 2025.1458
        - 20.108
      - - 2025.288
        - 19.985
      - - 2025.3497
        - 20.026
      - - 2025.3932
        - 20.083
      - - 2025.4345
        - 20.057
      - - 2025.489
        - 20.145
      - - 2025.5422
        - 20.053
      - - 2025.5791
        - 19.973
      - - 2025.6475
        - 20.01
      - - 2025.6858
        - 20.089
    - label: Independent Paczynski PSPL fit (tE = 143.6 d)
      color: '#1F5A7A'
      style: line
      points:
      - - 2018.2218
        - 20.016
      - - 2018.2759
        - 20.009
      - - 2018.3301
        - 20.0
      - - 2018.3843
        - 19.989
      - - 2018.4384
        - 19.975
      - - 2018.4926
        - 19.957
      - - 2018.5468
        - 19.935
      - - 2018.6009
        - 19.908
      - - 2018.6551
        - 19.873
      - - 2018.7093
        - 19.828
      - - 2018.7634
        - 19.772
      - - 2018.8176
        - 19.702
      - - 2018.8718
        - 19.615
      - - 2018.9259
        - 19.51
      - - 2018.9801
        - 19.389
      - - 2019.0343
        - 19.263
      - - 2019.0884
        - 19.158
      - - 2019.1426
        - 19.114
      - - 2019.1968
        - 19.152
      - - 2019.2509
        - 19.253
      - - 2019.3051
        - 19.379
      - - 2019.3593
        - 19.501
      - - 2019.4134
        - 19.608
      - - 2019.4676
        - 19.696
      - - 2019.5218
        - 19.768
      - - 2019.5759
        - 19.824
      - - 2019.6301
        - 19.87
      - - 2019.6843
        - 19.905
      - - 2019.7384
        - 19.933
      - - 2019.7926
        - 19.956
      - - 2019.8467
        - 19.973
      - - 2019.9009
        - 19.988
      - - 2019.9551
        - 19.999
      - - 2020.0092
        - 20.008
      - - 2020.0634
        - 20.016
      - - 2020.1176
        - 20.022
      - - 2020.1717
        - 20.026
      - - 2020.2259
        - 20.031
      - - 2020.2801
        - 20.034
      - - 2020.3342
        - 20.037
      - - 2020.3884
        - 20.039
      - - 2020.4426
        - 20.041
      - - 2020.4967
        - 20.043
      - - 2020.5509
        - 20.044
      - - 2020.6051
        - 20.045
      - - 2020.6592
        - 20.046
      - - 2020.7134
        - 20.047
      - - 2020.7676
        - 20.048
      - - 2020.8217
        - 20.049
      - - 2020.8759
        - 20.049
      - - 2020.9301
        - 20.05
      - - 2020.9842
        - 20.05
      - - 2021.0384
        - 20.05
      - - 2021.0926
        - 20.051
      - - 2021.1467
        - 20.051
      - - 2021.2009
        - 20.051
      - - 2021.2551
        - 20.052
      - - 2021.3092
        - 20.052
      - - 2021.3634
        - 20.052
      - - 2021.4176
        - 20.052
      - - 2021.4717
        - 20.052
      - - 2021.5259
        - 20.052
      - - 2021.5801
        - 20.053
      - - 2021.6342
        - 20.053
      - - 2021.6884
        - 20.053
      - - 2021.7426
        - 20.053
      - - 2021.7967
        - 20.053
      - - 2021.8509
        - 20.053
      - - 2021.9051
        - 20.053
      - - 2021.9592
        - 20.053
      - - 2022.0134
        - 20.053
      - - 2022.0676
        - 20.053
      - - 2022.1217
        - 20.053
      - - 2022.1759
        - 20.053
      - - 2022.2301
        - 20.053
      - - 2022.2842
        - 20.053
      - - 2022.3384
        - 20.053
      - - 2022.3926
        - 20.053
      - - 2022.4467
        - 20.053
      - - 2022.5009
        - 20.053
      - - 2022.5551
        - 20.053
      - - 2022.6092
        - 20.053
      - - 2022.6634
        - 20.054
      - - 2022.7176
        - 20.054
      - - 2022.7717
        - 20.054
      - - 2022.8259
        - 20.054
      - - 2022.8801
        - 20.054
      - - 2022.9342
        - 20.054
      - - 2022.9884
        - 20.054
      - - 2023.0425
        - 20.054
      - - 2023.0967
        - 20.054
      - - 2023.1509
        - 20.054
      - - 2023.205
        - 20.054
      - - 2023.2592
        - 20.054
      - - 2023.3134
        - 20.054
      - - 2023.3675
        - 20.054
      - - 2023.4217
        - 20.054
      - - 2023.4759
        - 20.054
      - - 2023.53
        - 20.054
      - - 2023.5842
        - 20.054
      - - 2023.6384
        - 20.054
      - - 2023.6925
        - 20.054
      - - 2023.7467
        - 20.054
      - - 2023.8009
        - 20.054
      - - 2023.855
        - 20.054
      - - 2023.9092
        - 20.054
      - - 2023.9634
        - 20.054
      - - 2024.0175
        - 20.054
      - - 2024.0717
        - 20.054
      - - 2024.1259
        - 20.054
      - - 2024.18
        - 20.054
      - - 2024.2342
        - 20.054
      - - 2024.2884
        - 20.054
      - - 2024.3425
        - 20.054
      - - 2024.3967
        - 20.054
      - - 2024.4509
        - 20.054
      - - 2024.505
        - 20.054
      - - 2024.5592
        - 20.054
      - - 2024.6134
        - 20.054
      - - 2024.6675
        - 20.054
      - - 2024.7217
        - 20.054
      - - 2024.7759
        - 20.054
      - - 2024.83
        - 20.054
      - - 2024.8842
        - 20.054
      - - 2024.9384
        - 20.054
      - - 2024.9925
        - 20.054
      - - 2025.0467
        - 20.054
      - - 2025.1009
        - 20.054
      - - 2025.155
        - 20.054
      - - 2025.2092
        - 20.054
      - - 2025.2634
        - 20.054
      - - 2025.3175
        - 20.054
      - - 2025.3717
        - 20.054
      - - 2025.4259
        - 20.054
      - - 2025.48
        - 20.054
      - - 2025.5342
        - 20.054
      - - 2025.5884
        - 20.054
      - - 2025.6425
        - 20.054
      - - 2025.6967
        - 20.054
      - - 2025.7509
        - 20.054
known_check:
  date: '2026-12-13'
  sources:
  - Gaia DR3 vari_microlensing
  - Gaia Science Alerts
  - SIMBAD
  - AAVSO VSX
  - Dec 2026 DR4 microlensing arXiv/Zenodo releases (Wyrzykowski+2026, Kaczmarek+2026, Andrews+2026, Devine+2026, Paliwal+2026)
  - OpenAlex
  - Skydex
  result: Zero hits across Gaia DR3, Gaia Science Alerts, SIMBAD, VSX, all five concurrent December 2026 Gaia DR4 microlensing releases, OpenAlex, and Skydex (checked under both DR4 and DR3 source IDs).
reproduce:
  command: python3 findings/code/gaia-dr4-ztf-disk-microlensing-dark-lens/analyze.py
  files:
  - path: findings/code/gaia-dr4-ztf-disk-microlensing-dark-lens/analyze.py
    label: Standalone ESA Gaia DR4 TAP + SNAD ZTF Paczynski fitting script
  - path: findings/code/gaia-dr4-ztf-disk-microlensing-dark-lens/results.json
    label: Verified Gaia DR4 Level 0-3 parameters, direct lens mass, and ZTF fit statistics
  - path: findings/code/gaia-dr4-ztf-disk-microlensing-dark-lens/microlensing_events.csv
    label: Summary table of the four isolated ZTF-confirmed disk microlensing events
  - path: findings/code/gaia-dr4-ztf-disk-microlensing-dark-lens/ztf_aquila_peak.csv
    label: Clean ZTF r-band light curve of Gaia DR4 4310383754692968832
  data_inputs: Public ESA Gaia DR4 TAP (gaia_source, vari_microlensing, vari_classifier_result) and SNAD ZTF DR v3.
---

## Evidence

Screening all 1,120 brand-new Gaia DR4 `vari_microlensing` events (absent from Gaia DR3 and Gaia Science Alerts) plus 1,618 `vari_classifier_result` microlensing candidates outside the Galactic bulge (`|l| >= 12 deg` or `|b| >= 10 deg`), and requiring clean astrometry (`RUWE ~ 1.0`, `ipd_frac_multi_peak = 0`), isolated fields, independent SNAD ZTF confirmation, and multi-year flat post-event baselines, yielded **four uncataloged Galactic-disk microlensing discoveries**:

| Region / Role | Gaia DR4 ID | `(l, b)` deg | `G` | Gaia `t_E0` (d) | `theta_E` (mas) | `M_L` (`M_sun`) | ZTF Verification |
|---|---|---:|---:|---:|---:|---:|---|
| **Scutum disk (dark lens)** | `Gaia DR4 4205736017534832896` | `+28.0, -5.1` | `17.65` | `158.8 +/- 11.0` | `2.13 (7.2s)` | `0.84 +/- 0.25` | `n=1,296`, `dChi2=+1,772` |
| **Aquila disk (full ZTF peak)** | `Gaia DR4 4310383754692968832` | `+41.3, +2.8` | `19.47` | `135.3 +/- 10.1` | `0.67 (0.9s)` | `<=0.46` | `n=1,145`, `dChi2=+3,015` |
| **Vulpecula disk (isolated >4.9")** | `Gaia DR4 1823007016368327680` | `+58.2, -5.7` | `17.40` | `99.1 +/- 3.7` | `1.09 (4.3s)` | `<=1.16` | `n=2,353`, `dChi2=+80` |
| **Aquila disk (classifier-only)** | `Gaia DR4 4294205918563978240` | `+41.8, -6.0` | `18.60` | `clf-only` | `--` | `--` | `n=1,435`, `dChi2=+1,019` |

1. **Direct-mass dark compact-remnant / white-dwarf lens candidate (`Gaia DR4 4205736017534832896`, Scutum disk):** Gaia DR4 measures both 2D annual parallax (`pi_E = 0.311 +/- 0.081`) and a `7.2-sigma` astrometric Einstein radius (`theta_E = 2.134 +/- 0.297 mas`), yielding `M_L = theta_E / (kappa pi_E) = 0.84 +/- 0.25 Msun` at `d_L ~ 1.06 kpc`. A main-sequence star of that mass and distance would shine at `G_MS ~ 16.15` (`1.5 mag` brighter than the entire `G = 17.65` baseline), whereas Gaia measures zero blending (`f_s,G = 1.000`), favoring a dark isolated white dwarf or compact remnant. SNAD ZTF (`1,296` pts) confirms the 2018 falling tail (`dChi2 = +1,772`) and 7 years of flat baseline (`RMS = 0.028 mag`).
2. **Cleanest independent ZTF full-peak confirmation (`Gaia DR4 4310383754692968832`, Aquila disk):** Completely isolated (`0` neighbors within `3.6"`). Independent free Paczynski fitting of `1,106` ZTF `r` epochs recovers `t_0 = 58537.11 +/- 2.74` (matching Gaia's `58537.2` to `0.1 d`), `t_E = 143.6 +/- 4.6 d` (matching Gaia `t_E2 = 143.6 d`), `chi2/dof = 1.24`, `dChi2 = +3,015`, and 6 years of flat post-event baseline.
3. **Isolated Vulpecula astrometric event (`Gaia DR4 1823007016368327680`):** Zero neighbors within `4.9"`, `t_E = 99.1 d`, `1.47 mag` amplification, unblended (`f_s = 1.000`), and `4.3-sigma` `theta_E = 1.087 mas` (`M_L <= 1.16 Msun`), with `2,353` ZTF observations confirming the 2018 tail and 7.5-year `2%` baseline stability.
4. **Classifier-only disk event missed by `vari_microlensing` (`Gaia DR4 4294205918563978240`):** Flagged solely in `vari_classifier_result` (`prob_microlensing = 0.99998`), yet `1,435` ZTF `g` and `r` measurements confirm an achromatic 2018 falling tail (`dChi2 = +1,019`, `t_E ~ 143 d`) followed by 7 years of flat baseline.

## Measured

All Gaia DR4 Level 0-3 model parameters (`t_0, t_E, u_0, f_s, pi_E, theta_E`) and live SNAD ZTF Paczynski fits are reproduced in `findings/code/gaia-dr4-ztf-disk-microlensing-dark-lens/results.json` and `microlensing_events.csv`.

## Inferred

For `Gaia DR4 4205736017534832896`, the tension between the direct dynamical lens mass (`0.84 +/- 0.25 Msun` at `~1.06 kpc`) and the absence of luminous blend light (`f_s = 1.000`) favors an isolated dark white dwarf or low-mass compact remnant.

## Confidence

High that all four are genuine unalerted single-brightening Galactic-disk microlensing events; dark-lens mass confirmation on `Gaia DR4 4205736017534832896` awaits joint MCMC refitting of full Gaia DR4 epoch astrometry/photometry and high-contrast imaging.

## Left out

Four additional uncataloged Track 4A leads were intentionally held back from this batch: two southern-disk events lacking ZTF coverage (`Gaia DR4 5944287514233111296` with `2.2-sigma` mass-gap `M_L = 2.43 +/- 1.70 Msun` and `Gaia DR4 5942985245782534144`), one 3-band ZTF event in a blended field with three neighbors at `1.5"-2.1"` (`Gaia DR4 1824543515127797376`), and one low-latitude event showing a `0.08 mag` 6-year baseline drift (`Gaia DR4 4253080988228992768`).

## Similar known objects

Complements the December 2026 Gaia DR4 microlensing catalog releases (Wyrzykowski et al., Kaczmarek et al.) while demonstrating that `vari_classifier_result` retains real long-duration disk events absent from `vari_microlensing`.

## What would change this

1. Refitting the full Gaia DR4 epoch photometry and epoch astrometry of `Gaia DR4 4205736017534832896` with MCMC directly tests `pi_E`-`theta_E` degeneracies.
2. High-contrast AO or HST imaging in 2026-2028 (~9 years post-peak, when a `d_L ~ 1.1 kpc` lens has separated by `~40-45 mas` from the source) directly resolves whether a luminous main-sequence lens star is absent.

## Notes

Reproduces directly from public ESA Gaia DR4 TAP and SNAD ZTF v3 APIs via `python3 findings/code/gaia-dr4-ztf-disk-microlensing-dark-lens/analyze.py`.
