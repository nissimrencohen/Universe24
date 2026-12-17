# Handoff note (research audit, D6 rounds 5–8). Read this first after a context reset

Updated 2026-12-14 17:20 UTC. Branch: `research/audit` (push only here; never main or upstream; no PRs).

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
  - **I1:** done, null (F55): 10/10 hit maxit, wall-pinned; best max|λ| = 2e−3.
  - The cloud queue from the 22:23 plan is empty.
  - The PC owns P1, L2, #5 and #3-4D.

- **Round 8 (`qca/PREREG_D6_step8.md`; FINDINGS F56–F62). User's 10:42 standing instruction:** never leave the
  cloud idle. Queue: R4′, then T-nodes, then my own ideas, each with a reviewer at pre-registration.
  - **R4′:** P2 slopes are about 2, but this is a registered FAIL on the float floor. N3 (E5/2) passes (F56).
  - **T-nodes:** a ~21-dim tensor-null family (F57).
  - **N4-KKT:** stalls are not KKT points (F58).
  - **N5/N5b:** GN-SQP, a third optimizer null (F59).
  - **N6:** third-order c₃ nulling, null. The trajectory is an artefact: a cone was flattened to the 0.03 cutoff
    (F60). N6-KKT was withdrawn.
  - **N7:** Φ*(c) is flat at ~0.008 for c = 0.06–0.20, so no lattice-artefact scaling (F61).
  - **N8:** family-constrained c₃/c descent. 4 starts converge to one point: c = 0.113, max|c₃|/c = 0.1666, near the
    lattice baseline −Σk̂⁴/6 (F62).
  - **N8b:** jams at a nonsmooth corner of the gap walls (s₃ = 0.07).
  - **N9:** inconclusive. The coverage is degenerate, but a + bΣk̂⁴ is exact to 7e−10 (F63).
  - **N10/N10b:** gap floor 0.20/0.15 and CMIN 0.06 leave max|c₃|/c at 0.165–0.167. c runs to its floor (F65).
  - **N11:** single-component KKT descent. H11 rejected; one cone component was driven to 1.8e−5 (F64).
  - **N13:** the coin correction to c₃/c is O(1) (F66).
  - **N14:** the family nearly locks the axial c₃ (family/full gradient ratio 1–2%) (F67).
  - **N15:** the exact formula c₃ = ⅓Re(⟨ψ″|D|ψ⟩ + ⟨ψ′|D|ψ′⟩) is verified to 9e−11. The axial lock is an out /
    ⟨ψ′|D|ψ′⟩ cancellation, and in-cluster ψ′ = 0 on the family (F69).
  - **N16 (Pareto, running):** in progress. λ = 10³…1 stay at max|c₃|/c ≈ 0.165–0.167 with max|t₂| ≤ 6e−4.
    λ = 0 reaches 0.087, but only with t₂ = 0.108. After the container restart the chain was resumed
    (`n16_resume.log`, λ = 0.1, 1e−2, 1e−3).
  - **N17:** an eigenphase k⁴ fit confirms the N11 zero (F68).
  - **N18:** lemma: tensor c₂ = 0 ⇒ [M,h] = 0 ⇒ in-cluster ψ′ = 0 (F70). The registered bar failed on a basis-phase
    bug in the check; after the fix the lemma holds.
  - **N19/N20:** the lock is near-axial, and there is no fifth-order lock (F71).
  - **N21/N23/N24:** the lock holds at 42 + 10 + 23 family points (median 0.018), out to distance ~2. It is tighter at
    small c for 3 of 4 clusters; cluster 2 is the exception (F72, F74, F78).
  - **N22/N25:** the cancellation is diffuse among the 6 T clusters, and no two-cluster model explains it (F73, F75).
  - **N26:** the Weyl (spinor) cones are not locked, so the lock is tied to the tensor c₂ = 0 conditions (F76).
  - **N27:** Weyl c₃ descent 1.9 → 0.25, stopped by the c floor (F77).
  - **N28 (running):** the same descent with CMIN 0.06 (`n28_<start>.log`; summary `n27_c06_<start>.json`).
  - **N29 (reviewer pending):** coin-metric robustness of the lock (`e45_n29_metric.py`).
  - Scripts: e29 (N6), e30 (N7), e31 (N6-KKT, unused), e32 (N8/N8b), e33 (N9), e34 (N10), e35 (N11), e36 (N17),
    e37 (N16), e38/e38b (N15), e39 (N18–N20), e40 (N21/N23/N24), e41 (N22),
    e42 (N25), e43 (N26), e44 (N27/N28), e45 (N29). The scratch env with scipy is needed
    for e28c and e30.

