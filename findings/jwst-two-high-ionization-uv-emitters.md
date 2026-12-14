---
id: jwst-two-high-ionization-uv-emitters
name: Two N IV] emitters in NIRSpec G140M spectra
batch_count: 2
short_description: N IV] 1486 and O III] 1666 emission in G140M spectra of two galaxies at z = 5.53 and 6.16
claim: Public JWST NIRSpec G140M/F070LP spectra show N IV] 1486 and O III] 1666 emission within the nominal first-order band in J1148 Field 9314 (z = 6.16) and DIVER GOODS-N 1087388 (z = 5.53).
claim_type: measurement
status: candidate
kind: emission-line-galaxy-candidates
moving: false
discoverer: "Jacob West-Roberts (@jwestrob)"
discovered_date: "2026-12-14"
viewer: data-plot
coords:
  ra_deg: 177.082128
  dec_deg: 52.875877
identifiers:
  - "J1148 Field 9314"
  - "DIVER GOODS-N 1087388"
  - "FRESCO-GN-9771"
  - "JADES-GN NC 1087388"
  - "[SWM2014] GOODS-N 21322"
images:
  cutout: findings/assets/jwst-two-high-ionization-uv-emitters/cutout.webp
  cutout_label: "J1148 Field 9314 · JWST NIRCam RGB · 4.0\" field (N up, E left)"
  fov_arcsec: 4.0
  scale_label: "1 arcsec"
  figure: findings/assets/jwst-two-high-ionization-uv-emitters/figure.webp
  figure_caption: "NIRCam cutouts, 2D G140M/F070LP traces, and rest-frame UV 1D spectra for J1148 Field 9314 (z = 6.16) and DIVER GOODS-N 1087388 (z = 5.53). All reported lines lie within the nominal 0.70 to 1.27 um first-order science band."
summary_rows:
  - label: J1148 Field 9314
    value: "z = 6.1573 · N IV] 6.6σ, O III] 7.0σ"
    dim: "27,573 s (3 exp) · resolved C IV 1548/1551 · N IV] 1483 4.5σ"
  - label: DIVER 1087388
    value: "z = 5.5349 · N IV] 12.5σ, O III] 8.6σ"
    dim: "73,528 s (12 exp, jw08018-o001) · FRESCO-GN-9771 · C III] 18.2σ"
  - label: band integrity
    value: "All lines <= 1.25 um"
    dim: "Inside nominal G140M/F070LP 0.70-1.27 um first-order band"
  - label: 2D verification
    value: "Multi-pixel traces"
    dim: "Top pixel carries 17-28% of box flux; O III] 1661 & N IV] 1483 seen"
  - label: sweep controls
    value: "10 published emitters"
    dim: "Sign-reversed test: 1 / 14,922 (~6.7 expected before 2D vetting)"
viewer_data:
  export_pill: "Two JWST G140M N IV] Emitters vs. Benchmarks"
  plot:
    title: "N IV] 1486 rest EW vs. 1D SNR (matched sideband estimator)"
    mode: scatter
    x_label: "Rest-frame N IV] 1486 EW (A)"
    y_label: "N IV] 1486 1D SNR (sideband method)"
    x_min: 0
    x_max: 60
    y_min: 0
    y_max: 64
    annotations:
      - x: 20.3
        y: 6.9
        text: "J1148 Field 9314"
      - x: 14.2
        y: 9.1
        text: "DIVER 1087388"
    series:
      - label: "Two G140M UV emitters (n=2)"
        color: "#DB693B"
        style: points
        points:
          - [20.3, 6.9]
          - [14.2, 9.1]
      - label: "Published UV emitters in sweep (n=10)"
        color: "#00838F"
        style: points
        points:
          - [8.1, 10.0]
          - [20.9, 8.3]
          - [38.9, 11.4]
          - [21.7, 24.8]
          - [24.1, 59.0]
          - [14.0, 14.2]
          - [50.9, 33.5]
          - [37.7, 13.5]
          - [47.4, 14.5]
          - [54.9, 5.1]
      - label: "Excluded / provisional PRISM controls (n=5)"
        color: "#687078"
        style: points
        points:
          - [3.5, 2.5]
          - [11.4, 3.7]
          - [18.0, 4.2]
          - [47.5, 3.3]
          - [16.6, 5.0]
