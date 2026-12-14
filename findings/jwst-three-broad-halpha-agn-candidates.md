---
id: jwst-three-broad-halpha-agn-candidates
name: Three broad Hα AGN candidates at z=5–6
batch_count: 3
short_description: Broad Hα wings of 1,750 to 2,119 km/s with narrow [O III] in three public JWST spectra at z = 5.2 to 6.1
claim: Public JWST NIRSpec grating spectra reveal broad Hα wings of 1,750 to 2,119 km/s with narrow [O III] 5007 in three galaxies at z = 5.24 to 6.08.
claim_type: candidate detection
status: candidate
kind: broad-line-agn-candidates
moving: false
discoverer: "Jacob West-Roberts (@jwestrob)"
discovered_date: "2026-12-14"
viewer: data-plot
coords:
  ra_deg: 150.650449
  dec_deg: 2.099814
identifiers:
  - "COSMOS2020 Classic 707998"
  - "EMBER UDS 5845"
  - "[FJN2024] 13"
  - "[KFB2025] PRIMER-UDS 5480"
  - "EMBER UDS 16536"
  - "[KCG2024] 29106"
  - "ZFOURGE UDS 15846"
images:
  cutout: findings/assets/jwst-three-broad-halpha-agn-candidates/cutout.webp
  cutout_label: "COSMOS2020 707998 · JWST NIRCam monochrome cutout · 4.0\" field (N up, E left)"
  fov_arcsec: 4.0
  scale_label: "1 arcsec"
  figure: findings/assets/jwst-three-broad-halpha-agn-candidates/figure.webp
  figure_caption: "NIRCam cutouts, 2D grating traces around Hα, and normalized Hα versus [O III] 5007 velocity profiles for COSMOS2020 707998 (G395H), EMBER UDS 5845 (G395M), and EMBER UDS 16536 (G395M). Broad Hα wings span 1,750 to 2,119 km/s while [O III] 5007 remains narrow."
summary_rows:
  - label: lead source
    value: "COSMOS2020 707998 (z = 5.560)"
    dim: "G395H ungraded · 18,674 s · Hα FWHM 2,119 ± 53 km/s"
  - label: EMBER UDS 5845
    value: "z = 6.083 · FWHM 1,870 ± 66 km/s"
    dim: "G395M 3,283 s · [FJN2024] 13 / [KFB2025] PRIMER-UDS 5480"
  - label: EMBER UDS 16536
    value: "z = 5.240 · FWHM 1,750 ± 80 km/s"
    dim: "G395M 3,283 s · [KCG2024] 29106 · DJA comment"
  - label: broad [O III] limit
    value: "< 11.9 to 13.9% of broad Hα"
    dim: "Measured 3σ limits at Hα FWHM; exponential wings beat Gaussian"
  - label: culled duplicate
    value: "SPURS EGS 43 dropped"
    dim: "Matched published RUBIES-EGS-24210 (Hviding+2025)"
viewer_data:
  export_pill: "Three JWST Broad Hα AGN Candidates vs. Controls"
  plot:
    title: "Broad Hα FWHM vs. broad-component SNR"
    mode: scatter
    x_label: "Intrinsic broad Hα FWHM (km/s)"
    y_label: "Broad Hα flux SNR"
    x_min: 850
    x_max: 2600
    y_min: 0
    y_max: 42
    annotations:
      - x: 2119
        y: 37.8
        text: "COSMOS2020 707998"
      - x: 1870
        y: 28.1
        text: "EMBER UDS 5845"
      - x: 1750
        y: 22.3
        text: "EMBER UDS 16536"
    series:
      - label: "Three broad Hα candidates (n=3)"
        color: "#DB693B"
        style: points
        points:
          - [2119.0, 37.8]
          - [1870.0, 28.1]
          - [1750.0, 22.3]
      - label: "Published broad-line AGN in sweep (n=4)"
        color: "#00838F"
        style: points
        points:
          - [1736.0, 16.0]
          - [1867.0, 14.1]
          - [2428.0, 15.4]
          - [1826.0, 19.2]
      - label: "Excluded / provisional controls (n=7)"
        color: "#687078"
        style: points
        points:
          - [982.0, 2.0]
          - [995.0, 10.6]
          - [1535.0, 5.0]
          - [2329.0, 6.6]
          - [2070.0, 6.5]
          - [1738.0, 24.8]
          - [1885.0, 10.0]
