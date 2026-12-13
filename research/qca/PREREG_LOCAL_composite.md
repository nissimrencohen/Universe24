# PREREG (local) P1: can a coin carry both a gapped two-particle continuum and a fast light cone? (v1 draft, before review)

Branch `research/local-composite`. Separate research law (`qca/`), Engine untouched. Written 2026-12-13, before any search run. Only the probes listed in `REVIEW_LOCAL_composite.md` (review 0) have been run.

## Why this could be significant

* "Mass" in the proposal needs a massive object. Round 6 (cloud) studies the one-particle Dirac mass. A different route is a **composite**: two massless or light particles bound by a local interaction into one object with a mass gap.
* A true (non-decaying) two-body bound state at total momentum K needs a gap in the two-particle continuum {E_a(k) + E_b(K − k)}. For generic coins there is none (largest gap ≤ 1.3e−3 rad, `local_probes/cont_cover.py`). Near the 8 flat-band coins R_h there is a large gap, but the particles there barely move (speed ≈ ε).
* So the open question is a trade-off. **Can one coin have a real continuum gap and also a light cone close to the law's maximum speed?**
  - If yes: true composites and fast massless particles can coexist in one law. That would justify a two-body binding round (P1b).
  - If no (within the search budget): composites exist only in the slow, near-classical "caged" corner of the family. That is a clear no-go-type statement for the proposal.
* Why the answer is not known in advance: F47 shows that the 18 k = 0 quasi-energies are free parameters, separate from the first-order speeds. So the quasi-energies could be bunched (which helps a gap) while the speeds stay large. But speed also sets the band widths across the Brillouin zone, which fills gaps. Which effect wins is the question.
* Not significant by itself: a PASS is a feasibility map, not a bound state. The significance bar of this local research line would be met only by P1b (an isolated two-body eigenvalue in the gap with a dispersing pair band), which will be pre-registered separately and only if P1 passes.

## Law and measures

* One particle: U(k) = P_T D(k) C (`qca/dispersion.py`), C a covariant coin. Parametrisation for the search: C = R_h · exp(i Σ_s y_s B_s), y ∈ R^48, B_s the basis of `e17_universal_cone` (every covariant unitary has this form, because covariant unitaries form a group and R_h is one of them).
* L_z (central −1) commutes with U(k). Sectors: vector (v) and spinor (s), 24 + 24. Two-particle sector pairs σ ∈ {vv, vs, ss}. A local interaction that depends only on whether the two particles share a cell keeps both particles' L_z, so a gap in any one sector pair is enough.
* **Continuum gap g_n(K, σ)**: on the n³ grid of k, the largest arc of the circle that contains none of the points E_a(k) + E_b(K − k) (a in sector σ₁, b in σ₂). K runs over the n³ grid too.
  - **G_n(C) = max over K and σ of g_n(K, σ).**
* **Grid certification.** Each point of the true continuum lies within a small distance of a grid point. ‖D(k) − D(k')‖ ≤ max_i |k_i − k'_i|, so sorted eigenphases move by at most about that much. A gap is **certified** iff G_48 − 2·v_max·(π/48) ≥ the bar, and |G_48 − G_24| ≤ 0.2·G_24, where v_max is the measured maximum group speed (practical Lipschitz constant; it is not a rigorous bound and that is stated).
* **Speeds** (Hellmann–Feynman, ∂_j E_a = Im(⟨a|∂_j U|a⟩/λ_a), on a 16³ grid shifted by (0.37, 0.21, 0.13)·2π/16 off the symmetry points):
  - v_rms² = (1/48) Σ_a mean_k |∇E_a(k)|². This is the ballistic RMS speed of a packet started on one cell. It is the same for every start label (one 2O orbit). F22 reports 0.31–0.40 for generic coins.
  - v_max = max over the grid and bands of |∇E_a(k)|. Round 6 bounds: Weyl 1/3, spin-1 1/2 at k → 0.
  - Checked against central finite differences in the implementation tests.

## Hypothesis and bar (fixed now)

**H-P1 (feasibility). PASS iff** the search finds **≥ 3 coins**, pairwise distance ‖C − C'‖_F/√48 ≥ 0.1, each with all of:
* certified G ≥ 0.05 rad;
* v_rms ≥ 0.15 (about half the generic value);
* v_max ≥ 0.30 (at least 90% of the Weyl maximum).

Stated expectation: **FAIL** (I expect the gap to close before the speed reaches these values; the probe gives gap 0 by ε = 0.2 with v ≈ 0.2 along one direction).

**Descriptive (always reported):** the Pareto front: the largest certified G found at each v_rms level (bins of 0.025), and which sector pair carries it.

**Wording of a FAIL:** "not found within the registered budget", not "impossible". The search cannot prove non-existence.

## Search (fixed now)

* 16 restarts in parallel processes (single-threaded BLAS each): the 8 flat coins × 2 random initial directions (rng 5000 + restart index), step sizes from ε = 0.02.
* Objective during search (coarse grid n = 8): maximise F = min(G_8/0.05, v_rms/0.15, v_max/0.30), capped at 1.5 per term. Derivative-free: (1+λ) evolution strategy with step-size adaptation, at most 3000 evaluations per restart.
* Every coin with F ≥ 1 at n = 8 is re-measured at n = 24 and n = 48 for certification. Only certified coins count.

## Controls (registered)

* Generic coins (seeds 4000–4009): G_24 ≤ 0.02 rad. If not, the gap measure is wrong and the round stops.
* Flat coins R_h: sector-resolved G = π (within 2 bins) and v_max ≤ 1e−9. (v1 said π/2, which is the gap with all sectors mixed. Found by the implementation test before any search: the vector bands sit at {0, π} and the spinor bands at {π/2, 3π/2}, so each sector pair has two sums π apart.)
* Hellmann–Feynman speeds agree with central differences (step 1e−6) to 1e−5 at 20 random non-degenerate points.
* The search code is run on the generic coins as starts too (2 restarts, descriptive): it should not climb to a PASS from there. If it does, that is reported as such (it would not be an error).

## Run conditions

* After the L2 chain ends (one heavy job at a time). Estimated cost: 16 × 3000 evaluations × about 0.3 s / 16 processes ≈ 1 h, plus certification.
* Outputs in ignored `runs/P1_composite/`. Code: `experiments/p1_composite.py`, `experiments/p1_tests.py`.

## Not done (stated)

* No interaction is simulated in P1. Binding is P1b.
* The K grid is finite. A gap that exists only between grid momenta can be missed (it would make a FAIL weaker, not a PASS false).
