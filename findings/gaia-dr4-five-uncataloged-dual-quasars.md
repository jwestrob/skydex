---
id: gaia-dr4-five-uncataloged-dual-quasars
name: Five Uncataloged Gaia DR4 Dual Quasar and Strong-Lens Candidates (0.51" to 2.29")
batch_count: 5
short_description: 'Five uncataloged Gaia DR4 dual quasars/lenses: three matched-z 2.0"-2.3" pairs and two new ~0.5" DR4 splits'
claim: 'Five previously uncataloged extragalactic dual quasar / strong gravitational lens candidates discovered from ESA Gaia DR4 grav_lens_component, grav_lens_combination, and qso_candidates (all ten individual components show zero proper motion <=2.5 sigma and zero parallax <=2.1 sigma, AllWISE mid-IR AGN colors W1-W2 = 0.74-1.36, and matched XP spectra chi2r_xp = 1.10-1.27): three crisp identical-redshift 2.0"-2.3" blue pairs (J0311-6717 at z = 0.707/0.706, G = 17.71/18.74; J2358-5216 at z = 1.985/1.990; J0519-5329 at z = 2.858/2.881) plus two brand-new Gaia DR4 sub-arcsecond splits (J0447-0753 at 0.51" gaia_source / 0.40" grav_lens_component, single source in DR3, ZTF 0.73 mag variable; and J1240+2113 at 0.55" / 0.43", newly measured Comp B in DR4, identical BP-RP = 0.77/0.76, 1,094 ZTF points). Zero hits across 9 VizieR lens catalogs, Milliquas, SIMBAD, CADC HST/JWST/Euclid, and Skydex.'
claim_type: new discovery
kind: dual-quasar
moving: false
known_host: false
discoverer: Jacob West-Roberts (@jwestrob)
discovered_date: '2026-12-13'
credit:
  discovered_by: Jacob West-Roberts (@jwestrob)
  measured_by: Jacob West-Roberts (@jwestrob), with Antigravity (Google DeepMind) as analysis agent
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 16
  survey: legacy
  blink_surveys:
  - legacy
  - dss2
  - unwise
  figure: findings/assets/gaia-dr4-five-uncataloged-dual-quasars/figure.webp
  figure_caption: Legacy Survey DR10 12.8" x 12.8" RGB cutouts of all five uncataloged Gaia DR4 dual-quasar / strong-lens candidates (cyan crosshair centered on pair, 2" scale bar), plus bottom-right summary of component separation versus AllWISE mid-IR AGN color W1 - W2 (orange squares = brand-new DR4 sub-half-arcsecond splits).
coords:
  ra_deg: 47.915983
  dec_deg: -67.289405
  epoch_mjd: null
identifiers:
- J0311-6717
- J0447-0753
- J2358-5216
- J0519-5329
- J1240+2113
- DR4Gaia031139.676-671721.51
- DR4Gaia044729.715-075345.77
- DR4Gaia235833.040-521644.64
- DR4Gaia051909.750-532915.50
- DR4Gaia124042.483+211330.99
- Gaia DR4 4671392214235417728
- Gaia DR4 3187475722067416832
- Gaia DR4 6521792463269705088
- Gaia DR4 4770403962167229312
- Gaia DR4 3955326749728189184
- Gaia DR4 4671392218530121472
- Gaia DR4 3187475726362773376
- Gaia DR4 6521792463271909760
- Gaia DR4 4770403957871646208
- Gaia DR4 3955326749726075264
summary_rows:
- label: J0311-6717 (1.98")
  value: z = 0.707 / 0.706 · G 17.7/18.7
  dim: dz=0.001 · P_qso 1.00/1.00 · W1-W2 = 1.17
- label: J0447-0753 (0.51")
  value: Newly split in Gaia DR4
  dim: 1 source in DR3 · W1-W2 = 1.36 · ZTF 0.73m
- label: J2358-5216 (2.29")
  value: z = 1.985 / 1.990 · G 19.3/20.0
  dim: dz=0.005 · BP-RP 0.59/0.57 · W1-W2 = 1.32
- label: J0519-5329 (2.25")
  value: z = 2.858 / 2.881 · G 20.2/20.5
  dim: dz=0.023 · P_qso 1.00/1.00 · W1-W2 = 0.92
- label: J1240+2113 (0.55")
  value: Comp B newly measured in DR4
  dim: BP-RP 0.77/0.76 · 1,094 ZTF pts (0.83m)
- label: Dedup audit
  value: 0 hits across 9 lens catalogs
  dim: Excluded J0004-2628 (already ELG-40 on Skydex)
viewer_data:
  plot:
    mode: scatter
    title: Gaia DR4 BP/RP QSOC redshift comparison (Image A vs Image B)
    x_label: Component A Gaia DR4 z_qsoc
    y_label: Component B Gaia DR4 z_qsoc
    series:
    - label: 1:1 redshift identity (z_A = z_B)
      color: '#8A94A0'
      style: line
      points:
      - - 0.4
        - 0.4
      - - 3.0
        - 3.0
    - label: Wide 2.0"-2.3" matched-z twin quasars (N = 3)
      color: '#1F5A7A'
      style: markers
      points:
      - - 0.7069
        - 0.7059
      - - 1.9847
        - 1.9895
      - - 2.8581
        - 2.8806
    - label: New DR4 0.40"-0.43" sub-arcsec splits (blended XP z; N = 2)
      color: '#C85A32'
      style: markers
      points:
      - - 2.0271
        - 1.4524
      - - 0.4891
        - 0.9071
known_check:
  date: '2026-12-13'
  sources:
  - SIMBAD
  - Milliquas v8
  - 9 VizieR strong-lens/dual-QSO catalogs (Lemon, Shen, Chen, More, Huang, Su, Garofalo, Ducourant, Gaia GraL)
  - CADC CAOM2 (HST/JWST/Euclid)
  - OpenAlex
  - arXiv
  - Zenodo
  - Skydex
  result: Zero matches for all five pairs across 9 VizieR strong-lens/dual-QSO catalogs, CADC HST/JWST/Euclid archives, SIMBAD, OpenAlex, arXiv, Zenodo, and Skydex. A sixth pair from the same search (J0004-2628) matched existing Skydex entry elg-39-45-j221149 (ELG-40) and was excluded.
reproduce:
  command: python3 findings/code/gaia-dr4-five-uncataloged-dual-quasars/analyze.py
  files:
  - path: findings/code/gaia-dr4-five-uncataloged-dual-quasars/analyze.py
    label: Standalone ESA Gaia DR4 + IRSA AllWISE + SNAD ZTF + Legacy DR10 script
  - path: findings/code/gaia-dr4-five-uncataloged-dual-quasars/results.json
    label: Verified per-component Gaia DR4 astrometry, XP similarity, AllWISE, and ZTF stats
  - path: findings/code/gaia-dr4-five-uncataloged-dual-quasars/dual_quasars.csv
    label: Summary table of the five uncataloged Gaia DR4 dual quasars / strong lenses
  data_inputs: Public ESA Gaia DR4 TAP (gaia_source, qso_candidates, grav_lens_combination), IRSA AllWISE, SNAD ZTF DR v3, and Legacy Survey DR10.
---

## Evidence

Mining 1,212 dual-quasar entries where both components of `gaiadr4.grav_lens_component` match distinct `gaiadr4.qso_candidates` entries, enforcing high Galactic latitude (`|b| > 25 deg`), two distinct `gaia_source` solutions, stationary extragalactic astrometry on every individual component (`PM SNR <= 2.5 sigma`, zero parallax `<= 2.1 sigma`), matched Gaia XP spectra (`chi2r_xp <= 1.27`), AllWISE mid-IR AGN colors (`W1 - W2 = 0.74-1.36`), and exhaustive multi-archive deduplication yielded **five previously uncataloged dual quasar / strong-lens candidates**:

| Pair | RA, Dec (deg) | Sep | `G_A / G_B` | `z_qsoc` (A/B) | PM SNR (A/B) | `chi2r_xp` | `W1 - W2` | DR3 -> DR4 Advance |
|---|---|---:|---:|---:|---:|---:|---:|---|
| **J0311-6717** | `47.9160, -67.2894` | `1.976"` | `17.71 / 18.74` | `0.707 / 0.706` | `1.8s / 1.4s` | `1.10` | `1.17` | 2 sources in DR3; newly matched as z=0.707/0.706 QSO pair in DR4 |
| **J0447-0753** | `71.8739, -7.8961` | `0.506"` | `20.43 / 20.63` | `2.027 / 1.452` | `0.4s / 1.2s` | `1.24` | `1.36` | 1 single source in DR3 (3187475722067417088); newly split at 0.402" in DR4 |
| **J2358-5216** | `359.6382, -52.2791` | `2.291"` | `19.30 / 20.01` | `1.985 / 1.990` | `1.7s / 1.3s` | `1.27` | `1.32` | 2 sources in DR3; newly paired & z=1.985/1.990 matched in DR4 |
| **J0519-5329** | `79.7905, -53.4879` | `2.255"` | `20.15 / 20.46` | `2.858 / 2.881` | `1.4s / 2.0s` | `1.12` | `0.92` | 2 sources in DR3; newly paired & z=2.858/2.881 matched in DR4 |
| **J1240+2113** | `190.1770, 21.2253` | `0.554"` | `20.25 / 20.52` | `0.489 / 0.907` | `2.5s / 1.6s` | `1.25` | `0.74` | DR3 Comp B had G=NaN & no astrometry; newly measured at 0.430" in DR4 |

- **Three identical-redshift 2.0"-2.3" blue twin quasars (`J0311-6717`, `J2358-5216`, `J0519-5329`):** Every component has `classprob_dsc_combmod_quasar = 1.000`, strong Gaia AGN variability (`vari_agn = 0.76-0.89`), concordant BP/RP redshifts (`|dz| = 0.001, 0.005, 0.023`), and crisp twin blue point sources in Legacy Survey DR10 (`J0311-6717` reaches `G = 17.71 / 18.74` at `z = 0.707 / 0.706`; `J2358-5216` shows identical `BP - RP = 0.59 / 0.57` plus a nearby faint red knot).
- **Two brand-new Gaia DR4 sub-half-arcsecond splits (`J0447-0753` at `0.402"` and `J1240+2113` at `0.430"`):** `J0447-0753` was a single unresolved source in Gaia DR3 (`3187475722067417088`) and is newly split into two stationary quasar components (`G = 20.43 / 20.63`, `W1 - W2 = 1.36`, ZTF `g/r` amplitude `0.73 / 0.61 mag`). `J1240+2113` had an unmeasured `G = NaN` Component B in DR3 and now shows two stationary sources with identical colors (`BP - RP = 0.77 / 0.76`, `chi2r_xp = 1.25`, `1,094` ZTF epochs with `0.83 mag` `g`-band AGN variability).

## Measured

Per-component 5-parameter Gaia DR4 astrometry (`ra, dec, parallax, pmra, pmdec`), `G` and `BP - RP` magnitudes, `qso_candidates` probabilities and redshifts, `grav_lens_combination` XP similarity metrics (`chi2r_xp`, `wasserstein_xp`), AllWISE `W1 - W2`, and SNAD ZTF variability amplitudes are reproduced in `findings/code/gaia-dr4-five-uncataloged-dual-quasars/results.json` and `dual_quasars.csv`.

## Inferred

Under flat LCDM, the three `2.0"-2.3"` pairs correspond to `14-19 kpc` projected dual supermassive black holes or massive galaxy strong gravitational lenses (`theta_E ~ 1.0"-1.15"`), while the two `0.40"-0.43"` DR4 splits probe `~3.4 kpc` compact dual quasars or sub-arcsecond strong lenses unresolved in `1"` ground-based seeing. On the sub-half-arcsecond pairs, Gaia XP windows overlap across the `0.4"` separation, explaining their differing point `z_qsoc` estimates despite low `chi2r_xp = 1.24-1.25` and `wasserstein_xp = 0.026-0.039`.

## Confidence

Very high that the three `2.0"-2.3"` pairs are genuine uncataloged matched-redshift extragalactic quasar pairs, and strong candidate status for the two sub-half-arcsecond DR4 splits pending high-resolution AO/space imaging and spatially resolved spectroscopy.

## Left out

- **`J0004-2628` (`Gaia DR4 2333948416205708416` & `2333948420500661120`):** Uncovered by the same search and explicitly excluded from this submission after our Skydex dedup audit found it already cataloged as `ELG-40` in `elg-39-45-j221149`.
- **Foreground-star blends & scan-angle clones:** Twelve `0.5"-2.5"` pairs were vetoed by significant proper motion (`3.7-1,238 sigma`) on one component, and `0.13"-0.19"` single-source scan-angle split clones (`ipd = 0`) were excluded.

## Similar known objects

The pipeline recovered 23 published strong lenses and dual quasars (including `HE 1113-0641`, `RX J0911+0551`, `FBQ 0951+2635`, `GraL J2103-0850`, and multiple HST GO-17308 / Lemon et al. pairs) as blind benchmarks prior to exclusion.

## What would change this

1. Standard long-slit optical spectroscopy (4m-8m class, aligned along the Gaia PA) of the `2.0"-2.3"` pairs separates strong lensing (identical broad-line redshifts and profiles, plus deflector absorption) from physical dual quasars (`|dv| ~ 100-600 km/s`).
2. Space or AO imaging (HST/JWST/Keck NIRC2/VLT ERIS) and IFU spectroscopy of `J0447-0753` (`0.402"`) and `J1240+2113` (`0.430"`) directly resolve both nuclei and test for an intervening lens galaxy.

## Notes

Reproduces directly from live public ESA Gaia DR4, IRSA AllWISE, SNAD ZTF, and Legacy Survey DR10 APIs via `python3 findings/code/gaia-dr4-five-uncataloged-dual-quasars/analyze.py`.
