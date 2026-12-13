# STATE: living status

_Last update: 2026-12-13. Phase: **Phase 3, D6 round 5 complete: NULL for significance** (universal emergent light cone; pre-registered, reviewed by fresh-context subagents). Step-2 F23–F27, step-3 F28–F35, step-4 F36–F41, round-5 F42–F46. Proposal evidence: `PROPOSAL_EVIDENCE.md`._

## Environment (VERIFIED)

| Item | Value |
| --- | --- |
| Fork / branch | `nissimrencohen/Universe24` @ `research/audit` (public fork of `Closer24/Universe24`) |
| Upstream code audited | `04269704b2856f6e281b538a312e7880bc76ff27` (fork `main` == upstream `main`) |
| Research code for all numbers | `41f8075460584bf8d606a861e4ad5ee4ec1cbd86` (engine unchanged) |
| Python / numpy / sympy | 3.11.18 / 2.4.6 / 1.14.0 in `.venv` (uv), never system Python |
| OS | Linux 6.18.44 x86_64, glibc 2.39, single core used |
| Isolation | Docker binary present but no daemon used; dedicated venv. Pre-run scan found no network, subprocess (except `date -u` in one test), or writes outside output paths |
| Full reproduction | `bash research/experiments/run_all.sh`: exit 0 in 2 min 35 s |

## Reproduction table (all VERIFIED at `41f8075`)

| # | README / doc claim | Claimed | Measured | Command / evidence |
| --- | --- | --- | --- | --- |
| R1 | Full test suite green | pass | **156 tests OK, 71 s** | `python -m unittest discover -s universe24/tests -t . -v` → `runs/phase1/unittest.log` |
| R2 | System smoke + replay | pass | **pass**, scalar oracle passed | `python -m universe24.system.checks --out …`; `verify --run …` |
| R3 | `verify --require-physics` fails on purpose | exit ≠ 0 | **exit 1** | `runs/phase1/require-physics.log` |
| R4 | Size-7 radius-1 burst conserves 366 | 366 | **366 at all 25 frames** | `prepare-model --size 7 --radius 1`; `run --steps 24`; E01 |
| R5 | Support at updates 0/5/12 | 25 / 137 / 32 | **25 / 137 / 32** | E01 (Engine) |
| R6 | No-halo symmetric control = free transport | identical | **identical at all 24 updates; 0 gate activations** | E01 |
| R7 | Sparse side-3 cubes, size 7, update 8 (lower / higher conc. vs free) | 13 / 3 | **13 / 3** | E02 (Engine-validated for the full window) |
| R8 | Dense side-2 cubes, size 5, integrated 1..30 | 5 / 11 | **5 / 11** | E02 (Engine-validated for the full window) |
| R9 | Four-run causal contrast nonzero; free control zero | ≠0 / 0 | **2 / 0** (aggregate node-load L1, updates 1–4) | E03 |
| R10 | Momentum proxy fails at blocked collision | (1,3,1)→(−1,3,−1) | **(1,3,1)→(−1,3,−1), Q=3** | E03 |
| R11 | Default radius-0 total occupation | 54 | **54** | E03 |
| R12 | Work schedule per node·update | 672 / 1,440 / 48 | **672 / 1,440 / 48** | E03 (`integer_work_profile`) |
| R13 | Only C0 clicks; integers do not grow | C0 only | **17,073 clicks, all C0; max 2 bits** | E03 on headline run |

**No mismatches.** Every reproduced number matches the repo exactly.

## What we added beyond reproduction (see FINDINGS.md)

* F4/F5: The support series is identical to free transport at every update and every L.
  The reconcentration at update 12 is specific to the periodic 7-lattice (32 → 49 → 85 for L = 7 → 9 → ≥11).
* F8: 13/3 is the most favorable of 30 single-update windows. On fresh samples (128 cases each) the gate's effect on concentration is indistinguishable from zero.
* F12: The headline state recurs exactly after 7,560 updates (free transport: 42).
* F13: Over 3,000 updates the gate produces no relaxation. Late concentration matches free transport (difference −0.003 ± 0.03) and stays 2.5–3.3× above the uniform baseline.

