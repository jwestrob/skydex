---
id: euclid-dr1-four-ring-and-shell-galaxies
name: Four Euclid DR1 ring and shell galaxy candidates
batch_count: 4
short_description: Four ring and shell galaxy candidates in Euclid DR1, led by a galaxy crossed at 77 degrees by a second band
claim: Euclid DR1 VIS imaging resolves crossing-band, isolated-ring, collisional-ring, and outer-shell structures in four galaxies absent from specialized polar-ring, ring, and peculiar-galaxy catalogs. All four have zero archival HST or JWST frames within 3 arcminutes, and ground-based Galaxy Zoo DESI classified none of these features.
claim_type: new identification
status: candidate
kind: ring-galaxy-candidate
moving: false

discoverer: "Jacob West-Roberts (@jwestrob)"
credit:
  discovered_by: "Jacob West-Roberts (@jwestrob)"
  measured_by: "Jacob West-Roberts (@jwestrob), with AI agents (Antigravity / Gemini, Claude, Codex)"
discovered_date: "2026-12-13"
data_source: "ESA Euclid DR1 (VIS, NIR-Y, NIR-J, NIR-H mosaics, PHZ, and NISP SPE; DOI 10.57780/esa-d079c51), Legacy Surveys DR9/DR10, AllWISE, and Galaxy Zoo DESI"
data_credit: "Data from ESA Euclid/Euclid Consortium/NASA/DR1-2026"
reported_to: "not yet"

coords:
  ra_deg: 50.47930
  dec_deg: -45.70472

images:
  cutout: findings/assets/euclid-dr1-four-ring-and-shell-galaxies/cutout.webp
  cutout_label: "LEDA 523793 · Euclid DR1 H/Y/VIS · 77-deg crossing band (photo-z 0.17–0.21)"
  fov_arcsec: 21.0
  scale_label: "5 arcsec"
  figure: findings/assets/euclid-dr1-four-ring-and-shell-galaxies/figure.webp
  figure_caption: "Euclid DR1 VIS, H/Y/VIS color, and host-subtracted VIS stamps for four ring and shell galaxy candidates, North up and East left. Right panels show LEDA 523793 inner-host and outer-band position-angle profiles and the LEDA 741151 radial VIS dip and ring profile."

viewer: data-plot

summary_rows:
  - label: Crossing-band candidate
    value: "LEDA 523793 (Tier 2)"
    note: "16\" band crossing inner host at 76.6 deg projected (binned peaks 85 vs 165 deg)"
  - label: Isolated ring candidate
    value: "LEDA 741151 (Tier 2)"
    note: "No bar detected (a2 = 0.103 < 0.20); 20% VIS dip at 2.7\" to ring at 3.5\""
  - label: Ring with rim companion
    value: "EUCL J053912.06-432626.9 (Tier 2)"
    note: "Complete outer ring (VIS - H = +1.18) with extended companion (FWHM 0.33\") at 4.5\""
  - label: Outer blue shell candidate
    value: "EUCL J130041.66+755317.3 (Tier 2)"
    note: "Catalog entry (common class); residual shell 0.8 to 1.0 mag bluer than core"
  - label: Ground vs. space morphology
    value: "Absent from PRC, SPRC, Arp-Madore, Buta, Madore"
    note: "Galaxy Zoo DESI scored LEDA 741151 88% undisturbed and EUCL J1300 85% smooth"
  - label: Space archive coverage
    value: "Zero HST or JWST frames within 3 arcmin"
    note: "Verified live in MAST CAOM on 2026-12-14; all four capped at Tier 2"

reproduce:
  command: python3 findings/code/euclid-dr1-four-ring-and-shell-galaxies/verify.py
  files:
    - path: findings/code/euclid-dr1-four-ring-and-shell-galaxies/verify.py
      label: Verify catalog photometry, LEDA 523793 peak angles (85 vs 165 deg), LEDA 741151 radial dip/peak, and shell color
    - path: findings/code/euclid-dr1-four-ring-and-shell-galaxies/catalog.csv
      label: Four ring and shell galaxy candidates with coordinates, photometry, Legacy SNR, and Galaxy Zoo DESI IDs
    - path: findings/code/euclid-dr1-four-ring-and-shell-galaxies/profiles.csv
      label: Binned Euclid azimuthal profile (LEDA 523793) and radial VIS profile (LEDA 741151)
  data_inputs: "Public ESA Euclid DR1 VIS and NISP mosaics (tiles 102023747, 102044042, 102026353, 102164720), Euclid PHZ and SPE catalogs, Legacy Surveys DR9/DR10, AllWISE, and Galaxy Zoo DESI."

