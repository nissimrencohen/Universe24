# Independent reviews: D6 round 5

Protocol (from 2026-12-13):
- **Review 1:** before each new run, a reviewer subagent with fresh context critiques the pre-registration.
- **Review 2:** before any result is called significant, a second fresh reviewer tries to break it.
- Raw reviews are stored verbatim next to this file. This summary lists what changed in response.

## Review 1: pre-registration critique (before certification and H5-obs)

Raw text: `REVIEWS_D6_step5_review1_raw.md`. The reviewer could read the repository and write only to the scratchpad.

| # | Finding | Response | Where |
|---|---|---|---|
| a | The sum-rule proof is correct. It has gaps: Gram invertibility at fixed i, the degenerate-W_ρ and merge cases, and the fact that the G3/2 doubled-Weyl line is numerical. The check script did not assert. | Gaps closed in the proof text; scope stated; check script now asserts | SUMRULE_PROOF.md, e17_sumrule_check.py (48b153a) |
| b1 | `certify` is not independent of the solver. It re-evaluates the same first-order algebra; only V5 touches U(k). | It is now labelled an implementation cross-check | Addendum B2 |
| b2 | The species pattern is never checked, and zero bands inside linear clusters are skipped silently. | `recertify` requires the exact pattern and exactly one helicity-0 band per linear spin-1 cluster | Addendum B2, `recertify` |
| b3 | "Distinct" is vacuous: the global phase and central directions count for free. | Distinctness is now defined by invariants: c plus the sorted k=0 gaps, threshold 1e−3 | Addendum B2 |
| b4 | The codimension from eigenvalue residuals is unreliable. | Rank of the smooth-residual Jacobian. Gap inequality rows were excluded later (note 5). | Addendum B2, note 5 |
| c1 | **Wrong scale.** On the U1 restart-0 point, along (1,2,3), the reviewer measured min/max group speed of 0.97, 0.73 and 0.38 at \|k\| = 0.0025, 0.025 and 0.07. H5-obs at σ_k = 0.05 probes second-order dispersion. | Reproduced: κ₁% = 8.8e−4. H5-obs is relabelled. Significance now also needs κ₁% ≥ 0.05. | Addendum B, B1 |
| c2 | Periodic wrap; the time rule uses first-order speeds. | The wrap-zone probability is reported. The registered t rule is kept, with its limitation stated. | B4 |
| c3 | Selection asymmetry: the tuned packet drops its flat clusters, generic packets do not. | A matched-selection generic control drops the slowest spin-1 cluster per block | B4 |
| c4 | Low resolution; no near-miss controls. | Not run. By B1, H5-obs can no longer support a positive. | B4 |
| c5 | Continuation diagnostics had no thresholds. | Tuned coins need zero assignment failures and minimum weight ≥ 0.9 | B4 |
| c6 | A single χ draw. | Tuned coins are also run at χ seeds 5051 and 5052 | B4 |
| d | "36 of 48 states" overstates. | Corrected: 32 move on the cone, 4 + 6 are flat, 6 are quadratic | B3 |
| e | **Novelty is low.** The cones follow from Wigner–Eckart. The spin-3/2 family is known from multifold fermions in chiral cubic crystals (Mañes 2012; Bradlyn et al. 2016; Tang–Zhou–Zhang 2017). Tuning many species to one c is the known naturalness problem of emergent Lorentz invariance (Chadha–Nielsen 1983; Volovik; Liberati et al.). Codimension ≈ 11–12 is what parameter counting predicts. The sum rule is a modest no-go. | Accepted. The proposal and findings will state it this way. | FINDINGS F42+, PROPOSAL_EVIDENCE |

**Found after review 1 (by us, during recertification).**
- The raw solutions failed V3 at 1.2–1.6e−12, against the registered tolerance of 1e−12. The cause was floating-point
  roundoff from huge generators: ‖x‖ about 2–3e4.
- Each solution was re-expressed as the same unitary (coin change ≤ 1.0e−12) with its generator eigenvalues wrapped, then
  re-polished. With tolerances unchanged, it passes: V3 = 1.6e−15.
- The codimension was inflated by active gap-inequality rows; 9–10 gaps sit within 1e−6 of 0.25. Over equality rows it is
  exactly 12, matching the analytic count.
- See implementation note 5. The raw failure is kept in `runs/E17_universal_cone/recert_v1_rawonly.json`.

## Review 2: breaker review

Not yet run. It is required only before a result is called significant. A breaker-style review of the final claims is
planned in any case: the mathematical existence of the U1 cone, and the null on significance.

## Review C: critique of draft Addendum C (manifold robustness test)

Raw text: `REVIEWS_D6_step5_reviewC_raw.md`.

- **Verdict: do not run; stop with the null.** The test could essentially only confirm the null.
  - The proxy S(0.01) tracks the linear term, while the gate binds at k = 0.05.
  - S(0.05) ≈ 0.3 would remain even with the linear term removed.
  - A 30-proposal greedy search in 37 dimensions cannot deliver the 30–65× cut needed in two orders.
- **Implementation defects it found** (moot, since the test is not run):
  - Part 1 had no cap on rejections;
  - the code used one start where the text said "each" solution;
  - the step was normalised on x only, leaving the change in c unbounded;
  - the global-phase direction was not projected out;
  - "Final" did not run the full recertify.
- **New fact it found:** shifting the quasi-energies of a single irrep (C → e^{iθΠ_ρ}C) keeps every first-order equation
  exactly satisfied (residual 9.7e−14). There are 7 such directions besides the global phase. Random shifts changed S by a
  factor of 1–2 only. INFERRED from the reviewer's check, not re-run by us.
- **Response:** Addendum C withdrawn before running. Round 5 declared null for significance under B1. Second-order tuning
  is listed as a possible separate round, with the reviewer's warning that it is plausibly over-determined.
