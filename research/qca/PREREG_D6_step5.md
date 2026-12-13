# PRE-REGISTRATION: D6 round 5. One universal emergent light cone?

Written and committed **before any round-5 measurement**. This round continues the owner's open-ended instruction:
"push it forward, run ideas and tests until there is a breakthrough; pre-register what counts as significant; stop when the bar is met or the promising directions are exhausted".

Separate research law Universe24-Q, single-particle sector (`qca/dispersion.py`). The repo Engine is not touched.

## Where step 4 left this (F36–F41)

* Every generic covariant coin has 14 massless species at long wavelength:
  - 4 Weyl clusters (E1/2, E5/2);
  - 6 spin-1 clusters (T1, T2);
  - 4 G3/2 clusters.
* Weyl and spin-1 cones are always isotropic at leading order. G3/2 cones are isotropic only on 3 lines of their 2-dimensional coupling space.
* The species have **different speeds** (H4A-universal FAIL). There is no single "c", and that is the obstacle to anything Lorentz-like.

## Design computations done before this registration (exploratory re-analysis of step-4 data, labelled)

* **Sum rule.** In every irrep block, the signed linear couplings of its clusters sum to zero.
  - The signed speed is the speed times the sign of the band's monopole charge; for G3/2 it is the 2-vector of couplings.
  - Over 200 coins the largest relative residual is 1.2e−12 (E1/2), 1.2e−12 (E5/2), 5e−13 (T1), 3e−13 (T2) and 5e−15 (G3/2, absolute).
* **Consequence (INFERRED, a no-go).** A T1 or T2 block has 3 clusters with s₁+s₂+s₃ = 0, so the three cannot all be massless at one common speed.
  So **no coin makes all 14 species share one speed**. A universal light cone must leave at least one T1 and one T2 cluster massless-free (zero linear term, i.e. quadratic or "massive-like").
* The best a universal configuration can do, consistent with the sum rule:
  - E1/2: ±c; E5/2: ±c;
  - T1: (c, −c, 0); T2: (c, −c, 0);
  - G3/2: four clusters on the doubled-Weyl isotropic line (bands ±c twice) with signed magnitudes (+, +, −, −).

  The spin-3/2 isotropic lines have band speeds in ratio 3:1, so they can never be universal.

## Configurations searched (fixed now)

Each configuration fixes, per cluster, a target pattern. The "massless" clusters must satisfy the stated identity with one common c > 0.

| config | Weyl E1/2, E5/2 (4) | T1 (3) | T2 (3) | G3/2 (4) | massless species |
| --- | --- | --- | --- | --- | --- |
| **U0** (all massless; expected impossible by the no-go) | speed c | all speed c | all speed c | H₁² = c² | 14 |
| **U1** (maximal allowed) | speed c | (c, c, 0) | (c, c, 0) | H₁² = c² (all four) | 12 |
| **U1′** | speed c | (c, c, 0) | (c, c, 0) | two H₁² = c², two H₁ = 0 | 10 |
| **U2** (Weyl-only light) | speed c | H₁ = 0 (all) | H₁ = 0 (all) | H₁ = 0 (all) | 4 |

Here "speed c" for a Weyl or spin-1 cluster means |s| = c; these cones are automatically isotropic. "H₁ = 0" means a zero linear term.
The quadratic clusters A1, A2 and E are unconstrained (always massive-like, F37).

## Method (fixed now)

* **Parametrisation.** The coin is C = exp(iH), with H = Σ_s x_s R_s Hermitian in the right group algebra (48 real parameters, the full covariant family), plus c.
* **Residuals.** Polynomial residuals, evaluated per cluster on 26 symmetry directions plus 100 Fibonacci directions:
  - Weyl and spin-1: (max band |slope|) − c, or the entries of H₁ for zero targets.
  - G3/2: the entries of H₁(k̂)² − c² I, or of H₁(k̂) for zero targets.

  A gap penalty keeps every pair of k=0 clusters at least 0.25 apart in quasi-energy, so clusters never merge and band continuation (round 5B) is well defined.
