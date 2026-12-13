# Handoff note (research audit, D6 rounds 5–6). Read this first after a context reset

Updated 2026-12-13 22:55 UTC. Branch: `research/audit` (push only here; never main or upstream; no PRs).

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
  - **R2** second-order nulling: bar not met (final). LM tally in F52.
  - **R3′** done (F53, descriptive): O forbids the DP xyz term. Leading Weyl anisotropy is O(k³), helicity-odd,
    a + bΣk̂⁴ with b ≠ 0. The even-t³ = 0 sharp test holds in 28/28 clusters.
  - **I1** (inverse search) downgraded by review 4 to descriptive and low priority. Run it only if nothing else is
    queued.
  - **R2 closed (16:05): bar not met (F52 final).** Joint Gauss–Newton runs: 11 unguarded, all stalled through gap
    collapse with c falling toward its floor; 11 guarded, all stalled at the gap wall. The independent check
    `e24_cert.py` (controls pass) was never triggered, because no run reached 1e−8.
- **Round 6 status: the lead's stop condition "ideas run out" (for changing the main conclusion) was reported at
  16:10.**
  - Remaining narrow, optional items, none able to change F44/F46: R4′ (Dirac with log-gas + τ nulling), tensor nodes
    at k ≠ 0, the I1 descriptive run, and a bar-(a) analytic functional for the spinor sector.
  - Each needs pre-registration and a reviewer.

- **TOP5 cloud queue (user's acceleration plan; prereg `PREREG_TOP5_cloud.md`), done 18:37:** T4 HaPPY hard bars pass;
  T2 MM dimension passes; T2 BD passes, but only because the noise is large; T1 ℓ₃ = 0 for 2O and 0.66 for the 2T
  control. The local PC owns #5 (space from Hilbert space) and #3 (CDT); do not duplicate. Reports: at most 5 lines.

- **Round 7 (user 22:23: "keep managing loads"; prereg `qca/PREREG_D6_step7.md`):**
  - **A1:** inconclusive (F54).
    - Within the spinor sector alone, G* = 0.58–0.75 ≥ 0.25 at all 43 points.
    - The joint 18-cluster gap is 0.09–0.18 < 0.25, so the tension is cross-sector crowding.
    - A1b (LP) cannot give a no-go.
  - **C2:** dropped (tautological bar).
  - **I1:** descriptive, running: `experiments/i1_inverse.py`, seeds 7000–7009, 3 parallel, log
    `runs/I1_inverse/i1.log`, ~20 s per LM iteration.
  - The PC owns P1, L2, #5 and #3-4D.

**Key code.**
- `experiments/e17_universal_cone.py`: U1 residuals and recertify.
- `e19_second_order.py`: second-order formula, per-sector residuals, LM, rank.
- `e21_closed_form.py`: closed-form U1 coins; `copies`, `mult_single`, `mult_g`.
- `e21_exact_check.py`: exact check over Q(√2).
- `e22_weyl_iso.py`: Cauchy Taylor coefficients (`band_coeffs`), r3prime. `e23_spinor_gn.py`: note-4/4a–c solvers. `e24_cert.py`: independent Riesz-projector certification.
- `e18_dirac_mass.py` and `e18_dirac_scaling.py`; `e20_chirality.py`.
- To run: `cd research && OPENBLAS_NUM_THREADS=1 PYTHONPATH=$PWD:$PWD/experiments ../.venv/bin/python experiments/<script>`.
