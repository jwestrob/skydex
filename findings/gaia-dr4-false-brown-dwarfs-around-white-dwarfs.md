---
id: gaia-dr4-false-brown-dwarfs-around-white-dwarfs
name: Four false brown-dwarf candidates around white dwarfs
batch_count: 4
short_description: Four Gaia DR4 brown-dwarf candidates around white dwarfs exposed as double white dwarfs
  or aliases.
claim: Four official brown-dwarf candidates orbiting white dwarfs in Gaia DR4's exoplanet candidate catalog
  are stellar false positives or astrometric aliases. Two entries are previously confirmed double white
  dwarfs whose combined light cancels most of their orbital wobble, a third is 2.2 times too luminous
  for a single white dwarf, and a fourth is a 1-year alias next to a brighter star.
claim_type: refutation
kind: false-positive-vetting
moving: false
known_host: true
discoverer: Jacob West-Roberts (@jwestrob)
discovered_date: '2026-12-13'
credit:
  observed_by: ESA Gaia Mission (DR4), 2MASS, AllWISE, CatWISE2020, and archival white-dwarf spectroscopy
  discovered_by: Jacob West-Roberts (@jwestrob)
  measured_by: "Jacob West-Roberts (@jwestrob), with AI agents (Antigravity / Gemini, Claude, Codex)"
data:
  survey: Gaia DR4, CatWISE2020, AllWISE, and 2MASS
  release: Gaia DR4 gaia_exoplanet_candidates, nss_two_body_orbit, and nss_masses
  usage_rules: Public archive data (ESA Gaia Archive, IRSA, and SIMBAD)
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 40
  survey: ps1
  blink_surveys:
  - dss2
  - ps1
  - unwise
  figure: findings/assets/gaia-dr4-false-brown-dwarfs-around-white-dwarfs/figure.webp
  figure_caption: 'Vetting all 14 white dwarfs inside Gaia DR4''s exoplanet candidate catalog. Left: white-dwarf
    absolute magnitude versus optical color showing L 279-25 0.87 mag above the single-star cooling track
    while confirmed double white dwarfs PG 0945+246 and LP 939-74 sit on or below it. Right: how companion
    light cancels astrometric wobble in a double white dwarf to mimic a 20 to 36 Jupiter mass brown dwarf.'
coords:
  ra_deg: 147.19396
  dec_deg: 24.356663
  epoch_mjd: null
identifiers:
- PG 0945+246
- LB 11146
- Gaia-ASOI-01464
- Gaia DR4 643183348419998336
- LP 939-74
- MCT 0128-3846
- Gaia-ASOI-06796
- Gaia DR4 5009694457291031168
- L 279-25
- WD 2034-532
- Gaia-ASOI-00033
- Gaia DR4 6471102606408911360
- GALEX J054625.8-203437
- Gaia-ASOI-06643
- Gaia DR4 2966010445031835520
summary_rows:
- label: PG 0945+246
  value: Gaia-ASOI-01464 (36.4 M_J)
  dim: 'Refuted: known DA+DXP double WD LB 11146 (P = 124.3 d)'
- label: LP 939-74
  value: Gaia-ASOI-06796 (26.1 M_J)
  dim: 'Refuted: known DA+DB double WD MCT 0128-3846 (P = 60.8 d)'
- label: L 279-25
  value: Gaia-ASOI-00033 (20.6 M_J)
  dim: 'Refuted: +0.87 mag (2.2x) overluminous double-WD locus; gof = 5.66'
- label: GALEX J0546-2034
  value: Gaia-ASOI-06643 (28.6 M_J)
  dim: 'Refuted: 1-yr alias (378.9 d, sig 5.8) + 4.2x brighter star at 3.92"'
- label: Census scope
  value: 14 WD exoplanet rows
  dim: Complete audit of every white dwarf in gaiadr4.gaia_exoplanet_candidates
- label: Decisive test
  value: Two-epoch RVs <= 10 km/s
  dim: Required on remaining IR-clean WDs to catch hidden double WDs
