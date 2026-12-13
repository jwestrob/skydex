---
id: erosita-gaia-dr4-compact-xray-binaries
name: Four Uncataloged Compact X-Ray Binaries from eROSITA eRASS1 and Gaia DR4 Orbits
batch_count: 4
short_description: 'Four uncataloged eROSITA x Gaia DR4 compact X-ray binaries: an absorbed NS SyXB twin and three dark WD/NS systems'
claim: 'Four previously uncataloged dynamically supported compact X-ray binary candidates identified by cross-matching eROSITA eRASS1 against ESA Gaia DR4 orbits, companion masses, and NASA MAST TESS light curves: (1) 1eRASS J160601.2-400651 (202 pc; dual orbits match to 28 s at P = 2.7513 d, i = 92.2 +/- 3.3 deg, m2 = 1.268 Msun, fluxratio = 2.0%, smooth 4.9% K-dwarf spot wave in TESS SAP with zero sharp eclipses down to 0.6% in KSPSAP despite near-edge-on geometry, ultra-massive ONe WD or low-mass NS); (2) 1eRASS J092639.2-471919 (2.46 kpc; M-giant in 204.9 d e=0.405 orbit with m2 = 1.565 Msun and heavily absorbed ultra-hard X-rays b3/b2 = 3.59, Lx = 8.3e32 erg/s, matching confirmed NS symbiotic IGR J16194-2810); (3) 1eRASS J035351.7-125506 (40.7 pc; dual orbits match to 5 s at 2.05 d, dark 0.617 Msun CO WD + active M dwarf); and (4) 1eRASS J111212.6-523943 / HD 97448 (359 pc; dual 18.73 d orbits, dark 1.109 Msun WD, persistent hard X-rays Lx = 3.7e31 erg/s, TESS pure 3.0% ellipsoidal
  modulation at P/2).'
claim_type: new discovery
kind: compact-xray-binary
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
  figure: findings/assets/erosita-gaia-dr4-compact-xray-binaries/figure.webp
  figure_caption: 'Left: eROSITA hard-band X-ray fraction (2.3-5.0 keV / total) versus X-ray luminosity showing 1eRASS J092639.2-471919 in the absorbed hard-X-ray accretion regime alongside confirmed neutron-star symbiotic positive control IGR J16194-2810. Right: Gaia DR4 companion mass m2 versus optical light fraction F2/F1 separating three dark compact objects far below main-sequence and inner-triple predictions, contrasted with TESS-rejected triple 1eRASS J151934.7-141629.'
coords:
  ra_deg: 241.504211
  dec_deg: -40.114426
  epoch_mjd: null
identifiers:
- Gaia DR4 5996887295822366976
- Gaia DR4 5422389996390004096
- Gaia DR4 5111424640348386944
- Gaia DR4 5347712609748531200
- 1eRASS J160601.2-400651
- 1eRASS J092639.2-471919
- 1eRASS J035351.7-125506
- 1eRASS J111212.6-523943
- ASASSN-V J160601.02-400651.8
- HD 97448
- 2MASS J09263914-4719218
summary_rows:
- label: 1eRASS J1606-4006
  value: m2 = 1.268 Msun · 2.0% light
  dim: 2.75 d · i=92.2 deg · no TESS eclipses · ONe WD / NS
- label: 1eRASS J0926-4719
  value: m2 = 1.565 Msun · b3/b2 = 3.59
  dim: 204.9 d M-giant · Lx 8.3e32 · SyXB NS twin
- label: 1eRASS J0353-1255
  value: m2 = 0.617 Msun · 5.9% light
  dim: 2.05 d · 40.7 pc · dark CO WD + M dwarf
- label: HD 97448 (J1112)
  value: m2 = 1.109 Msun · 5.3% light
  dim: 18.73 d · Lx 3.7e31 · TESS 3.0% ellipsoidal
- label: Positive control
  value: IGR J16194-2810 (b3/b2 = 1.91)
  dim: Confirmed NS SyXB recovered at 192.5 d
- label: Dormant BH X-rays
  value: 0/57 in eRASS1 Main
  dim: Quiescence bound Fx < 1e-14 erg/s/cm^2
