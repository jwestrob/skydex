---
id: jwst-capers-cosmos-8201-brown-dwarf
name: CAPERS COSMOS 8201 mid-T brown dwarf
short_description: First JWST PRISM spectrum reclassifies COS 25286 from a rough HST T8 estimate to a mid-T (T5 ± 1) brown dwarf
claim: JWST NIRSpec PRISM spectroscopy reclassifies COS 25286 (CAPERS COSMOS 8201) from a low-S/N HST grism T8 estimate to a mid-T (T5 ± 1) brown dwarf.
claim_type: refinement
status: candidate
kind: brown-dwarf
moving: false
discoverer: "Jacob West-Roberts (@jwestrob)"
discovered_date: "2026-12-14"
viewer: data-plot
coords:
  ra_deg: 150.137118
  dec_deg: 2.440075
identifiers:
  - "CAPERS COSMOS 8201"
  - "[SWM2014] COSMOS 25286"
  - "COS 25286"
  - "[NHM2017] 21468"
  - "S-CANDELS J100032.90+022624.4"
  - "JWST jw06368-o019_s000008201"
images:
  cutout: findings/assets/jwst-capers-cosmos-8201-brown-dwarf/cutout.webp
  cutout_label: "CAPERS COSMOS 8201 · JWST NIRCam RGB · 4.0\" field (N up, E left)"
  fov_arcsec: 4.0
  scale_label: "1 arcsec"
  figure: findings/assets/jwst-capers-cosmos-8201-brown-dwarf/figure.webp
  figure_caption: "NIRCam cutout, 2D NIRSpec PRISM trace, and 1D PRISM spectrum of CAPERS COSMOS 8201 alongside recovered benchmarks UNCOVER-BD-2 (T6) and JADES-GS-BD-5 (Y1). The shaded band marks the NRS1 to NRS2 detector gap."
summary_rows:
  - label: spectral type
    value: "T5 ± 1 (mid-T)"
    dim: "Burgasser+2006 bins T4 to T7; revises HST T8 flag"
  - label: integration
    value: "11,379 s (12 exposures)"
    dim: "PID 06368 jw06368-o019 · 24/24 MAST public"
  - label: model distance
    value: "~770 pc"
    dim: "Z = +540 pc · thin-disk prior 70%, thick 28%, halo 2%"
  - label: detector gap
    value: "3.15 to 4.77 um"
    dim: "Valid NRS1 0.55-3.15 um · NRS2 4.77-5.50 um"
  - label: sweep controls
    value: "17 known dwarfs in list"
    dim: "12 of 17 pass strict quality cut; 47,616 PRISM swept"