known_check:
  date: '2026-12-13'
  sources:
  - Gaia DR4 gaiadr4.gaia_exoplanet_candidates
  - SIMBAD and spectroscopic double-WD literature (Liebert+1993, Wesemael+1994, Schmidt+1998, Nelan 2007)
  - Gentile Fusillo et al. (2021) Gaia EDR3 White Dwarf Catalog (J/MNRAS/508/3877)
  - CatWISE2020, AllWISE, and 2MASS (matched with proper motion)
  - Skydex findings index
  result: None of these four Gaia-ASOI entries has a prior Skydex refutation. Two (PG 0945+246 and LP
    939-74) are well-known spectroscopic double white dwarfs that entered Gaia DR4's automated exoplanet
    table through astrometric photocenter cancellation.
reproduce:
  command: python3 findings/code/gaia-dr4-false-brown-dwarfs-around-white-dwarfs/verify.py
  files:
  - path: findings/code/gaia-dr4-false-brown-dwarfs-around-white-dwarfs/verify.py
    label: Verification script testing photocenter cancellation, overluminosity, aliasing, and optional
      live Gaia DR4 TAP IDs
  - path: findings/code/gaia-dr4-false-brown-dwarfs-around-white-dwarfs/catalog.csv
    label: Complete 14-star census of white dwarfs in gaiadr4.gaia_exoplanet_candidates with cooling-track
      and infrared diagnostics
  data_inputs: Public Gaia DR4 gaia_exoplanet_candidates, nss_two_body_orbit, nss_masses, and gaia_source
    via ESA TAP, paired with proper-motion-matched 2MASS, AllWISE, and CatWISE2020 photometry.
reported_to: not yet
viewer_data:
  export_pill: 4 refuted Gaia-ASOI white-dwarf candidates across all 14 catalog WDs
  plot:
    mode: scatter
    title: All 14 Gaia DR4 white-dwarf exoplanet candidates vs single-WD cooling track
    x_label: Gaia optical color, BP - RP (mag)
    y_label: Absolute Gaia magnitude, M_G (brighter upward)
    invert_y: true
    series:
    - label: Single 0.60 Msun WD cooling track
      color: '#39444e'
      style: line
      points:
      - - -0.26
        - 10.949
      - - -0.209
        - 11.224
      - - -0.157
        - 11.42
      - - -0.106
        - 11.512
      - - -0.054
        - 11.749
      - - -0.003
        - 11.884
      - - 0.049
        - 12.097
      - - 0.1
        - 12.262
      - - 0.151
        - 12.434
      - - 0.203
        - 12.644
      - - 0.254
        - 12.854
      - - 0.306
        - 13.057
      - - 0.357
        - 13.219
      - - 0.409
        - 13.336
      - - 0.46
        - 13.446
      - - 0.511
        - 13.569
      - - 0.563
        - 13.723
      - - 0.614
        - 13.876
      - - 0.666
        - 14.029
      - - 0.717
        - 14.176
      - - 0.769
        - 14.323
      - - 0.82
        - 14.47
      - - 0.871
        - 14.617
      - - 0.923
        - 14.759
      - - 0.974
        - 14.759
    - label: Equal-luminosity double-WD track (-0.75 mag)
      color: '#8d99a6'
      style: line
      points:
      - - -0.26
        - 10.199
      - - -0.209
        - 10.474
      - - -0.157
        - 10.67
      - - -0.106
        - 10.762
      - - -0.054
        - 10.999
      - - -0.003
        - 11.134
      - - 0.049
        - 11.347
      - - 0.1
        - 11.512
      - - 0.151
        - 11.684
      - - 0.203
        - 11.894
      - - 0.254
        - 12.104
      - - 0.306
        - 12.307
      - - 0.357
        - 12.469
      - - 0.409
        - 12.586
      - - 0.46
        - 12.696
      - - 0.511
        - 12.819
      - - 0.563
        - 12.973
      - - 0.614
        - 13.126
      - - 0.666
        - 13.279
      - - 0.717
        - 13.426
      - - 0.769
        - 13.573
      - - 0.82
        - 13.72
      - - 0.871
        - 13.867
      - - 0.923
        - 14.009
      - - 0.974
        - 14.009
    - label: Other Gaia-ASOI white dwarfs
      color: '#94A3B8'
      style: points
      points:
      - - 0.664
        - 13.774
      - - 0.497
        - 13.165
      - - 1.132
        - 14.662
      - - 0.595
        - 13.775
      - - 0.921
        - 14.519
      - - -0.095
        - 11.375
      - - 0.604
        - 14.14
    - label: IR-clean candidates (need RV test)
      color: '#00838F'
      style: points
      points:
      - - 0.401
        - 12.726
      - - -0.054
        - 11.38
      - - -0.2
        - 10.88
    - label: Four refuted Gaia-ASOI candidates
      color: '#C94A38'
      style: points
      points:
      - - -0.212
        - 11.499
      - - -0.093
        - 11.595
      - - -0.173
        - 10.439
      - - 0.35
        - 12.796
