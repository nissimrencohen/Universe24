# STATE: living status

_Last update: 2026-12-02. Phase: **Phase 3, D6 step 2 complete (many-body Universe24-Q, pre-registered); stopped for owner review as instructed.** H1 verified (F21); H2 preliminary (F22); step-2 results F23–F27._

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

**Stopped after D6 step 2, as instructed. Waiting for the owner.** Do not start step 3 (few-particle / number-conserving sector) or step 4 (tensor networks) before approval.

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
| D6 | **Owner's idea, interpretation B, ACTIVE (step 2 done, F23–F27; stopped for review):** Universe24-Q, a 2O-covariant quantum walk / QCA on the same lattice and labels. H1 existence: done (F21). H2 continuum isotropy and dispersion (Weyl/Dirac?): next. H3 interference vs classical control. Multi-particle (per-slot superposition of occupation, the quantum capacity gate): later, small lattices | G5 Lorentz, G10 quantum |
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
3. Branch: this cloud session was assigned `claude/gracious-tesla-dvcv0o`. Per your explicit instruction, all work is on `research/audit`. The same commits are also mirrored to the session branch so they survive the container.

No engine, model, test or doc file of upstream was modified (`git diff 0426970 -- universe24 docs README.md AGENTS.md` is empty).
