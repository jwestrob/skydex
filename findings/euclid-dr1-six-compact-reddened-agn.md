---
id: euclid-dr1-six-compact-reddened-agn
name: Six red WISE-bright AGN candidates in Euclid DR1
batch_count: 6
short_description: Six red, WISE-bright AGN candidates in Euclid DR1; two show flat optical and steeply rising near-infrared colors
claim: Euclid DR1 provides the first 0.16-arcsecond optical and near-infrared characterization of six AllWISE-selected AGN candidates, revealing point-like VIS cores, sub-pixel VIS-to-H alignment, steep near-infrared slopes (Y - H = +1.58 to +2.16 mag), and two single-line NISP grism features. All six appear in Assef et al. (2018) WISE AGN catalogs with zero prior HST or JWST imaging, and EUCL J032807.51-380333.8 matches a 5.7 mJy RACS-DR1 radio source.
claim_type: characterization
status: candidate
kind: reddened-agn-candidate
moving: false

discoverer: "Jacob West-Roberts (@jwestrob)"
credit:
  discovered_by: "Jacob West-Roberts (@jwestrob)"
  measured_by: "Jacob West-Roberts (@jwestrob), with AI agents (Antigravity / Gemini, Claude, Codex)"
discovered_date: "2026-12-13"
data_source: "ESA Euclid DR1 (VIS, NIR-Y, NIR-J, NIR-H mosaics, MER 2xFWHM PSF-matched photometry, and NISP SPE; DOI 10.57780/esa-d079c51), AllWISE, RACS-DR1, and Legacy Surveys DR9/DR10"
data_credit: "Data from ESA Euclid/Euclid Consortium/NASA/DR1-2026"
reported_to: "not yet"

coords:
  ra_deg: 79.98323
  dec_deg: -58.05574

images:
  cutout: findings/assets/euclid-dr1-six-compact-reddened-agn/cutout.webp
  cutout_label: "EUCL J051955.98-580320.7 · Euclid DR1 H/Y/VIS · VIS - Y = +0.10, Y - H = +2.16"
  fov_arcsec: 5.0
  scale_label: "1 arcsec"
  figure: findings/assets/euclid-dr1-six-compact-reddened-agn/figure.webp
  figure_caption: "Euclid DR1 VIS, Y, J, H, and H/Y/VIS stamps for six red WISE-bright AGN candidates, North up and East left. Right panels show PSF-matched Euclid plus AllWISE flux SEDs and the Y - H against W1 - W2 diagram alongside six reference ellipticals from the lens search."

viewer: data-plot

summary_rows:
  - label: Flat-optical, steep-NIR pair
    value: "EUCL J0519-5803 and EUCL J1413+7501"
    note: "VIS - Y = +0.10 +/- 0.07 and -0.05 +/- 0.15; Y - H = +2.16 and +1.93"
  - label: Single-line NISP grism sources
    value: "EUCL J0522-3451 and EUCL J0328-3803"
    note: "1.82 um (aon 3.99, tentative) and 1.69 um (aon 7.17; 5.7 mJy RACS radio match)"
  - label: WISE-blend flagged source
    value: "EUCL J060225.21-450701.4"
    note: "Brightest W3 (9.67 mag), but an H-band neighbor within 6.5\" reaches 44% of target peak"
  - label: Reddest optical-to-NIR source
    value: "EUCL J050210.28-300629.7"
    note: "VIS - H = +4.56 mag; isolated in the 6.5\" WISE beam; W1 - W2 = +0.99"
  - label: VIS compactness and alignment
    value: "VIS FWHM 0.14 to 0.17\"; offset < 0.03\""
    note: "Point-like at 0.16\" VIS resolution with sub-pixel VIS-to-H centroid alignment"
  - label: Tier and prior catalogs
    value: "All six Tier 2; in Assef+2018 (5 in Secrest+2015)"
    note: "Zero prior HST or JWST frames within 3 arcmin; no spectroscopic redshifts in Secrest+2015"

