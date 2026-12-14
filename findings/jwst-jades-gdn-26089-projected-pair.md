---
id: jwst-jades-gdn-26089-projected-pair
name: Projected galaxy pair in JADES GOODS-N 26089
short_description: Foreground z = 1.484 galaxy 0.07 arcsec along the slit from JADES GOODS-N 26089 at z = 1.994
claim: Multi-disperser JWST NIRSpec spectroscopy reveals an uncataloged foreground z = 1.484 emission-line galaxy offset 0.07 arcsec along the slit from JADES GOODS-N 26089 at z = 1.994.
claim_type: candidate detection
status: candidate
kind: projected-galaxy-pair
moving: false
discoverer: "Jacob West-Roberts (@jwestrob)"
discovered_date: "2026-12-14"
viewer: data-plot
coords:
  ra_deg: 189.080327
  dec_deg: 62.263284
identifiers:
  - "JADES GOODS-N 26089"
  - "JADES-GN NS 26089"
  - "GOODS J123619.29+621548.1"
  - "[WCB2004] GOODS 850-3a"
  - "S-CANDELS J123619.28+621547.8"
images:
  cutout: findings/assets/jwst-jades-gdn-26089-projected-pair/cutout.webp
  cutout_label: "JADES GOODS-N 26089 · JWST NIRCam RGB · 4.0\" field (N up, E left)"
  fov_arcsec: 4.0
  scale_label: "1 arcsec"
  figure: findings/assets/jwst-jades-gdn-26089-projected-pair/figure.webp
  figure_caption: "JADES GOODS-N 26089 NIRCam cutout, 2D PRISM trace, and 1D PRISM spectrum showing foreground (z = 1.484, blue) and background (z = 1.994, orange) lines, alongside two rejected controls: an offset neighbor (cosmos-alpha 31588) and a second-order diffraction ghost (lyc22 600143)."
summary_rows:
  - label: foreground galaxy
    value: "z = 1.484 (uncataloged)"
    dim: "6 transitions across G140M, G235M, G395M, PRISM"
  - label: background galaxy
    value: "z = 1.994 (cataloged)"
    dim: "8 transitions across all 4 dispersers · TKRS z = 1.995"
  - label: 2D slit offset
    value: "+0.065 ± 0.005 arcsec"
    dim: "4-disperser combined (chi2 = 6.7 / 3 dof; PRISM +0.068\")"
  - label: dispersion bound
    value: "|dx| < 0.16 arcsec (3σ)"
    dim: "G235M vs G140M Hα differential shift (-0.05 ± 0.04\")"
  - label: integration
    value: "6,127 s/grating · 12,255 s PRISM"
    dim: "PID 01181 jw01181-o005/o006 · 42/42 MAST public"
