---
id: desi-two-white-dwarf-binary-spectra
name: First spectra for two white-dwarf binaries
batch_count: 2
short_description: First optical spectra for a pure-helium wide white-dwarf binary and a close 2.25-hour eclipsing white-dwarf pair.
claim: DESI DR1 provides the first spectroscopic classifications for two known white-dwarf binary systems lacking published spectral types in SIMBAD. WDJ021243.27-080216.23 is a pure helium DB white dwarf in a 330 AU wide binary at 119 pc, while MGAB-V3384 is a composite DA white dwarf plus active M-dwarf eclipsing binary showing an 11.3-sigma orbital H-alpha velocity shift between exposures.
claim_type: characterization
kind: white-dwarf-binary
moving: false
known_host: true
discoverer: Jacob West-Roberts (@jwestrob)
discovered_date: '2026-12-13'
credit:
  observed_by: DESI Collaboration (DESI DR1), ESA Gaia, Legacy Survey DR10, and Subaru HSC DR3
  discovered_by: Jacob West-Roberts (@jwestrob)
  measured_by: "Jacob West-Roberts (@jwestrob), with AI agents (Antigravity / Gemini, Claude, Codex)"
data:
  survey: DESI DR1 (iron)
  release: DESI DR1 public healpix coadd and individual-exposure cframe spectra, Gaia DR3, Subaru HSC DR3
  usage_rules: Public archive data (NERSC DESI DR1, ESA Gaia Archive, HSC DR3)
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 12
  survey: legacy
  blink_surveys:
  - legacy
  - ps1
  - unwise
  figure: findings/assets/desi-two-white-dwarf-binary-spectra/figure.webp
  figure_caption: 'First DESI DR1 optical spectra for two Gaia white-dwarf binaries. A: Gaia color-magnitude diagram showing both binaries alongside five blindly recovered benchmark exotic white dwarfs. B: Legacy DR10 image and DESI spectrum of WDJ021243.27-080216.23 displaying pure neutral helium absorption lines with zero hydrogen. C: Subaru HSC DR3 image and composite DA + dMe spectrum of MGAB-V3384, with an inset comparing the H-alpha emission peak across two exposures separated by 25 days (-222 +/- 20 km/s shift).'
coords:
  ra_deg: 222.081044
  dec_deg: -2.106693
  epoch_mjd: null
identifiers:
- DESI 39627740135032574
- MGAB-V3384
- WDJ144819.44-020623.85
- Gaia DR3 3650187770230022784
- DESI 39627592516506324
- WDJ021243.27-080216.23
- GALEX J021243.3-080215
- Gaia DR3 2486390515077933696
summary_rows:
- label: MGAB-V3384
  value: DA + dMe (2.25 h EB)
  dim: H-alpha shift -222 +/- 20 km/s (11.3σ) · K2 >= 111 km/s
- label: MGAB-V3384 DESI err
  value: Galaxy z = 1.646
  dim: Redrock & Mg II afterburner both misclassified it
- label: WDJ0212-0802
  value: Pure-helium DB (SNR 81.5)
  dim: 8 He I lines · H-alpha EW -0.14 A · 119 pc
- label: WDJ0212 companion
  value: 330 AU wide binary
  dim: 2.8" from VSX variable K/M star · delta-pm 0.7 km/s
- label: Blind WD controls
  value: 15+ known exotic WDs
  dim: Recovered PB 6944, PB 5224, EGGR 346 blindly
- label: Prior spectroscopy
  value: sp_type = None in SIMBAD
  dim: Absent from Manser+ 2024 EDR and Vincent+ 2024 XP
known_check:
  date: '2026-12-13'
  sources:
  - SIMBAD
  - Gentile Fusillo et al. (2021) Gaia EDR3 White Dwarf Catalog
  - El-Badry et al. (2021) Gaia Wide Binary Catalog
  - AAVSO VSX
  - Manser et al. (2024) DESI EDR White Dwarf Catalog (J/MNRAS/527/8687)
  - Vincent et al. (2024) Gaia XP White Dwarf Catalog (J/A+A/682/A5)
  - DESI DR1 MWS Stellar Parameter VAC (rvtab and sptab)
  - Skydex
  result: Both objects appear as photometric white-dwarf candidates in Gentile Fusillo et al. (2021) with sp_type = None in SIMBAD and zero entries in Manser et al. (2024), Vincent et al. (2024), or Skydex. WDJ021243.27-080216.23 is listed as a Gaia wide binary in El-Badry et al. (2021), where DESI MWS RVS failed (SUCCESS = False) and MWS SP flagged SUCCESS = 0. MGAB-V3384 is listed in AAVSO VSX as a 2.246-hour eclipsing binary (EA/WD) with zero published spectroscopy; DESI Redrock labeled it a z = 1.646 galaxy and MWS SP fit a single star.
