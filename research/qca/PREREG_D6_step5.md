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

## Addendum A: response to the round-5 review (2026-12-13, before any certification or H5-obs run)

**State of knowledge when this addendum was written (disclosed):**
- After the polish stage, U1 restart 0 had reached residual 5.3e−13 (c = 0.1698), and U1′ restart 0 had reached 1.5e−12
  (c = 0.1148).
- No certification (b–d) had been run.
- One timing run of the packet pipeline had been made on generic seed 4000. That seed is not checked against the control
  gap rule, and the run is not part of the result. It gave F_shell 0.670, R_prop 1.017, signal in all classes, so it
  fails. It took 221 s and 1.1 GB.
- That run shows R_prop alone does not discriminate a generic coin. Discrimination rests on F_shell.

**A1. The sum rule is now proved.** See `qca/SUMRULE_PROOF.md`; its exact inputs are checked by
`experiments/e17_sumrule_check.py`.
- In every irrep block, the signed first-order couplings sum to zero for every covariant coin.
- Consequences:
  - H5-nogo (U0 impossible) is a theorem; the U0 run is only a consistency check of the code.
  - A1, A2 and E are always quadratic.
  - The Weyl pair of an irrep always has equal speed.
- The INFERRED tag no longer applies.

**A2. What a pass means physically, decided now. This strengthens the bar.**
- *U1 pass:* 36 of 48 states share one isotropic first-order cone with speed c. These are 4 Weyl clusters (8 states),
  4 spin-1 clusters (12 states) and 4 G3/2 clusters on the doubled-Weyl line (16 states).
- The remaining 12 states are not on that cone:
  - 6 states (A1, A2, E) are quadratic by symmetry; this is a theorem, not a tuning failure;
  - 6 states (two spin-1 clusters) are flat at first order, as the sum rule forces.
- This is weaker than a universal light cone for every species. It is "one light cone for all the species that can be
  massless, with the rest massive-like or flat".
- *U1′ pass:* 28 of 48 states on the cone.
- *U2 pass:* only 8 states, the Weyl pairs. By A1 the two Weyl pairs already have equal speed within each irrep, so U2 adds
  only |s_{1/2}| = |s_{5/2}| plus zero conditions. That is too weak to call a shared light cone.
- **Revised bar for "significant"** (stricter than the original; nothing else changes):
  - H5-U must pass with U1 or U1′, **and** H5-obs must pass on those certified U1/U1′ coins;
  - H5-U alone is never significant;
  - a U2-only pass is reported as descriptive and not significant.
- H5-obs is still required because the claim is about propagation on one isotropic cone, not only about first-order
  coefficients.

**A3. Changelog. Criteria are unchanged since the pre-registration commit a13d32a, except the stricter bar in A2.**

| Commit | Change | Criterion change |
|---|---|---|
| a13d32a | pre-registration | — |
| 1a1f379 | implementation notes 1–2 (basis-invariant residuals; gauge-invariant packet) and E17 code | none |
| 796a7a9 | implementation note 3 (subspace continuation) and packet code | none |
| 819788c, 62c845d, 7f781d0 | polish stage (solver only) and note 4 | none |
| this commit | Addendum A: sum-rule proof; bar made stricter (U2-only no longer significant) | stricter only |

- Check it with `git diff a13d32a -- research/qca/PREREG_D6_step5.md`: through 7f781d0 the diff contains only added lines
  (0 removed), and this addendum is also append-only.

**A4. Generic-coin control through the identical pipeline.** This was already registered: 10 generic controls (the first
seeds ≥ 4000 with all k=0 cluster gaps ≥ 0.25) and the classical shadow run through exactly the same `e17_packets.py`
pipeline. They use the same σ_k, the same χ, and t = floor(100/v_fastest) of each coin. The default appearance of a
generic coin in this pipeline is therefore reported next to the tuned coins.

**A5. Review protocol from now on.**
- Before each new run, an independent reviewer subagent with fresh context critiques the pre-registration.
- Before any result is called significant, a second fresh reviewer tries to break it: other seeds, sizes and coins, and
  a hunt for artefacts.