reproduce:
  command: python3 findings/code/jwst-three-broad-halpha-agn-candidates/verify.py
  files:
    - path: findings/code/jwst-three-broad-halpha-agn-candidates/verify.py
      label: Verify Planck18 L_Ha, Reines+2013 M_BH, broad [O III] limits, H-beta, and MAST receipt
    - path: findings/code/jwst-three-broad-halpha-agn-candidates/catalog.csv
      label: Three broad Hα candidates with [N II] limits, [O III]-tied refits, wing profiles, and priors
    - path: findings/code/jwst-three-broad-halpha-agn-candidates/controls.csv
      label: 15 audited controls (4 published AGN, 5 provisional, 5 rejected, 1 anonymized proprietary)
    - path: findings/code/jwst-three-broad-halpha-agn-candidates/mast_receipt.csv
      label: Exact 37-exposure MAST JWST Nirspec non-restricted receipt across all 5 input files
  data_inputs: "Public DJA v4.6 NIRSpec spectra from JWST PID 01635 (jw01635-o054, jw01635-o056) and PID 07076 EMBER (jw07076-o019, jw07076-o016), all 37 constituent exposures verified MAST isRestricted=False."
credit:
  observed_by: "JWST PID 01635 (PI Crystal Linn Martin) and PID 07076 EMBER (PI Hollis Akins); reduced in DAWN JWST Archive v4.6 (G. Brammer / Cosmic Dawn Center)"
  measured_by: "Jacob West-Roberts (@jwestrob), with AI agents (Antigravity / Gemini, Claude, Codex)"
  found_by: "COSMOS2020 707998 broad Hα identified by Jacob West-Roberts (photometry Weaver+2022); EMBER UDS 5845 and 16536 follow photometric little red dot selections by Kokorev+2024, Fudamoto+2024, Kocevski+2025, and Leung+2025 plus DJA curator comment 'broadened Halpha' on EMBER UDS 16536"
data:
  survey: "JWST NIRSpec MSA (PID 01635, PID 07076 EMBER)"
  release: "DAWN JWST Archive (DJA) v4.6; MAST JWST Nirspec public releases 2024-05-21 to 2026-08-19"
  usage_rules: "All 37 constituent detector exposures verified non-restricted in MAST on 2026-12-14. PID 07076 is mixed-rights; only public observations jw07076-o016 and jw07076-o019 are used."
known_check:
  date: "2026-12-14"
  sources:
    - "SIMBAD TAP cone search and bibliography (5 arcsec)"
    - "NED cone search where available (3 arcsec)"
    - "Local Skydex archive snapshot (972 primary findings plus supporting tables, 60 arcsec)"
    - "Shared 55-paper 2024-2026 arXiv JWST e-print scan plus Hviding et al. (2025) Zenodo catalog (15528783)"
    - "MAST JWST Nirspec exact 37-exposure rights query (PID 01635, PID 07076)"
  result: "No prior published NIRSpec broad-line spectrum appeared for any of the three retained targets. COSMOS2020 707998 (PID 01635 ID 182) is ungraded in DJA v4.6 and has a photometric entry in Weaver et al. (2022); an unrelated proper-motion row sits 9.92 arcsec away in a Skydex table. EMBER UDS 5845 matches the z = 6.087 Lyα emitter [FJN2024] 13 (Fudamoto+2024) and photometric little red dot [KFB2025] PRIMER-UDS 5480 (Kocevski+2025; MIRI in Leung+2025). EMBER UDS 16536 matches [KCG2024] 29106 (Kokorev+2024) and ZFOURGE UDS 15846, with a DJA PRISM comment 'broadened Halpha'. A fourth sweep candidate, SPURS EGS 43, matched published AGN RUBIES-EGS-24210 (Hviding+2025) and was dropped."
reported_to: "not yet"
---

## Evidence

Three public NIRSpec grating spectra in DAWN JWST Archive v4.6 show broad Hα wings with narrow [O III] 5007 at z = 5.24 to 6.08. Simultaneous fits with narrow Hα, broad Hα, and [N II] 6548/6583 require the broad component at SNR 22.3 to 37.8 (dBIC = +253 to +1,783). In every fit the [N II] amplitude reaches its lower bound, setting 3σ upper limits of [N II] 6583 / Hα_narrow < 0.03 to 0.09. Intrinsic widths subtract nominal grating line spread functions of 110 km/s (G395H) and 300 km/s (G395M) in quadrature.

