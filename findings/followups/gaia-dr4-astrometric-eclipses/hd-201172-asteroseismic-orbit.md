---
parent: gaia-dr4-astrometric-eclipses
id: hd-201172-asteroseismic-orbit
title: 3-mode Delta Scuti pulsation timing confirms HD 201172's Gaia DR4 orbit and solves its missing companion mass (M2 = 1.65 Msun)
kind: follow-up
author: Jacob West-Roberts (@jwestrob)
date: '2026-12-12'
summary: TESS S101-S105 3-mode Delta Scuti timing confirms HD 201172's Gaia DR4 109.40 d, e = 0.501 orbit (a_1 sin i = 153.2 ± 8.3 s, F = 342.7, p = 7.0e-29) and solves M_2 = 1.65 Msun (DR4 m2 = NaN).
reproduce:
  command: python3 findings/followups/gaia-dr4-astrometric-eclipses/code/hd-201172-asteroseismic-orbit/analyze.py
  files:
  - path: findings/followups/gaia-dr4-astrometric-eclipses/code/hd-201172-asteroseismic-orbit/analyze.py
    label: End-to-end 5-sector SPOC Delta Scuti phase-delay orbit fit, 200 controls, M2 mass solver, and S103 TPF check
  - path: findings/followups/gaia-dr4-astrometric-eclipses/code/hd-201172-asteroseismic-orbit/results.json
    label: Machine-readable pulsation orbit fit, dynamic mass solution, and control metrics
  - path: findings/followups/gaia-dr4-astrometric-eclipses/code/hd-201172-asteroseismic-orbit/phase_delays.csv
    label: Non-overlapping 5-day light-travel-time delays for all 3 modes vs. fixed Gaia DR4 prediction
  data_inputs: Public NASA MAST TESS SPOC Sectors 101-105 light curves + Sector 103 TPF, and ESA Gaia DR4 TAP.
