---
id: gaia-dr4-euclid-planet-nine-exclusion
name: All-sky Gaia DR4 search yields zero Planet Nine candidates and models 10.9% orbit exclusion
short_description: "All-sky Gaia DR4 and 102 deg² deeper search recovers 23 known TNOs; modeled exclusion 10.9% of unmarked v3.0 orbits"
subtitle: "All-sky Gaia DR4 onboard detections · 102.3 deg² Euclid DR1-Foundation and archival search · calibrated on 70 real bodies"
claim: "A blind all-sky search of Gaia DR4 onboard detections finds zero uncataloged Planet Nine candidates and associates every recovered outer Solar System track with a cataloged Minor Planet Center body. The search excludes an estimated 10.90% of the Brown & Batygin v3.0 reference orbits unmarked by ZTF, DES, and Pan-STARRS1 flags. This estimate uses a scan-law sensitivity model scaled to the measured recovery rate of bright real trans-Neptunian objects. Tiles searched under the tested primary linker configuration contribute 4.53 of those percentage points. A complementary deeper archival search also finds zero candidates and adds minor modeled sensitivity after orbit-by-orbit deduplication. Modeled bright-orbit sensitivity is concentrated in the southern sky, where it rests primarily on the reprocessed crowded tiles, and directs future wide-field searches toward fainter trajectories and the Galactic center."
claim_type: search null and modeled exclusion limit (fraction of a published reference population)
kind: planet-nine-search-limits
moving: false
discoverer: "Jacob West-Roberts (@jwestrob)"
discovered_date: "2026-12-15"
viewer: figure
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
  - "Gaia DR4 all-sky onboard AF/XP search (3,072 HEALPix Nside=16 tiles)"
  - "Euclid DR1-Foundation Wide (159 tiles; 60 of 61 orbit-bearing completed) and Deep Fields"
  - "Brown & Batygin v3.0 unmarked reference-orbit subset (21,740 orbits)"
images:
  figure: findings/assets/gaia-dr4-euclid-planet-nine-exclusion/figure.webp
  figure_caption: "(a) Equatorial Mollweide map of the 21,740 Brown & Batygin v3.0 reference orbits unmarked by ZTF, DES, and Pan-STARRS1 flags. Teal points show orbits with modeled empirical Gaia DR4 probability at least 0.5 across the 2,010 primary uncapped tiles and 140 reprocessed crowded tiles. Purple points mark the 1,106 reference positions inside the deeper archival search footprint, and gray points mark lower-probability orbits. Ochre squares mark centers of the 11 timed-out Galactic-center tiles set to zero. The dashed curve traces the Galactic plane, and orange rings show all 23 tracks associated with Minor Planet Center bodies. (b) Gaia DR4 recovery versus apparent magnitude V. Orange points show unconditional recovery across 70 real Minor Planet Center bodies beyond 38 au with 68% Wilson intervals. Open gray squares show conditional recovery of synthetic injections with at least five detected visits. The solid teal curve traces an illustrative cadence of 20 paired and 11 single visits under the empirical 80.0% bright ceiling. The dashed teal curve shows the same cadence under the 99.5% synthetic linking ceiling, which exceeds the pooled bright real-body rate of 20 of 25. The dotted vertical line marks the half-asymptote midpoint G₅₀ = 20.45. (c) Modeled Gaia DR4 sensitivity by sky region and validation tier. Teal bars and the right-hand column show the empirical 80.0% bright ceiling. Black whiskers span its 95% Wilson bright-recovery interval. Orange triangles mark a G = V + 0.30 methane color shift. Open teal diamonds mark the 99.5% synthetic ceiling, and gray shows the prior 0.62% NSC DR2 limit."