known_check:
  checked_on: "2026-12-14"
  sources:
    - "Polar-ring and peculiar-galaxy catalogs in VizieR (PRC Whitmore+1990, SPRC Moiseev+2011, Arp-Madore VII/170, Buta+1995, Madore+2009; 30 arcsec)"
    - "Galaxy Zoo DESI morphology catalog (Walmsley+2023 J/MNRAS/526/4768; 15 arcsec)"
    - "SIMBAD, SkyVet, ECLIPSE DR1, Euclid Q1, and Skydex (10 arcsec)"
    - "MAST HST and JWST imaging archive (3 arcmin footprint check)"
  result: "None of the four appears in PRC, SPRC, Arp-Madore, Buta+1995, Madore+2009, ECLIPSE DR1, Euclid Q1, or Skydex, and none has HST or JWST imaging within 3 arcminutes. SIMBAD lists LEDA 523793 and LEDA 741151 as generic galaxies. All four appear in ground-based Galaxy Zoo DESI without polar-ring, isolated-ring, or shell flags (scoring EUCL J1300 85% smooth and 85% undisturbed, and LEDA 741151 88% undisturbed)."

viewer_data:
  plot:
    title: "LEDA 523793: inner host and outer band position angles"
    x_label: "Position angle East of North (deg)"
    y_label: "Normalized surface brightness"
    mode: timeseries
    export:
      pill: "Four Euclid DR1 ring and shell candidates"
      caption: "Azimuthal profiles of LEDA 523793 in Euclid DR1 showing the inner NIR-H host peaking at 85 deg and the outer VIS crossing band peaking at 165 deg (80 deg projected offset)."
    annotations:
      - x: 85
        y: 1.00
        text: "Inner NIR-H host (85 deg)"
      - x: 165
        y: 1.00
        text: "Outer crossing VIS (165 deg)"
    series:
      - name: "Inner host NIR-H (1.2-2.6\")"
        color: "#D55E00"
        points:
          - [5, 0.4919]
          - [15, 0.4090]
          - [25, 0.3886]
          - [35, 0.4009]
          - [45, 0.4744]
          - [55, 0.5877]
          - [65, 0.7478]
          - [75, 0.9036]
          - [85, 1.0000]
          - [95, 0.9672]
          - [105, 0.7521]
          - [115, 0.6015]
          - [125, 0.5427]
          - [135, 0.5789]
          - [145, 0.6426]
          - [155, 0.6844]
          - [165, 0.6251]
          - [175, 0.5671]
      - name: "Outer crossing VIS (3.5-8.0\")"
        color: "#0072B2"
        points:
          - [5, 0.5579]
          - [15, 0.3547]
          - [25, 0.2909]
          - [35, 0.2528]
          - [45, 0.2225]
          - [55, 0.2116]
          - [65, 0.2421]
          - [75, 0.2869]
          - [85, 0.2832]
          - [95, 0.2584]
          - [105, 0.2063]
          - [115, 0.2115]
          - [125, 0.2683]
          - [135, 0.3765]
          - [145, 0.6010]
          - [155, 0.9163]
          - [165, 1.0000]
          - [175, 0.7850]
---

## Evidence

Four Euclid DR1 galaxies show distinct ring, crossing-band, and shell structures resolved cleanly in 0.16-arcsecond VIS imaging. We requested 3,289 featured-galaxy cutouts, analyzed 3,127 valid frames, and removed 232 barred hosts (inner m=2 quadrupole amplitude >= 0.20 across three consecutive ellipses) during screening. All four candidates are capped at Tier 2 (morphological candidates without kinematic confirmation) because this morphological scan had no calibrated false-positive benchmark and image signal strength measures detectability, not physical class.

None of the four galaxies appears in specialized polar-ring, ring, or peculiar-galaxy catalogs (PRC, SPRC, Arp-Madore, Buta+1995, Madore+2009), and none has HST or JWST imaging within 3 arcminutes. Ground-based Legacy Surveys imaging detects all four hosts (DECam DR10 in the south; BASS/MzLS DR9 at declination +75.9 degrees for EUCL J1300+7553). Ground-based Galaxy Zoo DESI lists all four without identifying these structures.

