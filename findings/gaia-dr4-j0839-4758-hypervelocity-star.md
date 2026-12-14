---
id: gaia-dr4-j0839-4758-hypervelocity-star
name: A 5.4-sigma unbound hypervelocity star in Vela
batch_count: null
short_description: An isolated Vela star confirmed over 40 years of imaging moves at least 374 km/s above Milky Way escape speed.
claim: Gaia DR4 5329230094152932864 (J0839-4758) is an isolated, uncataloged hypervelocity star in Vela that exceeds the local Milky Way escape speed by 5.40 standard deviations, or 5.37 standard deviations with a 0.03 mas systematic floor. Forty years of archival imaging confirm its southward motion, and its brightness and color match either a reddened supernova survivor white dwarf or a hypervelocity K dwarf that crossed the Galactic disk 70 to 100 thousand years ago.
claim_type: new discovery
kind: hypervelocity-star
moving: false
known_host: false
discoverer: Jacob West-Roberts (@jwestrob)
discovered_date: '2026-12-13'
credit:
  observed_by: ESA Gaia Mission (DR4 and DR3), DECaPS2, DSS2, and UKST GSC 2.3
  discovered_by: Jacob West-Roberts (@jwestrob)
  measured_by: "Jacob West-Roberts (@jwestrob), with AI agents (Antigravity / Gemini, Claude, Codex)"
data:
  survey: Gaia DR4, DECaPS2, and DSS2
  release: Gaia DR4 gaia_source and spurious_signal, Gaia DR3, DECaPS2, and DSS2 Red
  usage_rules: Public archive data (ESA Gaia Archive, Legacy Survey / DECaPS2, and STScI DSS2)
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  blink_surveys:
  - dss2
  - unwise
  figure: findings/assets/gaia-dr4-j0839-4758-hypervelocity-star/figure.webp
  figure_caption: 'Discovery summary for Gaia DR4 5329230094152932864 (J0839-4758). Panel A compares archival DSS2 Red imaging from February 1991 against DECaPS2 imaging from 2018 across a matched 29-arcsecond field, revealing a 5.2-arcsecond southward proper motion across empty sky. Panel B plots minimum Galactocentric speed versus distance against the local Milky Way escape speed near 558 km/s, highlighting the 5.40-sigma gap above the bound limit at 0.62 kpc. Panel C places the dereddened track of J0839-4758 on the empirical 70 pc Gaia DR4 color-magnitude diagram alongside blindly recovered D6 and LP 40-365 controls, ruling out normal cool white dwarfs by 13 to 21 standard deviations.'
coords:
  ra_deg: 129.96091
  dec_deg: -47.974965
  epoch_mjd: null
identifiers:
- Gaia DR4 5329230094152932864
- Gaia DR3 5329230094152932864
- GSC 2.3 S66G147900
summary_rows:
- label: Sky position
  value: 08:39:50.6 -47:58:29.9
  dim: Vela (l = 266.25 deg, b = -3.86 deg); G = 20.12, BP-RP = 1.61
- label: Proper motion
  value: 189.88 mas/yr
  dim: Confirmed visually over 27 yr (DSS2 Red to DECaPS2) and 40.5 yr (GSC 2.3)
- label: Corrected parallax
  value: +0.152 +/- 0.273 mas
  dim: Raw +0.098 mas minus -0.054 mas Gaia DR4 bias; 1.5x tighter than DR3
- label: Minimum Milky Way speed
  value: 932 km/s (3-sigma floor)
  dim: +374 km/s above local escape speed of 558 km/s (927 km/s sys floor)
- label: Unbound significance
  value: 5.40 sigma (5.37 sys)
  dim: Bound limit at 0.62 kpc; < 0.007 expected Gaussian false positives all-sky
- label: Astrometry audit
  value: RUWE 0.981, excess 0.000
  dim: 49 visibility periods, blended 0, spurious_signal chi2 1.032 (cleaner than D6-1)
known_check:
  date: '2026-12-13'
  sources:
  - SIMBAD (30 arcsec)
  - Gaia DR3 and Gaia DR4
  - Skydex findings index (864+ entries)
  - arXiv, OpenAlex, and Zenodo (including El-Badry et al. 2023 and 2026)
  result: Zero mentions in SIMBAD, Skydex, arXiv, OpenAlex, or Zenodo. The star appears only as an unflagged faint point source in Gaia DR3/DR4 and archival sky catalogs (1977 UKST GSC 2.3 S66G147900).