viewer_data:
  export_pill: "JWST NIRSpec PRISM · JADES GOODS-N 26089 (z = 1.484 + 1.994)"
  plot:
    title: "PRISM spectrum of JADES GOODS-N 26089 (two redshifts)"
    mode: spectrum
    x_label: "Observed wavelength (um)"
    y_label: "Flux density F_nu (uJy)"
    x_min: 0.90
    x_max: 4.90
    y_min: 0.0
    y_max: 0.92
    annotations:
      - x: 1.24
        y: 0.56
        text: "[O III] z=1.484"
      - x: 1.50
        y: 0.72
        text: "[O III] z=1.994"
      - x: 1.63
        y: 0.62
        text: "Hα z=1.484"
      - x: 1.97
        y: 0.84
        text: "Hα z=1.994"
      - x: 3.84
        y: 0.72
        text: "Paβ z=1.994"
      - x: 4.66
        y: 0.72
        text: "Paα z=1.484"
    series:
      - label: "JADES GOODS-N 26089 PRISM"
        color: "#171b1f"
        style: line
        points:
          - [0.905, 0.212]
          - [0.916, 0.232]
          - [0.928, 0.245]
          - [0.94, 0.246]
          - [0.952, 0.247]
          - [0.977, 0.246]
          - [1.004, 0.255]
          - [1.031, 0.244]
          - [1.06, 0.25]
          - [1.09, 0.264]
          - [1.106, 0.309]
          - [1.121, 0.401]
          - [1.137, 0.323]
          - [1.154, 0.31]
          - [1.187, 0.319]
          - [1.204, 0.372]
          - [1.222, 0.465]
          - [1.239, 0.428]
          - [1.257, 0.351]
          - [1.275, 0.309]
          - [1.293, 0.333]
          - [1.33, 0.321]
          - [1.367, 0.307]
          - [1.405, 0.307]
          - [1.443, 0.322]
          - [1.462, 0.38]
          - [1.482, 0.471]
          - [1.501, 0.683]
          - [1.52, 0.537]
          - [1.54, 0.339]
          - [1.559, 0.294]
          - [1.598, 0.312]
          - [1.617, 0.503]
          - [1.636, 0.409]
          - [1.655, 0.381]
          - [1.675, 0.322]
          - [1.713, 0.305]
          - [1.751, 0.302]
          - [1.789, 0.32]
          - [1.826, 0.328]
          - [1.863, 0.308]
          - [1.9, 0.326]
          - [1.937, 0.359]
          - [1.955, 0.561]
          - [1.973, 0.779]
          - [1.991, 0.569]
          - [2.009, 0.422]
          - [2.044, 0.356]
          - [2.079, 0.315]
          - [2.114, 0.366]
          - [2.148, 0.379]
          - [2.182, 0.32]
          - [2.215, 0.331]
          - [2.249, 0.373]
          - [2.281, 0.357]
          - [2.314, 0.353]
          - [2.346, 0.325]
          - [2.378, 0.349]
          - [2.409, 0.336]
          - [2.44, 0.365]
          - [2.471, 0.362]
          - [2.501, 0.327]
          - [2.532, 0.327]
          - [2.561, 0.326]
          - [2.591, 0.341]
          - [2.62, 0.356]
          - [2.649, 0.343]
          - [2.678, 0.417]
          - [2.692, 0.424]
          - [2.706, 0.405]
          - [2.72, 0.447]
          - [2.734, 0.457]
          - [2.762, 0.326]
          - [2.79, 0.302]
          - [2.817, 0.295]
          - [2.831, 0.342]
          - [2.844, 0.382]
          - [2.858, 0.545]
          - [2.871, 0.432]
          - [2.885, 0.341]
          - [2.898, 0.349]
          - [2.925, 0.346]
          - [2.951, 0.365]
          - [2.977, 0.318]
          - [3.003, 0.298]
          - [3.028, 0.332]
          - [3.054, 0.37]
          - [3.079, 0.367]
          - [3.104, 0.351]
          - [3.129, 0.37]
          - [3.153, 0.354]
          - [3.178, 0.371]
          - [3.202, 0.346]
          - [3.226, 0.384]
          - [3.238, 0.453]
          - [3.25, 0.476]
          - [3.262, 0.436]
          - [3.273, 0.39]
          - [3.297, 0.337]
          - [3.32, 0.298]
          - [3.344, 0.33]
          - [3.367, 0.339]
          - [3.39, 0.326]
          - [3.412, 0.295]
          - [3.435, 0.29]
          - [3.457, 0.303]
          - [3.48, 0.327]
          - [3.502, 0.344]
          - [3.524, 0.328]
          - [3.546, 0.316]
          - [3.567, 0.338]
          - [3.589, 0.387]
          - [3.611, 0.368]
          - [3.632, 0.312]
          - [3.653, 0.326]
          - [3.674, 0.362]
          - [3.695, 0.402]
          - [3.716, 0.321]
          - [3.737, 0.359]
          - [3.757, 0.376]
          - [3.778, 0.417]
          - [3.798, 0.368]
          - [3.819, 0.363]
          - [3.829, 0.353]
          - [3.839, 0.518]
          - [3.849, 0.601]
          - [3.859, 0.411]
          - [3.879, 0.386]
          - [3.899, 0.329]
          - [3.918, 0.394]
          - [3.938, 0.364]
          - [3.958, 0.326]
          - [3.977, 0.351]
          - [3.996, 0.323]
          - [4.016, 0.381]
          - [4.035, 0.327]
          - [4.054, 0.335]
          - [4.073, 0.393]
          - [4.092, 0.35]
          - [4.11, 0.365]
          - [4.129, 0.289]
          - [4.148, 0.367]
          - [4.166, 0.329]
          - [4.185, 0.336]
          - [4.203, 0.36]
          - [4.221, 0.335]
          - [4.239, 0.352]
          - [4.257, 0.37]
          - [4.275, 0.322]
          - [4.293, 0.314]
          - [4.311, 0.358]
          - [4.329, 0.32]
          - [4.347, 0.359]
          - [4.364, 0.287]
          - [4.382, 0.327]
          - [4.399, 0.311]
          - [4.417, 0.264]
          - [4.434, 0.329]
          - [4.451, 0.352]
          - [4.468, 0.263]
          - [4.485, 0.282]
          - [4.502, 0.316]
          - [4.519, 0.329]
          - [4.536, 0.337]
          - [4.553, 0.315]
          - [4.57, 0.233]
          - [4.587, 0.313]
          - [4.603, 0.373]
          - [4.62, 0.344]
          - [4.636, 0.273]
          - [4.644, 0.403]
          - [4.653, 0.499]
          - [4.661, 0.621]
          - [4.669, 0.565]
          - [4.677, 0.414]
          - [4.685, 0.399]
          - [4.702, 0.344]
          - [4.718, 0.359]
          - [4.734, 0.409]
          - [4.75, 0.367]
          - [4.766, 0.221]
          - [4.782, 0.361]
          - [4.798, 0.352]
          - [4.814, 0.345]
          - [4.829, 0.36]
          - [4.845, 0.364]
          - [4.861, 0.248]
          - [4.876, 0.392]
          - [4.892, 0.494]