reproduce:
  command: python3 findings/code/jwst-two-high-ionization-uv-emitters/verify.py
  files:
    - path: findings/code/jwst-two-high-ionization-uv-emitters/verify.py
      label: Verify nominal-band wavelengths, 2D multi-pixel traces, N IV]/O III] ratios, and MAST receipt
    - path: findings/code/jwst-two-high-ionization-uv-emitters/catalog.csv
      label: Line fluxes, 1D/2D SNRs, FWHMs, global-continuum EWs, and doublet constraints for both emitters
    - path: findings/code/jwst-two-high-ionization-uv-emitters/benchmarks.csv
      label: 10 recovered published UV emitters plus 5 excluded or provisional PRISM controls
    - path: findings/code/jwst-two-high-ionization-uv-emitters/mast_receipt.csv
      label: Exact 30-exposure MAST JWST Nirspec non-restricted receipt (jw03117-o002, jw08018-o001)
  data_inputs: "Public DJA v4.6 G140M/F070LP spectra j1148-eilers-v4_g140m-f070lp_3117_9314.spec.fits (PID 03117, jw03117-o002) and diver-gdn-01b-v4_g140m-f070lp_8018_1087388.spec.fits (PID 08018, jw08018-o001), all 30 constituent exposures verified MAST isRestricted=False."
credit:
  observed_by: "JWST PID 03117 (PI Anna-Christina Eilers) and PID 08018 DIVER (PI Xiaojing Lin); reduced in DAWN JWST Archive v4.6 (G. Brammer / Cosmic Dawn Center)"
  measured_by: "Jacob West-Roberts (@jwestrob), with AI agents (Antigravity / Gemini, Claude, Codex)"
  found_by: "J1148 Field 9314 annotated 'strong FUV lines' in DJA v4.6; FRESCO-GN-9771 discovered by Matthee et al. (2024), PRISM C III] reported by Torralba et al. (2025), DIVER Lyα by Zhu, Ma et al. (2026); G140M N IV] and O III] measurements by Jacob West-Roberts"
data:
  survey: "JWST NIRSpec MSA (PID 03117, PID 08018 DIVER)"
  release: "DAWN JWST Archive (DJA) v4.6; MAST JWST Nirspec public releases 2025-02-17 and 2026-03-03"
  usage_rules: "All 30 constituent detector exposures verified non-restricted in MAST JWST Nirspec on 2026-12-14."
known_check:
  date: "2026-12-14"
  sources:
    - "SIMBAD TAP cone search and bibliography (5 arcsec)"
    - "Local Skydex archive snapshot (972 primary findings plus supporting tables, 60 arcsec)"
    - "Shared 55-paper 2024-2026 arXiv JWST e-print scan (incl. Torralba+2025 2510.00103, Zhu, Ma+2026 2611.03801, Zhang+2026)"
    - "MAST JWST Nirspec exact 30-exposure rights query (jw03117-o002, jw08018-o001)"
  result: "J1148 Field 9314 has no SIMBAD, Skydex, or published line identification in our searched arXiv papers, while DJA v4.6 notes 'strong FUV lines Lya in second order'. DIVER GOODS-N 1087388 is the known z = 5.535 little red dot FRESCO-GN-9771 (Matthee+2024; Zhang+2026). Torralba et al. (2025) listed PRISM C III] 1909 in Section 3.2 while stating high-ionization UV lines were absent in Section 6.2. Zhu, Ma et al. (2026) measured DIVER Lyα only; neither reported N IV] 1486 or O III] 1666."
