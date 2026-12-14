---
id: euclid-dr1-four-strong-lens-candidates
name: Four strong lens candidates in Euclid DR1
batch_count: 4
short_description: Candidate lensed arcs around four red ellipticals in Euclid Deep Fields; the best shows a possible counter-image
claim: Galaxy-subtracted Euclid DR1 images show blue arc-shaped features around four red ellipticals in the Euclid Deep Fields. Three are absent from every lens catalog we checked, and the fourth resolves a prior ground-based neural-network candidate from space.
claim_type: candidate detection
status: candidate
kind: strong-lens-candidate
moving: false

discoverer: "Jacob West-Roberts (@jwestrob)"
credit:
  discovered_by: "Jacob West-Roberts (@jwestrob)"
  measured_by: "Jacob West-Roberts (@jwestrob), with AI agents (Antigravity / Gemini, Claude, Codex)"
discovered_date: "2026-12-13"
data_source: "ESA Euclid DR1 (VIS, NIR-Y, NIR-J, NIR-H mosaics, MER, and PHZ catalogs; DOI 10.57780/esa-d079c51), Legacy Survey DR10, and AllWISE"
data_credit: "Data from ESA Euclid/Euclid Consortium/NASA/DR1-2026"
reported_to: "not yet"

coords:
  ra_deg: 64.20281
  dec_deg: -45.65682

images:
  cutout: findings/assets/euclid-dr1-four-strong-lens-candidates/cutout.webp
  cutout_label: "EUCL J041648.67-453924.5 · Euclid DR1 H/Y/VIS · 1.33\" blue arc (photo-z 0.66)"
  fov_arcsec: 8.0
  scale_label: "2 arcsec"
  figure: findings/assets/euclid-dr1-four-strong-lens-candidates/figure.webp
  figure_caption: "Euclid DR1 VIS, H/Y/VIS color, and blue-excess residual stamps for four strong lens candidates plus the DESI J0957+0145 control, North up and East left. Right panels show the 59-target calibration set and arc radius against blue color contrast."

viewer: data-plot

summary_rows:
  - label: Lead candidate
    value: "EUCL J041648.67-453924.5 (Tier 1)"
    note: "1.33\" blue arc (SNR 88.3) plus opposite blue knot; prior DES CNN Table-5 flag"
  - label: Compact inner crescent
    value: "EUCL J035219.52-502450.6 (Tier 2)"
    note: "0.84\" blue residual crescent (SNR 16.5), visible only after host subtraction"
  - label: Two single-arc candidates
    value: "EUCL J0336-2931 and EUCL J0402-4947 (Tier 2)"
    note: "1.52\" and 1.17\" blue arcs (SNR 58.3 and 42.3) around red ellipticals"
  - label: Detector calibration set
    value: "18/19 recalled; 0/40 false positives"
    note: "In-sample ROC AUC 0.97 on brighter ECLIPSE rings; upper false-positive bound 7.2%"
  - label: Space archive coverage
    value: "Zero HST or JWST frames within 3 arcmin"
    note: "Verified live in MAST CAOM on 2026-12-14 across all four fields"

reproduce:
  command: python3 findings/code/euclid-dr1-four-strong-lens-candidates/verify.py
  files:
    - path: findings/code/euclid-dr1-four-strong-lens-candidates/verify.py
      label: Verify candidate table cuts, AllWISE color arithmetic, and 59-target calibration ROC AUC
    - path: findings/code/euclid-dr1-four-strong-lens-candidates/catalog.csv
      label: Four Euclid DR1 strong lens candidates with coordinates, photometry, and catalog provenance
    - path: findings/code/euclid-dr1-four-strong-lens-candidates/assay_controls.csv
      label: 59-target calibration set (19 ECLIPSE rings and 40 negative controls)
  data_inputs: "Public ESA Euclid DR1 VIS and NISP mosaics (tiles 101280098, 101275826, 101500110, 101276715), Euclid MER and photometric-redshift catalogs, Legacy Survey DR10, and AllWISE."