reproduce:
  command: python3 findings/code/jwst-jades-gdn-26089-projected-pair/verify.py
  files:
    - path: findings/code/jwst-jades-gdn-26089-projected-pair/verify.py
      label: Verify 4-disperser lines, [O III] ratio, PaA/Ha, 2D offsets, Einstein radius, and MAST receipt
    - path: findings/code/jwst-jades-gdn-26089-projected-pair/catalog.csv
      label: 27 emission-line measurements across G140M, G235M, G395M, and PRISM with blend and band flags
    - path: findings/code/jwst-jades-gdn-26089-projected-pair/controls.csv
      label: 21 audited controls, artifacts, anonymized proprietary policy row, and culled JADES GDS 15357
    - path: findings/code/jwst-jades-gdn-26089-projected-pair/jades_15357_dispersion_check.csv
      label: Grating dispersion-scaling measurements supporting the cull of JADES GOODS-S 15357
    - path: findings/code/jwst-jades-gdn-26089-projected-pair/mast_receipt.csv
      label: Exact 42-exposure MAST JWST Nirspec non-restricted receipt (jw01181-o005, jw01181-o006)
  data_inputs: "Public DJA v4.6 NIRSpec spectra jades-gdn2-v4_{g140m-f070lp,g235m-f170lp,g395m-f290lp,prism-clear}_1181_26089.spec.fits from JWST PID 01181 (jw01181-o005 and jw01181-o006, 42 constituent exposures verified MAST isRestricted=False)."
credit:
  observed_by: "JWST JADES team (PID 01181, PI Daniel J. Eisenstein); reduced in DAWN JWST Archive v4.6 (G. Brammer / Cosmic Dawn Center)"
  measured_by: "Jacob West-Roberts (@jwestrob), with AI agents (Antigravity / Gemini, Claude, Codex)"
  found_by: "Foreground z = 1.484 component identified by Jacob West-Roberts; background z = 1.995 redshift first measured by TKRS (Wirth et al. 2004) and cataloged in GOODS, 3D-HST, HDUV, and JADES"
data:
  survey: "JWST NIRSpec MSA (JADES GOODS-N, PID 01181)"
  release: "DAWN JWST Archive (DJA) v4.6; MAST JWST Nirspec public release 2024-02-05 to 2024-02-07"
  usage_rules: "All 42 constituent detector exposures verified non-restricted in MAST JWST Nirspec on 2026-12-14."
known_check:
  date: "2026-12-14"
  sources:
    - "SIMBAD TAP cone search and full bibliography (5 arcsec)"
    - "NED cone search (3 arcsec)"
    - "Local Skydex archive snapshot (972 primary findings plus supporting tables, 60 arcsec)"
    - "Shared 55-paper 2024-2026 arXiv JWST e-print scan"
    - "MAST JWST Nirspec exact 42-exposure rights query (jw01181-o005, jw01181-o006)"
  result: "SIMBAD (GOODS J123619.29+621548.1), TKRS (Wirth+2004), 3D-HST, HDUV, JADES, NED, and DJA v4.6 record only the single redshift z = 1.994 to 1.995. SIMBAD also lists candidate SCUBA 850 um counterpart [WCB2004] GOODS 850-3a at 0.15 arcsec. No published record of the foreground z = 1.484 component appeared in SIMBAD, NED, Skydex, or our searched arXiv papers; JADES photometric sub-catalogs and unpublished ground spectra were not exhaustively queried."