viewer_data:
  export_pill: "JWST NIRSpec PRISM · CAPERS COSMOS 8201 (T5 ± 1)"
  plot:
    title: "JWST NIRSpec PRISM spectrum of CAPERS COSMOS 8201"
    mode: spectrum
    x_label: "Observed wavelength (um)"
    y_label: "Flux density F_nu (nJy)"
    x_min: 0.75
    x_max: 5.30
    y_min: -120
    y_max: 1150
    y_ref: 0
    highlight_x:
      - 3.153
      - 4.766
    annotations:
      - x: 1.29
        y: 980
        text: "J peak (1.29 um)"
      - x: 1.60
        y: 1020
        text: "H peak (1.60 um)"
      - x: 2.10
        y: 660
        text: "K peak (2.10 um)"
      - x: 3.96
        y: 520
        text: "NRS1-NRS2 gap"
    series:
      - label: "NRS1 PRISM (0.75-3.15 um)"
        color: "#00838F"
        style: line
        points:
          - [0.75, -1.8]
          - [0.765, 6.3]
          - [0.781, -3.7]
          - [0.797, 7.2]
          - [0.815, 14.8]
          - [0.833, -2.4]
          - [0.852, 13.8]
          - [0.873, -1.0]
          - [0.894, 9.2]
          - [0.916, 45.1]
          - [0.94, 38.4]
          - [0.964, 54.7]
          - [0.99, 83.2]
          - [1.017, 124.0]
          - [1.046, 225.7]
          - [1.075, 292.0]
          - [1.106, 181.7]
          - [1.137, 83.6]
          - [1.17, 100.2]
          - [1.204, 243.9]
          - [1.239, 468.7]
          - [1.275, 651.2]
          - [1.311, 557.7]
          - [1.348, 93.3]
          - [1.386, 20.6]
          - [1.424, 13.4]
          - [1.462, 50.1]
          - [1.501, 109.4]
          - [1.54, 247.7]
          - [1.578, 472.8]
          - [1.617, 347.1]
          - [1.655, 196.0]
          - [1.694, 174.5]
          - [1.732, 174.4]
          - [1.77, 121.7]
          - [1.808, 51.2]
          - [1.845, 57.7]
          - [1.882, 56.4]
          - [1.919, 95.1]
          - [1.955, 68.6]
          - [1.991, 103.9]
          - [2.026, 176.5]
          - [2.062, 275.3]
          - [2.096, 326.7]
          - [2.131, 282.1]
          - [2.165, 239.7]
          - [2.199, 123.4]
          - [2.232, 64.1]
          - [2.265, 41.4]
          - [2.298, 29.0]
          - [2.33, 24.0]
          - [2.362, 36.9]
          - [2.393, 37.6]
          - [2.425, 49.8]
          - [2.456, 66.8]
          - [2.486, 51.9]
          - [2.517, 58.1]
          - [2.546, 42.4]
          - [2.576, 36.1]
          - [2.606, 40.1]
          - [2.635, 70.6]
          - [2.664, 42.1]
          - [2.692, 30.5]
          - [2.72, 43.0]
          - [2.748, 54.4]
          - [2.776, 37.1]
          - [2.804, 49.4]
          - [2.831, 48.8]
          - [2.858, 61.1]
          - [2.885, 72.1]
          - [2.911, 106.4]
          - [2.938, 99.0]
          - [2.964, 105.7]
          - [2.99, 141.8]
          - [3.015, 135.1]
          - [3.041, 134.7]
          - [3.066, 116.2]
          - [3.091, 69.3]
          - [3.116, 66.1]
          - [3.141, 44.0]
      - label: "NRS2 PRISM (4.77-5.30 um)"
        color: "#DB693B"
        style: line
        points:
          - [4.766, 128.6]
          - [4.774, 166.9]
          - [4.782, 111.2]
          - [4.79, 101.2]
          - [4.798, 188.8]
          - [4.806, 209.8]
          - [4.814, 195.9]
          - [4.822, 191.7]
          - [4.829, 187.4]
          - [4.837, 240.7]
          - [4.845, 115.3]
          - [4.853, 193.4]
          - [4.861, 244.7]
          - [4.869, 191.7]
          - [4.876, 258.9]
          - [4.884, 91.3]
          - [4.892, 201.6]
          - [4.9, 198.4]
          - [4.908, 263.2]
          - [4.915, 143.7]
          - [4.923, 152.7]
          - [4.931, 160.9]
          - [4.938, 258.1]
          - [4.946, 159.8]
          - [4.954, 196.6]
          - [4.961, 188.2]
          - [4.969, 196.3]
          - [4.977, 225.9]
          - [4.984, 233.2]
          - [4.992, 236.5]
          - [4.999, 218.8]
          - [5.007, 218.5]
          - [5.015, 176.5]
          - [5.022, 141.3]
          - [5.03, 224.4]
          - [5.037, 285.6]
          - [5.045, 325.5]
          - [5.052, 221.8]
          - [5.06, 230.2]
          - [5.067, 280.2]
          - [5.075, 191.3]
          - [5.082, 259.5]
          - [5.09, 225.5]
          - [5.097, 209.9]
          - [5.104, 222.8]
          - [5.112, 259.7]
          - [5.119, 199.5]
          - [5.127, 288.7]
          - [5.134, 256.3]
          - [5.141, 249.4]
          - [5.149, 165.7]
          - [5.156, 166.7]
          - [5.163, 15.7]
          - [5.171, 125.9]
          - [5.178, 307.8]
          - [5.185, 256.2]
          - [5.192, 295.7]
          - [5.2, 186.0]
          - [5.207, 132.0]
          - [5.214, 214.7]
          - [5.221, 60.0]
          - [5.229, 254.3]
          - [5.236, 312.4]
          - [5.243, 163.9]
          - [5.25, 226.9]
          - [5.257, 245.9]
          - [5.265, 197.2]
          - [5.272, 268.2]
          - [5.279, 202.8]
          - [5.286, 79.4]
          - [5.293, 185.8]
