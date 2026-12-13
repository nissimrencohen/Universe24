# Referee review 1: PREREG_D6_step5 (before H5-obs)

**Bottom line.** The sum-rule proof is correct, apart from two small gaps. H5-U certification is sound arithmetic, but it checks less than it claims to. **H5-obs, as registered, is mis-scaled and cannot test the claim.** I ran one cheap computation (under 2 min) on the existing U1 restart-0 point (c = 0.1698), and it changes the picture. Disclosure: you now know this result too, so any H5-obs change made after this review is informed by tuned-coin data. Record it as such in REVIEWS_D6_step5.md.

**Key measurement.** I computed the group speeds of the 32 selected bands along (1,2,3)/√14:

| \|k\| | tuned U1: min/max speed | tuned U1: fastest / c | generic 4000: min/max speed |
|---|---|---|---|
| 0.0025 | 0.97 | 1.02 | 0.22 |
| 0.025 | 0.73 | 1.15 | 0.21 |
| 0.07 (peak of k²g²) | 0.38 (median 0.71) | 1.40 | 0.17 |
| 0.15 | 0.03 | 1.77 | 0.03 |

- So κ₁% ≲ 1e−3: the shared cone exists only at wavelengths of order 10⁴ sites.
- At σ_k = 0.05 the tuned packet is controlled by O(k²) terms, not by the tuned first-order cone. The small c, which comes from cancellation, makes the higher-order terms large relative to c.

