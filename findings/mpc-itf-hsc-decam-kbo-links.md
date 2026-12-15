---
id: mpc-itf-hsc-decam-kbo-links
name: "H371171+H287096+H245122"
batch_count: 2
short_description: "Archival CTIO DECam detections extend two Subaru HSC candidate Kuiper Belt orbits across 8.0 and 2.1 years"
subtitle: "Two Candidate Kuiper Belt Linkages · Subaru HSC and Archival CTIO DECam"
claim: "Archival CTIO DECam images extend two Subaru Hyper Suprime-Cam candidate Kuiper Belt orbits drawn from the Minor Planet Center Isolated Tracklet File. Lead object H371171+H287096+H245122 spans four oppositions over 7.96 years with a 0.074 arcsec per-coordinate residual scatter, including measured motion across three 2017 DECam frames. Second candidate H371151+H301222+H204800 links four Subaru nights over two oppositions and adds a single 2018 DECam detection predicted within 0.15 arcsec."
claim_type: "link of existing observations"
status: candidate
kind: outer-solar-system-candidates
moving: true
discoverer: "Jacob West-Roberts (@jwestrob)"
discovered_date: "2026-12-15"
viewer: solar-orbit
coords:
  ra_deg: 203.6341882
  dec_deg: -4.4047381
  epoch_mjd: 60388.349332
identifiers:
  - "H371171+H287096+H245122"
  - "H371151+H301222+H204800"
  - "H371171 T09"
  - "H287096 T09"
  - "H245122 T09"
  - "H371151 T09"
  - "H301222 T09"
  - "H204800 T09"
images:
  fov_arcsec: 25.2
  scale_label: '25.2" North-up, East-left cutouts resampled from 96x96 grids at 0.262"/px to 512x512 px; crosshairs mark measured centroids'
  cutouts:
    - src: findings/assets/mpc-itf-hsc-decam-kbo-links/h371171-decam-2024-03-19-vr-1283702-n27.webp
      label: "H371171+H287096+H245122 · DECam VR · 2024-03-19 08:23 UTC · 250 s · exp 1283702 N27 · empirical S/N 12.1"
      crosshair: [0.50, 0.50]
    - src: findings/assets/mpc-itf-hsc-decam-kbo-links/h371171-dr10-ref-2024-03-19.webp
      label: "Legacy DR10 deep stack · 2024-03-19 field · forced g +3.42, r +2.45, z +0.78 at centroid"
      crosshair: [0.50, 0.50]
    - src: findings/assets/mpc-itf-hsc-decam-kbo-links/h371171-decam-2017-03-25-vr-633587-s31.webp
      label: "H371171+H287096+H245122 · DECam VR · 2017-03-25 06:39 UTC · 600 s · exp 633587 S31 · empirical S/N 12.5"
      crosshair: [0.50, 0.50]
    - src: findings/assets/mpc-itf-hsc-decam-kbo-links/h371171-dr10-ref-2017-03-25.webp
      label: "Legacy DR10 deep stack · 2017-03-25 field · forced g +0.32, r +1.18, z +0.36 at centroid"
      crosshair: [0.50, 0.50]
    - src: findings/assets/mpc-itf-hsc-decam-kbo-links/h371151-decam-2018-05-11-vr-744782-s18.webp
      label: "H371151+H301222+H204800 · DECam VR · 2018-05-11 01:20 UTC · 550 s · exp 744782 S18 · empirical S/N 6.1"
      crosshair: [0.50, 0.50]
    - src: findings/assets/mpc-itf-hsc-decam-kbo-links/h371151-dr10-ref-2018-05-11.webp
      label: "Legacy DR10 deep stack · 2018-05-11 field · forced g +1.80, r -0.05, z +0.04 at centroid"
      crosshair: [0.50, 0.50]
summary_rows:
  - label: lead orbit
    value: "H371171+H287096+H245122 · a 46.546 AU · e 0.161 · i 5.78°"
    dim: "4 oppositions (2016–2024, 7.96 yr) · 17 obs / 7 nights · 1D RMS 0.074\" · 2027-04-15 1σ 0.35\" x 0.18\""
  - label: lead motion
    value: "6 archival DECam detections (empirical S/N 4.6–12.5)"
    dim: "1.46\" motion in 29.5 min on 2017-03-25 · 5-yr 2024 holdout offset 1.93\""
  - label: second link
    value: "H371151+H301222+H204800 · a 43.159 AU · e 0.059 · i 2.54°"
    dim: "4 Subaru nights (2016–2017) + 1 DECam frame (2018) · 1D RMS 0.104\" · blind 2018 offset 0.15\""
  - label: photometry
    value: "Bowell H_r 7.22 & 8.21 (noncontemporaneous bands)"
    dim: "Illustrative diameters 85–213 km & 54–135 km for p_V 0.04–0.20 and V-r 0.25–0.50"
  - label: checks
    value: "1/216 lead & 0/23 second shifted triggers at raw S/N >= 5"
    dim: "Active WAMO status I on 30/30 Subaru rows · 5.0σ static-sky rejection on 2018-05-09"