reproduce:
  command: python3 findings/code/gaia-dr4-j0839-4758-hypervelocity-star/verify.py
  files:
  - path: findings/code/gaia-dr4-j0839-4758-hypervelocity-star/verify.py
    label: Standard-library verification script reproducing kinematics, 5.40-sigma bound significance, 904-star dust curve, and optional live ESA TAP audit
  - path: findings/code/gaia-dr4-j0839-4758-hypervelocity-star/catalog.csv
    label: Gaia DR4 and DR3 astrometry, spurious_signal metrics, and kinematic bounds for J0839-4758 and 10 blindly recovered hypervelocity controls
  - path: findings/code/gaia-dr4-j0839-4758-hypervelocity-star/sightline_dust.csv
    label: Empirical 904-star Gaia DR4 3D extinction sample within 10 arcminutes of J0839-4758
  data_inputs: Public ESA Gaia DR4 (gaia_source, spurious_signal), Gaia DR3, DECaPS2, and STScI DSS2 Red imaging.
reported_to: not yet
viewer_data:
  export_pill: 5.40-sigma unbound Vela hypervelocity star (932 km/s 3-sigma floor)
  plot:
    mode: scatter
    title: 'J0839-4758: Minimum Galactocentric speed vs distance against Milky Way escape velocity'
    x_label: Heliocentric distance (kpc)
    y_label: Minimum Galactocentric speed (km/s)
    x_min: 0.35
    x_max: 2.65
    y_min: 0
    y_max: 2450
    highlight_x: [0.616, 1.031]
    annotations:
    - x: 0.62
      y: 780
      text: 'Bound limit: 0.62 kpc (5.40 sigma)'
      align: center
    - x: 1.03
      y: 1180
      text: '3-sigma floor: 1.03 kpc (932 km/s)'
      align: center
    series:
    - label: J0839-4758 minimum Galactocentric speed (any RV)
      color: '#00838F'
      style: line+points
      points:
      - [0.4, 364.3]
      - [0.5, 454.3]
      - [0.6, 544.3]
      - [0.7, 634.3]
      - [0.8, 724.3]
      - [0.9, 814.3]
      - [1.0, 904.3]
      - [1.1, 994.4]
      - [1.2, 1084.4]
      - [1.3, 1174.4]
      - [1.4, 1264.4]
      - [1.5, 1354.4]
      - [1.6, 1444.4]
      - [1.7, 1534.4]
      - [1.8, 1624.4]
      - [1.9, 1714.4]
      - [2.0, 1804.4]
      - [2.1, 1894.5]
      - [2.2, 1984.5]
      - [2.3, 2074.5]
      - [2.4, 2164.5]
      - [2.5, 2254.5]
      - [2.6, 2344.5]
    - label: Local Milky Way escape speed (~558 km/s)
      color: '#687078'
      style: line
      points:
      - [0.4, 558.8]
      - [0.6, 558.5]
      - [0.8, 558.2]
      - [1.0, 557.7]
      - [1.2, 557.3]
      - [1.4, 556.8]
      - [1.6, 556.2]
      - [1.8, 555.6]
      - [2.0, 554.9]
      - [2.2, 554.2]
      - [2.4, 553.5]
      - [2.6, 552.7]
    - label: Key distance milestones (bound limit 5.40 sigma; 3-sigma floor)
      color: '#DB693B'
      style: points
      points:
      - [0.616, 558.5]
      - [1.031, 932.1]
---

## Evidence

Gaia DR4 5329230094152932864 (J0839-4758) is an isolated, uncataloged star in Vela moving southward fast enough to escape the Milky Way at 5.40 standard deviations. Four independent checks establish that both its rapid sky motion and its tiny parallax are genuine.

First, four decades of optical imaging confirm its 189.88 mas/yr proper motion. Deep DECaPS2 imaging from 2018 shows an isolated point source centered at the Gaia position with zero Gaia neighbors within 3 arcseconds. Archival DSS2 Red imaging from February 8, 1991 shows empty sky at that 2018 position. On that 1991 plate, the star sits 5.0 arcseconds north-northeast right where Gaia proper motion places it 26.4 years earlier. Earlier 1977 UKST photographic astrometry in GSC 2.3 (S66G147900) detects the star 8.7 arcseconds north-northeast, matching 40.5 years of southward motion.

Second, Gaia DR4 astrometry passes every single-star quality and scan-angle test. Across 649 good observations and 49 visibility periods, the fit gives a renormalized unit weight error (RUWE) of 0.981, astrometric excess noise of 0.000 mas, and zero blended or multi-peak transits. In `gaiadr4.spurious_signal`, J0839-4758 shows zero detected circular astrometric frequency and a scan-angle reduced chi-squared of 1.032 with F2 of 0.179. Those values match or beat the benchmark runaway white dwarf D6-1 (1.028 and 0.183). Gaia DR3 independently measured an identical proper motion of 189.83 mas/yr and a consistent parallax with 1.51 times larger uncertainty.