## Open questions

1. Which additional conserved quantities or constraints keep localized preparations from relaxing (F13)? Is there a conserved vector current that could serve as a momentum account?
2. Is there any preparation family where the gate has a statistically robust macroscopic effect, such as a transport coefficient or front speed, not just isolated cases?
3. Do localized, persistent (periodic or translating) gate-active structures exist, or is all structure prepared?
4. Can holding delays define an operational effective signal speed (optical-metric candidate) that is consistent across probes?

## Next step

**D6 round 6 complete for significance: no result changes the main conclusion** (`qca/PREREG_D6_step6.md`; order R4, R2, R5, R3′, R1).
- R4 (Dirac mass): derivation done, registered numeric bar FAILED, not significant (F49, `qca/DERIVATION_D6_step6.md`).
- **R1: MET its pre-registered bar** (F50). c_max = 1/3 for U1 and U1′; g* = 1/3 exactly; closed-form U1 coins for any
  c ∈ (0, 1/3]. This is a first-order, group-theoretic lemma; κ₁% is unchanged. Review 3: met, with wording caveats.
- R5 (descriptive): W₃ = 0; exact doubler at π(1,1,1); spinor k=0 nodes chirally balanced (F51).
- R2: **bar NOT met (final, F52).** Tensor sector nulled exactly (9/20 LM runs; independent Riesz-projector check to
  3e−12). Spinor sector not achieved in 60 LM and 22 joint Gauss–Newton runs: the residual falls only by collapsing the
  0.25 gaps. Evidence, not proof, of incompatibility with the gap rule.
- R3′ (descriptive, F53): O forbids the D'Ariano–Perinotti O(k²) xyz term; the leading Weyl anisotropy is O(k³),
  b ≠ 0 in 28/28 clusters.
- I1 (inverse search): downgraded by review 4 to descriptive and low priority; not run.
- Round-5 tail: complete (H5-U count final, F43; substitute controls, F45).

### D6 round 5 summary

Pre-registration: `qca/PREREG_D6_step5.md` (a13d32a; notes 1–5; Addenda A–C, stricter only; changelog inside).
Reviews: `qca/REVIEWS_D6_step5.md`. Results: F42–F46.

| Hypothesis | Verdict | Evidence |
| --- | --- | --- |
| H5-nogo (U0 impossible) | **PROVED** (theorem); numerics consistent (3/3 restarts ≥ 2.4e−3) | F42, `qca/SUMRULE_PROOF.md` |
| H5-U (shared isotropic cone, U1/U1′) | **Exists**: U1 and U1′ recertified to 1e−14, codim 12 (analytic 12). Final count: U1 2 distinct, U1′ 9, U2 18; max κ₁% 7.2e−3 | F43 |
| κ₁% conjunct (Addendum B1, ≥ 0.05) | **FAIL**: 8.8e−4 (U1), 7.6e−4 (U1′) | F44 |
| H5-obs (packets on one cone) | **FAIL**: F_shell 0.84–0.87 < 0.9 on 3 χ seeds; wrap 4–5%; R_prop alone not discriminative; re-spaced generic controls 0.66–0.81 (substitute, note 7) | F45 |
| Significant (A2 + B1) | **NO**: null | F46 |

### D6 step 4 summary

Pre-registration: `qca/PREREG_D6_step4.md` (c9ec343). Code: c220af5 and f271977. Results: F36–F41.

