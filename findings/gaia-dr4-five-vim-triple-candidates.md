---
id: gaia-dr4-five-vim-triple-candidates
name: Five hidden triple-star companions in Gaia DR4
batch_count: 5
short_description: Five isolated eclipsing binaries whose Gaia DR4 light-center shifts point to unresolved
  third stars 21 to 39 AU away.
claim: Five isolated eclipsing and variable binaries in Gaia DR4 show high-significance variability-induced
  light-center shifts (SNR 33.6 to 77.1) indicating unresolved outer companions at projected separations
  of 20.9 to 38.5 AU. Blind recovery of the VLTI-resolved 25.5 AU triple HD 167971 validates the physical
  separation scale.
claim_type: new discovery
kind: triple-star-candidate
moving: false
known_host: true
discoverer: Jacob West-Roberts (@jwestrob)
discovered_date: '2026-12-13'
credit:
  observed_by: ESA Gaia Mission (DR4) and Zwicky Transient Facility (ZTF)
  discovered_by: Jacob West-Roberts (@jwestrob)
  measured_by: "Jacob West-Roberts (@jwestrob), with AI agents (Antigravity / Gemini, Claude, Codex)"
data:
  survey: Gaia DR4 NSS VIM and ZTF
  release: Gaia DR4 nss_vim_fl, vari_summary, and gaia_source paired with IRSA ZTF light curves
  usage_rules: Public archive data (ESA Gaia Archive and IRSA)
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 40
  survey: ps1
  blink_surveys:
  - dss2
  - ps1
  - unwise
  figure: findings/assets/gaia-dr4-five-vim-triple-candidates/figure.webp
  figure_caption: 'Variability-induced mover (VIM) triple-star candidates in Gaia DR4. Left: physical
    mechanism showing how dimming of a close eclipsing pair shifts the blended center of light toward
    an unresolved steady third star. Right: projected separation versus VIM detection SNR across 2,973
    clean Galactic eclipsing VIMs, highlighting the five isolated triple candidates (teal) alongside blind
    VLTI benchmark HD 167971 (orange star).'
coords:
  ra_deg: 310.617975
  dec_deg: 9.254924
  epoch_mjd: null
identifiers:
- Gaia DR4 1750899360165927040
- ASASSN-V J204228.32+091517.7
- ZTF J183210.01+685523.3
- Gaia DR4 2259046699120698880
- ATO J274.0915+08.4175
- Gaia DR4 4481270165421981568
- CzeV2625
- ATO J091.2933+12.7135
- Gaia DR4 3342742608046963328
- CRTS J094304.3-213912
- Gaia DR4 5664664669144614528
summary_rows:
- label: '1750899360165927040'
  value: D_proj = 38.54 AU, SNR 77.1
  dim: Lead target; absent from SIMBAD; 0.52 mag Gaia range
- label: ZTF J1832+6855
  value: D_proj = 28.00 AU, SNR 64.8
  dim: 0.308 d contact EB; 354 ZTF epochs; 0 neighbors < 5"
- label: ATO J274+0841
  value: D_proj = 24.31 AU, SNR 38.8
  dim: 0.304 d contact EB; 87 ZTF epochs; 0 neighbors < 5"
- label: CzeV2625
  value: D_proj = 22.67 AU, SNR 33.6
  dim: 0.366 d contact EB; 147 ZTF epochs; 0 neighbors < 5"
- label: CRTS J0943-2139
  value: D_proj = 20.87 AU, SNR 48.2
  dim: 0.269 d contact EB; cleanest gof (2.71); 302 ZTF epochs
- label: VLTI benchmark
  value: HD 167971 at 25.52 AU
  dim: Blind recovery matching resolved ~25 AU triple scale
known_check:
  date: '2026-12-13'
  sources:
  - SIMBAD
  - AAVSO VSX
  - Gaia DR4 nss_vim_fl and gaia_source 5-arcsecond cone search
  - IRSA ZTF photometry
  - Skydex findings index
  result: Gaia DR4 1750899360165927040 is absent from SIMBAD and appears in VSX only as an automated variable
    entry (ASASSN-V J204228.32+091517.7, W1 - W2 = -0.02 mag). The other four appear in VSX and SIMBAD
    solely as short-period contact eclipsing binaries with zero reported 20 to 40 AU outer companions
    or Skydex entries.