* **Solver.** Levenberg–Marquardt with a finite-difference Jacobian. 20 restarts per configuration from `random_covariant_coin(5000 + r)` parameters, at most 400 iterations each.
  The assignment of which T cluster is the zero one is chosen per iterate as the slowest. U1′ takes the two slowest G clusters as zero.
* **Fine-tuning measure (descriptive).** At each solution, the rank of the residual Jacobian gives the codimension of the solution set inside the 49-dimensional (x, c) space.

## Hypotheses and the significance bar (fixed now)

**H5-nogo (consistency check of the sum-rule argument).** U0 should fail. PASS of the no-go iff no U0 restart reaches max residual ≤ 1e−3.

**H5-U (PRIMARY): a single universal, isotropic emergent light cone exists in the covariant family.** For a configuration, a solution is **certified** iff all four hold:

* **(a)** max residual ≤ 1e−10 after refinement.
* **(b)** independent re-analysis with the step-4 code (`e15_dispersion.analyse_coin`, 4,013 directions) gives:
  - every linear cluster A ≤ 1 + 1e−8;
  - every nonzero band speed within relative 1e−8 of c, over all directions and clusters (zero bands of spin-1 cones allowed);
  - every designated-zero cluster with max slope ≤ 1e−8.
* **(c)** step-4 validations V1–V3 and V5 pass on the coin.
* **(d)** at least 3 distinct certified solutions are found (pairwise ‖C − C′‖_max > 1e−3).

H5-U PASSES iff U1, U1′ or U2 has a certified solution set. The richest passing configuration is reported.

**H5-obs (observable confirmation): the tuned light cone is seen in real-space propagation.**

* **Setup.**
  - Exact momentum-space evolution on a periodic L = 256 lattice.
  - Initial state: a massless-sector packet φ(k) = g(k) Σ_b c_b e_b(k), with g = exp(−|k|²/(4σ_k²)) for |k| ≤ 4σ_k and σ_k = 0.05, so the real-space width is σ_x = 10.
  - e_b(k) are the eigenvectors of U(k) continued from every nonzero-slope first-order band of every linear cluster (maximum overlap with the first-order prediction; minimum overlap reported).
  - c_b are fixed random unit-modulus phases (seed 5050).
  - Time t = floor(100 / v_fastest), where v_fastest is the largest massless speed of the coin.
  - Observable: site probability p(x) = Σ_g |ψ(g, x)|².
* **Metrics.**
  - F_shell: the largest fraction of total probability within |r − r*| ≤ 3σ_x over shell centres r*.
  - R_prop: max/min over the axis, face and body classes of the probability-weighted mean radius of the shell, using cones of 15° half-angle pooled over each class.
  - A class whose cone probability per unit solid angle is < 1% of the largest class counts as "no signal" and fails isotropy.
* **Pass iff:** for every certified tuned coin tested (up to 3), F_shell ≥ 0.9 and R_prop ≤ 1.02 with signal in every class;
  **and** at least 9 of 10 generic controls fail that joint criterion.
  - The generic controls are the first 10 seeds ≥ 4000 whose k=0 clusters are all ≥ 0.25 apart.
  - The classical shadow is reported as a control. It is expected to fail by "no signal" off the body diagonals.

**Significant result (the bar for stopping with a positive report) = H5-U PASS and H5-obs PASS.**

If H5-U fails for U1, U1′ and U2, the round is a null. The best residuals are reported, and the round stops unless a new, separately pre-registered direction is justified by the null.

## Descriptive, reported with any solution

* Codimension (Jacobian rank).
* The value of c and its maximum over solutions found.
* The emergence scale κ₁%: the smallest |k| at which the spread of group speeds among the continued massless bands exceeds 1%, over 26 directions.
* The full-zone light-cone respect (max |∇ω| ≤ 1).