reported_to: "not yet"
---

## Evidence

Two public NIRSpec G140M/F070LP spectra show N IV] 1486 and O III] 1666 emission at redshifts 5.53 and 6.16. Every detected line lies between 0.87 and 1.25 µm, inside the nominal 0.70 to 1.27 µm first-order science band. Each feature appears in both the 1D extraction and the 2D trace across multiple pixels, ruling out single hot pixels. The brightest pixel in the 2D aperture carries only 17% to 28% of the box flux for every reported line.

In a sign-reversed test on 14,922 spectra (15% of the 99,478-spectrum sweep), 1 spectrum passed the automated nitrogen cut (0.0067%, Poisson 95% upper bound 0.032%). Scaling to the full sweep implies roughly 6.7 noise hits (95% upper bound 32) before 2D inspection. Sign reversal also misses positive-only artifacts, so multi-line and 2D verification carries the detection claim. The automated sweep also recovered ten published UV emitters (`benchmarks.csv`), while five PRISM candidates failed subsequent vetting.

- **J1148 Field 9314** (PID 03117, `jw03117-o002`, 3 exposures totaling 27,573 s) lies at z = 6.1573 ± 0.0007 from N IV] 1486 and O III] 1666. It shows strong Lyα, N IV] 1486 (278 km/s), O III] 1666 (207 km/s), and a resolved C IV 1548/1551 doublet purely in emission. The C IV doublet has 11.5σ and 6.4σ components with a flux ratio of 2.4 ± 0.4, consistent with optically thin gas. Companion lines N IV] 1483 (4.5σ) and O III] 1661 (2.9σ) corroborate both identifications against cosmic-ray artifacts. C III] 1909 falls in the 1.281 to 1.383 µm detector gap, and the second-order Lyα echo sits at 1.74 µm.
- **DIVER GOODS-N 1087388** (PID 08018, `jw08018-o001`, 12 exposures totaling 73,528 s, ungraded in DJA v4.6) is the known broad-line little red dot FRESCO-GN-9771. Its G140M spectrum shows N IV] 1486 (730 km/s), O III] 1666 (415 km/s), and combined C III] 1909 (518 km/s) at z = 5.5349 ± 0.0005. All three lines clear the 1.729 to 1.831 µm detector gap and match the optical redshift z = 5.535 (Torralba et al. 2025) within 10 km/s. All three line centroids align with the UV continuum along the slit within 0.011 arcsec. Our Lyα flux (1.57 ± 0.74 × 10⁻¹⁸) agrees with Zhu, Ma et al. (2026) (1.79 ± 0.25 × 10⁻¹⁸), though our fixed window yields lower SNR (2.1σ).

## Measured

| Source | RA, Dec (deg) | Redshift | N IV] 1486 Flux (`10⁻¹⁸`) | N IV] 1D / 2D opt / pk | O III] 1666 Flux (`10⁻¹⁸`) | O III] 1D / 2D opt / pk | N IV]/O III] | C IV 1549 | C III] 1909 | He II 3σ |
|---|---|---:|---:|---|---:|---|---:|---|---|---:|
| J1148 Field 9314 | 177.082128, +52.875877 | 6.1573 | 1.47 ± 0.22 | 6.6 / 4.1 / 5.0σ | 0.92 ± 0.13 | 7.0 / 3.6 / 8.3σ | 1.60 ± 0.33 | 2.66 ± 0.24 (11.3σ) | Chip gap | < 0.73 |
| DIVER 1087388 | 189.281014, +62.247308 | 5.5349 | 2.23 ± 0.18 | 12.5 / 8.8 / 7.6σ | 0.90 ± 0.10 | 8.6 / 5.5 / 6.2σ | 2.48 ± 0.34 | Tentative broad | 1.58 ± 0.09 (18.2σ) | < 0.36 |