reproduce:
  command: python3 findings/code/gaia-dr4-five-vim-triple-candidates/verify.py
  files:
  - path: findings/code/gaia-dr4-five-vim-triple-candidates/verify.py
    label: Verification script confirming D_proj, VIM SNR, isolation checks, and optional live Gaia DR4
      nss_vim_fl TAP query
  - path: findings/code/gaia-dr4-five-vim-triple-candidates/catalog.csv
    label: Gaia DR4 VIM, parallax, isolation, and ZTF variability table for all 5 candidates plus VLTI
      benchmark HD 167971
  data_inputs: Public Gaia DR4 nss_vim_fl, vari_summary, and gaia_source tables via ESA TAP, plus public
    ZTF light curves via IRSA.
reported_to: not yet
viewer_data:
  export_pill: 5 isolated eclipsing binaries with 21 to 39 AU Gaia VIM wobbles
  plot:
    mode: scatter
    title: Projected VIM separation vs detection SNR across 2,973 eclipsing VIMs
    x_label: Projected photocenter separation, D_proj = vim_d / parallax (AU)
    y_label: Gaia VIM detection signal-to-noise (SNR)
    series:
    - label: Clean Galactic eclipsing VIMs (2,973)
      color: '#94A3B8'
      style: points
      points:
      - - 0.05
        - 5.6
      - - 0.09
        - 8.07
      - - 0.11
        - 5.02
      - - 0.13
        - 5.29
      - - 0.15
        - 6.75
      - - 0.17
        - 6.07
      - - 0.19
        - 8.92
      - - 0.2
        - 5.57
      - - 0.22
        - 5.17
      - - 0.23
        - 5.09
      - - 0.25
        - 5.73
      - - 0.27
        - 10.42
      - - 0.29
        - 5.77
      - - 0.31
        - 6.11
      - - 0.33
        - 6.41
      - - 0.34
        - 5.51
      - - 0.36
        - 6.66
      - - 0.37
        - 7.78
      - - 0.39
        - 8.23
      - - 0.4
        - 5.44
      - - 0.42
        - 8.84
      - - 0.43
        - 26.27
      - - 0.45
        - 5.54
      - - 0.46
        - 9.31
      - - 0.48
        - 8.37
      - - 0.5
        - 6.2
      - - 0.52
        - 12.05
      - - 0.53
        - 5.89
      - - 0.55
        - 7.38
      - - 0.56
        - 8.06
      - - 0.58
        - 5.3
      - - 0.6
        - 17.18
      - - 0.62
        - 11.68
      - - 0.63
        - 10.51
      - - 0.65
        - 8.25
      - - 0.66
        - 7.34
      - - 0.67
        - 18.93
      - - 0.7
        - 8.07
      - - 0.72
        - 11.0
      - - 0.73
        - 5.82
      - - 0.75
        - 6.26
      - - 0.76
        - 10.87
      - - 0.78
        - 8.86
      - - 0.79
        - 5.92
      - - 0.8
        - 6.68
      - - 0.82
        - 9.37
      - - 0.84
        - 5.46
      - - 0.85
        - 9.42
      - - 0.89
        - 12.65
      - - 0.91
        - 6.34
      - - 0.93
        - 5.16
      - - 0.95
        - 24.07
      - - 0.97
        - 7.24
      - - 0.99
        - 8.85
      - - 1.0
        - 9.19
      - - 1.02
        - 5.56
      - - 1.05
        - 11.12
      - - 1.08
        - 5.32
      - - 1.1
        - 20.34
      - - 1.12
        - 6.56
      - - 1.14
        - 9.64
      - - 1.17
        - 7.85
      - - 1.19
        - 18.05
      - - 1.21
        - 6.88
      - - 1.23
        - 66.29
      - - 1.25
        - 7.62
      - - 1.28
        - 18.82
      - - 1.3
        - 12.71
      - - 1.32
        - 9.85
      - - 1.33
        - 27.22
      - - 1.35
        - 18.41
      - - 1.36
        - 7.87
      - - 1.38
        - 15.01
      - - 1.4
        - 7.09
      - - 1.42
        - 28.84
      - - 1.45
        - 11.55
      - - 1.46
        - 10.3
      - - 1.48
        - 26.96
      - - 1.5
        - 33.42
      - - 1.52
        - 6.65
      - - 1.55
        - 11.03
      - - 1.56
        - 11.19
      - - 1.6
        - 14.56
      - - 1.62
        - 14.61
      - - 1.64
        - 13.8
      - - 1.67
        - 15.64
      - - 1.7
        - 21.84
      - - 1.71
        - 21.97
      - - 1.74
        - 5.32
      - - 1.77
        - 12.81
      - - 1.79
        - 13.62
      - - 1.82
        - 6.53
      - - 1.84
        - 22.6
      - - 1.87
        - 10.01
      - - 1.89
        - 11.36
      - - 1.92
        - 6.28
      - - 1.95
        - 11.66
      - - 1.98
        - 32.12
      - - 2.01
        - 7.22
      - - 2.03
        - 26.62
      - - 2.05
        - 10.97
      - - 2.08
        - 15.52
      - - 2.11
        - 8.79
      - - 2.14
        - 23.43
      - - 2.16
        - 32.51
      - - 2.19
        - 6.54
      - - 2.21
        - 10.75
      - - 2.24
        - 18.37
      - - 2.28
        - 13.27
      - - 2.32
        - 7.46
      - - 2.34
        - 31.07
      - - 2.38
        - 19.81
      - - 2.42
        - 31.31
      - - 2.45
        - 24.53
      - - 2.49
        - 10.17
      - - 2.52
        - 31.38
      - - 2.56
        - 5.33
      - - 2.58
        - 9.57
      - - 2.61
        - 16.47
      - - 2.63
        - 26.01
      - - 2.66
        - 24.1
      - - 2.69
        - 18.85
      - - 2.73
        - 14.74
      - - 2.75
        - 8.75
      - - 2.77
        - 12.42
      - - 2.8
        - 8.81
      - - 2.85
        - 13.53
      - - 2.87
        - 31.66
      - - 2.9
        - 7.26
      - - 2.94
        - 7.6
      - - 2.97
        - 27.71
      - - 3.0
        - 12.53
      - - 3.04
        - 28.38
      - - 3.08
        - 15.58
      - - 3.12
        - 9.27
      - - 3.16
        - 27.08
      - - 3.2
        - 5.61
      - - 3.24
        - 21.99
      - - 3.29
        - 35.28
      - - 3.33
        - 34.11
      - - 3.37
        - 39.29
      - - 3.42
        - 30.9
      - - 3.46
        - 19.68
      - - 3.51
        - 18.95
      - - 3.54
        - 7.63
      - - 3.58
        - 44.49
      - - 3.64
        - 39.05
      - - 3.67
        - 9.67
      - - 3.7
        - 16.62
      - - 3.74
        - 13.47
      - - 3.78
        - 7.84
      - - 3.81
        - 16.68
      - - 3.85
        - 12.13
      - - 3.88
        - 9.23
      - - 3.95
        - 14.09
      - - 3.99
        - 28.72
      - - 4.03
        - 39.37
      - - 4.09
        - 21.9
      - - 4.15
        - 15.48
      - - 4.2
        - 25.45
      - - 4.27
        - 36.47
      - - 4.32
        - 24.82
      - - 4.38
        - 26.48
      - - 4.44
        - 21.41
      - - 4.49
        - 16.79
      - - 4.56
        - 34.5
      - - 4.63
        - 24.91
      - - 4.72
        - 25.67
      - - 4.8
        - 13.72
      - - 4.93
        - 7.16
      - - 5.03
        - 22.96
      - - 5.15
        - 30.75
      - - 5.22
        - 38.77
      - - 5.29
        - 30.62
      - - 5.4
        - 57.71
      - - 5.46
        - 13.88
      - - 5.58
        - 71.0
      - - 5.65
        - 36.88
      - - 5.73
        - 31.37
      - - 5.85
        - 22.3
      - - 5.97
        - 48.2
      - - 6.04
        - 36.91
      - - 6.16
        - 27.74
      - - 6.3
        - 35.29
      - - 6.44
        - 32.94
      - - 6.57
        - 21.2
      - - 6.7
        - 19.51
      - - 6.92
        - 44.79
      - - 7.13
        - 92.36
      - - 7.29
        - 25.23
      - - 7.49
        - 18.17
      - - 7.65
        - 31.41
      - - 7.73
        - 22.63
      - - 7.99
        - 10.83
      - - 8.2
        - 19.19
      - - 8.34
        - 59.7
      - - 8.6
        - 24.29
      - - 8.81
        - 79.92
      - - 9.05
        - 35.29
      - - 9.24
        - 35.33
      - - 9.49
        - 44.62
      - - 9.76
        - 46.51
      - - 10.02
        - 51.3
      - - 10.49
        - 65.77
      - - 10.86
        - 65.03
      - - 11.07
        - 35.97
      - - 11.32
        - 60.73
      - - 11.81
        - 47.55
      - - 12.32
        - 54.15
      - - 12.84
        - 43.71
      - - 13.25
        - 24.81
      - - 13.87
        - 38.41
      - - 14.43
        - 29.7
      - - 15.09
        - 36.18
      - - 15.77
        - 36.3
      - - 16.37
        - 36.59
      - - 17.43
        - 45.88
      - - 20.11
        - 47.31
      - - 23.02
        - 33.13
      - - 31.27
        - 89.48
    - label: Five isolated triple-star candidates
      color: '#00838F'
      style: points
      points:
      - - 38.54
        - 77.09
      - - 28.0
        - 64.78
      - - 24.31
        - 38.77
      - - 22.67
        - 33.65
      - - 20.87
        - 48.24
    - label: HD 167971 (blind VLTI 25.5 AU benchmark)
      color: '#DB693B'
      style: points
      points:
      - - 25.52
        - 30.05
