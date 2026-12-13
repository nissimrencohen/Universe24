# Handoff note (research audit, D6 rounds 5–6). Read this first after a context reset

Updated 2026-12-13 14:22 UTC. Branch: `research/audit` (push only here; never main or upstream; no PRs).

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
- **Queue, in order:**
  1. **R3′.** O(kⁿ) equivalence with the D'Ariano–Perinotti / Bisio et al. small-k dispersion. Descriptive; needs a
     pre-run reviewer.
  2. **Inverse search (autodiff).** Only where R1/R2/R4 show the target is allowed. Pre-register separately. Candidate:
     tensor-sector second order is allowed; spinor is not.
  3. **Own ideas, ranked.**
     - (a) R4′: Dirac block with the other clusters at log-gas equilibrium plus nulling of the block τ-components
       (4 linear conditions on 16 quasi-energies). Predicts better than O(m) error scaling.
     - (b) An analytic no-go for the spinor anisotropic G3/2 conditions (bar a of R2).
     - (c) Locate the tensor-sector nodes at k ≠ 0 required by F51.

**Key code.**
- `experiments/e17_universal_cone.py`: U1 residuals and recertify.
- `e19_second_order.py`: second-order formula, per-sector residuals, LM, rank.
- `e21_closed_form.py`: closed-form U1 coins; `copies`, `mult_single`, `mult_g`.
- `e21_exact_check.py`: exact check over Q(√2).
- `e18_dirac_mass.py` and `e18_dirac_scaling.py`; `e20_chirality.py`.
- To run: `cd research && OPENBLAS_NUM_THREADS=1 PYTHONPATH=$PWD:$PWD/experiments ../.venv/bin/python experiments/<script>`.