reproduce:
  command: python3 findings/code/euclid-dr1-six-compact-reddened-agn/verify.py
  files:
    - path: findings/code/euclid-dr1-six-compact-reddened-agn/verify.py
      label: Verify PSF-matched Euclid MER photometry, VIS compactness, AllWISE colors, NISP line solutions, and reference rows
    - path: findings/code/euclid-dr1-six-compact-reddened-agn/catalog.csv
      label: Six red WISE-bright AGN candidates with MER errors, VIS FWHM, AllWISE SNRs, RACS flux, and prior catalogs
    - path: findings/code/euclid-dr1-six-compact-reddened-agn/controls.csv
      label: Six reference ellipticals from the lens search plus one source lacking a mid-IR AGN signature
  data_inputs: "Public ESA Euclid DR1 VIS/NISP mosaics, MER 2xFWHM catalog, NISP SPE tables, AllWISE, RACS-DR1, and Legacy Surveys DR9/DR10."

known_check:
  checked_on: "2026-12-14"
  sources:
    - "AllWISE AGN catalogs (Assef et al. 2018 J/ApJS/234/23; Secrest et al. 2015 J/ApJS/221/12; 4 arcsec)"
    - "RACS-DR1 (888 MHz) and eRASS1 X-ray catalogs (12 arcsec)"
    - "SIMBAD, SkyVet, ECLIPSE DR1 (strong lenses), Euclid Q1 (deep fields), and Skydex (10 arcsec)"
    - "MAST HST and JWST imaging archive (3 arcmin footprint check)"
  result: "All six objects are absent from SIMBAD and Skydex, but all six appear as mid-IR AGN candidates in Assef et al. (2018), and five (all except EUCL J1413+7501) appear in Secrest et al. (2015) without redshifts. EUCL J032807.51-380333.8 matches RACS-DR1 J032807.4-380333 (5.70 +/- 0.60 mJy); the other five have zero RACS or eRASS1 hits. None has HST or JWST imaging within 3 arcminutes."

viewer_data:
  plot:
    title: "Euclid VIS - H vs. AllWISE W1 - W2"
    x_label: "PSF-matched Euclid VIS - H (AB mag)"
    y_label: "AllWISE W1 - W2 (Vega mag)"
    mode: scatter
    y_ref: 0.80
    export:
      pill: "Six Euclid DR1 red AGN candidates"
      caption: "PSF-matched Euclid VIS - H and AllWISE W1 - W2 for six red WISE-bright AGN candidates, six low-redshift reference ellipticals from the lens search, and one source lacking mid-IR AGN colors."
    annotations:
      - x: 2.27
        y: 1.098
        text: "J0519"
      - x: 1.89
        y: 0.856
        text: "J1413"
      - x: 2.60
        y: 1.656
        text: "J0522 (1.82 um)"
      - x: 2.55
        y: 1.277
        text: "J0328 (1.69 um)"
      - x: 2.71
        y: 1.732
        text: "J0602 (blend flag)"
      - x: 4.56
        y: 0.986
        text: "J0502 (reddest)"
    series:
      - name: "Photometric candidates (n=4)"
        color: "#0072B2"
        points:
          - [2.266, 1.098]
          - [1.886, 0.856]
          - [2.711, 1.732]
          - [4.564, 0.986]
      - name: "NISP single-line sources (n=2)"
        color: "#D55E00"
        points:
          - [2.598, 1.656]
          - [2.548, 1.277]
      - name: "Reference ellipticals (9A-2 hosts)"
        color: "#6b7280"
        points:
          - [1.55, 0.052]
          - [1.18, 0.239]
          - [1.22, 0.238]
          - [1.29, 0.273]
          - [1.45, 0.335]
          - [1.61, 0.172]
      - name: "No mid-IR AGN signature"
        color: "#888888"
        points:
          - [2.407, 0.614]
---

## Evidence