---

## Evidence

When a close eclipsing binary orbits near an unresolved steady third star, Gaia sees their combined light as one point. Each time the inner pair dims during an eclipse, the blended center of light slides toward the steady companion. Gaia DR4 measures this synchronized brightness and position wobble directly from epoch astrometry and photometry in its variability-induced mover (VIM) table (`gaiadr4.nss_vim_fl`). Dividing the measured photocenter shift `vim_d` by the parallax gives a direct lower bound on the projected separation between the binary and its steady companion.

We mined all 3,775 Gaia DR4 variability-induced movers after removing pulsating red giants, young stellar objects, extragalactic sources, and noisy parallaxes. Five isolated eclipsing and variable binaries stand out at the upper edge of the 2,973-star clean eclipsing sample. They combine projected separations of 20.9 to 38.5 AU with detection SNR from 33.6 to 77.1. Every candidate has a single-peaked Gaia image profile (`ipd_frac_multi_peak = 0`), zero resolved Gaia neighbors within 5 arcseconds, and confirmed ZTF variability across 87 to 356 epochs.

As an empirical scale validation, the same pipeline blindly recovered HD 167971 (MY Ser). This massive hierarchical triple was previously resolved near 25 AU with the Very Large Telescope Interferometer. Gaia's VIM vector recovers HD 167971 at 25.52 AU (SNR 30.0), matching the interferometric scale.