| hypothesis | role | verdict | evidence |
| --- | --- | --- | --- |
| H4A-lin (massless Weyl cones exist) | 4A | **PASS** 200/200: Weyl ±1 and spin-1 ±2 cones, isotropic at leading order | F37 |
| H4A-iso (isotropic long-wavelength limit) | **4A primary** | **FAIL** 0/200: spin-3/2-type (G3/2) cones anisotropic, A 1.06–1.41 per coin (classical √3) | F37 |
| H4A-universal (one speed) | 4A | **FAIL** 0/200: species speeds differ by 2.75–5,010× | F37 |
| ID4A (which parameters give isotropy) | 4A identification | 4 conditions on the G3/2 block only; an isotropic coin was constructed (A − 1 = 1e−7); anisotropy returns at finite k | F38 |
| H4B-geom (pairwise MI reads out adjacency) | 4B secondary | **PASS**, t = 1…8 (P 0.89–1.00, ρ ≈ −0.9) | F40 |
| H4B-late (readout survives scrambling) | 4B | **PASS**, against the stated expectation; Haar no readout; shadow local only | F40 |

Reproduce: `python research/experiments/e15_dispersion.py` (about 3 h, under 1 GB; the Brillouin-zone sweep dominates). Then `bash research/experiments/run_d6_step4.sh` and `python research/experiments/e16_info_geometry.py L2` (about 3.5 h, measured peak 11.4 GB). Then `python research/experiments/e16_analyze.py`.

### D6 step 3 summary

Pre-registration: `qca/PREREG_D6_step3.md` (951777c). Addendum: Part A 543d60e, Part B dd6e112, B4 engineering notes 27abea5 and 6cf64aa (no criteria changed). Results: F28–F35.

