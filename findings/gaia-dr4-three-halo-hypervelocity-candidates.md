---
id: gaia-dr4-three-halo-hypervelocity-candidates
name: Three high-latitude hypervelocity star candidates in Gaia DR4
batch_count: 3
short_description: Three isolated halo stars in Gaia DR4 exceed Milky Way escape speed at 2.8 to 3.3 sigma with clean astrometry.
claim: Three isolated high-latitude halo stars in Gaia DR4 exceed the Milky Way escape speed by 2.78 to 3.34 standard deviations and show zero astrometric scan-angle periodicity. Independent archival imaging over 5 to 41 years confirms their proper motions, and J1429+4456 traces back within 0.69 to 1.66 kpc of the Galactic Center 14 to 21 million years ago for modest positive radial velocities.
claim_type: new discovery
kind: hypervelocity-star-candidate
moving: false
known_host: false
discoverer: Jacob West-Roberts (@jwestrob)
discovered_date: '2026-12-13'
credit:
  observed_by: ESA Gaia Mission (DR4 and DR3), Pan-STARRS1 DR2, Legacy Survey DR10, ZTF, and USNO-B1.0
  discovered_by: Jacob West-Roberts (@jwestrob)
  measured_by: "Jacob West-Roberts (@jwestrob), with AI agents (Antigravity / Gemini, Claude, Codex)"
data:
  survey: Gaia DR4, Legacy Survey DR10, Pan-STARRS1 DR2, and ZTF
  release: Gaia DR4 gaia_source, spurious_signal, and ap_xp paired with Legacy DR10, PS1 DR2, and ZTF DR22
  usage_rules: Public archive data (ESA Gaia Archive, Legacy Survey, MAST PS1, VizieR USNO-B1.0, and SNAD ZTF)
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 36
  survey: legacy
  blink_surveys:
  - legacy
  - ps1
  - dss2
  figure: findings/assets/gaia-dr4-three-halo-hypervelocity-candidates/figure.webp
  figure_caption: 'Three isolated high-latitude Gaia DR4 halo hypervelocity star candidates. Panel A shows 28-arcsecond Legacy Survey DR10 optical cutouts confirming clean isolation for J1636+2841, J2349-0912, and J1429+4456. Panel B plots minimum Galactocentric speed versus distance against the Milky Way escape band (530 to 567 km/s), marking three-sigma parallax floors with filled circles and photometric or Gaia spectrum-fit distances with diamonds, including the 3.0 kpc dwarf-fit caveat for J1636+2841. Panel C shows Galactocentric backward orbit tracebacks for J1429+4456 alongside the verified S5-HVS1 Galactic Center control.'
coords:
  ra_deg: 249.133376
  dec_deg: 28.697152
  epoch_mjd: null
identifiers:
- Gaia DR4 1310924108657120256
- Gaia DR4 2435900631890908416
- Gaia DR4 1494397041300351488
- USNO-B1.0 1186-0246381
- USNO-B1.0 0807-0680271
- USNO-B1.0 1349-0249601
summary_rows:
- label: J1636+2841 (lead)
  value: 3.34 sigma (3.22 sys)
  dim: b = +40.7 deg; v_gc_min_lo = 689 km/s; PS1 resid 0.003"; needs log g
- label: J2349-0912
  value: 2.86 sigma (2.63 sys)
  dim: b = -66.9 deg; subgiant fit 5.77 kpc -> 633 km/s; PS1 resid 0.006"
- label: J1429+4456
  value: 2.78 sigma (2.51 sys)
  dim: b = +63.5 deg; newly emerged in DR4; traces 0.69-1.66 kpc from Sgr A*
- label: Astrometry audit
  value: 0 spurious circ freq
  dim: All 3 have clean scan-angle chi2 (1.24 to 1.86) and RUWE 0.99 to 1.07
- label: Proper-motion check
  value: 0.003" to 0.009" PS1
  dim: Independently verified over 5 to 6 yr (PS1) and 40 to 41 yr (USNO-B1)
- label: Blind recall
  value: 7/7 + 3 El-Badry+26
  dim: 100% blind recovery of eligible hypervelocity and D6 controls
known_check:
  date: '2026-12-13'
  sources:
  - SIMBAD (30 arcsec)
  - Gaia DR3 and Gaia DR4
  - Skydex findings index (864+ entries)
  - arXiv, OpenAlex, and Zenodo (including El-Badry et al. 2023 and 2026)
  result: Zero mentions of any of the three stars in SIMBAD, Skydex, arXiv, OpenAlex, or Zenodo. All three appear only as unflagged faint stars in Gaia DR3/DR4, Legacy DR10, Pan-STARRS1, and USNO-B1.0.
