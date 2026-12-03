# PRE-REGISTRATION: D6 step 4 (owner's redefinition, 2026-12-03)

Written and committed **before any step-4 measurement**. It replaces the earlier "step 4 = tensor
networks" plan, which the owner did not approve. Both tests are on the SEPARATE research law
Universe24-Q (`research/qca/`), never on the repository's `capacity-scatter48` Engine.

* **4A (primary):** emergent light-like propagation in the single-particle sector.
* **4B (secondary):** geometry from information, i.e. pairwise mutual information vs lattice distance.

Negative results are reported in full. Criteria below are not changed after measurement; any
deviation is appended as a dated note, with the reason, and never silently.

---

## 4A. Single-particle dispersion of Universe24-Q (PRIMARY)

### Model (as in step 1, `qca/u24q.py`, F21)

The state is ψ(g, x): g ranges over the 48 labels of 2O, x over the cubic lattice. One update is U = S·C:

* C is an on-site coin in the group algebra C[2O] (right convolution). It is 2O-covariant by construction.
* S is the repo's free transport: label g moves by its face vector n_g and becomes g·T (T = `TURN`).

For a plane wave ψ(g, x) = φ_g e^{ik·x}, one update gives the 48×48 matrix

    U(k) = P_T · D(k) · C,    D(k) = diag_g exp(−i k·n_g),    P_T |g> = |g·T>.

Quasi-energies ω are defined by eigenvalues e^{−iω}, and the group velocity is ∂ω/∂k. Everything is exact
linear algebra on 48×48 matrices, with no lattice-size or memory limit.

### Validation (must pass before any hypothesis is scored)

* V1: U(k) applied to φ equals `u24q.step` applied to the plane wave on a periodic L = 5 lattice for every
  allowed k = 2πm/5. Tolerance 1e−12.
* V2: unitarity of U(k) ≤ 1e−12 on the k-grid.
* V3: covariance. For every 2O element q, U(R_q k) = Λ_q U(k) Λ_q^{-1}, with Λ_q the left label permutation. Tolerance 1e−12.
* V4: classical shadow (C = I). Every band is exactly linear, ω = k·u + 2πj/6, with u ∈ {(±1, ±1, ±1)/3}.
  This is the √3 zigzag of F22 and GAPS G5. Tolerance 1e−12.
* V5: the first-order (linear-in-k) effective generator below matches finite-difference eigenphase slopes
  to 1e−6 at |k| = 1e−5.

### Theory, stated before computing (representation-theory predictions)

U(0) = R_T·C lies in the right group algebra. Under the left 2O action, the 48-dim label space is the regular representation.
So the k = 0 eigenvalues come in multiplets ("clusters") whose degeneracy is the dimension of a 2O irrep:

* A1 and A2 (1-dim);
* E, E1/2, E5/2 (2-dim);
* T1, T2 (3-dim);
* G3/2 (4-dim).

Irrep ρ contributes d_ρ clusters, for a generic coin.

Write U(k) ≈ U(0)(1 − i k·V). For a cluster with orthogonal projector Q, first-order degenerate
perturbation theory gives δω = eigenvalues of H₁(k) = Q (k·N′) Q. Here N′ = P_T N P_T^{-1} and N = diag(n_g).
A linear term needs the vector irrep T1 in ρ ⊗ ρ̄. Predictions:

| cluster irrep | T1 in ρ⊗ρ̄ | prediction at small k |
| --- | --- | --- |
| A1, A2 | 0 | no linear term (quadratic, "massive-like") |
| E | 0 | no linear term (quadratic) |
| E1/2, E5/2 | 1 | Weyl cone ±v·|k|, **isotropic at linear order** for every coin |
| T1, T2 | 1 | spin-1 cone {+v, 0, −v}·|k|, **isotropic at linear order** for every coin |
| G3/2 | 2 | two independent couplings: **anisotropic in general**, isotropic only on special lines |

The microscopic light cone is the octahedron |x|+|y|+|z| ≤ t. Its maximal speed is 1 along an axis and
1/√3 along a body diagonal. So any isotropic emergent speed is at most 1/√3.

### Coins tested (fixed now)

* **Generic family (primary sample):** `random_covariant_coin(seed)` for seeds 4000–4199 (200 coins, not used before).
* **Exact central-phase coins:** the 64 coins of E06 (`rng(6)` phase sets).
* **Step-1 coins:** C_z, `random_covariant_{0,1,2}` (seeds 100–102).
* **Control:** the classical shadow C = I.