- Both reviews, and what was changed in response, are recorded in `qca/REVIEWS_D6_step5.md`.

## Addendum B: response to review 1 (2026-12-13, before any certification or H5-obs run)

- Review 1 was by a fresh-context referee subagent. It is recorded verbatim in `qca/REVIEWS_D6_step5_review1_raw.md`.
- The response is summarised in `qca/REVIEWS_D6_step5.md`.

**State of knowledge when this addendum was written (disclosed).** The reviewer measured group speeds on the polished U1
restart-0 point. I reproduced the measurement with the registered descriptive κ₁% (`experiments/e17_descriptives.py`):

| Coin | κ₁% | Speed spread max\|v\|/min\|v\| − 1 at k = 1e−4 / 1e−3 / 1e−2 / 0.05 / 0.1 |
|---|---|---|
| U1 restart 0 | 8.8e−4 (26 directions and (1,2,3) agree) | 0.0012 / 0.013 / 0.13 / 0.94 / 5.2 |
| generic seed 4000 | < 1e−5 | 8.9 / 9.0 / 9.5 / 12.3 / 16.3 |

- The tuned shared cone holds only for |k| ≲ 1e−3. The spread grows roughly as 13|k|.
- At the registered packet scale σ_k = 0.05, the tuned coin's dynamics are governed by second-order terms.

**B1. H5-obs is relabelled.**
- As registered, H5-obs probes the |k| ~ 0.05 regime. It **cannot** confirm the first-order cone.
- It is still run exactly as registered and reported.
- The bar for "significant" (A2) gains one more conjunct: **κ₁% ≥ σ_k = 0.05** for the certified coins used. Otherwise
  the packets would not probe the cone.
- κ₁% is reported for every certified solution, as a primary quantity.
- If the largest κ₁% over certified solutions is below 0.05, round 5 is **null for significance**, whatever H5-obs shows.
  Any certified solution is then reported as a mathematical existence result with its emergence scale.

**B2. Certification is made stricter. Review 1 found that it checks less than claimed.**
- The original `certify` re-evaluates the same first-order algebra as the residual. It is reported as an *implementation
  cross-check*, not as independent evidence; only V5 touches U(k) itself.
- Re-certification (`recertify`) additionally requires:
  1. the exact species pattern: U1 E1/2 2, E5/2 2, T1 2, T2 2, G3/2 4; U1′ the same with G3/2 2; U2 E1/2 2, E5/2 2;
  2. that the only bands under 1e−6 inside linear clusters are the helicity-0 bands of the linear spin-1 clusters, exactly
     one per cluster in every direction.
- **Distinct** solutions are defined modulo phase and symmetry, using invariants: c and the sorted k=0 quasi-energy gaps.
  Two solutions are distinct if these differ by > 1e−3.
- **The codimension** is the rank of the central-difference Jacobian of the smooth residuals (note 4), with relative
  threshold 1e−6. It is compared with the analytic count for U1: 2 (Weyl, given the sum rule) + 4 (spin-1) + 6 (G3/2:
  8 conditions minus 2 sum-rule relations) = 12. That leaves a 37-dimensional solution set in 49 parameters.

**B3. Wording is corrected.** Under U1:
- 32 states move on the cone: 8 Weyl, 8 helicity ±1 states of the four linear spin-1 clusters, and 16 G3/2;
- 4 helicity-0 states inside linear spin-1 clusters are flat;
- 6 states in the two zero spin-1 clusters are flat at first order;
- 6 states (A1, A2, E) are quadratic.

**B4. Additions to the H5-obs report.** These are supplementary and outside the registered criterion.
- Probability in the wrap zone (|x_i| > 118) is reported.
- Each tuned coin is also run at χ seeds 5051 and 5052.
- A matched-selection generic control drops the slowest spin-1 cluster per block, as the tuned packet does.
- Near-miss controls are not run: by B1, H5-obs can no longer support a positive.
- Continuation validity for tuned coins requires zero assignment failures and a minimum cluster weight ≥ 0.9.
  Violations are reported.

**Changelog row:** this commit, Addendum B, stricter only. It adds the κ₁% conjunct and stricter certification; nothing is
relaxed.