Six WISE-bright red sources from Euclid DR1 combine point-like VIS morphology with steep near-infrared colors and bright 12-micron AllWISE detections. All six were already listed as mid-infrared AGN candidates in Assef et al. (2018), and five appear in Secrest et al. (2015) without spectroscopic redshifts. None has prior HST or JWST imaging within 3 arcminutes, so Euclid DR1 provides their first space-resolution morphology, PSF-matched optical-to-near-infrared colors, WISE neighbor-blend check, and slitless NISP spectra. All six are capped at Tier 2 (photometric or single-line candidates without multi-line spectroscopic confirmation) because this search had no formal positive-versus-negative detector calibration.

We corrected two photometric pitfalls before retaining these six objects from 13 visually audited candidates. First, fixed 0.3-arcsecond apertures biased VIS - Y blueward by 0.32 to 0.60 mag (0.35 to 0.43 mag for the two flat-optical sources). That bias occurs because the 0.16-arcsecond VIS PSF is sharper than the 0.40 to 0.49 arcsecond NISP PSF. Switching to official PSF-matched Euclid MER 2xFWHM catalog photometry preserves steep Y - H slopes (+1.58 to +2.16 mag) across all six sources. Second, an H-band annulus from 1.5 to 6.5 arcseconds showed no neighbor above 7% of the target peak for five sources. The same check flagged a 44% neighbor near EUCL J060225.21-450701.4. Direct VIS profile widths span 0.14 to 0.17 arcseconds across all six cutouts (matching the 0.16-arcsecond VIS PSF), and VIS-to-H centroid offsets sit below 0.03 arcseconds. That alignment argues against an offset blue galaxy projected between 0.2 and 1.5 arcseconds.

All six sources exceed W1 - W2 = 0.80 (the Stern et al. 2012 AGN cut), though two sit within 0.2 mag of that boundary. All six also have clean AllWISE W3 detections (SNR 9.5 to 33.9, contamination flags `0000`). Across the five isolated sources, W1 - W2 spans +0.86 to +1.66 mag and W2 - W3 spans +3.58 to +4.27 mag. Every source is detected in Legacy Surveys optical imaging (DECam DR10 in the south; BASS/MzLS DR9 at declination +75 degrees for EUCL J1413+7501).

- **EUCL J051955.98-580320.7** shows a flat optical slope (VIS - Y = +0.10 +/- 0.07) followed by a steep near-infrared rise (Y - H = +2.16 +/- 0.07). It is cleanly isolated in the H-band neighbor check and has red mid-infrared colors (W1 - W2 = +1.10, W2 - W3 = +4.16) consistent with warm or hot dust.
- **EUCL J141332.05+750132.8** also pairs a flat optical color within uncertainties (VIS - Y = -0.05 +/- 0.15) with a steep near-infrared rise (Y - H = +1.93 +/- 0.15). At W2 = 15.50 mag, it sits fainter than the W2 < 15.05 Stern/Secrest calibration limit and exceeds W1 - W2 = 0.80 by only 0.06 mag, though W2 - W3 reaches +4.27 mag.
- **EUCL J052228.28-345118.5** shows steady optical-to-near-infrared reddening (VIS - Y = +0.97, Y - H = +1.63) and strong mid-infrared colors (W1 - W2 = +1.66, W2 - W3 = +3.85). Euclid NISP grism data show a tentative single emission feature at 18,224.5 Å (amplitude-over-noise 3.99). That wavelength admits z = 1.776 for H-alpha (matching the automated Euclid SPE QSO template) or z = 2.639 for [O III] 5007.
- **EUCL J032807.51-380333.8** matches a 5.70 +/- 0.60 mJy radio source in RACS-DR1 (888 MHz, 0.5 arcsecond offset). That radio detection adds independent evidence of active-nucleus emission alongside its red colors (VIS - Y = +0.97, Y - H = +1.58, W1 - W2 = +1.28). Euclid NISP detects a single line at 16,905.8 Å (amplitude-over-noise 7.17). That feature admits z = 1.575 for H-alpha or z = 2.376 for [O III] 5007 (preferred by the automated galaxy template; photometric z = 1.77 matches neither).
- **EUCL J060225.21-450701.4** has the brightest AllWISE W3 measurement (9.67 mag, W1 - W2 = +1.73, W2 - W3 = +4.44), but an H-band neighbor within 6.5 arcseconds reaches 44% of the target peak. Because WISE beams span roughly 6 arcseconds in W1, W2, and W3, neighbor blending can affect all three mid-infrared bands. No NISP emission line is detected (peak amplitude-over-noise 1.84).
- **EUCL J050210.28-300629.7** has the reddest optical-to-near-infrared color in the sample (VIS - H = +4.56 mag, VIS = 23.39, H = 18.83). It is isolated in the H-band neighbor test and sits moderately above the WISE color cut (W1 - W2 = +0.99, W2 - W3 = +3.59).