viewer_data:
  export_pill: "Orbit: H371171+H287096+H245122 (7.96 yr) · Dot: H371151+H301222+H204800 (2018-05-11, r=40.63 AU)"
  el:
    a: 46.54561
    e: 0.161338
    i: 5.78029
    node: 81.9226
    peri: 125.4355
    M0: 348.9073
    n: 0.0031058263
    epoch: 2457870.900471
  obs_jd:
    - 2457482.962780
    - 2457482.965640
    - 2457482.995680
    - 2457483.060040
    - 2457815.781747
    - 2457837.777292
    - 2457837.784561
    - 2457837.797785
    - 2457870.899670
    - 2457870.911370
    - 2457870.923250
    - 2458539.893511
    - 2458579.856870
    - 2458579.952080
    - 2458579.965820
    - 2458580.017790
    - 2460388.849332
  dots:
    - [188.50159, -1.36950, 40.633]
reproduce:
  command: "python3 -O findings/code/mpc-itf-hsc-decam-kbo-links/verify.py"
  files:
    - path: findings/code/mpc-itf-hsc-decam-kbo-links/verify.py
      label: "Stdlib verifier: independent barycentric Kepler propagation, ADES 2022 checks, Bowell H-G, and frontmatter checks"
    - path: findings/code/mpc-itf-hsc-decam-kbo-links/H371171_W84_archival_ades.psv
      label: "H371171+H287096+H245122: archival W84 ADES 2022 PSV submission (6 new DECam rows across 4 nights)"
    - path: findings/code/mpc-itf-hsc-decam-kbo-links/H371171_H287096_H245122_mpc80.txt
      label: "H371171+H287096+H245122: combined 80-column MPC reference table (11 Subaru ITF + 6 DECam W84 rows)"
    - path: findings/code/mpc-itf-hsc-decam-kbo-links/H371171_H287096_H245122_residuals.csv
      label: "H371171+H287096+H245122: DE440s N-body residuals, Bowell H-G values, and observer/Sun vectors"
    - path: findings/code/mpc-itf-hsc-decam-kbo-links/H371151_W84_archival_ades.psv
      label: "H371151+H301222+H204800: archival W84 ADES 2022 PSV submission (1 new 2018 DECam row)"
    - path: findings/code/mpc-itf-hsc-decam-kbo-links/H371151_H301222_H204800_mpc80.txt
      label: "H371151+H301222+H204800: combined 80-column MPC reference table (19 Subaru ITF + 1 DECam W84 row)"
    - path: findings/code/mpc-itf-hsc-decam-kbo-links/H371151_H301222_H204800_residuals.csv
      label: "H371151+H301222+H204800: DE440s N-body residuals, Bowell H-G values, and observer/Sun vectors"
    - path: findings/code/mpc-itf-hsc-decam-kbo-links/summary.json
      label: "State vectors, SVD covariances, LOOO holdouts, DECam metadata, Horizons benchmark, and 2026-2028 ephemerides"
  data_inputs: "Public MPC Isolated Tracklet File (itf.txt.gz), MPCORB.DAT.gz, DAILY.DAT, Distant.txt, CometEls.txt, ObsCodes.html, JPL DE440s SPK, NOIRLab Astro Data Archive DECam InstCal CCDs (W84), Gaia DR3 TAP, Pan-STARRS DR2 MAST API, and Legacy Survey DR10 deep stacks."
credit:
  observed_by: "Subaru 8.2 m / Hyper Suprime-Cam (T09) observers and CTIO Blanco 4 m / DECam (W84) observers S. Sheppard, D. Lang, R. Zhou, S. Mau, D. Tucker, and C. Martinez-Vasquez"
  measured_by: "Original Subaru T09 astrometry from the public MPC Isolated Tracklet File; archival DECam W84 measurements, Pan-STARRS DR2 photometry, and N-body orbit linking by Jacob West-Roberts (@jwestrob) with AI agents (Antigravity / Gemini, Claude, Codex)"
  found_by: "Linkage and archival DECam recoveries by Jacob West-Roberts (@jwestrob), connecting public Subaru T09 tracklets in the MPC Isolated Tracklet File"