summary_rows:
  - label: Observed null
    value: "0 uncataloged Planet Nine candidates across Gaia DR4 and 102.3 deg² deeper search"
    dim: "All 23 Gaia DR4 tracks (38.02–96.23 au, G = 17.23–20.63) associate with cataloged MPC bodies; 0/65 Gaia and 0/287 deeper-search null links"
  - label: Adopted Gaia DR4 model
    value: "10.90% of 21,740 unmarked v3.0 orbits (2,369.8 equivalent orbits)"
    dim: "2,010 primary uncapped + 140 reprocessed crowded tiles (G ≤ 20.62), empirical 80.0% bright ceiling (95% Wilson 8.29%–12.42%; 9.03% at G = V + 0.30)"
  - label: Tested primary tier
    value: "4.53% empirical (984.9 equivalent orbits) · 5.63% synthetic (1,225.0)"
    dim: "2,010 tiles searched under the tested primary linker configuration without seed truncation; 140 reprocessed crowded tiles add 6.37 percentage points without in-pass controls"
  - label: Synthetic bright ceiling
    value: "13.56% of 21,740 unmarked orbits (2,947.5 equivalent orbits)"
    dim: "Optimistic 99.5% synthetic linking ceiling (G ≤ 20.62 in reprocessed tiles; 11.23% at G = V + 0.30; 15.70% if the 11 timed-out tiles are restored)"
  - label: Deeper 102.3 deg² union
    value: "+0.03 percentage points PS1-free and Gaia-free (+6.3 equivalent orbits)"
    dim: "Euclid DR1-Foundation + SkyMapper + Legacy DR10 alone; +0.07 pp (+14.8 orbits) with multi-survey Gaia, or +0.33 pp (+71.4) with simplified PS1"
  - label: Real-body calibration
    value: "20/25 (80.0%) at V ≤ 20.5 · 1/18 (5.6%) at 20.5 < V ≤ 20.8 · 1/27 (3.7%) at 20.8 < V ≤ 21.2"
    dim: "70 cataloged MPC bodies beyond 38 au on 2017-01-01; half-asymptote midpoint G₅₀ = 20.45 (41.5%–48.0% absolute single-transit efficiency)"
reproduce:
  command: "python3 -O findings/code/gaia-dr4-euclid-planet-nine-exclusion/verify.py"
  files:
    - path: "findings/code/gaia-dr4-euclid-planet-nine-exclusion/verify.py"
      label: "Stdlib consistency verifier checking arithmetic, finite bounds, per-tile sums, and controls across the published tables (python3 -O safe)"
    - path: "findings/code/gaia-dr4-euclid-planet-nine-exclusion/gaia_dr4_tiles_3072.csv"
      label: "All 3,072 HEALPix Nside=16 sky tiles with four-way validation tier labels, workload totals, and modeled orbit sums"
    - path: "findings/code/gaia-dr4-euclid-planet-nine-exclusion/gaia_dr4_active_orbits.csv"
      label: "All 3,976 unmarked Brown & Batygin v3.0 orbits with nonzero rounded nominal or methane-color Gaia DR4 modeled probability"
    - path: "findings/code/gaia-dr4-euclid-planet-nine-exclusion/euclid_multisurvey_orbits_1106.csv"
      label: "All 1,106 reference orbits inside the deeper archival search with PS1-free, Gaia-free, and full simplified union columns"
    - path: "findings/code/gaia-dr4-euclid-planet-nine-exclusion/recovered_outer_ss_23.csv"
      label: "Fitted epochs, distances, magnitudes, internal 2D RMS residuals, and MPC association separations for all 23 Gaia DR4 tracks"
    - path: "findings/code/gaia-dr4-euclid-planet-nine-exclusion/real_tno_calibration_70.csv"
      label: "All 70 cataloged MPC bodies beyond 38 au (V ≤ 21.2 on 2017-01-01) and their blind all-sky recovery outcomes"
    - path: "findings/code/gaia-dr4-euclid-planet-nine-exclusion/null_and_injection_controls.csv"
      label: "Archived Gaia DR4 (65 runs across 25 regions) and deeper-search (287 runs) null tallies, injection subtotals, and alert kinematics"
  data_inputs: "ESA Gaia DR4 AllSourceAstrometry, OnboardDetectionAfXp (all-sky search), onboard_sso_af_detection (deeper archival search), CommandedScanLaw, GaiaGap, and sso_alerts; ESA Euclid DR1-Foundation MER Wide and Vis-Stk-Catalog; Pan-STARRS1 DR2; SkyMapper DR4; Legacy Surveys DR10 DECam; JPL Horizons DE440s and L2 ephemerides; Minor Planet Center Distant.txt and Isolated Tracklet File; Planet Nine reference population v3.0 (Brown & Batygin 2021, 2022; Brown 2023; Brown et al. 2024; CaltechDATA 10.22002/8fjad-x7y61)."