reproduce:
  command: python3 findings/code/desi-two-white-dwarf-binary-spectra/verify.py
  files:
  - path: findings/code/desi-two-white-dwarf-binary-spectra/verify.py
    label: Public NERSC DESI DR1 verification of DB He I lines and MGAB-V3384 H-alpha RV shift
  - path: findings/code/desi-two-white-dwarf-binary-spectra/catalog.csv
    label: Measured astrometry, companion parameters, line equivalent widths, and RV shift table
  data_inputs: Public DESI DR1 (iron) main/dark healpix 17666 and 25936 coadd and cframe spectra via NERSC HTTPS, Gaia DR3, and Subaru HSC DR3.
reported_to: not yet
viewer_data:
  plot:
    mode: spectrum
    title: 'MGAB-V3384 (J1448-0206): 11.3-sigma H-alpha orbital velocity shift (-222 km/s)'
    x_label: Observed wavelength (Angstrom)
    y_label: Flux (1e-17 erg/s/cm^2/A)
    series:
    - label: 2022-04-04 exposure (+187 km/s)
      color: '#00838F'
      style: line
      points:
      - - 6548.0
        - 2.739
      - - 6548.8
        - 2.631
      - - 6549.6
        - 3.178
      - - 6550.4
        - 3.155
      - - 6551.2
        - 2.598
      - - 6552.0
        - 2.915
      - - 6552.8
        - 2.861
      - - 6553.6
        - 3.103
      - - 6554.4
        - 2.918
      - - 6555.2
        - 2.608
      - - 6556.0
        - 3.029
      - - 6556.8
        - 3.524
      - - 6557.6
        - 3.284
      - - 6558.4
        - 3.013
      - - 6559.2
        - 3.018
      - - 6560.0
        - 2.419
      - - 6560.8
        - 2.9
      - - 6561.6
        - 2.525
      - - 6562.4
        - 2.163
      - - 6563.2
        - 2.887
      - - 6564.0
        - 4.083
      - - 6564.8
        - 2.773
      - - 6565.6
        - 3.168
      - - 6566.4
        - 3.582
      - - 6567.2
        - 4.605
      - - 6568.0
        - 4.318
      - - 6568.8
        - 4.241
      - - 6569.6
        - 4.441
      - - 6570.4
        - 3.802
      - - 6571.2
        - 3.77
      - - 6572.0
        - 3.427
      - - 6572.8
        - 3.001
      - - 6573.6
        - 3.427
      - - 6574.4
        - 3.526
      - - 6575.2
        - 3.275
      - - 6576.0
        - 2.94
      - - 6576.8
        - 2.853
      - - 6577.6
        - 3.191
      - - 6578.4
        - 3.561
      - - 6579.2
        - 2.688
      - - 6580.0
        - 2.799
      - - 6580.8
        - 3.324
      - - 6581.6
        - 2.872
    - label: 2022-04-29 exposure (-35 km/s)
      color: '#DB693B'
      style: line
      points:
      - - 6548.0
        - 3.369
      - - 6548.8
        - 2.959
      - - 6549.6
        - 3.356
      - - 6550.4
        - 2.832
      - - 6551.2
        - 2.926
      - - 6552.0
        - 2.624
      - - 6552.8
        - 2.453
      - - 6553.6
        - 3.031
      - - 6554.4
        - 2.82
      - - 6555.2
        - 3.359
      - - 6556.0
        - 2.65
      - - 6556.8
        - 2.908
      - - 6557.6
        - 2.895
      - - 6558.4
        - 2.758
      - - 6559.2
        - 2.809
      - - 6560.0
        - 3.604
      - - 6560.8
        - 3.823
      - - 6561.6
        - 3.511
      - - 6562.4
        - 3.497
      - - 6563.2
        - 4.941
      - - 6564.0
        - 4.571
      - - 6564.8
        - 4.719
      - - 6565.6
        - 3.834
      - - 6566.4
        - 3.17
      - - 6567.2
        - 3.525
      - - 6568.0
        - 3.028
      - - 6568.8
        - 2.586
      - - 6569.6
        - 3.068
      - - 6570.4
        - 2.689
      - - 6571.2
        - 2.791
      - - 6572.0
        - 2.967
      - - 6572.8
        - 2.721
      - - 6573.6
        - 3.144
      - - 6574.4
        - 2.876
      - - 6575.2
        - 2.581
      - - 6576.0
        - 3.274
      - - 6576.8
        - 3.516
      - - 6577.6
        - 2.523
      - - 6578.4
        - 3.776
      - - 6579.2
        - 2.637
      - - 6580.0
        - 2.702
      - - 6580.8
        - 2.958
      - - 6581.6
        - 3.1
---

## Evidence

An unsupervised white-dwarf screen across 12,296 clean DESI DR1 spectra blindly recovered more than fifteen benchmark exotic white dwarfs. Those recoveries included magnetic, carbon, and metal polluted stars such as PB 6944, PB 5224, and EGGR 346. The same screen surfaced DESI spectra for two white-dwarf binaries that had prior photometric or variability entries yet lacked published spectral types.