known_check:
  checked_on: "2026-12-14"
  sources:
    - "ECLIPSE DR1 Euclid strong lens catalog (10 arcsec)"
    - "Euclid Q1 published strong lens catalog (10 arcsec)"
    - "VizieR ground-based DES and Legacy Surveys strong lens catalogs (Jacobs+2019, Rojas+2022, Huang+2020/2021, Stein+2022, Storfer+2024; 10 arcsec)"
    - "SIMBAD, SkyVet, and Skydex findings archive (10 arcsec)"
    - "MAST HST and JWST imaging archive (3 arcmin footprint check)"
  result: "Three candidates (EUCL J0352-5024, EUCL J0336-2931, EUCL J0402-4947) are absent from every catalog checked. EUCL J041648.67-453924.5 matches DES Y3A1 403385829 in Jacobs et al. (2019) Table 5, an ungraded ground-based neural-network list; it did not enter their visually graded Table 1. None of the four has HST or JWST imaging within 3 arcminutes."

viewer_data:
  plot:
    title: "Arc radius vs. blue color contrast"
    x_label: "Arc radius (arcsec)"
    y_label: "Arc-minus-host blue contrast (mag)"
    mode: scatter
    export:
      pill: "Four Euclid DR1 strong lens candidates"
      caption: "Measured arc radius and blue color contrast for four Euclid DR1 candidates, 18 recalled ECLIPSE calibration rings, and the DESI J0957+0145 control."
    annotations:
      - x: 1.33
        y: 0.78
        text: "J0416 (1.33\", Tier 1)"
      - x: 0.84
        y: 0.81
        text: "J0352 (0.84\")"
      - x: 1.52
        y: 0.97
        text: "J0336 (1.52\")"
      - x: 1.17
        y: 1.87
        text: "J0402 (1.17\")"
    series:
      - name: "Four Euclid candidates"
        color: "#0072B2"
        points:
          - [1.33, 0.78]
          - [0.84, 0.81]
          - [1.52, 0.97]
          - [1.17, 1.87]
      - name: "DESI J0957+0145 (control)"
        color: "#D55E00"
        points:
          - [1.51, 1.35]
      - name: "ECLIPSE calibration rings (n=18)"
        color: "#6b7280"
        points:
          - [0.85, 3.22]
          - [0.86, 5.07]
          - [1.10, 3.51]
          - [1.08, 1.53]
          - [1.47, 1.30]
          - [1.39, 2.09]
          - [0.94, 2.78]
          - [1.01, 0.27]
          - [0.58, 1.86]
          - [0.60, 1.19]
          - [0.63, 2.43]
          - [1.22, 1.24]
          - [0.79, 1.01]
          - [0.80, 1.66]
          - [1.27, 0.34]
          - [1.18, 1.46]
          - [1.45, -0.05]
          - [0.50, 2.61]
---

## Evidence

Galaxy-subtracted Euclid DR1 images reveal blue tangential arcs around four red elliptical galaxies in the Euclid Deep Fields. We screened 4,603 valid four-band cutouts from an input list of 4,808 targets combining red Euclid Wide and Deep ellipticals with a DESI strong-lens candidate list. Each surviving host is independently detected across all four bands of ground-based Legacy Survey DR10 imaging, and none has archival HST or JWST frames within 3 arcminutes.

We calibrated the elliptical-subtraction detector on 59 Euclid DR1 controls before visual shortlisting. The calibration set includes 19 ECLIPSE DR1 Grade-A rings selected inside a 0.45 to 1.35 arcsecond catalog window (measured radii span 0.50 to 1.47 arcseconds in the plot). Forty negative controls cover spirals, edge-on disks, smooth ellipticals, and bright stars. The detector recalled 18 of 19 rings (94.7%, one-sided 95% lower bound 77.4%) with 0 of 40 false positives (one-sided 95% upper bound 7.2%) and an in-sample ROC AUC of 0.97. These metrics measure rejection of obvious non-lenses on brighter calibration rings; purity on faint Deep Field arcs requires direct visual vetting and follow-up.

