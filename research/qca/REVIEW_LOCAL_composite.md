# Reviews for the local "composite" round (research/local-composite)

## Review 0: fresh-context critique of the idea list (`IDEAS_LOCAL.md`, 2026-12-13)

The reviewer ran four short single-thread checks. Its scripts are copied to `experiments/local_probes/rev_*.py`.

| # | Reviewer claim | Builder check | Action |
|---|---|---|---|
| 1 | D1 ("no true two-particle bound states") is wrong for the family as a whole. 8 group-element coins C = R_h (h ∈ {2, 5, 11, 20, 24, 27, 35, 38}) have flat bands: U(k)² does not depend on k, and the quasi-energies are {0, π/2, π, 3π/2}. Near them the two-particle continuum has a real gap (1.075 rad at ε = 0.05 toward coin 4000, K = 0). | **Confirmed** with my own script (`local_probes/my_flat_check.py`): R_h commutes exactly with every left multiplication (error 0.0), so it is a covariant coin. A different direction (coin 4001) at K = (3,1,0)·2π/8 gives gaps of 1.111 / 0.651 / 0.001 rad at ε = 0.05 / 0.1 / 0.2. The crude maximum group speed is about ε (0.052 / 0.104 / 0.208). | D1 withdrawn. Replaced by P1. |
| 2 | C1 (size dependence on non-cubic tori) passes its own test by construction. R = I(d=1)/I(d=3), and I(d=3) sits at the Haar floor, which falls like 2^−N. Also, L = 2 directions apply ZZ(J) twice, so at E0 the doubled bond is 2J = −0.77, near the maximally entangling −π/4. Size and geometry are collinear. | Agreed. The 2J argument follows from the doubled periodic edge in `manybody.py` (both edges of an L = 2 direction join the same pair of cells). I did not re-run anything. | C1 dropped. P2 (2D square tori with all sides ≥ 3) kept only as conditional on L2. |
| 3 | C2: the central −1 acts as a unitary Z2 (L_z), not an antiunitary symmetry. So it does not give the symplectic class; class A per sector is the likely outcome (predictable). Packets wrap at L = 64 by t ≈ 35. | Agreed on the logic. The reviewer measured ‖[L_z, U(k)]‖ = 2.6e−15; I did not repeat it. | C2 moved to last. |
| 4 | C3: all 48 labels form one orbit of the joint 2O action, so "many initial labels" adds nothing; L_z makes ρ∞ block-diagonal with 1 trivial bit; known style of result (2D: Annabestani et al. 2010). | Agreed. | C3 is a footnote only. |
| 5 | New candidate P1: is there a coin with both a two-particle continuum gap and a fast light cone? P2: 2D tori size scaling, only if L2 is anomalous. | Adopted P1 as the next round (see `PREREG_LOCAL_composite.md`). Builder addition: F47 (cloud, round 6) shows that the 18 k = 0 quasi-energies are free parameters, separate from the first-order speeds. That makes the trade-off a real open question, not a predictable outcome. | – |

Not verified by the builder: the reviewer's literature items marked "(memory)", and its C2 time-reversal remark.

## Builder notes from the implementation tests (before any search run)

* `experiments/p1_tests.py`: ALL PASS. [L_z, U(k)] = 2.7e−15; Hellmann–Feynman velocity vs finite difference 1.4e−9 over 2880 band components; generic coins 4000–4002 give G_8 = 0.010–0.011 rad.
* Correction to v1: the flat-coin control value is G = π for the sector-resolved gap, not π/2. Vector bands sit at {0, π} and spinor bands at {π/2, 3π/2} for all 8 flat coins (checked directly). The review-0 value π/2 mixes the sectors.
* Near flat coin h = 2 (ε = 0.05 toward coin 4001, K = (3,1,0)·2π/8) the sector-resolved gaps are 2.68 / 2.68 / 2.71 rad (vv / vs / ss), against 1.11 rad with the sectors mixed. That coin has v_rms = 0.017, v_max = 0.063.
* Calibration fact for the speed bar: with this v_rms definition, generic coins 4000–4002 give v_rms = 0.21 / 0.24 / 0.30 and v_max = 0.73 / 0.61 / 0.58 (n = 8). The prereg's "F22: 0.31–0.40" is a different quantity (front-based, t = 12). To be settled with the pre-run review.