## Implementation note 5 (2026-12-13, after the first recertification; no tolerance changed, failure disclosed)

**What happened.** The first `recertify` pass ran on U1 restart 0 and U1′ restart 0. Both had registered residual ≤ 1e−10.
Both failed the original `certify` *only* on V3 covariance:
- U1: 1.16e−12; U1′: 1.64e−12; registered tolerance 1e−12.
- All physics checks passed:

| | U1 | U1′ |
|---|---|---|
| max A − 1 | 3.9e−12 | 1.1e−11 |
| speed deviation | 4.9e−12 | 1.1e−11 |
| species pattern | exact | exact |
| helicity-0 bands | exact | exact |

- The raw record is kept in `runs/E17_universal_cone/recert_v1_rawonly.json`.

**Cause.** The optimizer let the generator grow (‖x‖ = 2.2e4 and 3.0e4; largest eigenvalue of H 3,135 and 4,299 rad). The
covariance defect max‖[L_q, C]‖ then equals the V3 value, about ‖H‖·ε: a floating-point representation effect.

**Change.**
- `recertify` now re-expresses each solution as the same unitary, with the generator eigenvalues wrapped into (−π, π].
  The wrapped generator is a function of H, so it stays in the covariant commutant.
- It then re-polishes and re-evaluates the registered residual (≤ 1e−10) and every certification check, with the
  tolerances unchanged.
- Raw and rewrapped verdicts are both reported.

**Codimension.**
- The smooth-Jacobian rank came out as 23 (U1) and 49 (U1′), against the analytic 12.
- The solutions sit on the gap boundary (smallest gaps ≈ 0.25), so the inequality rows max(0, 0.25 − gap) added rank.
- The rank is now taken over the equality rows only. The number of gaps within 1e−6 and within 1e−3 of 0.25 is reported:
  the tuning drives clusters toward the imposed minimum separation.

## Addendum C: supplementary robustness test of the κ₁% gate (2026-12-13; pre-registered before running; reviewer critique pending)

**Question.** Is κ₁% ≥ 0.05 reachable anywhere on the U1 solution set? That set is 37-dimensional (codimension 12,
note 5). So far κ₁% has been measured on single points: U1 8.8e−4, U1′ 7.6e−4. Random restarts sample the set slowly.

**Method.** Start from each recertified U1 solution, beginning with restart 0.
- *Manifold step.*
  - Take a random unit vector in the null space of the equality-row Jacobian (np.random seed 6000 + step).
  - Scale it to ‖Δx‖ = 0.5. ‖x‖ is about 12.7 after the rewrap, so this is about 4%.
  - Polish (note 4, with gap rows active), then rewrap.
  - The step is accepted only if the registered residual is ≤ 1e−10 and the B2 checks pass: species pattern and
    helicity-0 bands.
- *Proxy.* S(k) = max over the 26 directions of max|v|/min|v| − 1, at k = 0.01, over the continued nonzero-slope
  massless bands (as in e17_descriptives). At restart 0, S(0.01) = 0.13.
- *Part 1 (random walk, descriptive).* 12 accepted steps; report the distribution of S(0.01) and c.
- *Part 2 (greedy search).* Starting from the best Part-1 point, make 30 proposals. Accept a proposal if S(0.01) decreases.
- *Final.* Run the full registered κ₁% routine and full recertification on the point with the smallest S(0.01).

**Interpretation, fixed now.**
- If the best κ₁% < 0.05, the B1 null is robust to manifold exploration at this budget.
- If the best κ₁% ≥ 0.05, the B1 gate is not met by the registered solutions but is reachable.
  - H5-obs (registered pipeline) would then be run on that coin.
  - A fresh breaker review would be required before any claim.
  - Round 5 would still be reported as null unless the A2/B1 bar is met on certified coins.
- *Prediction (not a criterion).* S grows linearly in k because of second-order terms: particle–hole asymmetry and
  inter-cluster mixing, the latter through gaps pinned at the 0.25 floor. Removing it needs about 30 more conditions.
  A greedy walk is not expected to cut S(0.01) by the factor of about 60 required; we expect at most about 5×.