- **LEDA 523793** (polar-ring or crossing-band candidate) has a red elongated inner host (axis ratio 0.69, photometric redshift 0.17 to 0.21) crossed by a 16-arcsecond outer luminous band and central dust lane. The outer residual quadrupole axis crosses the inner host axis at 76.6 degrees in projection. In 10-degree binned azimuthal profiles, the inner NIR-H host (1.2 to 2.6 arcseconds) peaks at 85 degrees while the outer VIS band (3.5 to 8.0 arcseconds) peaks at 165 degrees, an 80-degree projected offset. AllWISE detects W3 at 15.3 sigma (W2 - W3 = +2.89 mag, typical of star-forming galaxies), though the 6-arcsecond WISE beam blends host and band.
- **LEDA 741151** (isolated-ring candidate) shows a round red core (axis ratio 0.89, photometric redshift 0.17; SPE QSO template z = 0.106, range 0.104 to 0.108). No bar is detected (inner quadrupole amplitude 0.103, below the 0.20 bar threshold). Euclid VIS resolves a visually continuous outer ring (30 of 36 azimuthal sectors above the detector contrast threshold). In the 0.2-arcsecond binned VIS profile (`profiles.csv`), median surface brightness dips to 23.14 +/- 0.01 mag/arcsec^2 (0.0202 uJy/px) at 2.7 to 2.9 arcseconds and rises 20% to 22.94 +/- 0.01 mag/arcsec^2 (0.0242 uJy/px) at 3.5 arcseconds. The smoothed detector places the dip at 2.9 and the ring crest at 3.7 arcseconds. Legacy Survey DR10 shows extended light at the ring radius, while the narrow 0.8-arcsecond dip-to-crest structure rests on Euclid VIS.
- **EUCL J053912.06-432626.9** (collisional-ring candidate) pairs a round core (axis ratio 0.93, photometric redshift 0.21) with a complete outer ring (VIS - H = +1.18 versus +1.33 in the core). A bright compact companion sits on the ring rim at radius 4.48 arcseconds. That companion has a VIS FWHM of 0.33 arcseconds (twice the 0.16-arcsecond VIS PSF) and no Gaia DR3 point-source match, indicating an extended galaxy rather than a foreground star. Euclid SPE templates give conflicting values on the host (QSO template z = 0.085; galaxy template z = 1.475), and no spectrum covers the rim companion.
- **EUCL J130041.66+755317.3** (outer-shell candidate) is a smooth red elliptical (axis ratio 0.71, photometric redshift 0.29) with a narrow concentric outer arc spanning radii of 5 to 7 arcseconds. Ground-based Galaxy Zoo DESI scored this galaxy as 85% smooth and 85% undisturbed. On host-subtracted residual pixels in the shell, VIS - H spans +0.55 to +0.71 mag across the top 5% to 25% brightest pixels (0.80 to 0.97 mag bluer than the +1.52 mag core). The pipeline residual shell estimate is +0.47 versus +1.50 mag (-1.03 mag). An unweighted full annulus gives a weaker -0.21 mag shift because sky and diffuse host halo dilute the narrow arc, and mismatched VIS versus H PSFs add systematic color uncertainty. Because shell ellipticals are a common class, we present EUCL J130041.66+755317.3 strictly as a Euclid-resolved catalog entry with no novelty claim for the class.

## Measured

| Candidate | Morphology class | RA, Dec (deg) | Core axis ratio | Redshift estimates | W1 - W2 / W2 - W3 (W3 SNR) | Legacy host SNR (g/r/i/z) | GZ DESI smooth frac |
|---|---|---|---:|---|---|---|---:|
| LEDA 523793 | Crossing-band / polar-ring cand. | 50.47930, -45.70472 | 0.69 | 0.17–0.21 (photo) | +0.20 / +2.89 (15.3s) | 39.5 / 50.1 / 58.0 / 56.8 | 0.40 |
| LEDA 741151 | Isolated ring cand. (no bar) | 65.31801, -28.48377 | 0.89 | 0.17 (photo); 0.106 (SPE QSO) | +0.14 / +1.86 (2.9s) | 83.4 / 170.1 / 199.5 / 206.6 | 0.49 |
| EUCL J053912.06-432626.9 | Ring cand. + rim companion | 84.80025, -43.44080 | 0.93 | 0.21 (photo); 0.085 / 1.475 (SPE) | +0.12 / +1.22 (2.6s) | 39.3 / 55.2 / 55.7 / 64.9 | 0.56 |
| EUCL J130041.66+755317.3 | Elliptical + blue shell cand. | 195.17358, +75.88813 | 0.71 | 0.29 (photo) | +0.28 / +1.20 (1.0s) | 26.9 / 52.6 / — / 86.9 (DR9) | 0.85 |