### Metrics (fixed now)

* **Clusters.** k = 0 eigenvalues of U(0) are grouped when their phases differ by < 1e−8. Each cluster's irrep content is
  identified from its character under the left 2O action.
* **Linear or not.** A cluster is *linear* if max over directions of ‖H₁(k̂)‖ ≥ 1e−6; otherwise *non-linear*.
* **Directions.** Primary: 4,000 Fibonacci-sphere directions, plus the 3 axis, 6 face-diagonal and 4 body-diagonal directions.
  The axis, face-diagonal and body-diagonal values are also reported separately, as requested.
* **Front speed of a linear cluster m in direction k̂:** c_m(k̂) = max_b |s_{m,b}(k̂)|, with s_{m,b} the eigenvalues of H₁(k̂).
* **Isotropy metric:** A_m = max_k̂ c_m / min_k̂ c_m. The classical shadow gives √3 (prediction V4).
* **Band-resolved check (reported, not a criterion):** the same ratio for every band of the cluster that is not identically zero.
* **Chirality:** the Berry-monopole charge of each band of each linear spinor or vector cluster. It is computed as the Chern number on a
  sphere around k = 0 from H₁ (Fukui–Hatsugai–Suzuki lattice method, 40×80 grid), and must be an integer to 1e−6.

### Hypotheses and pass rules (fixed now)

**H4A-lin (massless modes exist).** PASS iff in ≥ 95% of the 200 generic coins every E1/2 and E5/2 cluster is
linear, with spectrum ±v (|s₁ + s₂| ≤ 1e−9 at every direction) and monopole charge ±1.

**H4A-iso (PRIMARY: isotropic long-wavelength propagation).** For a coin, the long-wavelength limit is
*isotropic* iff A_m ≤ 1.01 for **every** linear cluster.
PASS iff ≥ 95% of the 200 generic coins are isotropic.
Pre-stated expectation: **FAIL**, because G3/2 clusters are generically anisotropic.

**H4A-universal (a single "speed of light").** For a coin, the linear clusters are *universal* iff all their isotropic front
speeds agree within 1% (max/min ≤ 1.01). PASS iff ≥ 95% of generic coins are universal.
Pre-stated expectation: **FAIL**. Different clusters have different speeds, which is not Lorentz-like.

**ID4A (which mixing parameters give isotropy; identification, scored but not a pass/fail on the law).**

1. Decompose H₁ of each G3/2 cluster on the two-dimensional space of equivariant couplings, with an angle θ.
   Find the isotropic set {θ : A(θ) ≤ 1.01} by a 3,600-point scan.
2. State the coin conditions: each G3/2 cluster's right eigenvector must give θ in that set.
3. Construct at least one coin satisfying them, by minimising Σ_m max(0, A_m − 1) over the G3/2 block of the
   coin with 20 random restarts and the other blocks fixed at seed 4000.
4. Report whether max_m A_m ≤ 1.001 is reached.
5. Check that its finite-k anisotropy grows with |k|. The fit exponent p of (A(κ) − 1) ∝ κ^p over κ ∈ [0.01, 0.1] is reported.

**Massive / Dirac classification (descriptive, fixed now).**

* Non-linear clusters are reported with their second-order (finite-difference) curvature as "quadratic / massive-like".
* A *Dirac-like* pair is two linear spinor clusters of opposite chirality with quasi-energy separation |Δω| < 0.1. Its "mass" is |Δω|/2.
  We report, for every generic coin, the smallest |Δω| over opposite-chirality spinor pairs.
  We also report the hybridised 4-band dispersion along the axis for the closest pair across the sample.
* A massless Dirac point (|Δω| < 1e−6) is expected only on a fine-tuned set.

**Finite-k behaviour (descriptive).**

* For each linear cluster of the step-1 coins, the bands are followed continuously from k = 0 along the axis, face-diagonal and body-diagonal directions,
  for κ ∈ {0.01, 0.03, 0.1, 0.3, 1.0}. We report the group-velocity anisotropy vs κ.
* For each generic coin we report the Brillouin-zone dispersion on a 24³ grid: bandwidths, max |∇ω| (must be ≤ 1 per axis
  component by the light cone), and the fraction of the zone where any band has |∇ω| > 1/√3.

**Comparisons.**