reported_to: "not yet"
---

## Evidence

The NIRSpec spectra of JADES GOODS-N 26089 contain two sets of emission lines at different redshifts across all four dispersers. Observations span two visits (`jw01181-o005` and `jw01181-o006`) and four MSA mask configurations. Total integration is 6,127 s per grating (6 exposures) and 12,255 s in PRISM (12 exposures). The cataloged background galaxy at z = 1.994 shows 8 transitions from [O II] 3727 through Paβ. An uncataloged foreground galaxy at z = 1.484 appears in 6 transitions: Hβ, [O III] 4959, [O III] 5007, Hα, He I 1083, and Paα.

Four checks rule out diffraction ghosts, shutter bleed, and line misidentification. First, G140M detects foreground Hβ (5.6σ), [O III] 4959 (7.8σ), and [O III] 5007 (20.5σ) inside the nominal 0.70 to 1.27 µm first-order band. Second, the G140M foreground [O III] 5007 / 4959 flux ratio is 2.74 ± 0.38, matching the theoretical 2.98 ratio. A joint doublet fit yields 3.16 ± 0.39. Third, foreground wavelengths agree across G140M, G235M, G395M, and PRISM with different dispersions, ruling out light from another open shutter. Fourth, the PRISM foreground Paα / Hα flux ratio is 0.123 ± 0.017, matching Case-B recombination (0.118).

Cross-dispersion 2D centroids show a small differential offset along the slit across all four dispersers. Excluding the blended PRISM 2.723 µm feature, foreground minus background is +0.068 ± 0.007 arcsec in PRISM and +0.070 ± 0.007 arcsec in G140M. G235M gives +0.031 ± 0.017 arcsec and G395M gives +0.003 ± 0.043 arcsec. Combining all four dispersers yields +0.065 ± 0.005 arcsec (chi2 = 6.7 for 3 degrees of freedom). Absolute trace zero points shift by ~0.04 arcsec between G140M and G235M, but alternating foreground and background lines in G140M alternate in sign. That alternating pattern proves a real differential slit offset, whereas wider neighbors rejected as controls lie at 0.20 to 0.78 arcsec.

Differential Hα wavelengths between G235M and G140M bound the offset along the dispersion axis to -0.05 ± 0.04 arcsec (3σ < 0.16 arcsec). In the NIRCam cutout, the blue-excess light centroid sits 0.060 arcsec southeast of the red core (PA = 128.9 deg). The MSA slit axis lies at PA = 19.4 deg (PA_V3 = 240.9 deg), so resolving the exact 2D counterpart geometry requires joint imaging decomposition.

## Measured