Four checks test whether broad Balmer emission arises near the nucleus, in an ionized outflow, or in a neighboring source. First, fitting broad [O III] 5007 fixed to each broad Hα width sets 3σ limits below 11.9% to 13.9% of broad Hα. Second, both COSMOS2020 707998 (394 km/s, dv = -34 km/s) and EMBER UDS 5845 (360 km/s, dv = +15 km/s) have narrower [O III] wings (`catalog.csv`). Tying narrow Hα to each full two-component [O III] profile still requires broad Hα at 1,909 to 2,380 km/s (23.0 to 34.5σ). Third, an Hα-shaped template detects conditional broad Hβ at 5.5σ in COSMOS2020 707998 and 6.5σ in EMBER UDS 5845. Fourth, 2D wing centroids match the narrow core within 0.007 arcsec (3σ < 0.03 arcsec, ~180 pc). Inspecting `SLITS` traces shows no neighboring shutter contamination.

Comparing equal-parameter line shapes favors non-Gaussian wings in all three spectra. An exponential broad profile lowers chi-square relative to a Gaussian by 219.2 in COSMOS2020 707998, 27.3 in EMBER UDS 5845, and 23.8 in EMBER UDS 16536. The loose sweep also recovered four published broad-line AGN (`controls.csv`): RUBIES-EGS-24210, Skyfire 299, Skyfire 23289, and SPURS EGS 39. None of those four reached our stricter retained SNR threshold.

- **COSMOS2020 707998** (PID 01635 ID 182, ungraded G395H, 8 exposures totaling 18,674 s, no detector gap) has broad Hα FWHM = 2,119 ± 53 km/s. Its broad peak sits +186 km/s redward; fixing the offset to zero yields FWHM = 2,337 km/s with zero [N II].
- **EMBER UDS 5845** (PID 07076, `jw07076-o019`, 3 exposures totaling 3,283 s) confirms broad Hα (1,870 ± 66 km/s) in the z = 6.087 Lyα galaxy [FJN2024] 13. The Lyα offset is +150 km/s relative to Hα, supporting the match. Its gap-free PRISM spectrum shows a blue UV slope (beta_UV = -1.95 ± 0.09) and flat optical slope (beta_opt = -0.17 ± 0.09). That optical slope implies a 3.2× endpoint F_nu rise across 4,000 to 7,500 Å.
- **EMBER UDS 16536** (PID 07076, `jw07076-o016`, 3 exposures totaling 3,283 s) measures broad Hα (1,750 ± 80 km/s) in the little red dot candidate [KCG2024] 29106 (Kokorev et al. 2024). The DJA PRISM metadata already carries the comment "broadened Halpha". A detector gap removes 0.62 to 2.99 µm from PRISM, leaving a flat optical slope (beta_opt = -0.11 ± 0.17). That slope implies a 2.0× endpoint F_nu rise across 5,208 to 7,495 Å.

## Measured

