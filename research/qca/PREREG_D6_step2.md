# Pre-registration: D6 step 2, information spreading in Universe24-Q many-body

Written and committed **before** running `experiments/e08_qca_measure.py`.
Model validation (E07: unitarity, covariance, light cone, exact variant) ran before this file, because it is a correctness check, not a measurement.
Owner's idea: each cell is a full quantum system in superposition of all its states, and information about the whole can end up in every cell.

**SEPARATE LAW.** Universe24-Q is not the repo's `capacity-scatter48` law. Results are never pooled with it.

## The model (research/qca/manybody.py)

* **Lattice:** the periodic L-cube. L=2 (8 cells) is the cube graph with doubled edges, below the repo's own minimum of L ≥ 3. L=3 has 27 cells.
* **Cell:** a d-level system. Its basis is a set of geometric objects that the cube group permutes:
  - tet2 (d=2): the two inscribed tetrahedra
  - diag4 (d=4): the four body diagonals
  - face6 (d=6): the six faces/ports
  - vert8 (d=8): the eight vertices
* **Update** U = W^{⊗N}·D.
  - D is a product of commuting diagonal two-cell edge phases exp(iφ(a_x, a_y, e)). φ is rotation-invariant and endpoint-swap-symmetric.
  - W = exp(iH) is the on-site mixing, with H in the commutant of the cell representation.
  - This gives strict one-edge locality per update, exact unitarity, and exact covariance under all 24 cube rotations acting jointly on positions and labels.

### What is lost compared with the 48-channel Universe24 cell (stated before seeing results)

1. **Regular → permutation representation.** The cell keeps a coset space of the cube group (d = 2, 4, 6, 8), not the 48-element regular representation. The orientation information inside each coset is dropped.
2. **No spinor.** The central element −1 of 2O acts trivially, so the cell is a representation of O (24), not a faithful representation of 2O.
3. **No transport and no conserved occupation.** Cells interact only through edge phases plus on-site mixing. There are no ballistic carriers and no conserved Q. Missing conservation laws can make scrambling *easier* than in a number-conserving law; that variant is left for step 3.
4. **Arithmetic.** Rule3 is left behind, as authorized. An exact cyclotomic variant (tet2 at J = θ = π/8, Z[ζ₁₆][1/2]) checks the floating-point simulation exactly. At π/4 the circuit would be Clifford, hence classically simulable, which is why we use π/8.

## Configurations, parameters, horizon (fixed now)

| id | cell | L | cells | qubits | horizon T |
| --- | --- | --- | --- | --- | --- |
| A | tet2 | 2 | 8 | 8 | 12 |
| B | diag4 | 2 | 8 | 16 | 12 |
| C | face6 | 2 | 8 | 20.7 | 12 |
| D | vert8 | 2 | 8 | 24 | 12 |
| E | tet2 | 3 | 27 | 27 | 8 |

Main parameters come from `default_rng(20261202)`, uniform on [0, π), drawn in the order tet2, diag4, face6, vert8 (J first, then θ). E uses the tet2 values.

| cell | J | θ |
| --- | --- | --- |
| tet2 | 1.187322 | 0.50155 |
| diag4 | 0.240142, 2.562166, 1.158031 | 1.437372 |
| face6 | 0.010214, 2.294013, 1.679723 | 1.500764, 1.426201 |
| vert8 | 2.424987, 2.911431 | 1.088722, 2.73151, 1.84079 |

Robustness: two further draws (seeds 20261203 and 20261204) for A–D, measuring M1 and M4 only. All draws are reported.

## Measurements

Cell 0 is at (0,0,0); "far" is the cell at (1,1,1), graph distance 3 for both L.

* **M1** Single-cell entropy S(ρ_x) for every cell, every t, from a random product state (seed 1). Reference values are log2 d and the Page value P1 = Page(d, d^{N−1}).
* **M2** Half-system entropy: the cells with x=0 vs the rest (L=2) at every t, against Page(d⁴, d⁴). For E, 13 vs 14 cells at t=T only.
* **M3** Mutual information I(cell 0 : far)(t). Baseline: Haar-random states (3 samples for L=2; Page estimate for E).
* **M4** Perturbation spread. D_y(t) = trace distance between ρ_y with and without V₀ = shift operator on cell 0 applied at t=0, for all cells y.
* **M5** OTOC. C(t) = 1 − Re⟨W(t)† V₀† W(t) V₀⟩, estimated with one Haar-random state as an infinite-temperature proxy. V₀ = shift on cell 0, W = shift on the far cell.
  t ∈ {1,2,3,4,6,8,12} for L=2 and {2,4,8} for E. The control also uses W = clock (diagonal).
* **M6** Recoverability (Hayden–Preskill style). A reference R of dimension d is maximally entangled with cell 0; the other cells are random product.
  - At t=T: I(R : y) for every single cell y, and I(R : A) for nested regions grown outward from cell 0 (ties broken by index).
  - Region sizes 1..N−1 for L=2, and {1,3,6,9,12,15,18,21,24,26} for E.
  - I(R:y) for all y over time: every t for L=2; t ∈ {0,2,4,6,8} for E. The maximum is 2·log2 d.
  - E's reference run uses complex64 (memory).

**Controls:**
* (i) Classical shadow: the same law with W = I (no mixing), for M1–M6.
* (ii) Random local circuit (L=2 only): fresh Haar two-cell gates on the axis pairings, 3 layers per update, for M1, M3, M4.
* (iii) Haar-state / Page values.

## Hypotheses and decision criteria (main parameters)

**H-sat (single-cell entropy saturates near maximal).** For every configuration, the late-window mean S̄ (mean over cells, t ∈ [T−3, T]) is ≥ 0.95·P1, and every individual cell's late-window mean is ≥ 0.90·P1.

**H-spread (local information spreads to every cell).** For every configuration:
* every cell y ≠ 0 has max_t D_y(t) ≥ 0.05, **and**
* C_far(t) ≥ 0.9 for some t ≤ T.

Control expectation (also tested): the shadow has D_y ≡ 0 (< 1e−12) for every cell at graph distance ≥ 2 at all t, and C_far = 0 for W = clock.

**Primary claim** = H-sat ∧ H-spread. Owner's hypothesis as stated: "under this law, local information spreads to every cell and single-cell entropy saturates near maximal."

**H-where (Holevo-aware: where does the information live?)** Two mutually exclusive predictions, judged at t=T:
* *Strong "every cell holds it" reading:* I(R : y) ≥ 0.5·(2 log2 d) for every single cell y.
* *Scrambling reading:* I(R : y) ≤ 0.1·(2 log2 d) for every single cell y (including cell 0), **and** I(R : A) ≥ 0.9·(2 log2 d) for every region with |A| ≥ ⌊N/2⌋ + 1.

Interpretation constraint (Holevo): a d-level cell can yield at most log2 d bits of classical information about anything, superposition notwithstanding.
So "information about the whole in every cell" can only mean information encoded in *correlations* that involve that cell, not information readable from the cell alone.

**Secondary (reported, no threshold):** late MI(0:far) vs the Haar baseline; the random-circuit saturation time vs the law's; M2 vs Page.

Any configuration that cannot run is reported as not run. No configuration or parameter set will be dropped after seeing results.