| Disperser | Component | Clean lines (obs. wave in µm, 1D SNR) | Weighted 2D y (") |
|---|---|---|---|
| G140M/F070LP | Foreground (1.484) | Hβ (1.208, 5.6σ), [O III] 4959/5007 (7.8σ / 20.5σ), Hα* (1.631, 16.8σ) | +0.0529 ± 0.0057 |
| G140M/F070LP | Background (1.994) | [O II] (1.116, 16.4σ), Hβ* (4.1σ), [O III]* 4959/5007 (7.9σ / 22.6σ), Hα* (21.2σ) | -0.0165 ± 0.0048 |
| G235M/F170LP | Foreground (1.484) | Hα* (1.630, 8.1σ), He I 1083 (2.690, 4.4σ) | +0.0539 ± 0.0161 |
| G235M/F170LP | Background (1.994) | Hα (1.966, 28.6σ), [S III] 9531 (2.855, 7.8σ) | +0.0234 ± 0.0057 |
| G395M/F290LP | Foreground (1.484) | Paα (4.659, 3.9σ) | +0.0395 ± 0.0369 |
| G395M/F290LP | Background (1.994) | [S III] 9531 (4.7σ), He I 1083 (3.5σ), Paβ (3.839, 5.3σ) | +0.0368 ± 0.0217 |
| PRISM/CLEAR | Foreground (1.484) | Hβ+[O III] blend (17.9σ), Hα (14.1σ), Paα (4.662, 8.1σ) | +0.0624 ± 0.0059 |
| PRISM/CLEAR | Background (1.994) | [O II] (16.2σ), Hβ+[O III] blend (35.5σ), Hα (34.8σ), [S III] (10.2σ), Paβ (8.6σ) | -0.0056 ± 0.0031 |

Starred entries (`*`) fall outside the nominal filter edges of G140M above 1.27 µm or G235M below 1.66 µm. Those lines confirm wavelengths only and are excluded from flux ratios. All 27 measurements, blend flags, and extraction notes appear in `catalog.csv`. Foreground [O II] 3727 (< 2.73), [S III] 9531 (< 0.68), and Paβ (< 0.45, in 10⁻¹⁸ erg s⁻¹ cm⁻²) are undetected at 3σ in PRISM.

## Inferred

JADES GOODS-N 26089 is two galaxies at different redshifts seen along nearly the same sightline. Under flat Planck18 cosmology (8.68 kpc/arcsec at z = 1.484), the 0.068 arcsec PRISM offset sets a minimum impact parameter of 0.59 kpc along the slit. Catalog photometry and SED fits assigning all aperture flux to z = 1.995 mix continuum and emission lines from both redshifts. That blending also affects interpretations of the candidate SCUBA 850 µm counterpart [WCB2004] GOODS 850-3a.

For a singular isothermal sphere lens at z = 1.484 with a z = 1.994 source, the lensing distance ratio is 0.161. The Einstein radius is 0.012 arcsec at 50 km/s velocity dispersion and 0.046 arcsec at 100 km/s, comparable to the slit offset. NIRCam imaging shows no resolved arc or multiple images.

## Confidence

The two-redshift spectroscopic detection is high confidence across all four dispersers. Three in-band G140M foreground lines match the expected [O III] doublet ratio, and PRISM Paα/Hα matches Case B. The entry is filed as a candidate because the sky offset is resolved along one slit axis only and carries ~0.04 arcsec inter-disperser trace wander.

## Left out

Twenty-one additional candidates and controls from the multi-redshift search are documented in `controls.csv`:

- **JADES GOODS-S 15357** (53.105232, -27.766432, PID 01180): Culled prior to release because apparent Hα splitting grows from 250.3 ± 5.8 km/s in G235M to 438.2 ± 9.4 km/s in G395M. Constant pixel offset (2.64 pix, chi2 = 19.4, p = 0.0002 residual scatter) is strongly preferred over constant velocity (chi2 = 292.8, dchi2 = 273.3). Two 0.22 arcsec NIRCam clumps align with the dispersion axis (`jades_15357_dispersion_check.csv`).
- **Rejected false positives:** Most rejected candidates were diffraction-order ghosts (29 near second order and 5 near third order among 173 candidates, e.g. lyc22 600143). Others were open-shutter mask overlaps (glimpse-obs01 9961), [S III] aliases, neighbors offset by 0.20 to 0.78 arcsec (cosmos-alpha 31588), wrong catalog redshifts, or single-exposure glitches (`controls.csv`).
- **One proprietary MAST spectrum (PID 08047):** Withheld under public-data policy; target identifiers and coordinates are omitted.
- **Two provisional overlaps:** DIVER GOODS-N 1025819 (3 PRISM exposures, DJA comment "overlap z=3.9102") and SPURS EGS 325 (+0.17 arcsec G395M offset).

## Open questions

- **Multi-band NIRCam decomposition:** A joint PSF-matched fit across short and long NIRCam filters could estimate the full 2D sky separation. It would also separate stellar masses for both galaxies.
- **Integral-field spectroscopy:** NIRSpec IFU mapping would measure both spatial coordinates of the foreground and background emission directly and test for subtle lensing magnification.

## Reproduce

Run `python3 findings/code/jwst-jades-gdn-26089-projected-pair/verify.py` using only the Python standard library. The script checks every line SNR, redshift, [O III] ratio, and PRISM Paα/Hα ratio in `catalog.csv`. It also computes four-disperser 2D offsets, Einstein radii, the JADES GOODS-S 15357 dispersion check, and the 42-exposure MAST receipt.
