# Handoff note (research audit, D6 rounds 5–6). Read this first after a context reset

Updated 2026-12-13 14:40 UTC. Branch: `research/audit` (push only here; never main or upstream; no PRs).

**Rules.**
- The Engine is never modified. Experiments live in `research/`, and outputs go to the ignored `runs/`.
- Pre-register every hypothesis and its bar (append-only). Get a fresh reviewer subagent before each run and before
  any "significant" claim, and record the reviews.
- Run single-thread BLAS (`OPENBLAS_NUM_THREADS=1`), at most 4 jobs on 4 cores. Do not start a job estimated above
  13 GB.
- Commit trailer: Co-Authored-By plus Claude-Session lines (see recent commits).
- Report negatives plainly. **Stop and report only on a result that meets its bar AND changes the main conclusion, or
  when ideas run out** (the lead's 14:21 instruction).

**Where things stand.**
- Round 5: null for significance (F46). The tail is complete: F43 final counts, F45 substitute controls (note 7).
- Round 6 (`qca/PREREG_D6_step6.md`; reviews `qca/REVIEWS_D6_step6*.md`; derivations `qca/DERIVATION_D6_step6.md`):
  - **R4** Dirac mass: derived; numeric bar FAILED (F49).
  - **R1** c_max = 1/3, g* = 1/3 exact, closed-form U1/U1′: **met its bar**, but the lead judged it narrow and not a
    breakthrough (F50).
  - **R5** chirality and doubling: descriptive (F51).
  - **R2** second-order nulling: bar not met. Tensor sector nulled exactly; spinor rank 13 < 15; log-gas lemma (F52).
    The background LM runs (`e19_second_order.py lm {both,tensor}`) were finishing at 14:22. Tally them into F52 with
    the snippet in F52's history: count runs on U1 and the minimum residual per sector.
  - **R3′** done (F53, descriptive): O forbids the DP xyz term. Leading Weyl anisotropy is O(k³), helicity-odd,
    a + bΣk̂⁴ with b ≠ 0. The even-t³ = 0 sharp test holds in 28/28 clusters.
  - **I1** (inverse search) downgraded by review 4 to descriptive and low priority. Run it only if nothing else is
    queued.
  - **R2 note 4 (active, 14:32).**
    - Diagnostic: the spinor rank deficit (13 on U1 vs 16 effective) consists of 3 identities consistent with r = 0.
      There is no local obstruction, and the LM endpoints were off U1 or below the gap rule.
    - New method: `experiments/e23_spinor_gn.py`. Sector-split Gauss–Newton; the tensor block is fixed at the exact
      tensor solutions (lm_tensor 0, 4, 6, 8, 16, 18); 6 starts each.
    - Status: mechanics check passed; **waiting for the review of note 4 before any U1 run.** The reviewer also
      advises on an independent certification (Cauchy or Richardson) for bar (b) at 1e−8.
    - If bar (b) is met: get an adversarial reviewer, compute κ₁% (A2 predicts about 8.2e−3 vs F44's 1e−3), and
      judge whether it changes the main conclusion.
- **Queue after that:** own ideas (a) R4′ Dirac with log-gas plus τ nulling; (c) tensor nodes at k ≠ 0. Idea (b),
  the analytic no-go, is superseded by note 4's diagnostic: there is no rank obstruction.

**Key code.**
- `experiments/e17_universal_cone.py`: U1 residuals and recertify.
- `e19_second_order.py`: second-order formula, per-sector residuals, LM, rank.
- `e21_closed_form.py`: closed-form U1 coins; `copies`, `mult_single`, `mult_g`.
- `e21_exact_check.py`: exact check over Q(√2).
- `e22_weyl_iso.py`: Cauchy Taylor coefficients (`band_coeffs`), r3prime. `e23_spinor_gn.py`: note-4 solver.
- `e18_dirac_mass.py` and `e18_dirac_scaling.py`; `e20_chirality.py`.
- To run: `cd research && OPENBLAS_NUM_THREADS=1 PYTHONPATH=$PWD:$PWD/experiments ../.venv/bin/python experiments/<script>`.