## (a) Sum-rule proof: correct
- Step 1 (U(0) = 1⊗W_ρ), Step 2 (Wigner–Eckart with a common frame on the ρ factor; the phase of m_j drops out) and Step 3 (the h-independence of ⟨h|L_gP_ρ|h⟩ plus Σ_h N'_h = 0) all check out. N' is a T1 operator by fact 2. The cluster structure ρ⊗|m_j⟩ holds whenever W_ρ is non-degenerate and clusters of different irreps do not merge. The gap rule (≥ 0.25) guarantees both.
- Gap 1, SUMRULE_PROOF.md:49. The Gram matrix is taken at fixed i. Its invertibility needs a short argument: Schur orthogonality makes ⟨V^α_i, V^β_j⟩ ∝ δ_ij K_αβ. Alternatively, sum over i.
- Gap 2. The degenerate-W_ρ and cross-irrep-merge cases are excluded (line 52) but not treated. State that the speed corollaries fail there.
- Gap 3. The G3/2 "doubled-Weyl line" and its uniqueness come from numerics (F38), not from the proof. U1 feasibility rests on that line.
- e17_sumrule_check.py only prints its results. Add asserts.
- Context: this is a trace (traceless-velocity) identity, an irrep-resolved cousin of chirality cancellation. It is neat but elementary.

## (b) H5-U certification
- **It is not independent of the solver.** `certify` (e17_universal_cone.py:248–268) re-evaluates the same Q N' Q algebra as the residual. The 4,013-direction scan cannot fail when an algebraic residual is ≤ 1e−10, because the tolerances are consistent (about 2e−9 relative). Only V5 (3 directions, 1e−6) touches U(k) itself. Call it an implementation cross-check.
- **The config is never checked.** `config` is unused, and `species` is recorded but excluded from `ok` (line 264). Require the exact species pattern:
  - U1: E½ 2, E5/2 2, T1 2, T2 2, G 4;
  - require that the only sub-1e−6 bands inside linear clusters are the spin-1 helicity-0 bands (lines 256–257 silently skip any band under 1e−6).
- **The "distinct" criterion is vacuous** (lines 317–320). A global phase (x along R_e) and the central R_z direction change C without changing H1, and the expected solution manifold has dimension about 37 (≈12 conditions in 49 parameters). Compare modulo phase and symmetry, or compare invariants: c and the sorted gaps of the k=0 quasi-energies.
- **Codimension is unreliable.** `jac_rank` (238–245) takes finite differences of the eigenvalue residuals at the degenerate targets, which note 4 itself calls non-differentiable. Central differences of sorted ±|ε| eigenvalues vanish, so the rank, and with it the fine-tuning, is underestimated. Use `smooth_residuals` and cross-check against the analytic count.

## (c) H5-obs
1. **Mis-scaled; it will mostly measure O(k²) dispersion.** The verdict becomes close to arbitrary. A pass would not support the first-order claim, and a fail would not refute it.
2. **Periodic wrap.** t = floor(100/v_fastest) uses first-order speeds (e17_packets.py:148–149). Actual fronts reach 1.4–1.8 × 100, beyond L/2 = 128, and the window r* + 30 already reaches 130 (geometry is minimum-image, line 107). The time rule is also unfair: dispersion relative to v_fastest is about 40% for the tuned coin and about 16% for the generic one at k = 0.07.
3. **Selection asymmetry.** Bands with slope < 1e−6 are excluded (lines 58, 77). In the tuned coin this removes exactly the non-conforming species: the zero T clusters and, in U1′, two G clusters. In generic coins the same slow clusters are kept and land at small r, which depresses F_shell. Seed 4000 (F 0.67) may fail largely for this reason.
4. **Weak resolution.** r* is free and the window is ±30, so speed spreads of roughly 30–40% pass. R_prop is non-discriminative, as the disclosure shows. H5-obs cannot distinguish 1e−8 tuning from 20% detuning. No near-miss controls exist.
5. **Silent drops.** Assignment failures drop bands silently (lines 71–73), and the diagnostics have no thresholds.
6. **Single χ draw.** The χ choice is fixed in advance, so it is not biased per coin. But one draw sets the species weights, which are roughly χ²-distributed. Use several seeds.

## (d) Bar (Addendum A2)
- The stricter bar is good. But "36 of 48 states share one cone" (line 170) overstates it. The 4 linear T clusters have flat helicity-0 bands, so 32 states propagate on the cone, 4 are flat in cone clusters and 12 are off-cone.
- Ambiguities to resolve:
  - Only `richest_passing` (U1) gets packets (e17_packets.py:165). Say what happens if U1 fails H5-obs and U1′ was not tested.
  - The continuation diagnostics have no pass/fail thresholds.
  - The 1% "signal" threshold is arbitrary.

## (e) Novelty
- Low.
- **Isotropy.** Isotropic leading-order Weyl and spin-1 cones follow from Wigner–Eckart under O. The two-parameter spin-3/2 k·p family with special isotropic lines is known from multifold fermions (Mañes 2012; Bradlyn et al., Science 2016; Tang–Zhou–Zhang, PRL 2017).
- **One shared c.** In D'Ariano–Perinotti and Bisio–D'Ariano–Perinotti, every species is built from the same Weyl automaton, so one c (with DSR deformation) is structural. Here it is tuned.
- **Naturalness.** Equal speeds for many species in a free theory, by tuning, is the known naturalness problem of emergent Lorentz invariance (Chadha–Nielsen 1983; Volovik; Liberati et al.). Existence at codimension about 11 in a 49-parameter family is expected from counting, and κ₁% ≲ 1e−3 makes it physically marginal.
- **Sum rule.** Interesting as a no-go, but modest.

## (f) Required changes before the H5-obs run

**Must fix**
1. Register κ₁% for the tuned and generic coins as a primary reported quantity. Disclose my measurement.
2. Redesign or relabel H5-obs. Either make the packet scale k_typ ≲ κ₁%, which is infeasible at L = 256 in 3D, or state that the test probes O(k²) behaviour and cannot certify the first-order cone. In the latter case it should not sit in the significance bar as evidence for one cone.
3. If H5-obs is kept, still run the registered version and report it.
4. Apply the same band-selection rule to the controls, either by dropping the slowest T cluster per block (and two G clusters for U1′) or by including the flat clusters in the tuned packet.
5. Add near-miss controls (tuned coin perturbed to 1%, 5% and 20% first-order spread) and a linearised (first-order ω) evolution as the reference.
6. Base t on the actual maximum group speed over the k-ball. Report the probability in the wrap zone (|x_i| > 118), and fail if it exceeds 1%. Spot-check L = 512.
7. Certification: check the species pattern. Make "distinct" phase- and symmetry-invariant. Compute codimension from smooth residuals.
8. Fix the "36 of 48" wording. Give the continuation diagnostics thresholds: zero assignment failures and min weight ≥ 0.9.

**Nice to have**
1. Average over 3–5 χ seeds.
2. Add asserts to the sum-rule check, and close the Gram and degenerate-case gaps.
3. Add a 1D long-line packet test of the per-direction dispersion.
4. Discuss the multifold-fermion and emergent-LI literature in docs.