Third, the star stays far above the Milky Way escape speed even at extreme parallax error floors. Subtracting Gaia's tentative parallax bias of -0.0538 mas yields a corrected parallax of +0.152 +/- 0.273 mas. Moving three full standard deviations closer places the star at 1.03 kpc, where its tangential speed is 928 km/s and its minimum 3D Galactocentric speed over all possible radial velocities is 932 km/s. That floor exceeds the local escape speed of 558 km/s by 374 km/s. Adding a 0.03 mas systematic parallax floor in quadrature adjusts that three-sigma minimum speed only to 927 km/s.

Fourth, our all-sky Gaia DR4 search blindly recovered all seven eligible known hypervelocity and supernova runaway benchmarks (D6-1, D6-2, D6-3, LP 40-365, S5-HVS1, J1235-3752, and J1332-3541) plus all three June 2026 discoveries from El-Badry et al. (2026). Earlier white dwarf searches missed J0839-4758 because Galactic plane dust in Vela reddens its BP minus RP color to 1.61 mag, outside standard blue selection cuts, while Gaia DR3 parallax errors were 1.5 times larger.

## Measured

| Quantity | Gaia DR4 (2017.5) | Gaia DR3 (2016.0) | Notes |
|---|---:|---:|---|
| Source ID | `5329230094152932864` | `5329230094152932864` | 0 SIMBAD or Skydex matches |
| ICRS RA, Dec (deg) | 129.960910, -47.974965 | 129.960929, -47.974887 | Galactic l = 266.25, b = -3.86 deg |
| Raw parallax (mas) | +0.0978 +/- 0.2729 | -0.4969 +/- 0.4128 | 1.51x tighter in DR4 |
| Bias-corrected parallax (mas) | +0.1516 +/- 0.2729 | — | DR4 bias = -0.0538 mas |
| Proper motion RA, Dec (mas/yr) | -30.70 +/- 0.14, -187.38 +/- 0.16 | -30.49 +/- 0.54, -187.37 +/- 0.45 | Total 189.88 mas/yr |
| G / BP / RP magnitude | 20.12 / 20.93 / 19.32 | 20.10 / 20.93 / 19.27 | BP - RP = 1.607 mag |
| Astrometric RUWE / excess noise | 0.981 / 0.000 mas | 1.002 / 0.000 mas | chi2 = 617.4 over 649 obs |
| Visibility periods / blended | 49 / 0 | 24 / duplicated = False | Nearest Gaia neighbor 4.81" |
| Spurious-signal scan-angle chi2 / F2 | 1.032 / 0.179 | — | astro_circ_freq null; phot chi2 2.03 |

| Distance bin (kpc) | Calibration stars | Median A_G (mag) | Median E(BP-RP) (mag) | J0839-4758 M_G,0 |
|---|---:|---:|---:|---:|
| 0.2 to 0.5 | 44 | 0.48 | 0.28 | — |
| 0.5 to 0.8 | 107 | 0.62 | 0.36 | 10.55 (at 0.62 kpc bound) |
| 0.8 to 1.2 | 98 | 0.75 | 0.37 | 9.31 (at 1.03 kpc floor) |
| 1.2 to 1.8 | 177 | 0.81 | 0.41 | 8.43 (at 1.50 kpc) |
| 1.8 to 2.5 | 195 | 0.85 | 0.43 | 7.28 (at 2.50 kpc) |
| 2.5 to 4.0 | 188 | 1.09 | 0.55 | — |

The full benchmark catalog and all 904 sightline dust calibration stars are bundled in `findings/code/gaia-dr4-j0839-4758-hypervelocity-star/catalog.csv` and `sightline_dust.csv`.

## Inferred

Reaching the Milky Way escape boundary in the Gala MilkyWayPotential requires a distance of 0.616 kpc, corresponding to a parallax of 1.624 mas. That bound limit sits 5.40 standard deviations from the corrected Gaia DR4 parallax, or 5.37 standard deviations with a 0.03 mas systematic floor. Under Gaussian parallax errors, the upper tail probability is 3.4 x 10^-8, predicting fewer than 0.007 false positives across all roughly 200,000 Gaia stars moving faster than 150 mas/yr.