reproduce:
  command: python3 findings/code/gaia-dr4-three-halo-hypervelocity-candidates/verify.py
  files:
  - path: findings/code/gaia-dr4-three-halo-hypervelocity-candidates/verify.py
    label: Standard-library verification script reproducing kinematics, bound significance, PS1 residuals, and optional live ESA TAP spurious_signal audit
  - path: findings/code/gaia-dr4-three-halo-hypervelocity-candidates/catalog.csv
    label: Full Gaia DR4/DR3 astrometry, spurious_signal, PS1 proper-motion checks, and GSP-Phot table for the 3 halo stars, J0839-4758, and 10 controls
  data_inputs: Public ESA Gaia DR4 (gaia_source, spurious_signal, ap_xp), Pan-STARRS1 DR2, Legacy Survey DR10, USNO-B1.0, and SNAD ZTF DR22.
reported_to: not yet
viewer_data:
  export_pill: 3 clean high-latitude Gaia DR4 halo hypervelocity candidates (2.78 to 3.34 sigma)
  plot:
    mode: scatter
    title: Unbound parallax significance vs 3-sigma minimum Milky Way speed
    x_label: Bound-parallax significance, N_sigma_unbound
    y_label: Minimum Galactocentric speed at 3-sigma floor (km/s)
    x_min: 1.5
    x_max: 21.5
    y_min: 350
    y_max: 1850
    annotations:
    - x: 3.1
      y: 790
      text: '3 new halo candidates (teal)'
      align: center
    - x: 5.4
      y: 1030
      text: 'J0839-4758 (5.40 sigma)'
      align: center
    series:
    - label: Blindly recovered controls (D6-1/3, S5-HVS1, EB23, EB26)
      color: '#94A3B8'
      style: points
      points:
      - [15.85, 1187.5]
      - [19.97, 1729.9]
      - [6.63, 861.9]
      - [3.64, 628.0]
      - [2.48, 505.7]
      - [4.42, 757.1]
      - [3.14, 564.6]
      - [2.42, 435.3]
    - label: Companion Vela discovery (J0839-4758)
      color: '#DB693B'
      style: points
      points:
      - [5.4, 932.1]
    - label: Three clean high-latitude halo candidates
      color: '#00838F'
      style: points
      points:
      - [3.34, 688.9]
      - [2.86, 510.6]
      - [2.78, 488.6]
---

## Evidence

Three isolated stars far above and below the Galactic plane in Gaia DR4 exceed the Milky Way escape velocity at 2.78 to 3.34 standard deviations while passing every astrometric, imaging, and variability check. All three sit at Galactic latitudes above 40 degrees with low dust reddening (E(B-V) between 0.011 and 0.028 mag), clean Legacy Survey DR10 isolation, and zero Gaia neighbors within 3 arcseconds.

Four independent checks validate each candidate ahead of optical spectroscopy:

1. **Multi-epoch proper motion verification:** Comparing Gaia DR4 positions against Pan-STARRS1 DR2 over 4.9 to 5.8 years matches the predicted proper motions to 0.003 to 0.009 arcseconds. A stationary star would miss by 0.10 to 0.23 arcseconds over the same interval. Four-decade USNO-B1.0 plate astrometry from 1976 to 1978 independently confirms both the direction and speed of sky motion for all three stars.
2. **Clean single-star astrometry and zero scan-angle periodicity:** All three stars yield clean Gaia DR4 single-star fits across 31 to 56 visibility periods, with renormalized unit weight error (RUWE) between 0.993 and 1.066 and zero blended or multi-peak transits. Zero entries appear in Gaia DR4 non-single-star orbital or acceleration tables. Querying `gaiadr4.spurious_signal` returns null circular astrometric frequencies and clean scan-angle reduced chi-squared values of 1.24 to 1.86 across the trio.
3. **Photometric stability:** Multi-year ZTF light curves spanning 331 to 1,532 epochs per band show steady brightness with r-band standard deviations of 0.024 to 0.045 mag, ruling out eclipsing binaries and eruptive variables.
4. **Blind pipeline calibration:** Our all-sky Gaia DR4 search blindly recovered all seven eligible known hypervelocity and supernova runaway benchmarks (D6-1, D6-2, D6-3, LP 40-365, S5-HVS1, J1235-3752, and J1332-3541) plus all three June 2026 D6 and LP 40-365 stars from El-Badry et al. (2026).