plot:
  mode: timeseries
  title: 'HD 201172: 3-mode Delta Scuti light-travel delays vs. fixed Gaia DR4 109.40 d orbit'
  x_label: Time (BTJD)
  y_label: Pulsation light-travel delay τ (s)
  series:
  - label: Fixed Gaia DR4 orbital curve
    color: '#171b1f'
    style: line
    points:
    - - 4103.94
      - 195.8
    - - 4108.94
      - 182.0
    - - 4113.94
      - 163.9
    - - 4118.94
      - 141.6
    - - 4123.39
      - 118.6
    - - 4129.55
      - 82.2
    - - 4133.94
      - 53.5
    - - 4138.94
      - 18.8
    - - 4143.94
      - -16.9
    - - 4148.82
      - -50.2
    - - 4154.91
      - -80.6
    - - 4158.94
      - -82.3
    - - 4163.94
      - -46.8
    - - 4168.94
      - 16.6
    - - 4173.94
      - 76.6
    - - 4178.94
      - 123.8
    - - 4183.94
      - 158.6
    - - 4188.27
      - 180.2
    - - 4195.22
      - 201.2
    - - 4198.94
      - 206.6
    - - 4202.99
      - 208.3
    - - 4208.97
      - 203.8
    - - 4213.94
      - 194.4
    - - 4217.61
      - 184.3
    - - 4224.08
      - 160.8
    - - 4228.94
      - 138.6
  - label: Mode f1 (14.58 d^-1)
    color: '#2876be'
    style: points
    points:
    - - 4103.94
      - 209.3
      - 9.2
    - - 4108.94
      - 203.0
      - 9.5
    - - 4113.94
      - 187.9
      - 10.9
    - - 4118.94
      - 114.6
      - 10.6
    - - 4123.39
      - 190.4
      - 10.2
    - - 4129.55
      - 68.6
      - 11.3
    - - 4133.94
      - 70.3
      - 8.7
    - - 4138.94
      - -35.5
      - 14.9
    - - 4143.94
      - -37.7
      - 11.3
    - - 4148.82
      - -55.5
      - 9.2
    - - 4154.91
      - -99.4
      - 15.5
    - - 4158.94
      - -115.5
      - 15.0
    - - 4163.94
      - -76.9
      - 26.0
    - - 4168.94
      - -29.4
      - 12.3
    - - 4173.94
      - 66.3
      - 12.5
    - - 4178.94
      - 112.5
      - 21.0
    - - 4183.94
      - 142.1
      - 15.9
    - - 4188.27
      - 192.0
      - 19.5
    - - 4195.22
      - 176.1
      - 22.6
    - - 4198.94
      - 253.9
      - 20.1
    - - 4202.99
      - 148.4
      - 19.9
    - - 4208.97
      - 251.6
      - 9.8
    - - 4213.94
      - 196.7
      - 11.3
    - - 4217.61
      - 235.7
      - 16.1
    - - 4224.08
      - 202.2
      - 16.8
    - - 4228.94
      - 110.8
      - 12.9
  - label: Mode f3 (27.43 d^-1)
    color: '#db693b'
    style: points
    points:
    - - 4103.94
      - 205.9
      - 20.7
    - - 4108.94
      - 160.6
      - 24.5
    - - 4113.94
      - 142.2
      - 24.8
    - - 4118.94
      - 114.1
      - 24.6
    - - 4123.39
      - 109.5
      - 24.0
    - - 4129.55
      - 69.1
      - 22.7
    - - 4133.94
      - 42.4
      - 20.7
    - - 4138.94
      - 29.8
      - 29.1
    - - 4143.94
      - 14.5
      - 25.0
    - - 4148.82
      - -27.7
      - 18.3
    - - 4154.91
      - -67.0
      - 30.9
    - - 4158.94
      - -52.5
      - 30.4
    - - 4163.94
      - -73.4
      - 58.2
    - - 4168.94
      - 51.4
      - 23.2
    - - 4173.94
      - 91.8
      - 22.7
    - - 4178.94
      - 106.9
      - 38.5
    - - 4183.94
      - 179.6
      - 24.8
    - - 4188.27
      - 161.4
      - 33.7
    - - 4195.22
      - 237.5
      - 37.5
    - - 4198.94
      - 176.3
      - 32.3
    - - 4202.99
      - 180.3
      - 28.8
    - - 4208.97
      - 224.6
      - 16.8
    - - 4213.94
      - 141.3
      - 15.5
    - - 4217.61
      - 230.4
      - 26.2
    - - 4224.08
      - 165.8
      - 21.8
    - - 4228.94
      - 123.0
      - 16.6
images:
  figure: findings/followups/gaia-dr4-astrometric-eclipses/assets/hd-201172-asteroseismic-orbit/figure.webp
  figure_caption: 'Left: 5-day light-travel delays of three independent Delta Scuti modes across TESS Sectors 101-105 overlaid on the fixed Gaia DR4 orbit (a_1 sin i = 153.2 s, F = 342.7, p = 7.0e-29). Center: 131-day amplitude spectrum highlighting the three timed modes. Right: Sector 103 SPOC 2D pixel difference image localizing the periastron eclipse 0.08 px on HD 201172.'
coords:
  ra_deg: 317.602372
  dec_deg: -59.407791
evidence:
- label: Fixed Gaia DR4 timing
  value: a_1 sin i = 153.2 ± 8.3 s (0.3069 AU), F = 342.7, p = 6.95e-29; controls 2/200
- label: Free pulsation-only fit
  value: 'e = 0.574 ± 0.114 (Gaia DR4: 0.501 ± 0.058), F = 83.2, p = 1.89e-25'
- label: Mode coherence
  value: r(f1, f3) = 0.936, r(f1, f2) = 0.770, r(f2, f3) = 0.770
- label: Dynamic mass & photocenter
  value: f(M) = 0.322 ± 0.052 Msun → M_2 = 1.65 [1.42, 1.81] Msun; a_1 = 1.69 mas vs. Gaia a_0 = 1.02 mas
- label: S103 2D pixel check
  value: 0.083 px on HD 201172 (SPOC TPF periastron eclipse)
---