---

## Evidence

When two white dwarfs orbit too closely for Gaia to separate visually, Gaia tracks their blended center of light. That light center wobbles by only a fraction of the true orbital size, proportional to the difference between the companion's mass share and its light share. When two white dwarfs carry similar shares of mass and light, their opposite motions nearly cancel. A massive double white dwarf then produces a sub-milliarcsecond wobble that mimics a dark brown dwarf or giant planet.

We audited all 14 white dwarfs inside Gaia DR4's official `gaiadr4.gaia_exoplanet_candidates` catalog. Our checks combined archival spectroscopy, Bergeron 0.60 solar mass cooling models, infrared catalogs matched for proper motion, and 5-arcsecond Gaia neighbor searches. Four official candidates are exposed as false brown-dwarf solutions.

- **PG 0945+246 (Gaia-ASOI-01464):** Gaia DR4 reports a 124.30-day orbit with significance 24.3 in Orbital and 27.0 in OrbitalAlternative, implying a 36.4 Jupiter mass dark companion. Archival spectroscopy and Hubble Space Telescope astrometry already established this system as LB 11146, an unresolved pair of one nonmagnetic and one magnetic white dwarf (Liebert et al. 1993; Schmidt et al. 1998; Nelan 2007). Both stars are hot and massive, giving zero infrared excess (+0.03 mag in G - W1). The combined system even sits 0.48 mag fainter than a single 0.60 solar mass white dwarf.
- **LP 939-74 (Gaia-ASOI-06796):** Gaia DR4 reports a 60.80-day orbit implying a 26.1 Jupiter mass dark companion. Archival spectroscopy already identified this star as MCT 0128-3846, an unresolved double white dwarf pairing a hydrogen atmosphere star with a helium atmosphere star (Wesemael et al. 1994). It shows zero infrared excess (-0.04 mag in G - W1) and sits directly on the single white dwarf cooling track.
- **L 279-25 (Gaia-ASOI-00033):** Gaia DR4 lists a 462.45-day orbit (significance 16.6 in Orbital, 18.5 in OrbitalAlternative, goodness of fit 5.66) implying a 20.6 Jupiter mass dark companion. Its absolute magnitude of 10.44 at BP - RP = -0.173 sits 0.87 mag brighter than a single 0.60 solar mass white dwarf, representing 2.2 times single-star luminosity with zero infrared excess. Single-star photometric fits give an unphysically low mass of 0.40 to 0.43 solar masses (Gentile Fusillo et al. 2021), pointing to an unresolved equal-brightness double white dwarf.
- **GALEX J054625.8-203437 (Gaia-ASOI-06643):** Gaia DR4 lists a low-significance (5.8) OrbitalAlternative fit at 378.94 ± 6.30 days, within 2.2 standard deviations of one sidereal year. An unrelated field star 4.2 times brighter (G = 16.15 against G = 17.70) sits 3.92 arcseconds away. This combination identifies a scan-law period alias compounded by a nearby optical blend.

## Measured