data:
  survey: "MPC Isolated Tracklet File (Subaru T09) + NOIRLab DECam Public Archive (W84) + Legacy Survey DR10"
  release: "MPC WAMO, itf.txt.gz, MPCORB.DAT.gz, DAILY.DAT, Distant.txt, and CometEls.txt snapshots of 2026-12-15; NOIRLab DECam InstCal archive; Gaia DR3; PS1 DR2; Legacy Survey DR10"
  usage_rules: "All inputs are public astronomical archives; cite NOIRLab DECam programs 2014B-0404, 2017A-0367, 2018A-0393, 2019A-0305, and 2024A-463033, Gaia DR3, Pan-STARRS DR2, Legacy Survey DR10, and the Minor Planet Center."
known_check:
  date: "2026-12-15"
  sources:
    - "Live MPC Where Are My Observations (WAMO) API on 2026-12-15 for all six T09 tracklets (30 active rows status='I', iau_desig=null; 4 deleted H245122 and 5 deleted H204800 rows excluded)"
    - "MPCORB.DAT.gz, DAILY.DAT, and Distant.txt (34,162 outer/high-e orbits checked within 300\" at representative opposition epochs)"
    - "CometEls.txt (983 comets propagated to representative opposition epochs; nearest approach > 3,150\")"
    - "IMCCE SkyBoT conesearch (180\" radius at Subaru opposition epochs and six DECam epochs)"
    - "Gaia DR3 TAP conesearch (5\" radius at checked Subaru and DECam epochs)"
    - "OrbitSift catalog (457 GCT orbits checked in a, i, and node_deg) and local Skydex repository scan (157 moving findings)"
  result: "No identity match found in any checked catalog on 2026-12-15. All 30 active Subaru rows remain unlinked in the MPC ITF. Two unrelated known classical KBOs lie near the 5 arcmin boundary of H371151+H301222+H204800: 2017 BN235 (291\") and 2017 BW236 (295\"). Nearest SkyBoT hits are Main Belt asteroids at separations >= 38\". Local Skydex dedup flags one unrelated centaur (2004-tz387-recovery) 99.5 arcmin and 2,544 days away."
reported_to: "Not yet submitted to the Minor Planet Center"
---

## Evidence

Six unlinked Subaru Hyper Suprime-Cam (`T09`) tracklets from the Minor Planet Center Isolated Tracklet File (ITF) combine with seven archival Dark Energy Camera (`W84`) detections. Together they define two candidate trans-Neptunian orbits. Each orbit was fit in the Solar System barycentric frame with an N-body model driven by JPL DE440s. The force model includes the Sun, eight major planets, Pluto, and first-order general relativity. Against JPL Horizons over 12 years (13 annual epochs), this integrator reproduces `(136199) Eris` from `T09` to `0.003 mas` RMS (`0.006 mas` max). It reproduces `(90377) Sedna` from `X05` to `0.002 mas` RMS (`0.003 mas` max). Optimization uses centered finite-difference Jacobians with trust-region reflective (TRF) least squares and singular value decomposition (SVD) covariance. Varying the derivative step fivefold changes April 2027 recovery positions by less than `0.0001"`.

**Lead object `H371171+H287096+H245122` spans four oppositions and 7.96 years.** Direct sky motion is measured in three 600 s DECam `VR` exposures on `2017-03-25`. Over `29.5 minutes`, the source moves `1.34"` west and `0.58"` north (`1.46"` total) across two pointings on chips `S31` and `N15`. Three additional DECam detections (`2017-03-03`, `2019-02-25`, and `2024-03-19`) and three Subaru tracklets (`2016`, `2017`, `2019`) bring the arc to 17 observations across seven nights (`2,905.89 days`). The N-body fit achieves a per-coordinate RMS (`RMS_1D`) of `0.0740"` and a maximum radial residual of `0.2466"`. That largest residual belongs to `2017-03-25` exposure `633588`, whose photometric zero point is `0.66 mag` worse than the frame ten minutes earlier. The mean DECam minus Subaru residual is `+0.047"` in RA and `−0.064"` in Dec, pointing to a small station or catalog offset.