viewer_data:
  plot:
    mode: scatter
    title: Gaia DR4 companion mass vs optical light fraction (F2 / F1)
    x_label: Companion mass m2 (Msun)
    y_label: Companion optical light fraction (F2 / F1)
    series:
    - label: Four uncataloged eRASS1 x Gaia DR4 compact X-ray binaries
      color: '#C85A32'
      style: markers
      points:
      - - 1.268
        - 0.0202
      - - 1.565
        - 0.2059
      - - 0.617
        - 0.0589
      - - 1.109
        - 0.0534
    - label: Single main-sequence star (0.85 Msun primary)
      color: '#4A5560'
      style: line
      points:
      - - 0.45
        - 0.0786
      - - 0.467
        - 0.0909
      - - 0.483
        - 0.1045
      - - 0.5
        - 0.1197
      - - 0.517
        - 0.1365
      - - 0.533
        - 0.155
      - - 0.55
        - 0.1753
      - - 0.567
        - 0.1975
      - - 0.583
        - 0.2218
      - - 0.6
        - 0.2483
      - - 0.617
        - 0.277
      - - 0.633
        - 0.3082
      - - 0.65
        - 0.342
      - - 0.667
        - 0.3784
      - - 0.683
        - 0.4177
      - - 0.7
        - 0.46
      - - 0.717
        - 0.5054
      - - 0.733
        - 0.554
      - - 0.75
        - 0.6061
      - - 0.767
        - 0.6618
      - - 0.783
        - 0.7213
      - - 0.8
        - 0.7847
      - - 0.817
        - 0.8521
      - - 0.833
        - 0.9238
      - - 0.85
        - 1.0
    - label: Equal-mass inner triple (two M/2 dwarfs)
      color: '#8A94A0'
      style: line
      points:
      - - 0.6
        - 0.031
      - - 0.633
        - 0.0385
      - - 0.667
        - 0.0473
      - - 0.7
        - 0.0575
      - - 0.733
        - 0.0693
      - - 0.767
        - 0.0827
      - - 0.8
        - 0.0981
      - - 0.833
        - 0.1155
      - - 0.867
        - 0.1351
      - - 0.9
        - 0.1571
      - - 0.933
        - 0.1817
      - - 0.967
        - 0.2091
      - - 1.0
        - 0.2395
      - - 1.033
        - 0.273
      - - 1.067
        - 0.31
      - - 1.1
        - 0.3506
      - - 1.133
        - 0.3951
      - - 1.167
        - 0.4436
      - - 1.2
        - 0.4965
      - - 1.233
        - 0.5541
      - - 1.267
        - 0.6164
      - - 1.3
        - 0.6839
      - - 1.333
        - 0.7568
      - - 1.367
        - 0.8354
      - - 1.4
        - 0.9199
known_check:
  date: '2026-12-13'
  sources:
  - SIMBAD
  - HEASARC eRASS1 Main/Hard
  - ROSAT 2RXS
  - NVSS/SUMSS
  - NASA MAST TESS
  - OpenAlex
  - arXiv
  - Skydex
  result: Zero prior compact-binary identifications across SIMBAD, arXiv, OpenAlex, and Skydex for all four systems (1eRASS J160601.2-400651 is listed in AAVSO VSX only as rotational variable ASASSN-V J160601.02-400651.8 at P = 3.019 d — matching our TESS 3.04 d K-dwarf spot wave — near ROSAT source RX J1606.0-4006; 0 SIMBAD refs for J035351.7-125506; 3-4 general catalog refs for 2MASS J09263914-4719218 and HD 97448).
reproduce:
  command: python3 findings/code/erosita-gaia-dr4-compact-xray-binaries/analyze.py
  files:
  - path: findings/code/erosita-gaia-dr4-compact-xray-binaries/analyze.py
    label: Standalone ESA Gaia DR4 + HEASARC eRASS1 + NASA MAST TESS reproduction script
  - path: findings/code/erosita-gaia-dr4-compact-xray-binaries/results.json
    label: Verified Gaia DR4 orbits, dynamical masses, X-ray hardness ratios, and TESS checks
  - path: findings/code/erosita-gaia-dr4-compact-xray-binaries/compact_xray_binaries.csv
    label: Full table of the four Tier-1 compact X-ray binaries plus positive and rejected controls
  data_inputs: Public ESA Gaia DR4 TAP (gaia_source, nss_two_body_orbit, nss_masses), HEASARC eROSITA eRASS1 Main and Hard catalogs, and NASA MAST TESS light curves.
---

## Evidence