Key measurements for each star:

- **J1636+2841 (Gaia DR4 1310924108657120256, lead target):** This faint K-type halo star at b = +40.7 degrees shows the highest unbound significance in the trio at 3.34 standard deviations, or 3.22 with a 0.03 mas systematic floor. Its three-sigma minimum Galactocentric speed reaches 689 km/s, and Pan-STARRS1 confirms its 40.82 mas/yr motion to 0.003 arcseconds. Its Gaia low-resolution spectrum fit favors a metal-poor dwarf at 3.02 kpc, which would fall below escape speed, making spectroscopic surface gravity (log g) the decisive test.
- **J2349-0912 (Gaia DR4 2435900631890908416):** Located at b = -66.9 degrees with zero neighbors within 10 arcseconds, this star exceeds the bound parallax limit by 2.86 standard deviations, or 2.63 systematic. Gaia's low-resolution spectrum fit classifies it as a metal-poor F/G subgiant at 5.77 kpc, where its minimum Galactocentric speed reaches 633 km/s against a local escape speed of 536 km/s.
- **J1429+4456 (Gaia DR4 1494397041300351488):** This F/G halo star at b = +63.5 degrees newly emerged in Gaia DR4 as its three-sigma tangential speed floor rose from 337 km/s in DR3 to 578 km/s in DR4. It sits 2.78 standard deviations above the bound limit, or 2.51 systematic. For modest positive radial velocities, its backward 3D orbit passes 0.69 to 1.66 kpc from Sgr A* 14 to 21 million years ago.

## Measured

| Target | Gaia DR4 Source ID | Coordinates (deg) | (l, b) (deg) | G / BP-RP | plx_corr (mas) | pm (mas/yr) | v_gc_min_lo (sys) | N_sig (sys) | PS1 resid |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| **J1636+2841** | `1310924108657120256` | `249.1334, +28.6972` | `48.6, +40.7` | 18.77 / 1.00 | -0.097 +/- 0.106 | 40.82 | 689 (643) km/s | 3.34 (3.22) | 0.003" |
| **J2349-0912** | `2435900631890908416` | `357.4400, -9.2065` | `80.9, -66.9` | 17.47 / 0.75 | -0.001 +/- 0.070 | 28.31 | 511 (461) km/s | 2.86 (2.63) | 0.006" |
| **J1429+4456** | `1494397041300351488` | `217.4253, +44.9464` | `81.7, +63.5` | 17.89 / 0.68 | -0.010 +/- 0.063 | 21.62 | 489 (434) km/s | 2.78 (2.51) | 0.009" |

| Target | RUWE | Vis periods | scanangle chi2 / F2 | GSP-Phot Teff / log g / d | Bailer-Jones rpgeo | ZTF r std (N) |
|---|---:|---:|---:|---|---:|---:|
| **J1636+2841** | 0.993 | 52 | 1.24 / 1.52 | 5,129 K / 4.67 / 3.02 kpc | 5.54 kpc | 0.045 mag (1,532) |
| **J2349-0912** | 1.021 | 31 | 1.46 / 1.93 | 6,038 K / 3.98 / 5.77 kpc | 4.75 kpc | 0.024 mag (331) |
| **J1429+4456** | 1.066 | 56 | 1.86 / 4.25 | 6,308 K / 4.41 / 4.55 kpc | 6.24 kpc | 0.026 mag (1,011) |

Full Gaia DR4 and DR3 astrometry, spurious-signal metrics, Pan-STARRS1 residuals, and the 10-star control table are stored in `findings/code/gaia-dr4-three-halo-hypervelocity-candidates/catalog.csv`.

## Inferred

All three stars have bias-corrected parallaxes consistent with zero and exceed their exact Milky Way bound limits in the Gala MilkyWayPotential: 3.88 kpc for J1636+2841, 5.05 kpc for J2349-0912, and 6.11 kpc for J1429+4456. Confirming unbound orbits requires radial velocities and spectroscopic luminosity distances, because all three stars sit at 2.8 to 3.3 standard deviations from the bound threshold and could include rare negative parallax tails of bound halo stars.