**Second candidate `H371151+H301222+H204800` links four Subaru nights across two oppositions and adds one 2018 DECam detection.** The Subaru data span two nights in April 2016 (`H371151`) and two nights separated by 21 days in February 2017 (`H301222` and `H204800`). A converged N-body orbit fit to those 19 Subaru positions predicts a point source on `2018-05-11` (`EXPNUM 744782`, chip `S18`, 550 s `VR`) to `0.151"`. That single detection supplies the entire 2018 epoch. It sits 80 pixels from the chip edge with zero bad pixels in its `9 × 9` neighborhood. No intra-night motion is measured on 2018-05-11, so we tested those exact sky coordinates on two 2018-05-09 DECam VR frames (`EXPNUM 744039` and `744049`). Empirical forced aperture signals at that fixed sky position are −1.27σ and +0.29σ. A stationary `r = 23.98` source would produce +2.60σ and +3.67σ, so those frames reject a stationary source at 5.0σ. Including the 2018 point yields a 20-observation, 768.66-day fit with `RMS_1D = 0.1038"` and a maximum residual of 0.2919".

| Object and Ecliptic J2000 Frame | Epoch (`JD TDB`) | `a` (AU) | `e` | `i` (°) | `Ω` (°) | `ω` (°) | `M` (°) | `q` (AU) | `Q` (AU) | `P` (yr) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **`H371171+H287096+H245122` (Barycentric)** | `2457870.900471` | `46.54561 ± 0.00628` | `0.161338 ± 0.000091` | `5.78029 ± 0.00007` | `81.9226` | `125.436 ± 0.017` | `348.907 ± 0.013` | `39.03602` | `54.05519` | `317.35` |
| `H371171+H287096+H245122` (Heliocentric) | `2457870.900471` | `46.95631` | `0.168571` | `5.77762` | `81.9924` | `125.045` | `349.315` | `39.04085` | `54.87178` | `321.77` |
| **`H371151+H301222+H204800` (Barycentric)** | `2457482.964949` | `43.15884 ± 0.01293` | `0.058856 ± 0.000516` | `2.54113 ± 0.00037` | `63.9345` | `131.3 ± 5.5` | `352.1 ± 4.9` | `40.61868` | `45.69899` | `283.35` |
| `H371151+H301222+H204800` (Heliocentric) | `2457482.964949` | `43.47841` | `0.065582` | `2.53957` | `63.9935` | `130.1` | `353.2` | `40.62699` | `46.32983` | `286.69` |

Formal `1σ` uncertainties assume independent, equal `0.15"` per-coordinate measurement errors. Repeated observations on the same night share local calibration errors, so true systematic uncertainties can exceed these formal diagonals. Full state vectors and SVD covariances are stored in `summary.json`.

**Leave-one-opposition-out (LOOO) holdout tests.** For each test, we omitted an entire opposition year and refit the N-body state from a cold start. The table separates all-row median and maximum offsets from statistics evaluated at the first withheld row. For that first row, it lists the offset, pure prediction `1σ` ellipse, and Mahalanobis distance including `0.15"` measurement noise.

| Object | Omitted Year | `N` Held | All-Row Med / Max | First-Obs Offset | First-Obs Pred `1σ` | First-Obs Mahalanobis |
|---|---|---:|---:|---:|---:|---:|
| `H371171+H287096+H245122` | `2016` (`T09`) | 4 | `0.169″` / `0.253″` | `0.253″` | `0.112″ × 0.066″` | `1.36` |
| `H371171+H287096+H245122` | `2017` (`W84 + T09`) | 7 | `0.120″` / `0.290″` | `0.073″` | `0.145″ × 0.055″` | `0.38` |
| `H371171+H287096+H245122` | `2019` (`W84 + T09`) | 5 | `0.185″` / `0.282″` | `0.281″` | `0.176″ × 0.055″` | `1.24` |
| `H371171+H287096+H245122` | `2024` (`W84`) | 1 | `1.933″` / `1.933″` | `1.933″` | `1.557″ × 0.216″` | `1.30` |
| `H371151+H301222+H204800` | `2016` (`T09`) | 11 | `46.66″` / `47.03″` | `46.52″` | `74.03″ × 0.143″` | `1.14` |
| `H371151+H301222+H204800` | `2017` (`T09`) | 8 | `15.34″` / `15.54″` | `8.69″` | `36.81″ × 0.519″` | `0.28` |
| `H371151+H301222+H204800` | `2018` (`W84`) | 1 | `0.151″` / `0.151″` | `0.151″` | `8.637″ × 0.150″` | `0.49` |

For `H371151+H301222+H204800`, the forward Subaru-only prediction hits the 2018 detection within `0.151"`. The backward holdouts for 2016 and 2017 remain wide along track (`46.7"` and `15.3"`), illustrating the weak eccentricity constraint from a single 2018 exposure.