Empirical 3D extinction from 904 precise Gaia DR4 stars within 10 arcminutes decisively rules out a nearby cool white dwarf. A standard 0.6 solar mass white dwarf at dereddened color 1.2 to 1.3 mag has absolute magnitude near 13.5. Matching J0839-4758's brightness places such a white dwarf at 169 pc with the measured foreground dust of 0.48 mag, 21.1 standard deviations from Gaia DR4, or at 211 pc even with zero dust, 16.8 standard deviations away. Even an extreme 0.3 solar mass white dwarf at absolute magnitude 12.5 requires 268 pc and is ruled out at 13.1 standard deviations.

Two physical interpretations fit the Gaia parallax, brightness, and dereddened color of 1.18 to 1.24 mag:

1. **Reddened bloated D6 or Type Ia supernova survivor (1.0 to 1.5 kpc):** Between 1.03 and 1.50 kpc, within 1.9 to 3.1 standard deviations of Gaia DR4, the dereddened absolute magnitude is 8.4 to 9.3 and the minimum Galactocentric speed is 930 to 1,350 km/s. That luminosity sits slightly fainter and cooler than known hot D6 survivors and matches a dust reddened supernova survivor white dwarf.
2. **Hypervelocity K dwarf or halo subdwarf (1.5 to 2.5 kpc):** Between 1.5 and 2.5 kpc, within 0.9 to 1.9 standard deviations of Gaia DR4, the dereddened absolute magnitude of 7.3 to 8.4 lands directly on the K-dwarf and subdwarf main sequence. Its minimum Galactocentric speed then reaches 1,350 to 2,250 km/s, pointing to an unbound non-degenerate companion ejected from a compact supernova binary or a violent few-body encounter.

Backward 3D orbit integrations across 1.03 to 2.50 kpc and radial velocities from -1,000 to +1,000 km/s trace J0839-4758 directly back through the Galactic midplane only 70 to 100 thousand years ago. The crossing occurs in the Carina-Vela spiral arm at Galactocentric radius 8.3 to 8.8 kpc. Its path misses the Galactic Center by more than 8.2 kpc and every Harris globular cluster by more than 2.1 kpc. Its backward sky vector passes within 1.31 degrees of the Vela supernova remnant and 1.74 degrees of Vela Junior. Both remnants are chance line-of-sight projections, because Vela lies in the foreground and both remnants formed only 2 to 11 thousand years ago. A disk supernova remnant born 70 to 100 thousand years ago at 1 to 2.5 kpc would already have faded into the diffuse interstellar medium.

## Confidence

High that J0839-4758 is a genuinely unbound Milky Way hypervelocity star, supported by its 5.40-sigma separation from the bound limit, clean single-star Gaia DR4 and DR3 astrometry, clean spurious-signal diagnostics, and 40 years of archival imaging. Optical spectroscopy will measure its radial velocity and separate a reddened bloated white dwarf from a hypervelocity K dwarf.

## Left out

Three low-latitude Galactic plane candidates from the same all-sky search (`4042097282547703552`, `5827185200880600704`, and `4506189428256977408`) were excluded after DECaPS2 and Pan-STARRS cutouts exposed visual neighbors within 1.5 to 2.5 arcseconds or dense bulge crowding. Two bright apparent high radial velocity stars (`EC 20217-3422` and `TYC 3556-325-1`) were rejected as stacked cross-correlation radial velocity artifacts and known variable binaries. Three clean high-latitude halo candidates from the same search are packaged separately in `gaia-dr4-three-halo-hypervelocity-candidates`.

## Open questions

1. A low-resolution optical spectrum from an 8-meter southern telescope such as VLT FORS2, Magellan IMACS or LDSS3, or Gemini South GMOS will measure radial velocity and surface gravity in roughly 20 to 30 minutes at G = 20.1. That spectrum will cleanly separate a metal-lined K dwarf from a carbon-oxygen or helium-dominated supernova survivor.
2. Measuring the true radial velocity will pin down the full 3D ejection speed and launch site inside the Carina-Vela disk 70 to 100 thousand years ago.
3. Deep near-infrared photometry in J, H, and Ks bands will independently constrain effective temperature and foreground dust reddening.

## Reproduce

Run `python3 findings/code/gaia-dr4-j0839-4758-hypervelocity-star/verify.py` using only the Python standard library to reproduce all Galactocentric speeds, the 5.40-sigma bound limit, the 904-star empirical dust curve, the cool white dwarf rejection, and the 10-star control table. Append `--live` to verify Gaia DR4 astrometry and `spurious_signal` diagnostics directly from ESA TAP.