As a pipeline sanity check, the scan also recovered the published candidate DESI J0957+0145 from the DESI input list. Euclid VIS resolves a near-complete ring at 1.51 arcseconds around this spectroscopic galaxy (redshift 0.57), with blue excess SNR 68.7 and color contrast +1.35 mag. We hold DESI J0957+0145 strictly as a control and exclude it from the four candidates below.

We rank the four candidates into two conservative internal tiers based on geometry and signal strength. Tier 1 denotes a strong arc with a possible opposite counter-image; Tier 2 denotes a single arc or inner residual feature needing high-resolution modeling and spectroscopy.

- **EUCL J041648.67-453924.5** (Tier 1 lead) is a red elliptical in Euclid Deep Field South at photometric redshift 0.66. Galaxy subtraction exposes a 1.33 arcsecond blue tangential arc (blue excess SNR 88.3) plus a second blue knot on the opposite side of the core. This source carries the lowest blue color contrast (+0.78 mag) and tangential alignment (0.63) of the four, so its Tier 1 rank rests on its high signal strength and opposite knot. Ground-based DES imaging previously flagged this galaxy in Jacobs et al. (2019) Table 5 (DES Y3A1 403385829) as an ungraded neural-network candidate; Euclid VIS resolves the arc and opposite knot from space.
- **EUCL J035219.52-502450.6** (Tier 2) is a red elliptical in Euclid Deep Field South at photometric redshift 0.33. After elliptical subtraction, the residual shows a blue tangential crescent at radius 0.84 arcseconds (blue excess SNR 16.5, contrast +0.81 mag) that is hidden beneath the host light in the raw frame. Because the blue-excess map subtracts unsmoothed VIS and broader NISP-H residuals without PSF matching, the apparent color contrast is susceptible to PSF-mismatch artifacts. Two model-free checks detect an asymmetric blue feature inside 1.1 arcseconds (180-degree rotational asymmetry SNR 92.8; peak color residual SNR 40.1), using a single-pixel sky-noise scale distinct from the smoothed arc SNR.
- **EUCL J033605.47-293144.2** (Tier 2) is a red elliptical in Euclid Deep Field Fornax at photometric redshift 0.34. Subtraction reveals a crisp blue tangential arc at 1.52 arcseconds (blue excess SNR 58.3, contrast +0.97 mag) with no opposite counter-image.
- **EUCL J040248.79-494731.4** (Tier 2) is a red elliptical in Euclid Deep Field South at photometric redshift 0.43. Subtraction isolates a blue tangential arc at 1.17 arcseconds (blue excess SNR 42.3) with the strongest blue contrast in the batch (+1.87 mag) and no opposite knot.

## Measured