| Candidate | RA, Dec (deg) | Grating (Total s) | Redshift | Broad Hα FWHM (km/s) | Broad Hα Flux (`10⁻¹⁸`) | Broad SNR | dBIC | Cond. Hβ SNR | Broad [O III] 3σ | dy_wing (") | Prior catalog |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| COSMOS2020 707998 | 150.650449, +2.099814 | G395H (18,674) | 5.55986 | 2,119 ± 53 | 24.26 ± 0.64 | 37.8 | +1,783 | 5.5 | < 12.0% Hα_b | 0.000 ± 0.007 | COSMOS2020 707998 |
| EMBER UDS 5845 | 34.430216, -5.113209 | G395M (3,283) | 6.08336 | 1,870 ± 66 | 18.85 ± 0.67 | 28.1 | +717 | 6.5 | < 11.9% Hα_b | +0.003 ± 0.009 | [FJN2024] 13; [KFB2025] 5480 |
| EMBER UDS 16536 | 34.331624, -5.159217 | G395M (3,283) | 5.24038 | 1,750 ± 80 | 16.16 ± 0.73 | 22.3 | +253 | 2.8 | < 13.9% Hα_b | -0.007 ± 0.010 | [KCG2024] 29106 |

Fluxes are in 10⁻¹⁸ erg s⁻¹ cm⁻² from simultaneous narrow Hα, broad Hα, and [N II] fits (`catalog.csv`). Broad Hα supplies 60.6% to 71.2% of total Hα flux. Width errors reflect statistical uncertainty without LSF error propagation. An injected Hα-scaled [O III] wing has template detectability of 95 to 123σ in the |v| > 400 km/s wings. The table reports actual measured 3σ upper limits on broad [O III].

## Inferred

Broad Balmer emission above 1,700 km/s paired with narrow [O III] 5007 is characteristic of Type-1 active galactic nuclei. Under flat Planck18 cosmology (H0 = 67.4, Omega_m = 0.315), broad Hα luminosities span log10(L_Ha / erg s⁻¹) = 42.69 to 42.93. Applying Reines, Greene & Geha (2013) Equation 5 with epsilon = 1.075 yields dust-uncorrected black hole masses of log10(M_BH / M_sun) = 7.43 to 7.71. Individual values are 7.71 (COSMOS2020 707998), 7.59 (EMBER UDS 5845), and 7.43 (EMBER UDS 16536).

These single-epoch masses carry at least ±0.3 dex calibration scatter plus reddening and non-virial bias. Conditional broad Balmer decrements are 15.0 ± 2.8 in COSMOS2020 707998 and 8.5 ± 1.3 in EMBER UDS 5845. EMBER UDS 16536 yields a Monte Carlo 3σ lower bound > 4.9. All three exceed Case-B recombination (2.86), indicating heavy dust extinction or collisional enhancement. Electron scattering in dense ionized gas near the nucleus can also produce the observed exponential wings. An interacting supernova is a second physical alternative.

## Confidence

The broad Hα detections are secure across all three multi-exposure grating spectra. They persist when narrow Hα is tied to the full two-component [O III] profile and satisfy tight measured [N II] and broad [O III] limits. The AGN classification is filed as a candidate because electron-scattering broadening and transient emission require variability or multi-wavelength follow-up to separate.

## Left out

Fifteen additional candidates and controls from the same grating and PRISM searches are recorded in `controls.csv`:

- **SPURS EGS 43** (215.066442, +52.941884, PID 09214): Culled prior to release after matching companion RUBIES spectra and published broad-line AGN RUBIES-EGS-24210 (Hviding et al. 2025).
- **Three other published broad-line AGN:** Skyfire 299, Skyfire 23289, and SPURS EGS 39, recovered by the sweep and retained as controls.
- **One proprietary MAST spectrum (PID 08047):** Withheld under public-data policy because MAST lists EXCLUSIVE_ACCESS; target identifiers, coordinates, and derived measurements are omitted.
- **Five provisional candidates:** RUBIES UDS 169240 ([KFB2025] PRIMER-UDS 4396, 6.6σ broad flux) and GDN Fujimoto 39857 (grade 2, 6.5σ) had modest significance. MACS1149 60001 (broad fraction 0.215) and SPT0615 3572 (0.51 arcsec arc) sit behind lensing clusters. NEXUS NEP 21941 had only a PRISM continuum V-shape.
- **Five rejected controls:** Three weak or narrow grating galaxies (cristal-cos01 3, egs-simons-04 19078, bluejay2 19705) and two saturated PRISM outlier artifacts (nexus-cy4 8076, gto-wide-egs2 6728).

## Open questions

- **Variability and Paschen lines:** A second JWST epoch can test continuum or broad-line variability and separate persistent AGN from transient supernovae. Near-infrared Paschen spectroscopy can measure broad-line dust reddening directly.
- **Host and mid-infrared decomposition:** Joint NIRCam point-source and Sérsic fits paired with MIRI photometry can separate reddened nuclear light from compact stellar hosts.

## Reproduce

Run `python3 findings/code/jwst-three-broad-halpha-agn-candidates/verify.py` using only the Python standard library. The script recomputes Planck18 luminosities and Reines et al. (2013) masses from `catalog.csv`. It also verifies conditional Hβ detections, [O III] limits, exponential wing fits, proprietary anonymization in `controls.csv`, and the 37-exposure MAST receipt.