**Archival DECam astrometry, empirical noise scaling, and background checks.** Each DECam CCD was shifted to Gaia DR3 using the median offset of 61 to 88 field stars. Photometry was calibrated against 46 to 78 Pan-STARRS DR2 stars (`r` or `i` zero point scatter `0.022–0.057 mag`). Correlated background noise inflates raw aperture S/N (`r_ap = 3.5 px`, annulus `7–13 px`) relative to true sky scatter. Measuring 4,000 random full-annulus apertures on each chip gives empirical noise scale factors of `1.11` to `1.40`. The table lists raw and empirical S/N, FITS header seeing (`FWHM`), radial fit residuals, and Legacy Survey DR10 forced signals.

| Object | UTC Epoch | Exp & CCD | Filter / Exp | Seeing | Raw / Emp S/N | PS1 Mag | `(O−C)` | DR10 Forced (`g, r, z`) |
|---|---|---|---|---:|---:|---:|---:|---|
| `H371171+...` | `2017-03-03 06:45:43` | `625410 S10` | `r` / `79 s` | `1.00″` | `7.0 / 6.1` | `23.35 r` | `0.037″` | `−1.80, −2.08, −2.81` |
| `H371171+...` | `2017-03-25 06:39:18` | `633587 S31` | `VR` / `600 s` | `1.77″` | `16.9 / 12.5` | `23.26 r` | `0.036″` | `+0.32, +1.18, +0.36` |
| `H371171+...` | `2017-03-25 06:49:46` | `633588 N15` | `VR` / `600 s` | `1.86″` | `10.3 / 7.6` | `23.07 r` | `0.247″` | `+0.32, −0.37, +0.23` |
| `H371171+...` | `2017-03-25 07:08:49` | `633589 N15` | `VR` / `600 s` | `1.82″` | `16.2 / 11.9` | `23.13 r` | `0.149″` | `−1.74, −0.35, +0.98` |
| `H371171+...` | `2019-02-25 09:26:39` | `827491 S11` | `i` / `90 s` | `0.89″` | `5.1 / 4.6` | `22.94 i` | `0.105″` | `+2.60, +1.02, +2.45` |
| `H371171+...` | `2024-03-19 08:23:02` | `1283702 N27` | `VR` / `250 s` | `1.20″` | `16.5 / 12.1` | `23.09 r` | `0.040″` | `+3.42, +2.45, +0.78` |
| `H371151+...` | `2018-05-11 01:19:32` | `744782 S18` | `VR` / `550 s` | `1.36″` | `8.5 / 6.1` | `23.98 r` | `0.052″` | `+1.80, −0.05, +0.04` |