**Key code.**
- `experiments/e17_universal_cone.py`: U1 residuals and recertify.
- `e19_second_order.py`: second-order formula, per-sector residuals, LM, rank.
- `e21_closed_form.py`: closed-form U1 coins; `copies`, `mult_single`, `mult_g`.
- `e21_exact_check.py`: exact check over Q(√2).
- `e22_weyl_iso.py`: Cauchy Taylor coefficients (`band_coeffs`), r3prime. `e23_spinor_gn.py`: note-4/4a–c solvers. `e24_cert.py`: independent Riesz-projector certification.
- `e18_dirac_mass.py` and `e18_dirac_scaling.py`; `e20_chirality.py`.
- To run: `cd research && OPENBLAS_NUM_THREADS=1 PYTHONPATH=$PWD:$PWD/experiments ../.venv/bin/python experiments/<script>`.

### Round 8 update (N30–N35)
- **F79 correction:** every lock ratio since N14 was biased low by the p₄₈ artefact (y = c₃/c(p₄₈)). The corrected
  ratios use y_meas = c₃/(measured slope).
  - N30 (F80): the corrected N21 bar fails, median 0.086. Clusters 3–4 are locked at ~0.04; clusters 1–2 at ~0.1.
  - N32 (F82): the partial lock is axial.
  - N31 (N24 rerun with y_meas) is running.
- **N33 (analytic F67):** exact axial closed form c₃/c = −1/6 + c²/6 + (1 − m_b)/4 + ⟨Ku|(D − s)|Ku⟩/s. A C₄ lemma
  gives R_in ≡ 0 along the axes. Pre-registered; under review.
- N34 (which term carries the lock) and N35 (Weyl with y_meas + closed form) are pre-registered.
- N16 Pareto: max|c₃|/c ≥ 0.165 whenever max|t₂| ≤ 6e−4. The λ = 0.01 and 0.001 resumes are running.

### Round 9 update (N36–N66; F86–F97). State as of 2026-12-17 04:10Z
- **Driver.** `e48_n36_37.py` drives the N8 trust region (`e32`) on one objective. The objective is set by
  N36_OBJ = dev | b | ball | ballc | bc.
  - Other env: N36_FLOOR A–F (gap, CMIN), N36_START, N36_SUFFIX, N36_MAXIT, N36_JSET, N36_C0 (pin target) and N36_CSTOP
    (stage-1 stop that writes `stop<SUF>.json`).
  - Output: `runs/E26_tnodes/n36_<j><sgn>[_FL]<SUF>.json`.
- **Results.**
  - Axial dev drift: − grows superlinearly as the gap floor falls (F91, F93).
  - The + side stalls at an exact bound, c ≤ 1/3 (F94 lemma, `e50`). F97: N56 replicates it, and N43 climbs only to +0.017.
  - The third-order cone is exactly a + b·Σk̂⁴ on the tensor-null family (F95, `e51`); b is not an isotropy measure
    off the family.
  - Removing b turns the anisotropy into an isotropic a ≈ −1/6 (F96). The joint isotropy hold-out is a conflict
    between clusters (N62). Best max|b|: 0.075–0.079 at c ≈ 0.11, and 0.185 at c 0.319 (N61, start-confounded).
  - The U1-only plateau is about 0.05 at gap 0 (F97, N51).