**Code and outputs:** `experiments/e17_manifold.py` → `runs/E17_universal_cone/manifold.json`.

### Addendum C withdrawn (2026-12-13, before any run of it)

A fresh-context reviewer (`qca/REVIEWS_D6_step5_reviewC_raw.md`) recommended not running it.
- The proxy S(0.01) mainly measures the linear-in-k spread, but the gate binds at k = 0.05.
- The U1 κ₁% profile fits S ≈ 11.5k + 147k², with further growth beyond. So even nulling the linear term leaves
  S(0.05) ≈ 0.3, about 30× over the 1% gate.
- Reaching κ₁% ≥ 0.05 would need the second- and third-order terms nulled as well, on top of 12 first-order conditions.
  That is a counting-and-solving problem, plausibly over-determined with 49 parameters. A greedy walk cannot settle it.
- Varying the 0.25 gap floor cannot help much. The minimum gap is at most 2π/18 ≈ 0.35, and per-irrep quasi-energy shifts,
  which leave all first-order equations exactly satisfied, changed S by a factor of only 1–2 in the reviewer's check.

Addendum C is withdrawn and was never run. `experiments/e17_manifold.py` is kept for the record, unexecuted.
**Round 5 stops as null for significance under B1.** The registered E17 restarts and H5-obs are completed and reported
as they finish. Any second-order tuning would be a new, separately pre-registered round.

## Implementation note 6: efficiency (2026-12-13 04:05, recorded before restarting; no method, order or criterion changed)

**Diagnosis.** Each of the 5 jobs used 4 OpenBLAS threads on a 4-core container: 20 spinning threads on 48×48 matrices.
- Measured under the same load: `residuals()` took 0.29 s per call with the default threads and 0.027 s with
  OPENBLAS_NUM_THREADS=1.
- Progress at 04:04: U0 4, U1 2, U1′ 4 and U2 2 restarts finished; 0 packet controls finished after 1.5 h.

**Changes.**
1. All jobs restart with OPENBLAS_NUM_THREADS=1.
2. The cluster characters in `qca/dispersion.py` are vectorised: tr(B†L_qB) is computed with one einsum instead of 48
   traces in Python. On 12 coins × 18 clusters it is identical to 4.0e−15. Irrep content is rounded to 1e−6, so no label
   can change.

Combined: 0.0147 s per call, about 20× faster than before.

**What is unchanged.**
- The restarts resume from the saved partial results; the restart in progress in each configuration is recomputed from
  its seed.
- Seeds, iteration caps, the solver, the polish stage, the residuals and all criteria are unchanged.
- Memory is about 45 MB per E17 job and about 1.1 GB per packet job, far under the 13 GB guard.

**Note 7 (13 Dec, 13:05 UTC): the registered generic-control seed rule is infeasible. A disclosed substitute is used. The
verdict is unchanged.**
- The rule was "the first 10 seeds ≥ 4000 whose k=0 clusters are all ≥ 0.25 apart" (H5-obs, line 88). For 18 clusters
  that event is astronomically rare.
  - Measured: the largest minimum pairwise gap over seeds 4000–4199 is 0.087. The median is 0.017 and the 99th
    percentile 0.077.
  - Estimate for independent uniform phases: P ≈ (1 − 18·0.25/2π)^17 ≈ 5e−10 per seed.
  - The controls job (all three restarts) therefore never left the seed search: 0 coins in about 2 h of CPU in total.
    This is logged as an **implementation/design error in the pre-registration**, not a result.
- The round-5 verdict does not depend on these controls. It is null through the B1 κ₁% conjunct (F44/F46). Addendum B
  already states that H5-obs can no longer support a positive.
- **Disclosed substitute (descriptive only).** Use seeds 4000–4009 with their 18 cluster bases unchanged and the
  quasi-energies re-spaced to equal gaps 2π/18 (≥ 0.25).
  - This is legitimate because the quasi-energies are free parameters independent of the bases (F47).
  - Run through the identical pipeline: χ seed 5050, plus the matched-selection variant.
  - The classical shadow is unchanged. Code: `experiments/e17_packets_respaced.py`.