- **WDJ021243.27-080216.23:** Two DESI exposures at signal to noise 81.5 reveal eight strong neutral helium absorption lines between 3,889 and 7,065 Angstroms, with equivalent widths of 3.0 to 8.8 Angstroms. Both H-alpha (-0.14 Angstroms) and calcium II K (-0.58 Angstroms) are absent, confirming a pure helium DB atmosphere. Gaia DR3 places the star 119.7 pc away and 2.8 arcseconds (330 AU) from a rotating variable K or M dwarf (Gaia DR3 2486390519371463552). Their proper motions agree within 1.2 mas/yr, or 0.7 km/s, matching a bound wide orbit. DESI's automated Milky Way Survey velocity fitter failed on this spectrum with Teff = 5,352 K, and its spectral grid pipeline flagged failure (`SUCCESS = 0`).
- **MGAB-V3384:** AAVSO VSX lists this star as a 2.246-hour eclipsing white-dwarf binary ranging from magnitude 19.6 to 21.5. Deep Subaru HSC DR3 imaging confirms an unresolved point source. DESI Redrock misclassified it as a redshift 1.646 galaxy in dark time and as a galaxy again in bright time. DESI's Mg II afterburner also misflagged it as a quasar. The DESI spectrum combines broad blue hydrogen Balmer lines from a DA white dwarf (H-delta, H-gamma, and H-beta) with red M-dwarf titanium oxide bands, Na I 8190 absorption, and sharp H-alpha emission. Between April 4 and April 29, 2022, the H-alpha emission line shifted by -221.8 +/- 19.7 km/s, an 11.3-sigma detection of orbital motion.

## Measured

| System | DESI TARGETID | Distance (pc) | Spectral Class | Binary Architecture | Key Spectroscopic Measurement | Automated DESI Output |
| :--- | :--- | ---: | :--- | :--- | :--- | :--- |
| **WDJ021243.27-080216.23** | `39627592516506324` | 119.7 | DB (pure He) | 330 AU wide binary (2.8") | 8 He I lines (EW 3.0-8.8 A); H-alpha EW = -0.14 A | MWS RVS failed; MWS SP `SUCCESS = 0` |
| **MGAB-V3384** | `39627740135032574` | 378.1 | DA + dMe | 2.246 h eclipsing binary | Broad H-delta/H-gamma/H-beta (19-24 A) + TiO + H-alpha shift -222 +/- 20 km/s | Redrock `GALAXY z = 1.646`; Mg II `QSO` |

On MGAB-V3384, Gaussian fits to the two r-arm exposure spectra place the H-alpha emission core at +186.5 +/- 16.6 km/s on 2022-04-04 and at -35.4 +/- 10.6 km/s on 2022-04-29. Complete coordinates, Gaia IDs, companion photometry, and exposure metadata are listed in `findings/code/desi-two-white-dwarf-binary-spectra/catalog.csv`.

## Inferred

On MGAB-V3384, the 222 km/s velocity change between two orbital phases sets a lower limit of 111 km/s on the M-dwarf orbital semi-amplitude. This speed matches compact post common envelope white-dwarf plus M-dwarf binaries with two hour orbits. Blue white-dwarf light dilutes the red continuum and biases the raw titanium oxide index (TiO5 = 0.802). That dilution makes the companion look warmer than the late M dwarf required to fit inside a 2.25-hour orbit.

In WDJ021243.27-080216.23, pairing a pure helium DB white dwarf with a rotating variable main sequence star at 330 AU creates a coeval benchmark for testing white-dwarf cooling ages against stellar rotation ages.

## Confidence

Very high for both spectral classifications, for the common proper motion pairing of WDJ021243.27-080216.23, and for the 11.3-sigma orbital velocity shift in MGAB-V3384.

## Left out

Three other candidate white-dwarf binaries from the same DESI run resolved into 1.5 to 2.0 arcsecond wide pairs in imaging and were set aside: DESI 39627751577096298, 39632976861989833, and 39633411316387965. One additional outlier, DESI 39633429863597296, was rejected as light bleeding from a saturated star 1.5 arcseconds away.

## Open questions

Phase resolved spectroscopy across the 2.246-hour orbit of MGAB-V3384 paired with high cadence eclipse photometry will measure full radial velocity curves and direct masses for both stars. Detailed atmospheric modeling of WDJ021243.27-080216.23 alongside a spectrum of its companion star will constrain the system metallicity and total age.

## Reproduce

Run `python3 findings/code/desi-two-white-dwarf-binary-spectra/verify.py` to stream the public DESI DR1 coadds and MGAB-V3384 exposure spectra from NERSC. The script verifies the helium line equivalent widths and reproduces the 11.3-sigma H-alpha velocity shift directly.