credit:
  observed_by: "ESA Gaia (DPAC; Gaia DR4), ESA Euclid Consortium (Euclid DR1-Foundation), Pan-STARRS1, SkyMapper DR4, CTIO/DECam (Legacy Surveys DR10), and Minor Planet Center contributors"
  measured_by: "Jacob West-Roberts (@jwestrob), with AI agents (Antigravity / Gemini, Claude, Codex)"
  found_by: "Planet Nine hypothesis and v3.0 reference population: M. E. Brown and K. Batygin (Brown & Batygin 2021, 2022; Brown 2023; Brown et al. 2024). Earlier survey exclusions: ZTF (Brown & Batygin 2022), DES (Belyakov et al. 2022; Bernardinelli et al. 2022), and Pan-STARRS1 (Brown et al. 2024; independent simulator analysis by Holman et al. 2025). Prior Skydex Planet Nine exclusion maps: M. Coll (planet9-galactic-plane-exclusion-2026-12-11, Galactic-plane PS1, joint DECam/PS1, WISE, and IRAS–AKARI null) and V. Mathur (nsc-dr2-planet-nine-reference-orbit-exclusion, 2026-12-13, 0.62% NSC DR2 exclusion plus blind Eris recovery and a 4.46 deg² Gaia DR4 test box). This all-sky Gaia DR4 and deeper archival search: Jacob West-Roberts (@jwestrob)."
data:
  survey: "Gaia DR4 + Euclid DR1-Foundation + Pan-STARRS1 DR2 + SkyMapper DR4 + Legacy Surveys DR10"
  release: "Gaia DR4 (Dec 2026); Euclid DR1-Foundation; PS1 DR2; SkyMapper DR4; Legacy Surveys DR10"
  usage_rules: "Public archival catalogs; derived per-tile, per-orbit, recovery, calibration, and control summary tables are attached in findings/code/gaia-dr4-euclid-planet-nine-exclusion/."
known_check:
  date: "2026-12-15"
  sources:
    - "Brown & Batygin (2022), Belyakov et al. (2022), Bernardinelli et al. (2022), Brown et al. (2024) (v3.0 reference population exclusion flags), and Holman et al. (2025) (independent Pan-STARRS1 survey simulator on the same 100,000-orbit population)"
    - "Minor Planet Center Distant.txt (9,558 orbits; all 23 Gaia DR4 tracks matched within 7.5–210.8 arcsec at 2017.0, median 83.6 arcsec, under a 600 arcsec and 12% distance threshold before invoking fallback services)"
    - "Skydex findings archive checked 2026-12-15, including V. Mathur (nsc-dr2-planet-nine-reference-orbit-exclusion, 0.62% NSC DR2 exclusion and 43/56 = 76.8% modeled bright-orbit exclusion in a 4.46 deg² Gaia DR4 box) and M. Coll (planet9-galactic-plane-exclusion-2026-12-11, Galactic-plane PS1, DECam/PS1, WISE, and IRAS–AKARI null)"
  result: "Zero uncataloged Planet Nine candidates across the all-sky Gaia DR4 and 102.3 deg² deeper archival searches. A separate MPC Isolated Tracklet File search from the same campaign is outside this exclusion claim. All 23 Gaia DR4 tracks associate with cataloged Minor Planet Center bodies. Modeled exclusion fractions apply specifically to the 21,740 Brown & Batygin v3.0 orbits unmarked by ZTF, DES, and Pan-STARRS1 flags and are not stacked with Mathur (2026) or Holman et al. (2025) without orbit-level deduplication."