Cross-matching the Western-sky eROSITA eRASS1 Hard and Main point-source catalogs against ESA Gaia DR4 two-body orbits (`nss_two_body_orbit`) and dynamical companion masses (`nss_masses`), followed by NASA MAST TESS vetting, radio blazar checks, and SIMBAD/literature/Skydex deduplication, isolated **four dynamically supported uncataloged compact X-ray binaries**:

| eROSITA Source | Gaia DR4 ID | `d` (pc) | `P_orb` (d) | `m_1 / m_2` (`M_sun`) | `F_2 / F_1` (upper) | `L_X` (`erg/s`) | TESS Check |
|---|---|---:|---:|---|---:|---:|---|
| **1eRASS J160601.2-400651** (`Gaia DR4 5996887295822366976`) | `Gaia DR4 5996887295822366976` | `201.7` | `2.7513` | `0.832 / 1.268` (`1.224-1.317`) | `2.0%` (`<8.7%`) | `7.12e+29` | amp 4.85%, min 0.960 |
| **1eRASS J092639.2-471919** (`2MASS J09263914-4719218`) | `Gaia DR4 5422389996390004096` | `2457.8` | `204.9017` | `1.609 / 1.565` (`1.398-1.778`) | `20.6%` (`<27.3%`) | `8.27e+32` | No TESS LC; radio-quiet |
| **1eRASS J035351.7-125506** (`Gaia DR4 5111424640348386944`) | `Gaia DR4 5111424640348386944` | `40.7` | `2.0498` | `0.288 / 0.617` (`0.593-0.645`) | `5.9%` (`<9.8%`) | `4.28e+28` | amp 1.82%, min 0.992 |
| **1eRASS J111212.6-523943** (`HD 97448`) | `Gaia DR4 5347712609748531200` | `358.8` | `18.7266` | `1.043 / 1.109` (`1.027-1.193`) | `5.3%` (`<8.2%`) | `3.71e+31` | amp 2.97%, min 0.982 |

1. **`1eRASS J160601.2-400651` (`Gaia DR4 5996887295822366976`, `202 pc`):** Independent Gaia DR4 `SB1` (`P = 2.75127 d`, `K_1 = 117.4 km/s`, `sig = 55.1`) and `OrbitalAlternative` (`P = 2.75160 d`, `i = 92.2 +/- 3.3 deg`) orbits agree to `28 s`, giving `m_1 = 0.832 Msun` and `m_2 = 1.268 [1.224-1.317] Msun` at `fluxratio = 2.0%` (`upper 8.7%`). A `1.27 Msun` main-sequence star is `~400x` brighter than observed, while an equal-mass K+K inner binary is both `~33x` brighter and dynamically unstable inside `a = 10.7 Rsun`. TESS QLP raw `SAP_FLUX` exhibits a smooth `4.85%` near-synchronized K-dwarf starspot modulation (`P = 3.04 d`, `pwr = 0.82`), while high-pass `KSPSAP_FLUX` shows zero sharp eclipses down to `0.6%` (`min = 0.996`) despite `i = 92.2 +/- 3.3 deg`, supporting a degenerate radius near the ONe white-dwarf / low-mass neutron-star boundary with rising `0.2-5 keV` X-rays (`L_X = 7.1e29 erg/s`).
2. **`1eRASS J092639.2-471919` (`2MASS J09263914-4719218`, `2.46 kpc`):** Combined `AstroSpectroSB1` (`P = 204.90 d`, `e = 0.405`, `i = 70.9 deg`, `K_1 = 27.05 km/s`, `gof = 1.45`) pairs an M-giant donor (`BP - RP = 2.74`, `m_1 = 1.61 Msun`) with `m_2 = 1.565 [1.398-1.778] Msun`. Its eROSITA spectrum is heavily absorbed and ultra-hard (`b1 [0.2-0.6 keV] = 0`, `b2 = 2.49e-13`, `b3 = 8.95e-13 erg/s/cm^2`, `b3/b2 = 3.59`, `78.2%` of flux above `2.3 keV`, `L_X = 8.3e32 erg/s`, zero radio counterpart), closely matching and exceeding the hardness of confirmed neutron-star symbiotic positive control `IGR J16194-2810` (`b3/b2 = 1.91`).
3. **`1eRASS J035351.7-125506` (`Gaia DR4 5111424640348386944`, `40.7 pc`):** Dual orbits agree to `5 s` (`P = 2.0498 d`, `i = 71.0 deg`), yielding a dark `0.617 [0.593-0.645] Msun` CO white dwarf (`fluxratio = 5.9%`, ruling out a main-sequence star by `~170x` and an M+M inner binary by `~37x`) around a coronally active `0.288 Msun` M dwarf (`L_X = 4.3e28 erg/s`, TESS QLP spot rotation at `2.33 d`).
4. **`1eRASS J111212.6-523943` (`HD 97448`, `359 pc`):** Dual `18.73 d` orbits (`sig = 177.6`, `i = 105.8 deg`) give a dark `1.109 [1.027-1.193] Msun` massive white dwarf (`fluxratio = 5.3%`) tidally distorting a persistent hard-X-ray giant (`429` eRASS1 counts plus archival ROSAT, `L_X = 3.7e31 erg/s`). TESS QLP (`10,478` pts) confirms clean `2.97%` double-peaked ellipsoidal modulation at `P_orb / 2 ~ 9.15 d` (`pwr = 0.72`) with zero eclipses and zero short-period inner binary.