On 2024-03-19, the Legacy DR10 forced aperture shows mild positive flux (`g = +3.42`, `r = +2.45`), so a faint static background blend near 24.5–25 mag remains possible. However, the 2024-03-19 DECam source is `r = 23.09` (~0.8 mag above typical DR10 depth) and lands 1.93" from the five-year blind prediction. Fixed shifted apertures at 20", 35", and 50" triggered 1/216 times on the lead CCDs and 0/23 times on `EXPNUM 744782` (raw S/N >= 5.0, max DR10 < 3.5). The single lead trigger (`EXPNUM 633587` at 50", raw S/N 5.53) had `DR10 z = +3.38`, and the three 2017-03-25 frames share overlapping sky. For `H371151+H301222+H204800`, 23 fixed offsets place only a 12.2% upper bound per fixed aperture. Static-source rejection therefore rests on the 5.0σ 2018-05-09 fixed-sky veto.

## Measured

All 30 active Subaru (`T09`) observations come verbatim from the public MPC ITF (`astCat = PS1_DR1`). The seven archival DECam (`W84`) rows carry unique per-night tracklet codes (`JWR01A`–`JWR01D`, `JWR02A`) in strict IAU Astrometry Data Exchange Standard (ADES) 2022 files (`H371171_W84_archival_ades.psv`, `H371151_W84_archival_ades.psv`). Per-row astrometric uncertainties (`rmsRA`, `rmsDec`) combine centroid error (`FWHM / (2.355 × empirical S/N)`) in quadrature with the Gaia DR3 registration scatter. DECam `VR` magnitudes calibrated against Pan-STARRS DR2 `r` stars use `band = r` and `photCat = PS1_DR2` in MPC-80 and ADES, while the physical `VR` filter is preserved in the residual CSVs and ADES remarks.

**`H371171+H287096+H245122` astrometric residuals and Bowell (1989) `H–G` magnitudes (`G = 0.15`):**

| # | Tracklet | Stn | Cat | Filter | UTC Epoch | RA (deg) | Dec (deg) | `(O−C)_α cosδ` | `(O−C)_δ` | `r_h` (AU) | `Δ` (AU) | Mag | `H` |
|---:|---|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | `H371171` | `T09` | `PS1_DR1` | `g` | `2016-04-04 11:06:24` | `191.5274583` | `+1.1644444` | `−0.1332″` | `+0.0468″` | `39.2837` | `38.2914` | `24.5 g` | `8.59` |
| 2 | `H371171` | `T09` | `PS1_DR1` | `g` | `2016-04-04 11:10:31` | `191.5274167` | `+1.1644444` | `−0.0767″` | `−0.0361″` | `39.2837` | `38.2914` | `24.5 g` | `8.59` |
| 3 | `H371171` | `T09` | `PS1_DR1` | `g` | `2016-04-04 11:53:47` | `191.5268333` | `+1.1646944` | `−0.0090″` | `−0.0057″` | `39.2837` | `38.2914` | `24.4 g` | `8.49` |
| 4 | `H371171` | `T09` | `PS1_DR1` | `g` | `2016-04-04 13:26:27` | `191.5255417` | `+1.1651944` | `−0.0271″` | `−0.0680″` | `39.2837` | `38.2915` | `24.4 g` | `8.49` |
| 5 | `JWR01A` | `W84` | `Gaia3` | `r` | `2017-03-03 06:45:43` | `193.5965537` | `+0.2145991` | `−0.0250″` | `+0.0266″` | `39.2447` | `38.3851` | `23.35 r` | `7.37` |
| 6 | `JWR01B` | `W84` | `Gaia3` | `VR` | `2017-03-25 06:39:18` | `193.2008560` | `+0.3977529` | `+0.0314″` | `+0.0168″` | `39.2422` | `38.2576` | `23.26 r` | `7.35` |
| 7 | `JWR01B` | `W84` | `Gaia3` | `VR` | `2017-03-25 06:49:46` | `193.2007401` | `+0.3977512` | `+0.1299″` | `−0.2096″` | `39.2422` | `38.2576` | `23.07 r` | `7.16` |
| 8 | `JWR01B` | `W84` | `Gaia3` | `VR` | `2017-03-25 07:08:49` | `193.2004842` | `+0.3979150` | `+0.1472″` | `−0.0206″` | `39.2422` | `38.2575` | `23.13 r` | `7.22` |
| 9 | `H287096` | `T09` | `PS1_DR1` | `i` | `2017-04-27 09:35:31` | `192.5643333` | `+0.6488333` | `+0.0644″` | `+0.0605″` | `39.2385` | `38.3338` | `23.2 i` | `7.23` |
| 10 | `H287096` | `T09` | `PS1_DR1` | `i` | `2017-04-27 09:52:22` | `192.5640833` | `+0.6489167` | `−0.0732″` | `+0.0986″` | `39.2385` | `38.3338` | `23.2 i` | `7.23` |
| 11 | `H287096` | `T09` | `PS1_DR1` | `i` | `2017-04-27 10:09:29` | `192.5639167` | `+0.6489722` | `+0.1006″` | `+0.0327″` | `39.2385` | `38.3339` | `23.2 i` | `7.23` |
| 12 | `JWR01C` | `W84` | `Gaia3` | `i` | `2019-02-25 09:26:39` | `196.6233162` | `−1.1920359` | `−0.1028″` | `−0.0220″` | `39.1683` | `38.4034` | `22.94 i` | `6.94` |
| 13 | `H245122` | `T09` | `PS1_DR1` | `i` | `2019-04-06 08:33:54` | `195.9180000` | `−0.8709722` | `+0.0409″` | `+0.0237″` | `39.1644` | `38.1683` | `22.8 i` | `6.91` |
| 14 | `H245122` | `T09` | `PS1_DR1` | `i` | `2019-04-06 10:51:00` | `195.9160417` | `−0.8701944` | `−0.0957″` | `+0.0657″` | `39.1644` | `38.1683` | `22.8 i` | `6.91` |
| 15 | `H245122` | `T09` | `PS1_DR1` | `i` | `2019-04-06 11:10:47` | `195.9157917` | `−0.8701111` | `+0.0025″` | `−0.0323″` | `39.1644` | `38.1683` | `23.1 i` | `7.21` |
| 16 | `H245122` | `T09` | `PS1_DR1` | `i` | `2019-04-06 12:25:37` | `195.9147500` | `−0.8696667` | `+0.0242″` | `+0.0623″` | `39.1644` | `38.1683` | `22.9 i` | `7.01` |
| 17 | `JWR01D` | `W84` | `Gaia3` | `VR` | `2024-03-19 08:23:02` | `203.6341882` | `−4.4047381` | `+0.0013″` | `−0.0400″` | `39.0451` | `38.1412` | `23.09 r` | `7.15` |

**`H371151+H301222+H204800` nightly summary (full 20-row table in `H371151_H301222_H204800_residuals.csv`):**

| Night (UTC) | Tracklet | Stn | `N` | Filter / Band | Mag Range | Bowell `H` Med | Median `(O−C)` | Max `(O−C)` |
|---|---|---|---:|---|---|---:|---:|---:|
| `2016-04-02` | `H371151` | `T09` | 5 | `i` / `i` | `23.8–24.1` | `7.94` | `0.108″` | `0.237″` |
| `2016-04-04` | `H371151` | `T09` | 6 | `g` / `g` | `24.8–26.0` | `9.33` | `0.157″` | `0.292″` |
| `2017-02-02` | `H301222` | `T09` | 3 | `i` / `i` | `23.9–24.2` | `8.00` | `0.098″` | `0.188″` |
| `2017-02-23` | `H204800` | `T09` | 5 | `r` / `r` | `24.2–24.9` | `8.26` | `0.093″` | `0.138″` |
| `2018-05-11` | `JWR02A` | `W84` | 1 | `VR` / `r` | `23.98` | `7.81` | `0.052″` | `0.052″` |

## Inferred

**Orbital context.** Under the outer Solar System taxonomy of Gladman, Marsden, and VanLaerhoven (2008), `H371171+H287096+H245122` lies in the main classical Kuiper Belt sunward of Neptune's 2:1 mean-motion resonance at `47.74 AU`. Its heliocentric perihelion occurs on `2026-07-22 TDB` at `39.033 AU`, and its barycentric distance reaches a minimum on `2027-02-07 TDB` at `39.036 AU`. `H371151+H301222+H204800` has low eccentricity (`0.059`) and low inclination (`2.54°`) consistent with classical Kuiper Belt elements, near the `7:4` resonance at `43.7 AU`. Secular and resonant dynamical classifications require multi-megayear integrations and free-inclination calculations beyond the current astrometric arcs.

**Photometry and illustrative sizes.** Absolute magnitudes use the full Bowell et al. (1989) IAU `H–G` phase law (`G = 0.15`, including the low-phase `W` term). Observations in `g`, `r`/`VR`, and `i` come from different nights up to three years apart and show substantial within-night scatter. Band differences therefore mix intrinsic color with rotational lightcurves and faint-end noise. On `H371151+H301222+H204800`, the `2018-05-11` `VR` point (`H_r = 7.81`) is `0.44 mag` brighter than the `H204800` `r` median (`8.26`). That factor of `1.5` in flux could reflect rotation, faint-end selection bias, or a `VR` color term.

| Object | `H_g` Med (Range, `N`) | `H_r` Med (Range, `N`) | `H_i` Med (Range, `N`) | Diameter (`V−r = 0.25`, `p_V = 0.20–0.04`) | Diameter (`V−r = 0.50`, `p_V = 0.20–0.04`) |
|---|---|---|---|---:|---:|
| `H371171+H287096+H245122` | `8.54` (`8.49–8.59`, 4) | `7.22` (`7.15–7.37`, 5) | `7.11` (`6.91–7.23`, 8) | `96–213 km` | `85–190 km` |
| `H371151+H301222+H204800` | `9.33` (`8.73–9.93`, 6) | `8.21` (`7.81–8.76`, 6) | `7.94` (`7.70–8.04`, 8) | `61–135 km` | `54–121 km` |

**Geocentric (`500`) recovery ephemerides at `00:00 UTC`.** Predicted `r`-band magnitudes (`m_r`) use each object's Bowell `H_r` median, and `1σ` sky ellipses propagate the `0.15"` per-coordinate SVD covariance. Position angle (`PA`) is measured east of north along the major axis.

| Object | Date (`00:00 UTC`) | RA (deg) | Dec (deg) | `r_h` (AU) | `Δ` (AU) | `m_r` | `1σ` Semiaxes | PA (°) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| `H371171+...` | `2026-12-15` | `208.08440` | `−6.56586` | `39.033` | `39.599` | `23.30` | `0.35″ × 0.17″` | `115.4` |
| `H371171+...` | `2027-04-15` | `207.61662` | `−6.21977` | `39.034` | `38.036` | `23.09` | `0.35″ × 0.18″` | `114.2` |
| `H371171+...` | `2028-04-15` | `209.10487` | `−6.87988` | `39.038` | `38.041` | `23.10` | `0.45″ × 0.20″` | `114.0` |
| `H371151+...` | `2026-12-15` | `201.71554` | `−7.29255` | `40.630` | `41.115` | `24.47` | `73.8″ × 0.58″` | `113.7` |
| `H371151+...` | `2027-04-15` | `200.99728` | `−6.95715` | `40.633` | `39.631` | `24.25` | `74.7″ × 0.63″` | `113.7` |
| `H371151+...` | `2028-04-15` | `202.33913` | `−7.53983` | `40.642` | `39.640` | `24.25` | `90.0″ × 0.68″` | `113.5` |

## Confidence

`H371171+H287096+H245122` rests on direct 1.46" sky motion across three 2017 DECam frames and four oppositions spanning 7.96 years. Three opposition holdouts stay below 0.30", and the five-year blind 2024 detection (empirical S/N 12.1) lands at 1.93". Its apparition-night pattern is `1/3/2/1`, meeting routine Minor Planet Center identification rules conditional on archival DECam acceptance.

`H371151+H301222+H204800` is a candidate linkage with weaker support. Four Subaru nights across 2016 and 2017 predict a `6.1σ` empirical DECam source in May 2018 to `0.151"`. Two May 9 exposures reject a stationary source at `5.0σ`. However, a single frame `80 px` from a chip edge supplies the entire 2018 epoch. Its `VR` flux is `0.44 mag` brighter than the 2017 Subaru `r` median, and its `2/2/1` night pattern requires one more night for routine Minor Planet Center acceptance.

## Left out

- **2021 DECam `i` exposure (`H371171+H287096+H245122`, `2021-03-18`, `90 s`, `EXPNUM 974646 S7`):** Omitted because raw S/N (`4.54`) sits below `5.0` (`PS1 i = 22.88`, `DR10 g = −2.19, r = +1.11, z = −0.32`). Including it raises `RMS_1D` from `0.074"` to `0.095"` (`0.34"` residual, `2.43σ` holdout miss) while trimming the 2024 holdout offset from `1.93"` to `0.27"`.
- **2016 DECam `z` exposure (`H371171+H287096+H245122`, `2016-03-01`, `80 s`, `EXPNUM 521806 N19`):** Omitted due to raw S/N `4.75` and `DR10 z = +3.68` at the centroid. That excess could reflect a background source or DECam epoch flux inside the DR10 stack.
- **2018-05-09 and 2018-05-12 DECam `VR` frames (`H371151+H301222+H204800`):** On `2018-05-09` (`EXPNUM 744039`, `744049`, empirical `5σ` `r` limits `23.27` and `23.64`), a faint static neighbor `1.17"` cross-track contaminates the moving aperture on `N29`. Those two frames are therefore restricted to the fixed-sky veto at the May 11 position. On `2018-05-12`, the predicted position fell in an inter-CCD gap.
- **Seven excluded search candidates:** Six other ITF candidates were omitted for three-night indeterminacy, poor internal residuals, or large noncontemporaneous magnitude differences. One Rubin+Subaru candidate (`tnoa016+3199020`) shares the orbital plane and May 2025 end date of Skydex entry `GCT0465` (`gct-archive-407-tnos`) and was withheld as a probable duplicate.

## Open questions

- Does the Minor Planet Center accept the archival `W84` ADES 2022 observations (`JWR01A`–`JWR01D`, `JWR02A`) and link them to the existing Subaru `T09` tracklets?
- Will `2027` imaging of `H371151+H301222+H204800` (`m_r ≈ 24.25`, April `1σ` ellipse `74.7" × 0.63"` along `PA = 114°`) confirm its 2018 single-frame recovery and supply a multi-night third apparition?
- What are the contemporaneous `g − r` and `r − i` colors and rotational lightcurve amplitudes of both bodies?

## Reproduce

Run `python3 -O findings/code/mpc-itf-hsc-decam-kbo-links/verify.py` using only the Python 3 standard library. The script uses explicit runtime checks active under `-O`. It runs an independent barycentric two-body Kepler plus light-time propagation from exported state vectors (`summary.json`) and observer vectors (`*_residuals.csv`). That propagation independently checks all 37 observed sky positions, 3D distances, phase angles, and full Bowell (1989) `H–G` magnitudes. The script also validates the `W84` ADES 2022 syntax and headers, checks MPC-80 and CSV parity, recomputes residual statistics from the exported residuals, and verifies frontmatter elements and cutout sizes.