## Measured

| Candidate | RA, Dec (deg) | MER VIS / Y / H (AB) | VIS - Y | Y - H | VIS FWHM / offset (") | AllWISE W2 / W3 (SNR) | W1 - W2 / W2 - W3 | 6.5" neigh | Legacy SNR (g/r/i/z) | NISP line / RACS |
|---|---|---|---:|---:|---|---|---|---:|---|---|
| EUCL J051955.98-580320.7 | 79.98323, -58.05574 | 22.87 / 22.77 / 20.60 | +0.10 | +2.16 | 0.15 / 0.02 | 14.38 / 10.22 (24s) | +1.10 / +4.16 | 0.00 | 4.8 / 12.3 / 9.3 / 4.1 | None / 0 mJy |
| EUCL J141332.05+750132.8 | 213.38355, +75.02579 | 23.33 / 23.38 / 21.44 | -0.05 | +1.93 | 0.14 / 0.02 | 15.50 / 11.23 (12s) | +0.86 / +4.27 | 0.00 | 3.1 / 4.3 / — / 3.2 (DR9) | None / 0 mJy |
| EUCL J052228.28-345118.5 | 80.61783, -34.85515 | 23.10 / 22.13 / 20.50 | +0.97 | +1.63 | 0.17 / 0.02 | 14.95 / 11.10 (10s) | +1.66 / +3.85 | 0.00 | 15.9 / 12.3 / 10.0 / 9.2 | 18,224.5 Å (4.0) / 0 mJy |
| EUCL J032807.51-380333.8 | 52.03134, -38.05941 | 22.61 / 21.64 / 20.07 | +0.97 | +1.58 | 0.15 / 0.01 | 14.81 / 11.23 (11s) | +1.28 / +3.58 | 0.06 | 11.9 / 17.4 / 29.6 / 19.2 | 16,905.8 Å (7.2) / 5.7 mJy |
| EUCL J060225.21-450701.4 | 90.60503, -45.11705 | 23.70 / 22.78 / 20.98 | +0.92 | +1.79 | 0.14 / 0.02 | 14.11 / 9.67 (34s) | +1.73 / +4.44 | 0.44 | 2.5 / 4.7 / 6.1 / 9.4 | None / 0 mJy |
| EUCL J050210.28-300629.7 | 75.54282, -30.10826 | 23.39 / 20.95 / 18.83 | +2.44 | +2.12 | 0.16 / 0.03 | 13.62 / 10.03 (26s) | +0.99 / +3.59 | 0.06 | 4.2 / 8.0 / 10.6 / 12.1 | None / 0 mJy |

Euclid colors are computed from unrounded MER 2xFWHM fluxes, so displayed two-decimal magnitudes can differ by 0.01 mag when subtracted directly. Exact three-decimal photometry, errors, and 19-digit MER object IDs are stored in `catalog.csv`. The six low-redshift ellipticals plotted in the right panel come from the companion strong-lens search (`controls.csv`) as visual color references, not matched AGN controls.

## Inferred

All six objects are bright mid-infrared candidates consistent with dust-reddened active galaxies or dust-obscured starbursts. Because we have no confirmed redshifts, we compute no luminosities. Their apparent brightness (H = 18.8 to 21.4 mag, W3 = 9.7 to 11.2 mag) is 3 to 6 magnitudes brighter than JWST high-redshift Little Red Dots (H ~ 24 to 27 mag; Matthee et al. 2024; Kokorev et al. 2024). Unlike this sample, JWST Little Red Dots are typically undetected in AllWISE.

For EUCL J051955.98-580320.7 and EUCL J141332.05+750132.8, the 1-micron inflection admits two distinct interpretations depending on redshift. At z ~ 1.5 to 1.8 (matching the H-alpha solutions of J0522 and J0328), 1 micron falls near a 3600 to 4000 Å Balmer break. At z ~ 2 to 3, it corresponds to scattered or host-galaxy ultraviolet light paired with a dust-reddened quasar continuum. Both models are viable pending spectra.

Several caveats apply across the batch. For EUCL J052228.28-345118.5 and EUCL J032807.51-380333.8, single slitless NISP lines admit H-alpha, [O III] 5007, Paschen, or [O II] identifications. Slitless spectra are also vulnerable to dispersion-axis contamination from nearby objects, and the 3.99 feature in J0522 could be noise. For the four line-free sources, compact dusty starbursts, obscured galaxies, or rare Galactic dusty stars cannot be excluded without spectra. Even where no bright H-band neighbor sits inside 6.5 arcseconds, an H-faint neighbor could still contribute to the 12-micron WISE flux.

## Confidence

All six objects are Tier 2 photometric or single-line candidates assigned after an internal automated referee pass and live archive verification. All six already appear in Assef et al. (2018), and five appear in Secrest et al. (2015). Our contribution is Euclid space-resolution morphology, PSF-matched optical-to-NIR colors, WISE neighbor auditing, NISP line-alias accounting, and the RACS-DR1 radio match on EUCL J032807.51-380333.8. Exposure-level mosaic checks for detector artifacts have not yet been performed.

## Left out

Seven of the 13 visually and referee-audited cutouts are excluded from this six-object batch:

- **Five visual rejections:** Four NISP-Y masked dead-column stripe artifacts and one source with flat near-infrared colors.
- **EUCL J053442.44-595314.9** (`83.67683, -59.88747`): Shows no mid-infrared AGN signature (W1 - W2 = +0.614, W3 SNR = -1.0; plotted in `controls.csv`).
- **EUCL J060443.47-442254.0** (`91.18113, -44.38166`): Bright optically blue source (MER VIS = 21.26, VIS - Y = -0.09) lacking optical reddening.

## Open questions

- **Single-line redshift disambiguation:** Slit near-infrared spectroscopy (VLT X-shooter, KMOS, or Gemini GNIRS) of EUCL J052228.28-345118.5 and EUCL J032807.51-380333.8 will separate H-alpha from [O III] 5007. For J0328, testing for [O III] 4959 near 16,744 Å at one-third the primary flux offers an immediate check.
- **Redshift and AGN confirmation for the four line-free sources:** Optical and near-infrared spectroscopy will test for broad emission lines and distinguish obscured AGN from dusty starbursts.
- **WISE deblending and exposure-level checks:** High-resolution mid-infrared imaging or spectroscopy of EUCL J060225.21-450701.4 and its 6.5-arcsecond neighbor will assign the WISE flux, and individual Euclid dither checks will test for mosaic artifacts.

## Reproduce

Run `python3 findings/code/euclid-dr1-six-compact-reddened-agn/verify.py` (Python standard library only). The script verifies PSF-matched MER color arithmetic, VIS FWHM and centroid offsets, AllWISE W3 detections, and WISE isolation counts in `catalog.csv`. It also recomputes exact H-alpha and [O III] 5007 redshift pairs, verifies the 5.70 mJy RACS-DR1 match, and validates the seven reference rows in `controls.csv`.
