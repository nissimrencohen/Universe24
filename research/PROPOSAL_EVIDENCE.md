# Evidence summary for a funding proposal (Universe24-Q research line)

_Draft, 2026-12-03 (step-4 commit: see `git log research/FINDINGS.md`; F36–F41). Fork `nissimrencohen/Universe24`, branch `research/audit`._

Every claim carries:
* a tag:
  - **VERIFIED**: measured here, reproducible from the cited commit;
  - **INFERRED**: an interpretation of verified numbers;
  - **DOCUMENTED**: from the literature or the repo's own docs;
* the commit that introduced it;
* the finding ID in `research/FINDINGS.md`.

Pre-registered hypotheses are reported with their registered verdicts, including every FAIL.

## Scope: what this is and is not

* Universe24-Q is a **separate quantum research law** in `research/qca/`. It reuses the repo's lattice, its 48 group labels (the binary octahedral group 2O) and its free transport.
  - It is **not** the repo's `capacity-scatter48` law. It never runs on, or feeds, the repo's Engine. The repo's code is unchanged (`git diff 0426970 -- universe24 docs README.md AGENTS.md` is empty).
* Nothing below shows Einstein gravity, Lorentz invariance, the Standard Model, or a Big Bang.
  - The results concern unitarity, symmetry, information spreading and single-particle dispersion.
  - The lattices are small: 8–27 cells for many-body, 125 cells for validation, and exact momentum space for one particle.

## 1. A quantum lift of the Universe24 lattice exists, with the repo's free transport as its exact classical shadow

* **VERIFIED, F21 (6e619d9).** U = S·C is local, unitary and exactly 2O-covariant on the Universe24 lattice and labels.
  - S is the repo's free transport; C is an on-site coin in the group algebra C[2O].
  - The covariant coins form a 48-parameter family, U(1)²×U(2)³×U(3)²×U(4).
  - 65,536 coins are exactly unitary over Q(√2, i), with integer-exact projectors.
  - Unitarity ≤ 2e−15; covariance under all 48 group elements ≤ 9e−14.
* **VERIFIED, F21 (6e619d9); F36 (this step).** With C = I the lift reproduces the repo's free transport bit for bit.
  In momentum space every classical band is exactly linear, ω = k·u + 2πj/6, with u along the 8 body diagonals at speed 1/√3.
* **Caveat.**
  - VERIFIED, F4/F5 (phase 1): the shadow is the repo's free-transport control, not its capacity-gated law.
  - DOCUMENTED + VERIFIED: the gate does not have a quantum counterpart here. In phase 1 the repo's headline support series was identical under free transport.
* **VERIFIED, F28 (d1f9433).** The same holds in the many-fermion lift of step 3: the shadow equals the repo's free transport exactly.

## 2. Many-body Universe24-Q scrambles close to the ideal on 27 cells

* **VERIFIED, F24 (09e5765, 185f9fa).** On 27 qubits (tet2 cell, 3³ lattice) the pattern is the Hayden–Preskill / Page pattern of a scrambler:
  - the OTOC between distant cells reaches 0.996 by t=8;
  - every single cell holds ≤ 1e−4 of 2 bits about a local initial state;
  - every region of ≥ 15 cells holds ≥ 1.86 bits.
* **Exploratory, post-hoc, F34 (d1f9433).** E's largest deviation from the Page ideal over all regions is 0.001 of the maximum.
* **VERIFIED, F24–F26.** Required caveats:
  - The step-2 **pre-registered primary hypothesis FAILED** in all five configurations. Its perturbation criterion D_y was also failed by a random-circuit control (F25).
  - Entropy saturation depends on the parameters: it fails for 4 of 8 robustness draws.
  - On 8 cells the law scrambles more slowly than a random circuit (F26).
  - The classical shadow never scrambles.
* **INFERRED, F27.** "Every cell holds the information" is rejected. What holds is the Holevo-consistent version: no single cell has it, and any region larger than half the system has it.

## 3. Conservation slows scrambling, and how much depends on density

* **VERIFIED, F29 (d1f9433).** In the number-conserving 6-port fermion law, step 2's collective encoding does **not** survive within the registered horizon (H-collective-cal FAIL in A3, A4, B6). Regions far below half the system retain information; the deviation from the ideal is still falling at t=24.
* **VERIFIED, F32 (d1f9433).** Matched qubit pair on 27 cells; the two members differ only in whether number is conserved. Times to 90% of the ideal:
  - dilute (N=3): conserving 6 / 6 vs broken 3 / 2 (recovery / OTOC);
  - half filling (N=13): 2 / 3 vs 2 / 2.

  The registered H-slowdown required "slower" at both fillings, so it **FAILED**.
* **INFERRED, F35.** Conservation is a bottleneck when few particles carry the charge, and not when the conserved sector is a large fraction of the space.
  - The 6-port law's slowness is not explained by conservation alone: free fermions are as slow (F29), and the same-law slab cannot tell the members apart (F33).
* **VERIFIED, F30.** H-conserved FAILED on its two-particle transport clause (α = 0.727, between the registered classes). Number is exact to 2e−11.

## 4. Emergent light-like propagation (step 4A, primary)

* **VERIFIED, F37.** For 200/200 generic covariant coins, the long-wavelength spectrum has 14 massless species, whose types follow the representation theory:
  - 4 Weyl cones with monopole charge ±1;
  - 6 spin-1 cones with charge ±2;
  - 4 spin-3/2-type cones.

  There are also 4 quadratic, massive-like bands.
  - Weyl and spin-1 cones are isotropic at leading order for every coin.
  - The classical shadow's √3 anisotropy falls to a median of 1.22.