---

## Evidence

### All-sky Gaia DR4 outer Solar System search

An all-sky blind moving-object search of Gaia DR4 onboard detections across all 3,072 HEALPix tiles (41,252.96 deg²) finds zero uncataloged Planet Nine candidates. The sweep recovers 23 unique outer Solar System trajectories, and all 23 associate with cataloged Minor Planet Center bodies. To isolate moving sources from stationary stars, we masked multi-semester catalog stars from `AllSourceAstrometry` and bright-star diffraction halos before streaming the revolution-ordered `OnboardDetectionAfXp` archive. Linking used exact JPL Horizons barycentric state vectors for Gaia at L2, inverse-distance linear search grids from 38 to 1,550 au, and a Keplerian orbit fitter with iterative light-time correction.

Every one of the 23 deduplicated Gaia DR4 tracks matches a cataloged outer Solar System body in Minor Planet Center `Distant.txt` within 7.5 to 210.8 arcsec at 2017.0, with a median separation of 83.6 arcsec. Fitted barycentric distances span 38.02 to 96.23 au, and median onboard magnitudes span G = 17.23 to 20.63. Internal 2D Keplerian orbit residuals span 61.1 to 118.2 mas, with a median of 72.5 mas. Recoveries include distant faint benchmarks such as Eris at 96.23 au and Sedna at 86.03 au at G = 20.63. Crowded Galactic-plane recoveries include Quaoar at Galactic latitude 4.89° and (307261) Mani directly on the Galactic equator at latitude 0.23° and G = 20.34. A separate check of the 1,718 archived Gaia DR4 `sso_alerts` entries containing 5,910 observations confirms that all 298 alerts spanning more than one day moved at first-to-last mean rates of at least 7.13 arcsec per hour.

Tile-level processing separates the sky into four distinct validation tiers. In the primary all-sky sweep, 2,010 HEALPix tiles fell below the 10,000 paired-visit seed cap and completed under the tested primary linker configuration without seed truncation. Among the remaining 1,062 crowded tiles exceeding 10,000 total paired visits, 911 held zero bright unmarked Planet Nine reference orbits at V ≤ 21.0 and carry zero modeled weight. The other 151 crowded tiles each held at least one bright unmarked orbit. A dedicated reprocessing pass without a paired-visit seed cap searched 150 to 1,550 au down to G ≤ 20.62, reaching 68,001 bright paired seeds per tile under internal limits of 600 proposals per grid and 120 final fits. That pass completed 140 of those 151 crowded tiles with zero candidates, and 98% of their modeled weight sits within 30° of the Galactic center. The final 11 Galactic-center tiles hold 561 unmarked orbits, including 436 with V ≤ 20.4. Those 11 tiles timed out during reprocessing and receive zero exclusion probability in all adopted totals.

### Real-body calibration, missed bright controls, and null tests

Empirical testing against cataloged outer Solar System bodies establishes a bright recovery rate of 80.0% and a steep faint dropoff near G = 20.45. We evaluated all 70 cataloged Minor Planet Center bodies beyond 38 au with estimated opposition magnitude V ≤ 21.2 on January 1, 2017. At V ≤ 20.5, the blind Gaia DR4 sweep recovered 20 of 25 bodies, or 80.0% with a 95% Wilson interval of 60.9% to 91.1%. Recovery fell to 1 of 18 (5.6%) at 20.5 < V ≤ 20.8 and 1 of 27 (3.7%, Sedna) at 20.8 < V ≤ 21.2. The 23rd recovered track, (482824) 2013 XC26, was fitted at 38.05 au at epoch 2015.17 and moved inward to 37.65 au by January 1, 2017, placing it sunward of the 38 au calibration cutoff.