Fluxes and 3σ upper limits are in 10⁻¹⁸ erg s⁻¹ cm⁻² (`catalog.csv`). Global smooth-continuum equivalent widths for N IV] 1486 and O III] 1666 are 10.8 ± 2.0 Å and 11.9 ± 1.6 Å in J1148 Field 9314. In DIVER 1087388 they are 22.2 ± 1.7 Å and 7.8 ± 0.9 Å, where UV Fe II bumps modulate the local continuum. DIVER 1087388 also shows a tentative broad excess near 1549 Å with FWHM near 3,100 km/s. That excess spans 14 pixels above 2σ at 2.7σ peak, where UV Fe II can blend with C IV. N III] 1750 is tentative in DIVER 1087388 (3.5σ 1D, 2.4σ 2D) and undetected in J1148 Field 9314 (3σ < 0.52).

## Inferred

Detecting N IV] 1486 (47.4 eV ionization potential) alongside O III] 1666 indicates hard ionizing radiation. J1148 Field 9314 resembles RXCJ2248-ID (Topping et al. 2024). It exhibits pure-emission C IV at EW = 20.7 ± 2.0 Å and N IV] 1483/1486 near 0.77 ± 0.22. That spectrum is consistent with either an active galactic nucleus or metal-poor young stars.

In DIVER 1087388, N IV] 1486 requires 47.4 eV photons while He II 1640 requires 54.4 eV. Detecting N IV] alongside undetected He II matches the ~50 eV ionizing cutoff inferred by Torralba et al. (2025). The simultaneous doublet fit leaves N IV] 1483 undetected (1.2σ, 1483/1486 < 0.50 at 3σ), consistent with high electron density (n_e > 10⁵ cm⁻³). The N IV]/O III] ratios are 1.60 and 2.48; converting them to N/O requires electron temperature and density modeling.

## Confidence

The N IV] 1486 and O III] 1666 lines in DIVER 1087388 are high confidence across 12 exposures and 9 to 13 significant 2D pixels. Their redshift also matches the optical systemic value within 10 km/s. In J1148 Field 9314, the 2D optimal SNRs (4.1σ and 3.6σ) are modest in three exposures. Multi-pixel traces plus companion N IV] 1483, O III] 1661, and resolved C IV corroborate those detections. Ionizing-source classification for J1148 Field 9314 awaits rest-optical diagnostics, while DIVER 1087388 already has optical broad-line confirmation.

## Left out

Fifteen additional ultraviolet spectra from the sweep are logged in `benchmarks.csv`:

- **Ten published UV emitters recovered by the sweep:** GN-z11, CEERS-1019, UNCOVER-45924, GN-z9p4, FRESCO-2756, RUBIES-EGS 055604, OASIS III 165902, DIVER 1020514, NEXUS 5819, and NEXUS 4316.
- **Bullet Cluster 7108588** (104.646023, -55.969202): Excluded as provisional because PRISM R ~ 35 blends N IV] 1486 (5.1σ) with C IV 1549 and UV continuum.
- **Four rejected PRISM candidates:** gds-udeep 200679, mom-cos05 318112, mom-uds02 134614, and j1007 4562, rejected for flat continua or noisy features (<= 4.2σ).

## Open questions

- **Rest-optical grating spectroscopy of J1148 Field 9314:** G395M or G395H spectra covering Hβ, [O III] 4363/5007, and Hα will test for broad Balmer lines. Those lines will also measure electron temperature.
- **High-resolution C III] and C IV follow-up of DIVER 1087388:** G140H spectroscopy can resolve the C III] 1907/1909 density doublet. It can also separate broad C IV 1549 from UV Fe II emission.

## Reproduce

Run `python3 findings/code/jwst-two-high-ionization-uv-emitters/verify.py` using only the Python standard library. The script checks every line wavelength against the nominal G140M/F070LP science band and verifies multi-pixel 2D traces in `catalog.csv`. It also recomputes N IV]/O III] ratios, the Poisson null bound, and the 30-exposure MAST receipt.