- **Running at the time of writing (see the PREREG tail for each one's registered criteria).**
  - N43 rerun: `n36_3+_B_x_run2.log`.
  - N56 rerun: `n36_1+_E_x_run2.log`. Replication check to ≤1e−9, then an eigenphase check at c ≈ 1/3.
  - N65: `n36_1+_D_pair12.log`.
  - N66 stage 1: `n36_0+_B_c20s1.log`. An auto-launcher starts stage 2 (`n36_0+_B_ballc_c20.log`) when stage 1 ends.
- **Infrastructure.** The container was reclaimed on 2026-12-15 at about 12:00Z, killing N56, N43 and N60 (recovered
  from logs or rerun). After any restart, check `ps` and the log tails before relaunching.

### Round 10 update (N66–N85; F96 isotropy-vs-c, F98 axial freeze). State as of 2026-12-17
- **Driver additions (`e48`).**
  - Objectives `abc` (a_J, b_J, 40(c − C0)) and `devc` (dev − N36_DTARGET, 40(c − C0)); DTARGET defaults to 1/6.
  - Two-stage pinned runs: stage 1 with N36_C0 and N36_CSTOP, then `e52_retract_stop.py <src> <dst>` (run it from
    `experiments/`; it retracts to convergence), then stage 2 from the retracted stop.
  - `e53_gap_adjacency.py <n8 json> <J> <floor>` lists the active gaps and whether J is adjacent to one.
  - `e49_n42_verify.py` overwrites `n42.json`: back it up and restore it; set E17.GAP and N8.CMIN for floors other than B.
- **Isotropy floor vs c (F96).** Best max|b| is 0.0725 / 0.079 / ~0.10 / 0.146 / ~0.18 at c 0.072 / 0.113 / 0.20 /
  0.255 / 0.32. The rise is convex, start-independent (N73, N76) and does not vanish at low c.
- **Axial freeze at fixed c (F98).** On the + side dev rises only 0.003–0.065 on every cluster: there is no axial null.
  The − side (DTARGET −0.2) moves 2–12× further (N77, N80, N81), carried by T2. a/b trade on 3 of 4 clusters.
- **Running at the time of writing.** N83 (J0 −), N84 (+ push from N77's endpoint, hysteresis test), N85 (J3 −) and
  the N43 rerun. Scoring rules are at the PREREG tail. N82 (gap-adjacency prediction) stands at 1–1 and awaits N83.
- **Stall rule.** Use the window rule (best-so-far change > 0.002 over the last 40 iterations), not the path-rate rule.
- **Update (later on 2026-12-17).**
  - **New tool.** `e54_kkt_pinned.py <n8 json> <J> <GAP>` is the pinned-gradient KKT certificate. A level claim needs a
    projected gradient < 1e−6 at the 2e−4 active threshold and correct multiplier signs (≥ 0 for −, ≤ 0 for +). A
    stall or collapse alone does not certify a level: N83 and N85 failed the test.
  - **Results N83–N93.**
    - The − side is gap-limited on J1 and J0: KKT levels at 0.20 / 0.15 / 0.10 of −0.112 / −0.172 / −0.322 (J1) and
      −0.162 / −0.289 at 0.15 / 0.10 (J0).
    - The + ceiling barely moves: 0.051 / 0.057 / 0.060 (J1). It is reached again from the − side (N84, N87).
    - H82 refuted. N91 retracted the "symmetry image" reading of N87.
  - **Running.** N94b (J3 −, gap 0.10; provisional, since L_B(J3) is uncertified), N95 (J2 −, gap 0.10), N96 (J0 +,
    gap 0.20) and the N43 rerun.
  - **Labels.** The log's `T_omega` list is in tcl() order. Use `matched()` for J identities. At N8end: J0 −2.438,
    J1 −0.437, J2 1.457, J3 2.291.