reproduce:
  command: python3 findings/code/jwst-capers-cosmos-8201-brown-dwarf/verify.py
  files:
    - path: findings/code/jwst-capers-cosmos-8201-brown-dwarf/verify.py
      label: Verify Burgasser+2006 Table 5 bins, disk/halo priors, benchmark heights, and MAST receipt
    - path: findings/code/jwst-capers-cosmos-8201-brown-dwarf/catalog.csv
      label: CAPERS COSMOS 8201 coordinates, spectral indices, fractional-pixel checks, and priors
    - path: findings/code/jwst-capers-cosmos-8201-brown-dwarf/benchmarks.csv
      label: 18 recovered published/Skydex benchmark spectra (17 unique dwarfs) plus 1 excluded provisional source
    - path: findings/code/jwst-capers-cosmos-8201-brown-dwarf/mast_receipt.csv
      label: Exact 24-exposure MAST JWST Nirspec non-restricted receipt (jw06368-o019)
  data_inputs: "Public DAWN JWST Archive (DJA) v4.6 NIRSpec PRISM spectrum capers-cos19-v4_prism-clear_6368_8201.spec.fits from JWST PID 06368 (CAPERS, jw06368-o019, 12 exposures, 24 detector records, all MAST isRestricted=False)."
credit:
  observed_by: "JWST CAPERS team (PID 06368, PI Mark Dickinson); COSMOS-Web/PRIMER NIRCam mosaic; reduced in DAWN JWST Archive v4.6 (G. Brammer / Cosmic Dawn Center)"
  measured_by: "Jacob West-Roberts (@jwestrob), with AI agents (Antigravity / Gemini, Claude, Codex)"
  found_by: "Flagged as an HST grism dwarf interloper by Ishikawa et al. (2022, ApJ, 936, 167) and annotated 'Star dwarf' in DJA v4.6; JWST PRISM mid-T characterization by Jacob West-Roberts"
data:
  survey: "JWST NIRSpec MSA (CAPERS, PID 06368)"
  release: "DAWN JWST Archive (DJA) v4.6; MAST JWST Nirspec public release 2025-05-22"
  usage_rules: "All 24 constituent detector exposures verified non-restricted in MAST JWST Nirspec on 2026-12-14."
known_check:
  date: "2026-12-14"
  sources:
    - "SIMBAD TAP cone search and bibliography (5 arcsec)"
    - "NED cone search (3 arcsec)"
    - "Local Skydex archive snapshot (972 primary findings plus supporting tables, 60 arcsec)"
    - "Shared 55-paper 2024-2026 arXiv JWST e-print scan plus Ishikawa et al. (2022)"
    - "MAST JWST Nirspec exact 24-exposure rights query (jw06368-o019)"
  result: "SIMBAD lists photometric entries [SWM2014] COSMOS 25286 and [NHM2017] 21468, and NED lists S-CANDELS J100032.90+022624.4. Ishikawa et al. (2022, ApJ, 936, 167) flagged COS 25286 as a dwarf star contaminant in low-S/N HST WFC3/G141 grism data with an approximate T8 template fit while noting low S/N prevented accurate characterization. DJA v4.6 carries the curator comment 'Star dwarf'. No primary Skydex finding overlaps within 60 arcsec (an archival alert sits 1.50 arcsec away in a supporting table, unrelated to this brown dwarf), and no prior JWST PRISM spectrum appeared in searched arXiv papers."
reported_to: "not yet"
---

## Evidence

CAPERS NIRSpec PRISM spectroscopy of CAPERS COSMOS 8201 shows deep water and methane absorption bands from 1.1 to 2.3 µm. The spectrum combines 12 exposures from observation `jw06368-o019` totaling 11,379 s across 24 detector records. Continuum flux peaks appear between absorption bands at 1.29, 1.60, and 2.10 µm. A gap between the two detectors removes 3.15 to 4.77 µm, while NRS2 recovers continuum to 5.50 µm.

Five near-infrared water and methane indices from Burgasser et al. (2006) Table 5 span T4 through T7 with a median of T5. These indices share one spectrum and common J and H denominators, making them correlated measurements. Three indices with published T8 upper bounds lie 9.9 to 24.5 measurement errors above the T8 ceiling. Direct comparison against published PRISM dwarfs matches T6 to T6.5 standards (`chi2_red = 7.2` to `25.6`). By contrast, T8 and T8.5 benchmarks give poor fits (`chi2_red = 74` to `140`).

The source is unresolved along the slit (FWHM 0.308 arcsec) and in NIRCam imaging, as expected for a star or brown dwarf. Our PRISM search scanned 47,616 PRISM spectra inside the 99,478-spectrum DJA v4.6 archive. The loose candidate list included 17 unique published or Skydex T and Y brown dwarfs across 18 files (`benchmarks.csv`). Twelve of those 17 pass our strict quality cuts. CAPERS COSMOS 8201 reached a molecular band score of 128.6 and favored brown dwarf templates over galaxy and M-star models (`catalog.csv`). Its reduced chi-square of 1.75 indicates template residuals at this signal level.

## Measured