* **VERIFIED, F37.** The pre-registered primary H4A-iso **FAILED** (0/200 isotropic at the 1% level): the spin-3/2-type cones are anisotropic (A up to 1.41). H4A-universal also **FAILED**: there is no single speed across species (ratios 2.75–5,010).
* **VERIFIED + INFERRED, F38.** Isotropy is a codimension-4 condition, on the 4 G3/2 clusters' couplings only.
  - An explicitly constructed coin is isotropic at leading order to 1e−7.
  - Its anisotropy reappears at finite wavelength, growing about ∝ κ to κ².
* **VERIFIED + INFERRED, F39.** Same-irrep Weyl pairs always have opposite chirality and equal speed. Each pair is a massless Dirac field with an axial quasi-energy offset, not a massive Dirac particle. No sampled coin shows a Dirac mass gap.
* **DOCUMENTED.** The qualitative picture matches D'Ariano & Perinotti (PRA 90, 062106, 2014): Weyl at small k, distorted covariance at large k. Universe24-Q adds multifold cones and multiple speeds.
* **VERIFIED, F39.** Over the whole Brillouin zone, group speeds respect the microscopic light cone (≤ 1). The fastest states move along cube axes (up to 0.90), so at short wavelength the octahedral lattice light cone, not an isotropic one, sets the limits.

### 4b. Round 5: can all species share one light cone? (pre-registered; fresh-context reviews)

* **PROVED, F42.** A sum rule follows from the symmetry: in every covariant coin, the signed first-order couplings in each
  irrep block add to zero. Consequences:
  - all 14 massless species can never share one speed;
  - the Weyl partners always have equal speed;
  - A1, A2 and E are always massive-like.
* **VERIFIED, F43.** The richest shared cone that the theorem allows exists. In a 37-dimensional family (codimension 12 of
  49 parameters), 32 of 48 states share one isotropic first-order cone. The cone was certified to 1e−14 by independent
  checks. Caveat: the solutions sit at the imposed minimum cluster separation.
* **VERIFIED, F44–F45.** The shared cone holds only for wavelengths above about 10⁴ sites (κ₁% ≈ 9e−4). Pre-registered
  real-space packets at σ_k = 0.05 **fail**: F_shell 0.84–0.87 against the 0.9 bar. **Round 5 is a null for significance
  (F46).**
* **DOCUMENTED (review).** Novelty is modest:
  - the cones follow from Wigner–Eckart;
  - the spin-3/2 family is known from multifold fermions;
  - tuning many species to one c is the known naturalness problem of emergent Lorentz invariance.

  The sum-rule theorem is the cleanest new piece.

## 5. Geometry from information (step 4B, secondary)

* **VERIFIED, F40.** In the 27-qubit step-2 law, pairwise mutual information between cells reconstructs the lattice adjacency at every t = 1…8:
  - adjacency precision 0.89–1.00 (chance 0.23);
  - Spearman ρ ≈ −0.9;
  - permutation p ≤ 1e−4.

  The pre-registered H4B-geom PASSED. H4B-late also PASSED, against our stated expectation.
  - At t = 8 the far pairs are at the Page/Haar level (8.7e−8 bits), while neighbours keep 5.5e−4 bits. The contrast grows over time.
  - The Haar control shows no readout. The classical shadow reads out adjacency but never scrambles.
* **INFERRED, F40.** This reflects the law's built-in locality, not an emergent geometry; the interpretation was registered in advance.
  - The informative, non-trivial part is that geometry stays readable, and becomes sharper, after the state has scrambled by every single-cell and far-pair measure.
  - With 3 conserved fermions (step 3, exploratory) there is no readout.

## Reproduction

| step | pre-registration | runner | outputs |
| --- | --- | --- | --- |
| 1 (F21–F22) | n/a | `experiments/e06_qca_h1.py` | `runs/E06_qca_h1/` |
| 2 (F23–F27) | `qca/PREREG_D6_step2.md` (7981e71) | `experiments/run_d6_step2.sh` | `runs/E08_qca_measure/` |
| 3 (F28–F35) | `qca/PREREG_D6_step3.md` (951777c) + addendum (543d60e, dd6e112) | `run_d6_step3.sh`, `run_d6_step3_addendum.sh` | `runs/E10`–`E14` |
| 4 (F36–F40) | `qca/PREREG_D6_step4.md` (c9ec343) | `experiments/e15_dispersion.py`; `run_d6_step4.sh` + `e16_info_geometry.py L2` | `runs/E15_dispersion/`, `runs/E16_info_geometry/` |

## What a funded next phase could test (not started)

* Whether a natural coin selection principle exists, such as a symmetry or a variational criterion, that lands on the
  codimension-12 shared-cone set (F43) and also suppresses the second-order spread that limits it to |k| ≲ 1e−3 (F44).
  Without one, a single emergent light cone needs fine tuning.
  - Tuning second-order terms directly is plausibly over-determined (review C).
  - The sum rule (F42) rules out a cone shared by all species.
* Interacting many-body dynamics with the 48-channel cell at larger sizes. This needs new numerical methods, which is why tensor networks were proposed and deferred.
* A quantum counterpart of the repo's capacity gate. It is absent from every result above.