| Candidate | Tier | RA, Dec (deg) | Euclid Field | Photo-z | Arc radius (") | Blue contrast (mag) | Blue SNR | Tang. ratio | Align | Core VIS - H | AllWISE W1 - W2 | Prior lens catalog |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| EUCL J041648.67-453924.5 | Tier 1 | 64.20281, -45.65682 | EDF-S | 0.66 | 1.33 | +0.78 | 88.3 | 3.18 | 0.63 | +1.55 | +0.05 | Jacobs+2019 Table 5 (CNN) |
| EUCL J035219.52-502450.6 | Tier 2 | 58.08133, -50.41406 | EDF-S | 0.33 | 0.84 | +0.81 | 16.5 | 8.17 | 0.86 | +1.18 | +0.24 | None checked |
| EUCL J033605.47-293144.2 | Tier 2 | 54.02281, -29.52895 | EDF-F | 0.34 | 1.52 | +0.97 | 58.3 | 2.60 | — | +1.22 | +0.24 | None checked |
| EUCL J040248.79-494731.4 | Tier 2 | 60.70331, -49.79206 | EDF-S | 0.43 | 1.17 | +1.87 | 42.3 | 3.53 | 0.89 | +1.29 | +0.27 | None checked |

All four hosts show AllWISE W1 - W2 colors below the standard AGN threshold (+0.05 to +0.27 mag), with W3 undetected or marginal (SNR -0.2 to 2.1). Legacy Survey DR10 detects all four host galaxies across g, r, i, and z, though ground-based seeing blurs arcs at 0.84 to 1.52 arcseconds. Photometric redshifts carry typical Euclid broad-band uncertainties and may include minor bias from the blue arc light; full 19-digit Euclid MER IDs, AllWISE W1/W2/W3 magnitudes, and DR10 host significances are listed in `catalog.csv`.

## Inferred

Each candidate is consistent with a galaxy-scale strong gravitational lens. At the Euclid photometric redshifts of 0.33 to 0.66 under a flat Planck18 cosmology, angular radii of 0.84 to 1.52 arcseconds correspond to physical Einstein radii of 4 to 10 kpc. Confirming any enclosed lensing mass requires spectroscopic redshifts for both the host galaxy and the background arc.

These images cannot exclude non-lensing alternatives. For EUCL J041648.67-453924.5, an unlensed star-forming spiral arm or dwarf companion could mimic the arc and opposite knot. For EUCL J035219.52-502450.6, a subtraction or PSF-mismatch artifact is the primary alternative, because the crescent is invisible before host subtraction; an inner blue ring is a second option. For EUCL J033605.47-293144.2 and EUCL J040248.79-494731.4, an edge-on background galaxy, tidal feature, or projected companion can reproduce a single curved arc.

## Confidence

All four objects are photometric and morphological candidates assigned after an internal automated referee review. Only EUCL J041648.67-453924.5 merits Tier 1 priority because it pairs high signal strength with a second opposite knot. The other three remain Tier 2 because they lack an opposite knot or appear only after host subtraction. Archive checks cover ECLIPSE DR1, Euclid Q1, SIMBAD, Skydex, MAST HST/JWST, and six major VizieR ground-based lens catalogs through 2026-12-14.

## Left out

Four additional shortlisted objects from the same scan are excluded from this four-object batch:

- **DESI J0957+0145** (`149.4201, +1.7549`): Prior published DESI candidate retained strictly as a pipeline control.
- **EUCL J040808.56-480028.4** (`62.03568, -48.00789`): Radial linear dust lane and bright spike rather than a tangential arc.
- **EUCL J0326-4950** (`51.72791, -49.84049`): Failed the lens quality cutoff (score Q = 1.42 versus 15 to 20 for kept Tier 2 arcs) due to weak tangential coherence.
- **EUCL J0408-4753** (`62.14893, -47.89355`): Faint diffuse feature with low tangential alignment and weak quality score.

## Open questions

- **Spectroscopic redshifts:** Slit or integral-field spectroscopy (VLT MUSE or X-shooter) will measure redshifts for each host and arc. A higher arc redshift is necessary for lensing, and matching spectra across both knots in EUCL J041648.67-453924.5 would confirm multiple imaging.
- **PSF-matched forward lens modeling:** Joint Sérsic host and lensed-source modeling in VIS, Y, J, and H will test whether the 0.84 arcsecond feature in EUCL J035219.52-502450.6 survives full PSF matching.

## Reproduce

Run `python3 findings/code/euclid-dr1-four-strong-lens-candidates/verify.py` (Python standard library only). The script checks all four candidate rows in `catalog.csv` against our radius, color, alignment, AllWISE, DR10 host, and MAST criteria. It also recomputes the 59-target calibration recall, exact one-sided 95% bounds, and ROC AUC from `assay_controls.csv`. In the upstream pixel pipeline, VIS and NISP-H cutouts were scaled to microjanskys using per-tile FITS zero points to account for the 5.3 to 5.6 mag VIS-to-NISP offset.
