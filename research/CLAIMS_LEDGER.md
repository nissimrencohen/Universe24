# CLAIMS LEDGER

Status key: **V** = VERIFIED by our run · **T** = covered by an upstream test we ran (156/156 pass) · **D** = DOCUMENTED only, no test or run found ·
**V\*** = verified but our run qualifies the interpretation (see the finding).
Evidence: `E0x` = `research/runs/E0x_*/result.json`; `test_*` = `universe24/tests/`.

## README.md

| # | Claim | Status | Evidence |
| --- | --- | --- | --- |
| C1 | 48 channels × (a,b,r) = 144 integers per node; no queue, padding or extra state | T | test_exact_48_channels, test_system_bundle |
| C2 | Update `divmod(2u+r,6)`, a←b, b←ell−a from one old snapshot | T, V | test_core T0.1, scalar oracle in system.checks (R2) |
| C3 | u has degree ≤3; each monomial touches target + ≤1 face edge | T, V | test_model_contract; E03 (672 monomials, max degree 3) |
| C4 | Three occupied slots hold the quartet; otherwise it rotates across the edge; fixed onsite turn follows | T, V | test_model_contract (all 16 words); harness stepper ≡ Engine |
| C5 | Gate expanded into one 672-monomial tensor with exact 2O covariance | T, V | test_model_contract, test_2o_contract; E03 |
| C6 | Prepared values stay positive: a,b ∈ {1,2}, carries 1..5, forward and backward | T, V | test_model_contract; E03 (max 2 bits) |
| C7 | Q conserved; node ΔQ = signed edge currents | T, V | test_load_contract; E01 (366 at all frames) |
| C8 | Four-run causal control: downstream occupation changes transported load | T, V | test_model_contract; E03 (2 vs 0) |
| C9 | No light/matter/dark-matter branches in the update rule | T | test_contract_audit (names/labels ignored) |
| C10 | Work = 672 monomials, 1,440 factor reads, 48 divmods per node·update | V | E03 |
| C11 | Integers do not grow with traffic in this sector | V | E03 (2 bits max) |
| C12 | Finite reversible sector recurs; concentration not monotonic | V | E04 (period 7,560; series non-monotone) |
| C13 | Radius-1 seed: 7 full core nodes + asymmetric 30-slot halo, total 366 | V | E01 (366); halo count from model metadata |
| C14 | Default radius 0 total 54 | V | E03 |
| C15 | Symmetric no-halo burst never activates the gate; motion is exactly free transport | T, V | test_model_contract; E01 (0 activations, bit-identical) |
| C16 | 24 updates conserve 366; support 25/137/32 at 0/5/12; "redistribution with reconcentration" | **V\*** | E01, E04. Numbers exact, but identical under free transport; reconcentration is L=7 wrap-around (F4, F5) |
| C17 | Sparse comparison 13/3 at update 8 | **V\*** | E02. Exact, but best single window; fresh samples ≈50/50 (F8) |
| C18 | Dense comparison 5/11 integrated 1..30 | V | E02 |
| C19 | Natural free-carrier momentum proxy fails at a blocked collision | T, V | E03 |
| C20 | Isolated carrier: one edge per update along a three-axis turning path | T | test_model_contract (all 48 roots, 6 updates) |
| C21 | Observer reconstructs a channel from clicks + explicit initial calibration | T | test_observer_contract, test_observer_cli |
| C22 | Board never opens full_trace or advances an Engine | T | test_board_contract (patched Engine.step) |
| C23 | Current tensor emits only C0 | V | E03 (17,073 C0) |
| C24 | Tests cover scalar oracle, inverse, big integers, 48 symmetries, 16 edge words, immutable bundles … | T | suite listing; all pass |
| C25 | Historical experiments are recoverable at 2d0ca44 / 2659ad8 | D | not checked (upstream history; not needed) |
| C26 | Some preparations disperse better than free transport, others worse | **V\*** | E02. True per case; no population effect detected (F8) |

## docs/ (beyond README)

| # | Claim (file) | Status | Evidence |
| --- | --- | --- | --- |
| C27 | P_d permutations have order 8, fix 16 labels; generated group order 196,608 (COUPLING_ALGEBRA) | T | test_coupling_algebra |
| C28 | Joint 2O action commutes with F and F⁻¹ on any cube size (COUPLING_ALGEBRA) | T | test_2o_contract |
| C29 | Invariant old-a dependency on a transitive orbit must be cyclic, so supported bundles exclude old-a reads (COUPLING_ALGEBRA) | D | argument only; consistent with model.py (b-only tensor) |
| C30 | Arithmetic recoding a'=a+K etc. preserves trajectories, so integer width is not intrinsic (LOAD_DISTRIBUTION) | D | algebraic argument; no test |
| C31 | Interaction contrast initially zero in both histories (LOAD_DISTRIBUTION, MODEL) | T, V | test_model_contract; E03 (0 at update 0) |
| C32 | Edge current J = a+c−b−d−ac(b+d)+bd(a+c) (MODEL) | D, INFERRED | equivalent to the 16-word table tested in test_load_contract; formula itself not tested symbolically |
| C33 | Euclidean speed over a 3-update block is 1/√3 (MODEL, PHYSICS) | D, INFERRED | follows from displacement R_g(1,1,1) in 3 updates (C20) |
| C34 | Held-capacity counts include blocked (3) and saturated (4) quartets (OBSERVATION) | T | test_load_contract |
| C35 | Click file alone cannot prove completeness; full replay can (OBSERVATION, ONE_SYSTEM) | T | test_system_runtime, test_observer_contract |
| C36 | Every supported bundle must satisfy 2O-left-regular-cube/1 regardless of role (ONE_SYSTEM) | T | test_2o_contract |
| C37 | Exact reversible lattice models can be ballistic, diffusive or insulating; reversibility selects none (LOAD_DISTRIBUTION) | D | literature claim; our F13 suggests no relaxation here (open) |
| C38 | Physics criteria table: all "unestablished" rows (PHYSICS) | V | `verify --require-physics` exit 1; no code path claims them |

## Claims with no test

* C25: no test, external history.
* C29, C30: mathematical arguments without a mechanized check.
* C32, C33: follow from tested facts but are not themselves tested.
* C37: literature.

Of these, C30 and C32 are cheap to mechanize, with a symbolic identity check in sympy.