- **Gaia DR4 1750899360165927040 (lead candidate):** Absent from SIMBAD and listed in VSX as ASASSN-V J204228.32+091517.7 with bare photospheric colors (W1 - W2 = -0.02 mag), this 1,534 pc variable swings by 0.52 mag in Gaia and across 356 ZTF epochs. Its 25.13 ± 0.33 mas astrometric shift (SNR 77.1) gives a projected separation of 38.54 AU.
- **ZTF J183210.01+685523.3:** This 0.308-day contact eclipsing binary sits at 1,489 pc and shows an 18.80 ± 0.29 mas VIM shift (SNR 64.8, goodness of fit 4.71). That shift corresponds to a projected separation of 28.00 AU, backed by 354 ZTF epochs.
- **ATO J274.0915+08.4175:** This 0.304-day contact binary at 1,356 pc shows a 17.93 ± 0.46 mas shift (SNR 38.8, goodness of fit 4.70). Its projected separation is 24.31 AU across 87 ZTF epochs.
- **CzeV2625 (ATO J091.2933+12.7135):** This 0.366-day contact binary at 1,686 pc exhibits a 13.44 ± 0.40 mas shift (SNR 33.6, goodness of fit 4.71). It gives a projected separation of 22.67 AU with 0.32-magnitude ZTF eclipses across 147 epochs.
- **CRTS J094304.3-213912:** This 0.269-day contact binary at 1,490 pc carries the cleanest astrometric fit (goodness of fit 2.71). Its 14.01 ± 0.29 mas shift (SNR 48.2) gives a projected separation of 20.87 AU across 302 ZTF epochs.