## Measured

All four systems have `rv_assumed_sb2 = False`, `conf_spectro_period = 1.0`, `bootstrap_probability = 1.0`, and verified eRASS1 point-source X-ray detections (`extent_likelihood = 0`). Separately, cross-matching all 57 Western-sky Gaia DR4 `bh_two_body_orbit` dormant black-hole candidates against the 930,203-source eRASS1 Main catalog yielded zero detections (`F_X < ~1e-14 erg/s/cm^2`), quantifying their deep X-ray quiescence.

## Inferred

- `1eRASS J160601.2-400651`, `1eRASS J035351.7-125506`, and `HD 97448` host dark degenerate companions (ultra-massive ONe WD / low-mass NS, CO WD, and massive WD respectively) whose X-rays arise from either low-level accretion or tidally synchronized coronal activity.
- `1eRASS J092639.2-471919` is a strong candidate wind-accreting symbiotic X-ray binary (`~1.57 Msun` neutron star or massive magnetic white dwarf; its `20.6%` optical flux ratio may reflect symbiotic nebular/disk light or Gaia M-giant photocenter bias, directly testable via optical spectroscopy).

## Confidence

High for the dark compact-companion identifications on `1eRASS J160601.2-400651`, `1eRASS J035351.7-125506`, and `HD 97448`, and strong candidate status for the symbiotic X-ray binary nature of `1eRASS J092639.2-471919`; optical and pointed X-ray spectroscopy are needed to confirm the accretor identities and X-ray emission mechanisms.

## Left out

Seven Tier-2 eRASS1 x Gaia DR4 candidates lacking flux-ratio upper limits or TESS exclusion of luminous companions (`TYC 8611-1423-1`, `TYC 233-1711-1`, `TYC 1317-887-1`, `TYC 9496-1715-1`, `TYC 8959-1108-1`, `CPD-57 8565`, `TYC 8630-958-1`) were held back pending blue/optical spectroscopy.

## Similar known objects

The pipeline recovered confirmed neutron-star symbiotic `IGR J16194-2810` (`P = 192.54 d`, `b3/b2 = 1.91`, `L_X = 1.8e33 erg/s`) as a positive control, while TESS cleanly exposed `1eRASS J151934.7-141629` (`Gaia DR4 6308107498013839360`) as an active `1.839 d` inner K+K hierarchical triple (`m_2 = 1.52 Msun`, `fr = 11.8%`) and four Gaia DR4 `SB1` period-aliasing artifacts.

## What would change this

1. Optical classification spectroscopy of `1eRASS J092639.2-471919` (`H-alpha`, `He II 4686`, `[O III]`) plus pointed Swift-XRT / XMM-Newton / NuSTAR observations testing for an absorbed hard power law, Fe K-alpha fluorescence, and X-ray spin pulsations.
2. High-resolution optical spectroscopy and deep UV photometry (Swift-UVOT / HST) of `1eRASS J160601.2-400651` to separate a hot `1.27 Msun` ONe white dwarf from a low-mass neutron star and test accretion versus coronal X-rays.

## Notes

Reproduces directly from live public ESA Gaia DR4, HEASARC eRASS1, and NASA MAST TESS APIs via `python3 findings/code/erosita-gaia-dr4-compact-xray-binaries/analyze.py`.