| Quantity | Value | Detail |
|---|---|---|
| Coordinates (ICRS) | 150.137118, +2.440075 deg | Galactic latitude b = +42.27 deg |
| Integration | 11,379.3 s | 12 exposures (948.3 s each), 24 detector records, `jw06368-o019` |
| Valid wavelength range | 0.549-3.153 µm; 4.766-5.495 µm | Detector gap covers 3.165-4.758 µm |
| Raw continuum peaks | 1.293, 1.598, 2.096 µm | J, H, and K flux peaks between absorption bands |
| 2D slit profile FWHM | 0.308 arcsec | Compact point source in NIRCam imaging |
| H2O-J (F_lambda) | 0.185 ± 0.012 | Burgasser+2006 Table 5 bin T5 (9.9σ above T8 ceiling 0.07) |
| CH4-J (F_lambda) | 0.483 ± 0.011 | Table 5 bin T4 (24.5σ above T8 ceiling 0.21; fractional pixel 0.559) |
| H2O-H (F_lambda) | 0.230 ± 0.011 | Table 5 bin T7 (2.7σ above T8 ceiling 0.20; fractional pixel 0.280) |
| CH4-H (F_lambda) | 0.385 ± 0.010 | Table 5 bin T5 (24.2σ above T8 ceiling 0.15) |
| CH4-K (F_lambda) | 0.157 ± 0.012 | Table 5 bin T6 (no Table 5 T8 bound) |
| Prior HST/Spitzer IDs | COS 25286, [SWM2014] COSMOS 25286 | Ishikawa+2022 rough T8 fit; Spitzer CH2/CH1 = 0.93 ± 0.55 |

## Inferred

CAPERS COSMOS 8201 is a mid-T brown dwarf of spectral type T5 ± 1. That type sits two to three subtypes earlier than the approximate T8 HST grism fit of Ishikawa et al. (2022). Two resolution effects prevent a tighter half-subtype assignment. First, PRISM resolution near 1.1 to 1.6 µm is lower than SpeX, which pulls H2O-H toward later bins. Second, each J band index uses one native pixel, so fractional pixel overlap shifts CH4-J to 0.559 and H2O-H to 0.280.

Atmospheric surface-flux scaling with a standard substellar radius places the dwarf near 770 pc, giving Galactic height Z = +540 pc. That distance carries at least a factor of 1.4 systematic uncertainty from equal-mass binarity, luminosity scatter, and slit losses. Standard Jurić et al. (2008) density priors at Z = +540 pc give 70% thin disk, 28% thick disk, and 2.1% halo. A spatial density prior describes population odds alone, whereas kinematic membership requires proper motion.

## Confidence

A mid-T substellar classification earlier than T8 is secure. The PRISM spectrum resolves deep water and methane absorption across J, H, and K and disagrees strongly with T8 and T8.5 PRISM standards. This entry is filed as a refinement (`status: candidate`) because Ishikawa et al. (2022) and DJA already flagged a dwarf star. PRISM sampling and the missing 3.15 to 4.77 µm band leave a ±1 subtype uncertainty.

## Left out

- **17 published or Skydex brown dwarfs (18 files):** Recovered in the loose list and stored as controls in `benchmarks.csv`. Notable controls include UNCOVER-BD-1, UNCOVER-BD-2, GLASS-JWST-BD1 / UNCOVER-BD-3, `cosmos2025-665004`, and JADES-GS-BD-5. Twelve of the 17 pass the strict quality cuts.
- **NEXUS NEP 2903** (268.436506, +65.126050): Excluded as provisional because it has only two detector records and a 0.40 arcsec trace. A bright star sits near 1 arcsec in NIRCam, and its L/T type is ambiguous.

## Open questions

- **Proper motion from CANDELS WFC3 and JWST NIRCam:** Archival CANDELS WFC3 imaging paired with JWST NIRCam provides a ~12-year baseline. Measuring proper motion and combining it with a refined distance will separate thin-disk from thick-disk or halo kinematics.
- **Matched-resolution grid fit with 3 to 5 µm photometry:** Jointly fitting PRISM and NIRCam F356W/F444W photometry against PRISM-convolved Sonora models will bridge the detector gap. That fit will tighten temperature, surface gravity, and metallicity constraints.

## Reproduce

Run `python3 findings/code/jwst-capers-cosmos-8201-brown-dwarf/verify.py` using only the Python standard library. The script verifies the Burgasser et al. (2006) Table 5 bins, adopted T5 type, and Jurić et al. (2008) priors. It also checks signed Galactic heights across `benchmarks.csv` and validates the 24-exposure receipt in `mast_receipt.csv`.