* The classical shadow: √3 anisotropy and exactly linear bands.
* Known QCA results (DOCUMENTED, literature, not re-derived here): D'Ariano & Perinotti, "Derivation of the Dirac
  equation from principles of information processing", Phys. Rev. A 90, 062106 (2014), arXiv:1306.1934.
  - There, Weyl automata from minimal assumptions give the Weyl equation at small k.
  - Coupling two Weyl automata gives Dirac's equation for small k and small mass.
  - Lorentz covariance is distorted at large k.

  Here the cell is 48-dimensional with a fixed transport, not a minimal 2-dimensional cell, and the cube group
  replaces their isotropy assumption. Any agreement is qualitative.

### Code and outputs

`research/qca/dispersion.py` and `research/experiments/e15_dispersion.py` produce `runs/E15_dispersion/result.json`.
Runtime is minutes and memory under 1 GB.

---

## 4B. Geometry from information (SECONDARY)

### Question

Does the pairwise mutual information between cells reconstruct the lattice distance?

### States (step-2 states are not stored, so they are recomputed bit-for-bit)

* **Main:** step-2 configuration **E**: tet2, L = 3, 27 qubits, the step-2 parameters (seed 20261202), the same random product initial state
  (seed 1), and the same complex128 law. Times t = 0…8 (T = 8 as in step 2).
  - Reproduction check: per-time single-cell entropies must equal `runs/E08_qca_measure/E.json` → `law.S1` to 1e−9.
    If they do not, 4B on E is not scored.
* **Controls on the same initial state:**
  - the classical shadow (W = I: edge phases only, no on-site mixing);
  - a Haar-random 27-qubit state (3 seeds: 700, 701, 702).
* **Exploratory (not counted):**
  - step-2 configurations A, B, C and D (8 cells, L = 2, t = 0…12). Graph distances there are 1, 2, 3 on the doubled-edge cube.
  - step-3 configuration A3 (fermions, L = 3, N = 3, `e10` parameters and initial state, R traced out), at t ∈ {2, 4, 8, 16, 24}.

### Metrics (fixed now)

* I_ij = S_i + S_j − S_ij (bits) for all 351 cell pairs; for L = 3 these are 27 cells. Here d_ij is the periodic graph distance.
  On 3³ it is the number of differing coordinates: 1 (6 per cell), 2 (12) or 3 (8).
* **Adjacency precision P:** the fraction of the 81 lattice edges among the 81 pairs with the largest I.
  Chance is 81/351 = 0.231. Ties at the cut are counted fractionally.
* **Spearman ρ** between I_ij and d_ij over all pairs, with a permutation p-value from 10,000 random relabellings of the 27 cells
  (seed 4242).
* **Shell means** Ī(d) for d = 1, 2, 3.
* **Classical MDS (descriptive only):** D_ij = −log2(I_ij / max I), floored at I = 1e−15, embedded in 3D. We report the
  rank correlation of embedded vs true distances. The 3-torus does not embed isometrically in R³, so this is not a criterion.

### Hypotheses and pass rules (fixed now)

**H4B-geom.** At time t, the state *reads out the lattice* iff P ≥ 0.8 and ρ ≤ −0.5 with p < 0.01.
H4B-geom PASSES for E iff this holds at some t ∈ {1,…,8}.

**H4B-late.** Does the readout survive scrambling? PASS iff it also holds at t = 8.
Pre-stated expectation: **FAIL**. Step 2 found E scrambled by t = 8 (OTOC 0.996, F23–F26), and for scrambled
states pairwise MI is tiny and nearly distance-independent.

**Interpretation registered in advance.**

* Any geometrically local circuit started from a product state builds MI first between neighbours (Lieb–Robinson).
  A PASS of H4B-geom therefore shows only that the law is local and the readout window exists. It is **not**
  evidence that geometry *emerges* from the law, since the lattice is put in by hand.
* The shadow control is expected to give MI on nearest neighbours only, at all t. It reads out adjacency perfectly
  but never spreads.
* The Haar control is expected to give P ≈ chance and ρ ≈ 0.
* The quantity of interest is the **window** {t : readout holds} and how it closes as the law scrambles.

### Resources

* E needs a complex128 statevector of 2 GB, the edge-phase diagonal (2 GB), temporaries and one pair-transposition copy.
  The estimated peak is ≤ 9 GB. The 13 GB start guard of step 3 is kept.
* E's evolution takes about 12 min per update on this machine (step-2 logs), plus 351 pair entropies per time.

### Code and outputs

`research/experiments/e16_info_geometry.py` produces `runs/E16_info_geometry/*.json`, and `e16_analyze.py` applies the criteria above.