All four galaxies show AllWISE W1 - W2 colors (+0.12 to +0.28 mag) below the luminous AGN threshold. Exact 19-digit Euclid MER IDs, Galaxy Zoo DESI IDs, full AllWISE photometry, and numerical shell-color columns are stored in `catalog.csv`.

## Inferred

Each morphology admits multiple formation or projection explanations that imaging cannot separate. For LEDA 523793, the 16-arcsecond crossing band spans roughly 50 kpc at photometric redshift 0.19. That large projected extent fits a massive polar-ring accretion event, a merger-warped edge-on S0 disk, or a chance superposition of two galaxies. A projected angle of 77 degrees also does not uniquely fix the three-dimensional angle between the two planes.

For LEDA 741151, a 3.5 to 3.7 arcsecond ring radius corresponds to roughly 7 kpc at z = 0.11 (or 11 kpc at photometric z = 0.17). That geometry fits a Hoag-type detached ring, a face-on unbarred resonant outer ring, or a dissolved-bar remnant. Its low W1 - W2 color (+0.14 mag) argues against a bright obscured AGN core despite the automated SPE QSO template fit.

For EUCL J053912.06-432626.9, a shared redshift and plausible velocity offset between core and rim companion would support a head-on collisional ring encounter. Differing redshifts would instead indicate a chance projection beside an ordinary ringed disk. For EUCL J130041.66+755317.3, a narrow blue shell favors a minor wet merger, a blue outer disk, Galactic cirrus, or an instrumental ghost. A group-scale gravitational arc at 5 to 7 arcseconds is also possible if a foreground group is present.

## Confidence

All four galaxies are Tier 2 morphological candidates assigned after an internal automated referee pass and live archive cross-matching. None has spectroscopic kinematics or single-exposure dither verification yet, so all four remain candidates pending spectroscopy and exposure-level ghost checks. Archive checks cover PRC, SPRC, Arp-Madore, Buta+1995, Madore+2009, Galaxy Zoo DESI, SIMBAD, ECLIPSE DR1, Euclid Q1, Skydex, and MAST HST/JWST through 2026-12-14.

## Left out

Four additional shortlisted objects from our Euclid DR1 morphological and elliptical scans are excluded from this four-galaxy batch:

- **EUCL J040808.56-480028.4** (`62.03568, -48.00789`): Elliptical galaxy with a central dust lane and narrow radial linear feature. A diffraction spike, detector artifact, or edge-on background disk are the leading alternatives ahead of an optical jet, so it is excluded pending dither and radio checks.
- **Three candidates set aside for insufficient evidence:** EUCL J060500.98-460237.5 (`91.25407, -46.04378`), EUCL J234431.39-585919.5 (`356.13079, -58.98875`), and EUCL J032023.57-645610.0 (`50.09820, -64.93612`) lacked quantitative diagnostic evidence in the internal audit.

## Open questions

- **Integral-field kinematics for LEDA 523793:** VLT MUSE spectroscopy will test whether the crossing band shares the host redshift and rotates on a near-polar plane or represents a chance superposition.
- **Spectroscopy of LEDA 741151 and EUCL J053912.06-432626.9:** Spectra of LEDA 741151 will settle its true redshift, and spectra of the core, ring, and rim companion in EUCL J053912.06-432626.9 will test the collisional-encounter hypothesis.
- **Individual dither and PSF-matched shell checks:** Single Euclid exposures of LEDA 741151 and EUCL J130041.66+755317.3 will test for ghosts or PSF halos. PSF-matched color modeling will also quantify the shell color uncertainty in EUCL J130041.66+755317.3.

## Reproduce

Run `python3 findings/code/euclid-dr1-four-ring-and-shell-galaxies/verify.py` (Python standard library only). The script validates all four rows in `catalog.csv` against AllWISE arithmetic, core axis ratios, Tier 2 status, MAST nulls, and the -1.03 mag residual shell offset. It also verifies the 85-degree and 165-degree azimuthal peaks for LEDA 523793 and the 2.7-arcsecond dip and 3.5-arcsecond ring crest (1.20x rise) for LEDA 741151 in `profiles.csv`.