- **J1636+2841:** Subgiant or giant surface gravity would place the star at or beyond 3.88 kpc, confirming an unbound trajectory that crossed the Galactic disk at radius 7.6 to 8.5 kpc just 5.2 million years ago. Conversely, if spectroscopy confirms Gaia's 3.02 kpc metal-poor dwarf fit (log g near 4.67), its minimum Galactocentric speed drops to 398 km/s, identifying it as a bound retrograde halo dwarf drawn from a negative parallax tail.
- **J2349-0912:** Both Gaia astrometry and the 5.77 kpc subgiant spectrum fit favor an unbound halo subgiant moving at least 633 km/s against a 536 km/s local escape speed. Backward orbits cross the inner to middle Galactic disk at radius 4.3 to 7.0 kpc roughly 18 to 19 million years ago.
- **J1429+4456:** Distances of 4.5 to 6.0 kpc bracket both the Gaia spectrum fit of 4.55 kpc and the Bailer-Jones photogeometric distance of 6.24 kpc. Across that range, backward 3D orbits pass 0.69 kpc from Sgr A* 17.8 million years ago for a radial velocity of +50 km/s, and 1.66 kpc from Sgr A* 13.8 million years ago for +250 km/s. Confirming a positive radial velocity and subgiant luminosity at or beyond 6 kpc would establish J1429+4456 as a strong Hills-mechanism candidate ejected from the Galactic Center.

## Confidence

Moderate as unconfirmed hypervelocity candidates, and high that all three stars carry clean single-star Gaia DR4 astrometry and verified proper motions. At 2.78 to 3.34 standard deviations above the bound parallax limit, modest negative parallax noise in a large all-sky halo catalog can produce bound interlopers, especially for J1636+2841 given its 3.02 kpc dwarf spectrum fit. Medium-resolution optical spectra will settle each star's unbound status directly.

## Left out

- **J2257-6034 (`Gaia DR4 6490951883666403456`):** This bright high-latitude F/G subgiant at G = 16.61 and b = -51.4 degrees initially passed all standard quality cuts at 2.76 standard deviations above the bound limit. It has zero entries in `gaiadr4.nss_two_body_orbit`, `gaiadr4.nss_acceleration_astro`, `gaiadr4.nss_non_linear_spectro`, or `gaiadr4.nss_vim_fl`. Live auditing of `gaiadr4.spurious_signal` uncovered a strong circular astrometric periodicity (`astro_circ_freq = 0.000335 d^-1`, `log10 FAP = -10.58`, `astro_scanangle_f2 = 7.94`) alongside clean photometry (`phot_g_scanangle_red_chi2 = 1.00`). We withheld J2257-6034 from this candidate sample until radial velocity monitoring tests for binarity, because an unresolved long-period binary can bias single-star parallax downward.
- **Crowded Galactic plane blends:** Three low-latitude candidates (`4042097282547703552`, `5827185200880600704`, and `4506189428256977408`) were dropped after DECaPS2 and Pan-STARRS cutouts exposed visual neighbors within 1.5 to 2.5 arcseconds or dense bulge crowding.
- **Gaia RVS method-2 artifacts:** Two apparent high radial velocity stars were rejected using `gaiadr4.all_source_rvs` and SIMBAD. `EC 20217-3422` is a composite sdB+F binary whose stacked cross-correlation pipeline reported +674 km/s despite a -13 km/s transit median and a radial velocity unit weight error (`rv_uwe`) of 25.9. `TYC 3556-325-1` is a known cataclysmic variable.
- **Standout Vela discovery:** The 5.40-sigma unbound Vela hypervelocity star (`Gaia DR4 5329230094152932864`, J0839-4758) from the same all-sky hunt is published in its own standalone finding (`gaia-dr4-j0839-4758-hypervelocity-star`).

## Open questions

1. Medium-resolution optical spectra (R = 2,000 to 5,000) will measure radial velocities, surface gravities, and metallicities for all three stars in 10 to 25 minutes on a 4-meter to 8-meter northern telescope such as Keck ESI, Palomar DBSP, or MMT Binospec.
2. On J1636+2841, measuring spectroscopic log g immediately resolves whether the star is a distant unbound subgiant or a 3.0 kpc bound halo dwarf.
3. On J1429+4456, measuring the radial velocity directly tests the Galactic Center ejection trajectory passing 0.69 to 1.66 kpc from Sgr A* 14 to 21 million years ago.
4. Multi-epoch radial velocities on the withheld bright star J2257-6034 will test whether its Gaia `spurious_signal` periodicity reflects a long-period binary orbit.

## Reproduce

Run `python3 findings/code/gaia-dr4-three-halo-hypervelocity-candidates/verify.py` using only the Python standard library to recompute all minimum Galactocentric speeds, bound limits, Pan-STARRS1 residuals, and the 10-star control table. Append `--live` to verify both the clean `spurious_signal` values for all three candidates and the periodicity flag on withheld J2257-6034 directly from ESA Gaia DR4 TAP.