## Findings
- **Context in the parent catalog:** In the parent `catalog.csv`, **HD 201172** (`HIP 104525`, `TIC 231632822`, `Gaia DR4 6453022649518870912`, `G = 6.94`, `181.3 pc`) appears as a previously reported candidate (`Zenodo: Zhou, doi:10.5281/zenodo.23609657`) with only one observed cycle per eclipse (`P_tess = NaN`) and an undetermined secondary mass in Gaia DR4 `nss_masses` (`m_1 = 2.094 Msun`, `m_2 = NaN`, wide allowed interval `[0.78, 3.25] Msun`).
- **Independent confirmation of the Gaia DR4 orbit via 3-mode pulsation timing:** Out-of-eclipse continuous TESS SPOC photometry across Sectors `101–105` (`131 days`) reveals a rich Delta Scuti spectrum led by `f_1 = 14.57966 d⁻¹` (`1214 ppm`), `f_2 = 12.94077 d⁻¹` (`618 ppm`), and `f_3 = 27.43076 d⁻¹` (`346 ppm`). Measuring non-overlapping 5-day pulsation phase delays (`26` bins) shows all three modes marching together (`r(f_1, f_3) = 0.936`, `r(f_1, f_2) = 0.770`) across a `~300 s` peak-to-peak light-travel-time swing. Fixing `(P, e, ω, T_p)` strictly to Gaia DR4's `Orbital` solution (`P = 109.3963 d`, `e = 0.501`, `i = 90.96°`) and fitting only the projected semi-major axis yields **`a_1 sin i = 153.2 ± 8.3 s` (`0.3069 AU`)**, dropping `χ²` from `950.3` to `163.1` (**`F = 342.7`, `p = 6.95e-29`**; only `2/200` phase-shifted control orbits reach comparable `F`, solely in the immediately adjacent phase bins). Allowing `(e, ω, T_p, a_1)` to float freely using pulsations alone independently recovers `e = 0.574 ± 0.114` (matching Gaia DR4's `0.501 ± 0.058` within `0.6σ`, `F = 83.2`, `p = 1.89e-25`).
- **Solving the missing companion mass (`M_2`) and photocenter dilution:** Because the eclipsing geometry fixes `sin i ≈ 1` (`i = 90.96°`), the pulsation mass function `f(M) = (a_1 sin i)³ / P_yr² = 0.322 ± 0.052 Msun` combined with Gaia DR4's `m_1 = 2.094 Msun` directly solves **`M_2 = 1.65 Msun`** (`[1.42, 1.81] Msun`, or `1.79 Msun` from the free pulsation fit). Converting `a_1` to angular units gives `a_1 = 1.69 mas` versus Gaia DR4's photocenter semi-major axis `a_0 = 1.02 mas`: the ratio `a_0 / a_1 = 0.61` directly measures photocenter dilution from a luminous `~1.65 Msun` A/F companion (`l ≈ 0.3`), explaining both the deep (`~10%`) primary and secondary eclipses and why Gaia's astrometry-only mass pipeline left `m_2` undetermined.
- **2D SPOC pixel verification:** Differencing the Sector 103 2-minute SPOC Target Pixel File across the periastron eclipse (`BTJD 4160.67`) confirms the eclipse centers `0.083 px` on HD 201172.

![HD 201172 3-mode Delta Scuti pulsation orbit, spectrum, and S103 pixel check](assets/hd-201172-asteroseismic-orbit/figure.webp)

## Limits
- Continuous SPOC coverage spans `131 days` (`1.20` orbital cycles), so the free-parameter pulsation fit fixes `P` to Gaia DR4's `109.396 d` period; longer baselines or ground radial velocities are needed to measure `P` from pulsations alone and to derive the primary mass `M_1` independently of Gaia's photometric `m_1 = 2.094 Msun` prior.
- Our `M_2` uncertainty propagates both `a_1 sin i` and Gaia's `m_1` bounds (`[1.83, 2.18] Msun`), assuming the three timed Delta Scuti modes originate on the `2.09 Msun` primary rather than the companion.