| Candidate | Gaia-ASOI ID | Gaia DR4 Source ID | Period (d) | Apparent Mass (M_J) | Track Offset (mag) | G - W1 Excess (mag) | Refutation Basis |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | :--- |
| **PG 0945+246** | `Gaia-ASOI-01464` | `643183348419998336` | 124.30 ± 0.18 | 36.4 | -0.48 | +0.03 | Known DA+DXP double WD (LB 11146) |
| **LP 939-74** | `Gaia-ASOI-06796` | `5009694457291031168` | 60.80 ± 0.11 | 26.1 | -0.05 | -0.04 | Known DA+DB double WD (MCT 0128-3846) |
| **L 279-25** | `Gaia-ASOI-00033` | `6471102606408911360` | 462.45 ± 3.08 | 20.6 | +0.87 | -0.04 | 2.2x overluminous double-WD locus; gof = 5.66 |
| **GALEX J0546-2034** | `Gaia-ASOI-06643` | `2966010445031835520` | 378.94 ± 6.30 | 28.6 | +0.32 | n/a | 1-yr alias (sig 5.8) + G = 16.15 star at 3.92" |

All 14 white dwarfs in `gaiadr4.gaia_exoplanet_candidates` with exact Gaia astrometry, cooling-track residuals, CatWISE and AllWISE photometry, and neighbor counts are bundled in `findings/code/gaia-dr4-false-brown-dwarfs-around-white-dwarfs/catalog.csv`.

## Inferred

Infrared photometry misses double white dwarf impostors completely because both stars are hot and blue. Photometric overluminosity also misses massive compact pairs such as PG 0945+246 and slightly unequal pairs such as LP 939-74, because heavier white dwarfs have smaller radii and lower luminosities.

For a 0.65 solar mass white dwarf, an apparent 30 Jupiter mass companion requires a fractional wobble of only 0.045. A random double white dwarf lands inside that cancellation window roughly 5 to 10 percent of the time, and double white dwarfs greatly outnumber white dwarf brown dwarf pairs. Three remaining infrared-clean Gaia-ASOI candidates therefore require radial-velocity screening before substellar status can be assigned. These are GALEX J175631.8-612005 at 30.0 Jupiter masses, 2MASS J18405933+3950016 at 34.1 Jupiter masses, and Gaia DR4 2055988582479610240 at 13.8 Jupiter masses.

## Confidence

Definitive for PG 0945+246 and LP 939-74, both of which have direct archival spectroscopic confirmation as double white dwarfs. High for L 279-25, supported by 2.2 times single-star luminosity and elevated astrometric goodness of fit. High for GALEX J054625.8-203437, supported by a 1-year period alias, low significance, and a brighter nearby neighbor.

## Left out

Two white dwarfs flagged during preliminary automated screening were removed after proper-motion crossmatching exposed false infrared associations. On VVV J141159.32-592045.7 (Gaia-ASOI-06167), a blind 5-arcsecond AllWISE cone picked up an unrelated distant red star 4.42 arcseconds away (Gaia DR4 5867776696271128192, W1 = 10.76). Proper-motion matching to CatWISE (W1 = 13.16, excess +0.37 mag) and 2MASS shows zero M-dwarf companion on the white dwarf. Similarly, GALEX J024113.2-703100 (Gaia DR4 4645161822461148032) sits outside `gaiadr4.gaia_exoplanet_candidates` entirely. Its apparent AllWISE infrared excess belongs to a G = 17.22 background star 4.21 arcseconds away (Gaia DR4 4645161822462302592).

We also omitted two already disposed Gaia-ASOI white dwarfs. WD 0141-675 (Gaia-ASOI-00008) is already flagged SPURIOUS by Gaia DR4 itself, and EGGR 199 (Gaia-ASOI-02222) was previously audited on Skydex for an invalid perspective radial velocity.

## Open questions

1. Two low-resolution optical or ultraviolet spectra with 10 km/s velocity precision will separate substellar companions (speed near 1.2 km/s) from double white dwarfs (speeds of tens of km/s). That check covers GALEX J175631.8-612005, 2MASS J18405933+3950016, and Gaia DR4 2055988582479610240.
2. Moderate-resolution spectroscopy of L 279-25 across its 462-day orbit will measure double-lined velocity shifts and yield direct masses for both white dwarfs.

## Reproduce

Run `python3 findings/code/gaia-dr4-false-brown-dwarfs-around-white-dwarfs/verify.py` to validate all four refutations, the photocenter cancellation scale, the 2.2-fold overluminosity of L 279-25, and the 1-year alias geometry of GALEX J054625.8-203437. Pass `--live` to verify all four Gaia-ASOI IDs directly against ESA Gaia DR4 TAP.