Five bright cataloged bodies at V ≤ 20.5 were absent from the blind all-sky list: (28978) Ixion, (136108) Haumea, (55636) 2002 TX300, (444030) 2004 NT33, and (308193) 2005 CB79. Individual loss mechanisms remain hypotheses, as no per-detection rejection ledger is archived for these five misses. Both Ixion and Haumea lay in tiles exceeding the initial 10,000-pair seed cap. Ixion sits in tile 1803, which later completed the 150 au reprocessing pass above Ixion's 39.8 au distance. Haumea's tile contained 29,930 paired visits, and Haumea was independently recovered from 28 Gaia DR4 detections in our deeper archival control table. Fast orbital motion near tile boundaries and tile-ownership deduplication provide additional candidate explanations for the sub-45 au misses. We scale our adopted bright-end exclusion probability to the measured 80.0% real-body recovery rate instead of adopting the unscaled 99.5% synthetic linking ceiling. For context, Varun Mathur's 4.46 deg² Gaia DR4 test box independently modeled 43 of 56 (76.8%) bright unmarked reference orbits as excluded, a distinct modeled quantity that likewise falls well below unity.

In pre-scale synthetic validation of the primary linker configuration, we injected 500 Brown & Batygin v3.0 orbits into live Gaia DR4 orphan backgrounds. The linker recovered 423 of 493 orbits with at least five detected visits, giving 85.8% conditional linking recall. Recovery reached 376 of 376 at V < 20.5, 47 of 73 (64.4%) at 20.5 ≤ V < 20.8, and 0 of 44 at V ≥ 20.8. Across 65 archived Gaia DR4 null realizations using reversed L2 parallax and permuted visit epochs across 25 sky regions, the primary linker produced zero false tracks. Those 65 realizations comprise five pre-scale fields with five runs each plus 20 production tiles with two runs each. The 20 production tiles include nine inside the 2,010 primary uncapped tiles, ten inside the dense zero-weight tier, and one timed-out Galactic-center tile with 7.14 million orphans in the null run. All ten planned null runs for the 140 reprocessed crowded tiles were assigned to tiles that timed out. Those 140 reprocessed tiles therefore lack in-pass null and injection controls and are reported both separately and combined with the 2,010 primary uncapped tiles.

### Deeper 102.3 deg² Euclid DR1-Foundation and archival search

To test sensitivity past Gaia DR4's faint cutoff, we ran a complementary moving-object search across approximately 102.3 deg². That search combined ESA Euclid DR1-Foundation with Pan-STARRS1 DR2, SkyMapper DR4, Legacy Surveys DR10 DECam, Gaia DR4 `onboard_sso_af_detection`, and the Minor Planet Center Isolated Tracklet File. We processed 159 Euclid DR1-Foundation Wide tiles spanning roughly 42.9 deg², completing 60 of 61 orbit-bearing tiles that cover 84 of 85 targeted unmarked orbits. We also searched 120 overlapping archival multi-survey circles covering a unique spherical union of 59.40 deg². That union spans 41.58 deg² in the northern aphelion peak holding 798 unmarked orbits and 17.82 deg² in the southern zone below Declination −30° holding 224 unmarked orbits. Three untouched multi-epoch Euclid Deep Fields, EDF-Fornax, EDF-N-Core, and EGS-Core, contributed 57 visits and 12,502 static-vetoed detections separately. DECam input was restricted to Legacy Surveys DR10 single-exposure bands yielding 0.0 DECam-only equivalent orbits, because NOIRLab Astro Data Lab was offline during execution.