## Measured

| Target | Gaia DR4 Source ID | Coordinates (deg) | d (pc) | VIM Shift (mas) | VIM SNR | Projected Sep (AU) | EB Period (d) | ZTF Epochs |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **Gaia DR4 1750899360165927040** | `1750899360165927040` | `310.6180, +9.2549` | 1,534 | 25.13 ± 0.33 | 77.1 | 38.54 | n/a | 356 |
| **ZTF J183210.01+685523.3** | `2259046699120698880` | `278.0418, +68.9231` | 1,489 | 18.80 ± 0.29 | 64.8 | 28.00 | 0.3080 | 354 |
| **ATO J274.0915+08.4175** | `4481270165421981568` | `274.0915, +8.4176` | 1,356 | 17.93 ± 0.46 | 38.8 | 24.31 | 0.3037 | 87 |
| **CzeV2625** | `3342742608046963328` | `91.2934, +12.7135` | 1,686 | 13.44 ± 0.40 | 33.6 | 22.67 | 0.3662 | 147 |
| **CRTS J094304.3-213912** | `5664664669144614528` | `145.7671, -21.6541` | 1,490 | 14.01 ± 0.29 | 48.2 | 20.87 | 0.2685 | 302 |

Full astrometric, photometric, isolation, and benchmark parameters (including HD 167971) are stored in `findings/code/gaia-dr4-five-vim-triple-candidates/catalog.csv`.

## Inferred

The projected separation `D_proj = vim_d / parallax` sets a strict lower bound on the physical sky separation. The measured light-center shift equals the true separation multiplied by the steady companion's light share. When the third star supplies roughly half the optical light, the true separation sits near 40 to 80 AU. That range matches the outer companions thought to tighten contact binaries via Kozai-Lidov oscillations and tidal friction.

Zero Gaia neighbors within 5 arcseconds eliminates wide field blends, while an unrelated background star within 20 to 50 milliarcseconds sits below Gaia's angular resolution. Local star densities yield formal chance alignment probabilities between 0.00023 and 0.0022 per system.

## Confidence

High that Gaia DR4 detects genuine light-center shifts synchronized with brightness changes across all five isolated targets. Moderate that every target is a physically bound hierarchical triple, since tight chance alignments under 50 milliarcseconds can mimic the same astrometric vector. HD 167971 verifies recall on one resolved benchmark, and a matched eclipsing-binary null calibration is needed to establish the catalog false-positive rate.

## Left out

Four other wide eclipsing VIM stars at the top of our screen were excluded after Gaia DR4 cone searches revealed one to ten neighbor stars within 5 arcseconds. These are ATO J281.0875-06.7076, Gaia DR4 6056309886363863680, Gaia DR4 5826860913670398464, and ATO J331.0911+47.1528. Known cataclysmic variables and symbiotic binaries recovered in the same catalog (GK Per, BG Tri, V341 Ara, and V840 Cen) sit below 0.6 AU and were excluded as previously known compact binaries.

## Open questions

1. High-contrast adaptive optics or speckle imaging at 20 to 80 milliarcsecond resolution can directly resolve the steady companions and verify common proper motion over two years.
2. Running the same VIM pipeline on 100 matched control eclipsing binaries without third stars will calibrate the empirical false-positive tail of Gaia DR4's `nss_vim_fl` catalog.
3. High-resolution optical spectroscopy can search for narrow stationary absorption lines from each outer companion superimposed on the broadened lines of the contact binary.

## Reproduce

Run `python3 findings/code/gaia-dr4-five-vim-triple-candidates/verify.py` to check `D_proj`, VIM SNR, isolation flags, and the HD 167971 benchmark from `catalog.csv`. Pass `--live` to verify the Gaia DR4 `nss_vim_fl` vectors and parallaxes directly from ESA TAP.