| hypothesis | role | verdict | evidence |
| --- | --- | --- | --- |
| H-collective-cal (does step 2's encoding survive number conservation?) | primary | **FAIL; SURVIVES = no** in A3, A4 and B6 (max dev 0.36 / 0.67 / 0.55; limit 0.10) | F29 (E10) |
| H-conserved | registered | **FAIL**: number exact (2.1e−11); N=1 ballistic (α 0.965); N=2 α 0.727 undetermined | F30 (E11) |
| H-slowdown (matched qubit pair, 27 cells) | primary | **FAIL**: slower at dilute N=3 (t90 6/6 vs 3/2); not slower at half N=13 (t90_rec 2 vs 2) | F32 (E13) |
| Same-law 6-port slab, 2×2×1 | secondary, not counted | not distinguishable (all t90 > T) | F33 (E14) |
| Step 2 under the step-3 metric | post-hoc, exploratory | calibrated criterion holds for A, C, D, E; fails for B | F34 |

Hardware and implementation events (`runs/hardware_events.log`): 3 container restarts are logged INCONCLUSIVE (hardware). The 8 E13 OOM kills are logged as **implementation error** (our memory estimate omitted the 2¹⁴×2¹⁴ Gram copies), not hardware; they were first logged as hardware and relabelled on 2026-12-03 at the owner's request. Every affected run was rerun or resumed; no verdict comes from a killed attempt.

Reproduce: `bash research/experiments/run_d6_step3.sh` then `bash research/experiments/run_d6_step3_addendum.sh`. Both are sequential and resumable, with a 13 GB memory guard. On this machine they need about 12.5 GB peak (E13) and roughly 20 h of compute in total.

### D6 step 2 summary (pre-registration `qca/PREREG_D6_step2.md` at 7981e71; results F23–F27)

| config | H-sat | H-spread (D_y / OTOC) | PRIMARY | controls | "every cell holds it" | scrambling |
| --- | --- | --- | --- | --- | --- | --- |
| A tet2 2³ | pass | pass / **fail 0.745** | fail | pass | fail | fail (finite size, see E) |
| B diag4 2³ | **fail** | **fail** / pass | fail | pass | fail | fail |
| C face6 2³ | pass | **fail** / pass | fail | pass | fail | pass |
| D vert8 2³ | pass | **fail** / pass | fail | pass | fail | pass |
| E tet2 3³ (27 qubits) | pass | **fail** / pass 0.996 | fail | pass | fail | pass |

Robustness draws: H-sat fails in 4 of 8; D_y fails in every d ≥ 4 draw, and the random-circuit control also fails it (F25).

Reproduce: `bash research/experiments/run_d6_step2.sh`. It runs sequentially and resumably, needs about 12 GB peak for E (on a 15 GB machine) and takes about 10 h on this machine.

### Proposed Phase 3 shortlist (not started)

| # | Direction | Gap (GAPS.md) |
| --- | --- | --- |
| D1 | Conserved-charge census: exhaustively find linear and quadratic local invariants, and test for a conserved vector current | G2 momentum / stress-energy |
| D2 | Transport regime: ballistic vs diffusive vs localized response of a single perturbation, large L, many seeds, capacity vs free | G1 balancing / distribution |
| D3 | Emergent persistent structures: exhaustive search for localized oscillators or translating gate-active patterns | G4 massive bodies / emergent structure |
| D4 | Operational delay metric: measure held-time delay through prepared congested media and test the probe independence the equivalence principle needs | G3 metric / clocks |
| D6 | **Owner's idea, interpretation B, ACTIVE (steps 2–4 done, F23–F41; stopped for review):** Universe24-Q, a 2O-covariant quantum walk / QCA on the same lattice and labels. H1 existence: done (F21). H2 continuum isotropy and dispersion: done in step 4A (F36–F39). H3 interference vs classical control. Multi-particle (per-slot superposition of occupation, the quantum capacity gate): later, small lattices | G5 Lorentz, G10 quantum |
| D5 | Coarse-grained isotropy and front speed: compare to the 1/√3 zigzag bound and to cube vs sphere anisotropy | G5 Lorentz / light cone |

## Phase 0 record

**Setup (VERIFIED).** `gh auth status` reports the token invalid, but REST via `gh api` works. `gh repo fork` (porcelain) is unavailable here; it wasn't needed because the fork already existed (public, parent `Closer24/Universe24`).
`origin` = fork. `upstream` = `https://github.com/Closer24/Universe24`, added and used read-only (fetch only).
`research/audit` was created from `main` and pushed with tracking. `research/runs/` and `.venv/` were added to `.gitignore` (the root `runs/` pattern already covered `research/runs/`).

**LICENSE / CONTRIBUTING (3 lines).**
1. MIT: a public derivative fork, modification, redistribution and research publication are all permitted, provided the copyright and permission notice is kept in copies. There is no warranty.
2. CITATION.cff asks users to cite the software (author Alon Gonen). The LICENSE holder reads "Tester" (F15).
3. CONTRIBUTING governs upstream contributions only: one fixed law, no runtime law switches, include failures and domain limits, and generate evidence under ignored `runs/`. It does not restrict a fork's research.

**AGENTS.md summary.** One CLI, one Engine, one fixed law. Rule3 is preserved exactly. All updates read one old snapshot, with full rewind.
Exactly 48 channels (144 integers) with no hidden state. The polynomial has degree ≤3 with target plus at most one face edge, and acyclic old-a reads.
Preparation finishes before evolution, and only the Engine evolves state. Bundles are immutable schema-3 with mandatory 2O symmetry.
Mechanics are not physics, and the free-transport control and unfavorable comparisons must be kept. Generated evidence goes in ignored `runs/`, and the full test suite plus the scalar smoke run after structural changes.

**Conflicts with the research prompt (reported, resolved by prompt precedence):**
1. AGENTS says not to restore an experiment menu or commit experiment archives. We add `research/experiments/*.py` to the fork branch. They are outside the package and CLI, and outputs stay gitignored, so rule 10 is kept.
2. AGENTS rule 5 says only the Engine advances state. The harness has an independent fast stepper for long-horizon measurement. It is Engine-validated, never feeds the Engine, and its caveat is noted in F19.
3. Branch: this cloud session was assigned `claude/gracious-tesla-dvcv0o`. Per your explicit instruction, all work is on `research/audit`. Nothing is pushed to the session branch: on your instruction it was deleted, and `git ls-remote origin` shows only `main` and `research/audit` (checked 2026-12-03).

No engine, model, test or doc file of upstream was modified (`git diff 0426970 -- universe24 docs README.md AGENTS.md` is empty).