All three deeper channels produced zero surviving Planet Nine candidates and zero false links across 287 archived null realizations. Those nulls span 159 Euclid Wide tiles, 3 Euclid Deep Fields, 120 multi-survey units, and 5 pre-scale realizations. Injecting synthetic five-to-seven-night tracks directly into the 120 live multi-survey catalogs gave conditional linking recall of 155 of 240, or 64.6% with a 95% Wilson interval of 58.3% to 70.4%. Pre-scale multi-survey tests at a looser 0.35 arcsec residual cut recovered 299 of 335 orbits (89.3%).

Orbit-by-orbit reconciliation across all 1,106 unique deeper-search orbits shows a modest non-overlapping increment once shared Gaia DR4 and Pan-STARRS1 data are removed. Joining the two tables by orbit ID confirms exact identity in magnitude and distance, with zero orbits in the 11 timed-out Galactic-center tiles. Under the conservative lower-bound union `max(P_Gaia, P_deep)`, 126.2 of the 197.7 harmonized deeper-model equivalent orbits (63.9%) overlap orbits already covered by the adopted empirical Gaia DR4 model. On the unclipped synthetic Gaia basis, maximum overlap reaches 127.2 of 197.7 equivalent orbits (64.4%) under the harmonized model and 127.0 of 215.8 equivalent orbits (58.8%) under the conservative as-run model. Disabling both Pan-STARRS1 and Gaia inside the deeper model leaves **+6.3 equivalent orbits (+0.03 percentage points)** purely from Euclid DR1-Foundation, SkyMapper DR4, and Legacy Surveys DR10. Removing those two surveys avoids re-crediting orbits that survived Brown et al. (2024) and avoids transferring our all-sky calibration to the preselected `onboard_sso_af_detection` catalog. Disabling Pan-STARRS1 while retaining the multi-survey Gaia channel yields **+14.8 equivalent orbits (+0.07 percentage points)** against the adopted empirical Gaia baseline and +14.2 against the synthetic baseline. Retaining the full simplified eight-night Pan-STARRS1 model adds **+71.4 equivalent orbits (+0.33 percentage points)** against the empirical baseline and +70.8 against the synthetic baseline.

## Measured

### Modeled exclusion hierarchy across validation tiers and sensitivity cases

All fractions use the 21,740 Brown & Batygin v3.0 reference orbits unmarked by the ZTF, DES, and Pan-STARRS1 flags as denominator. Cumulative percentages add the 78,260 previously flagged v3.0 orbits out of 100,000 and are not stacked with Mathur (2026) or Holman et al. (2025). Uncertainty is driven by systematic calibration choices. These are the bright ceiling, the reprocessed crowded-tile controls, and planet color, which exceed finite-sample counting scatter.