## Interpretation registered in advance

* A PASS shows that the covariant Universe24-Q family *contains* coins with one isotropic light cone shared by all of their massless species, at long wavelength. It also states how fine-tuned that is (the codimension).
* It is **not** Lorentz invariance:
  - it holds at leading order in |k| only;
  - there are massive-like species with non-relativistic dispersion;
  - nothing selects these coins dynamically.
* It is not gravity, and not the Standard Model.

## Code and outputs

`experiments/e17_universal_cone.py` produces `runs/E17_universal_cone/result.json`, and `experiments/e17_packets.py` produces `runs/E17_universal_cone/packets.json`.
Memory is under 2 GB: the L = 256 real-space transform runs one label at a time.

## Dated implementation notes (2026-12-13, before any H5-obs run; no criterion changed)

1. **E17 residuals.** They are implemented in the algebraically equivalent, basis-invariant form: eigenvalues of
   (h_i h_j + h_j h_i)/2 − c²δ_ij, eigenvalues of h for zero targets, and s² = tr(h_x²)/2 for Weyl and spin-1. Directions are not sampled.
   - The first implementation used raw matrix entries. Those depend on the arbitrary basis of a cluster, and the solver stalled.
   - c is parametrised as 0.05 + y², which excludes the trivial all-zero solution c → 0.
   - The certification (b) still uses 4,013 directions with the step-4 code.
2. **H5-obs packet.** The phases c_b of independently computed eigenvectors are gauge-dependent, and a random gauge per k
   would delocalise the packet. The packet is therefore φ(k) = g(k) P_sel(k) χ. Here P_sel(k) projects onto the continued
   nonzero-slope massless bands, and χ is a fixed random unit 48-spinor (seed 5050). This is gauge-invariant; k = 0 itself is excluded.
3. **H5-obs continuation (added before any H5-obs run; no criterion changed).** A smoke test showed that greedy matching of
   individual first-order eigenvectors is ill-defined: the overlap is ≤ 0.78 even at |k| = 0.02 for a generic coin. The cause
   is degenerate first-order pairs (the tuned G3/2 clusters are ±c twice) and generic tiny-slope bands dominated by higher
   order. Continuation is therefore by subspace:
   - each eigenvector of U(k) is assigned to the k=0 cluster holding most of its weight;
   - inside a linear cluster, the sorted frequency offsets are matched to the sorted first-order slopes × |k|;
   - bands whose first-order slope is ≥ 1e−6 are selected.

   Eigenvectors are taken orthonormal via eigh of A + βB, where A and B are the commuting Hermitian parts of U(k) and β is
   the golden-ratio conjugate. Reported diagnostics: the minimum cluster weight of a selected band, the maximum relative
   slope error, and the number of assignment failures.
4. **E17 polish stage (2026-12-13, solver only; no criterion changed).** The eigenvalue residuals are not differentiable at
   the degenerate targets: a zero T cluster has triply degenerate eigenvalues, and the G target H1² = c²I is fourfold
   degenerate. LM therefore converged only linearly; U1 restart 0 stalled at 1.16e−8 after 78 iterations.
   - LM now hands off at 1e−7 to a polish stage. Its residuals are the same targets written as raw matrix entries, in a
     basis gauge-aligned to the starting cluster bases (polar/Procrustes). These are differentiable.
   - Polish uses Gauss–Newton/LM with a central-difference Jacobian; LM results below 1e−4 are polished.
   - The pass test still uses the registered eigenvalue residual (≤ 1e−10), evaluated at the polished point, followed by
     the independent step-4 certification.
   - Test: U1 restart 0 went from 1.16e−8 to 5.3e−13 in 5 polish iterations; c = 0.16983.
   - The four configurations were restarted with the polish stage. Their first run, killed and kept as runs/E17_*.log.killed,
     had completed one restart.