| Model tier and assumptions | Sky and control basis | Equivalent orbits | % of 21,740 unmarked | Systematic bracket or increment | Cumulative % of 100,000 |
|---|---|---:|---:|---:|---:|
| **Adopted Gaia DR4 empirical bright ceiling (G = V)** | **2,010 primary uncapped + 140 reprocessed crowded tiles (G ≤ 20.62)** | **2,369.8** | **10.90%** | **95% Wilson 8.29%–12.42%** | **80.63%** |
| Gaia DR4 empirical ceiling, methane color (G = V + 0.30) | 2,010 primary uncapped + 140 reprocessed crowded tiles (G ≤ 20.62) | 1,963.4 | 9.03% | −1.87 pp vs. G = V | 80.22% |
| **Gaia DR4 tested primary tier only (empirical 80.0% ceiling)** | **2,010 primary uncapped tiles (tested linker configuration)** | **984.9** | **4.53%** | **95% Wilson 3.45%–5.16%; methane (+0.30) 3.68%** | **79.24%** |
| Gaia DR4 tested primary tier only (synthetic 99.5% ceiling) | 2,010 primary uncapped tiles (tested linker configuration) | 1,225.0 | 5.63% | Methane (+0.30) 4.58% | 79.48% |
| Reprocessed crowded-tile contribution alone | 140 reprocessed crowded tiles (G ≤ 20.62; no in-pass controls) | 1,384.9 | 6.37% | 7.92% at synthetic 99.5% ceiling | — |
| Gaia DR4 synthetic bright ceiling (99.5%, G = V) | 2,010 primary uncapped + 140 reprocessed crowded tiles (G ≤ 20.62) | 2,947.5 | 13.56% | Methane (+0.30) 11.23%; unclipped 13.61% | 81.21% |
| Gaia DR4 full-sky model scenario (restoring 11 timed-out tiles) | All 3,072 tiles (synthetic 99.5% ceiling) | 3,414.0 | 15.70% | 12.63% at empirical 80.0% ceiling | 81.67% |
| Combined union: PS1-free and Gaia-free deeper search | Adopted Gaia DR4 ∪ Euclid + SkyMapper + DR10 | 2,376.1 | 10.93% | +6.3 orbits (+0.03 pp; +0.03 pp vs. synth.) | 80.64% |
| Combined union: PS1-free deeper search (with multi-survey Gaia) | Adopted Gaia DR4 ∪ PS1-free deeper model | 2,384.6 | 10.97% | +14.8 orbits (+0.07 pp; +0.07 pp vs. synth.) | 80.64% |
| Combined union: full simplified deeper model (with PS1) | Adopted Gaia DR4 ∪ full simplified deeper model | 2,441.2 | 11.23% | +71.4 orbits (+0.33 pp; 13.88% synth., methane 11.60% unclipped) | 80.70% |
| *Prior comparator: NSC DR2 (Mathur 2026)* | *772 deg² (1.87% sky)* | *135* | *0.62%* | *90% interval 0.52%–0.76%* | *78.40%* |

### Regional Gaia DR4 model breakdown (2,010 primary uncapped plus 140 reprocessed crowded tiles, G ≤ 20.62)

| Subset of 21,740 unmarked orbits | Subset size | Empirical 80.0% ceiling (G = V) | Empirical methane shift (G = V + 0.30) | Synthetic 99.5% ceiling (G = V) | Primary 2,010 tiles only (empirical) |
|---|---:|---:|---:|---:|---:|
| Bright orbits (V ≤ 20.4) | 3,108 | 2,137.6 (68.78%) | 63.16% | 2,658.6 (85.54%) | 868.8 (27.95%) |
| Deep South (Declination below −30°) | 1,976 | 1,020.2 (51.63%) | 44.59% | 1,268.9 (64.21%) | 727.5 (36.82%) |
| Galactic latitude within 20° of plane | 8,791 | 1,247.8 (14.19%) | 11.86% | 1,551.9 (17.65%) | 14.8 (0.17%) |

## Methods and key limitations

The observed zero-candidate outcome, the 23 tracks associated with Minor Planet Center bodies, and the 0/65 Gaia and 0/287 deeper-search null realizations stand directly on the archived search outputs. Converting that null search into a population exclusion fraction rests on explicit modeling choices with six material limitations:

1. **Bright-end efficiency and empirical versus synthetic calibration:** The upstream Gaia DR4 model assigned a 99.5% bright linking efficiency derived from synthetic orbits injected after source cleaning. Real bright Minor Planet Center bodies were instead recovered 20 of 25 times (80.0%). Our adopted 10.90% figure scales the model to that measured 80.0% real-body rate, while the unscaled 13.56% synthetic ceiling serves as an upper model case.
2. **Uncontrolled reprocessed crowded tiles and seed-edge sensitivity:** More than half of the adopted total, 1,384.9 of 2,369.8 equivalent orbits or 6.37 percentage points, comes from 140 reprocessed crowded tiles where planned null runs timed out and no in-pass synthetic injections ran. Those reruns also enforce limits of 600 proposals per grid and 120 final fits and stop paired seeding at G ≤ 20.62. We remove the 10.8 synthetic-model equivalent orbits fainter than G = 20.62 in those tiles. Another 55.6 empirical (69.1 synthetic) equivalent orbits sit between V = 20.50 and 20.62, where per-transit photometric scatter can push visits past the 20.62 seed edge.
3. **Fixed-epoch scan-law geometry and transit-efficiency fit:** The upstream Gaia sensitivity code evaluates `CommandedScanLaw` crossings at each orbit's static 2018.4 reference coordinate rather than along its moving L2-parallax trajectory. At the nearest reference orbit, parallax reaches a 0.33° semiamplitude against a 0.35° cross-scan half-width, and the dynamic program also omits the observed-arc cut. In addition, the upstream single-transit efficiency fit has half-asymptote midpoint G₅₀ = 20.449 and width w = 0.106, yielding 41.5% to 48.0% absolute single-transit probability across Galactic latitude bins. That fit scaled trial exposures using recovered arcs for detected bodies while retaining full cone exposures for missed bodies.
4. **Planet color between Gaia G and Johnson V:** Brown & Batygin tabulate Johnson V magnitudes, whereas Gaia detects in broad optical G using onboard Star Mapper estimates. Cold giant-planet atmospheres near 40–50 K may undergo methane condensation (Fortney et al. 2016) or retain red methane absorption bands that make a planet fainter in G than in V. We report G = V + 0.30 (9.03% empirical, 11.23% synthetic) as a sensitivity test rather than a hard bound. We omit red icy-body shifts of G = V − 0.20 from the Planet Nine bracket because no synthetic passband convolution was run.
5. **Simplified deeper-search exposure model and separate Gaia catalog:** The deeper archival search model assigned capped field-level night counts of eight Pan-STARRS1, seven SkyMapper, and 22 Gaia nights instead of position-specific exposure histories. It also queried Gaia's preselected `onboard_sso_af_detection` catalog, which applies different selection criteria from `OnboardDetectionAfXp`. In Euclid Wide, 42 of the 84 targeted orbits have 2016 coordinates outside the 0.42° archival search cone. Removing both Pan-STARRS1 and Gaia leaves +6.3 equivalent orbits (+0.03 percentage points), of which 5.9 lie in the Euclid Wide zone and remain subject to that archival cone mismatch. The +71.4-orbit full simplified model largely reflects Pan-STARRS1 re-crediting on orbits that survived Brown et al. (2024), including 1.25 equivalent orbits fainter than V = 22.
6. **Reference-population scope and archival verification boundary:** Excluded fractions refer specifically to the 21,740 Brown & Batygin v3.0 orbits unmarked by ZTF, DES, and Pan-STARRS1 flags. Holman et al. (2025) independently modeled Pan-STARRS1 completeness on the same 100,000-orbit population without combining flags. Upstream streaming totals, `GaiaGap` intervals, and the maximum-likelihood transit fit are archived in upstream reports rather than re-run by `verify.py`.

## Reproduce

Run the standalone standard-library consistency verifier against the six attached CSV tables. Behavior is identical with Python assertions disabled via `-O`:

```bash
python3 -O findings/code/gaia-dr4-euclid-planet-nine-exclusion/verify.py
```

In the attached tile and orbit tables, the four `tile_tier` codes map directly to the sky tiers in the text: `nat_uncapped` denotes the 2,010 primary uncapped tiles, `bulge_rerun_2062` denotes the 140 reprocessed crowded tiles, `dense_no_bright_p9` denotes the 911 crowded zero-weight tiles, and `timeout_zeroed` denotes the 11 timed-out Galactic-center tiles. The verifier checks finite numerical ranges, distinct catalog identities across all 23 associations, 2013 XC26 epoch chronology, per-tile orbit reconciliation across all 3,072 tiles, cross-table orbit identity across all 1,106 deeper-search orbits, all empirical and synthetic model totals, true Pan-STARRS1-free and Gaia-free union increments, and all archived null and injection control tallies directly from the attached CSV files.
