# FINDINGS

Evidence paths are relative to `research/runs/` (regenerate with `experiments/run_all.sh`).
Code: upstream `0426970`, research `41f8075`, Python 3.11.18.

## Reproduction

**F1. VERIFIED: the mechanical contract holds.** 156/156 tests pass (71 s). The system smoke, the full replay with exact rewind, and the independent scalar oracle all pass.
`verify --require-physics` exits 1. Evidence: `phase1/unittest.log`, `phase1/smoke*.log`, `phase1/require-physics.log`.

**F2. VERIFIED: every headline number reproduces exactly.** 366 conserved, support 25/137/32, no-halo control equal to free transport, comparison rows 13/3 and 5/11, causal contrast, momentum counterexample, total 54, work schedule, C0-only clicks, 2-bit integers.
See the STATE.md reproduction table (R1–R13).

**F3. VERIFIED: the halo burst's metrics do not depend on the halo root.** All 48 `--root` choices give identical support, S2 and blocked-quartet series (as 2O covariance predicts). Evidence: `E03…/result.json`.

## New results from the red-team pass

**F4. VERIFIED: the headline support series is a free-transport fact.**
For the radius-1 halo burst, occupied-node support under the capacity law equals support under unconditional free transport at every update 0..24 on L=7.
It also equals it at every update up to 3L+3 for L ∈ {9, 11, 13, 15}.
The gate does fire (98 blocked-quartet events in 24 updates) and changes node loads: S2 differs by up to 738 at update 9. It never changes which nodes are occupied.
INFERRED: 25/137/32 cannot serve as evidence for capacity feedback; it is evidence for the kinematics both laws share. Evidence: `E01_headline`, `E04_redteam/size_scan`.

**F5. VERIFIED: the reconcentration at update 12 comes from the periodic 7-box.** Support at update 12 is 32 (L=7), 49 (L=9) and 85 (L=11, 13, 15).
Peak support is at update 5 on L=7 but at update 8 on L ≥ 9.
On L=7, free-transport concentration returns exactly to its initial value (41.4) at update 21 (3×7), and the full free state recurs at 42.
The README calls it "redistribution with reconcentration"; that wording is accurate for L=7 only, and the reconcentration is wrap-around. Evidence: `E01`, `E04/size_scan`.

**F6. VERIFIED: the no-halo symmetric burst never activates the gate.** It has 0 blocked quartets over 24 updates and is bit-identical to free transport, matching the repo's own statement. Evidence: `E01`.

**F7. VERIFIED: both comparison rows reproduce exactly.** Sparse update 8: 13 lower / 3 higher. Dense integrated 1..30: 5 / 11. The fast stepper was Engine-checked over the full claimed window of each case.

**F8. VERIFIED: the favorable comparison is a window and small-sample effect.** For the same 16 sparse cases, the "lower" count across single updates 1..30 ranges from 3 to 13.
Update 8 ties for the maximum (also 13 at update 12). Integrated over 1..30 the same cases give 10/6.
With fresh 128-case samples built the same way:
- sparse at update 8: 60/67 (two-sided sign test p=0.59)
- sparse integrated: 67/58 (p=0.47)
- dense integrated: 61/66 (p=0.72)
- dense at update 8: 63/65 (p=0.93)

The nominal 13/16 has p=0.021 but is the maximum over 30 windows.
INFERRED: on these preparation families we find no detectable population-level effect of the gate on concentration, in either direction.
The repo's wording ("some tested preparations disperse better … others worse") is literally true. A proposal should not cite 13/3 as an improvement. Evidence: `E02_comparisons`.

**F9. VERIFIED: the causal contrast is real.** The four-run interaction contrast in aggregate node load is 0 at update 0 and 2 at updates 1–4 under the capacity law, and 0 at all updates under free transport.
This is the cleanest demonstration that both endpoints affect transport. Evidence: `E03`.

**F10. VERIFIED: the momentum proxy fails.** P goes (1,3,1)→(−1,3,−1) at a blocked collision with Q=3. For an isolated carrier P is constant: (1,−1,−1) for 6 updates. Evidence: `E03`.

**F11. VERIFIED: the arithmetic is inert in the proved sector.** The integer maximum is 2 bits, the 17,073 headline clicks are all C0, and carries are constant.
INFERRED: Rule3's carry/click machinery plays no dynamical role in the supported law. The model is a reversible bit automaton embedded in Rule3. This is not a flaw, but it means no claim about "click classes" or integer cost can be drawn from it.

**F12. VERIFIED: the exact recurrence period of the headline preparation is 7,560 updates under the capacity law and 42 under free transport.**
The 24-update claims sit well inside one cycle. Any monotonic statement must be restricted to t ≪ 7,560. Evidence: `E04/recurrence_*`.

**F13. VERIFIED: the gate shows no coarse-grained relaxation.** We ran 24 localized random preparations on L=7 (12 at fill 0.25, 12 at fill 0.75), averaging concentration over updates 2001–3000.
At fill 0.25, capacity gives 5.084 vs free 5.087; at fill 0.75, 4.396 vs 4.399. The mean difference is −0.003 (sd 0.03 and 0.015).
Both laws stay 2.5× (fill 0.25) and 3.3× (fill 0.75) above the uniform random-placement baseline.
INFERRED: the interacting law is either effectively integrable or mixes far more slowly than 3,000 updates. Either way, extra invariants or constraints beyond Q are likely, which is the opening for direction D1.
Neither law "balances load" toward uniform. Evidence: `E04/long_horizon`.

## Repository inconsistencies (DOCUMENTED → VERIFIED by reading)

**F14. Broken link:** `CONTRIBUTING.md` links `README.md#verification-and-scope`, but the heading is "Verification and repository scope", so the anchor is `#verification-and-repository-scope`.

**F15. Attribution mismatch:** `LICENSE` says "Copyright (c) 2026 Tester" while `CITATION.cff` names Alon Gonen as author. A derivative publication should keep the LICENSE notice verbatim and cite CITATION.cff. The owner may want to fix the holder name.

**F16. Packaging:** `pyproject.toml` excludes `universe24.tests*` from the wheel, so the README verification commands need a source checkout, not just `pip install`. Minor.

**F17. Side effect:** `tests/test_core.py::record` writes `runs/tests/*.json` relative to the current directory. It is gitignored and harmless, but it is a write outside the test's temporary directories.

**F18. Not checked:** `status()` points coordination at upstream issue #40. We did not read upstream issues (out of session scope).

## Method notes

**F19. INFERRED: the harness stepper is a second implementation of the law.** It is an independent vectorized re-implementation of the Boolean-sector map.
It matched the Engine bit-for-bit on random states (L=3, 4, 5, 8 updates), on every Engine-checked comparison case, and on L=9 for the halo burst.
Results that rely on it beyond the Engine-checked windows (fresh samples in F8, F12, F13) carry that caveat. AGENTS.md rule 5 ("only Engine advances state") is respected in the sense that the stepper never feeds the Engine.

## Discussion probes

**F20. VERIFIED (E05): the engine already supports exact integer superposition, but not unitarity.**
With the linear tensor 3×L0 (2O-covariant, 288 monomials) and r=0, Rule3 reduces exactly to b' = Mb − a.
Over 40 updates, F(s1+s2) = F(s1)+F(s2) bit-for-bit. A state plus its negative cancels exactly (destructive interference), and the run rewinds exactly.
But amplitudes grow without bound: the largest integer is 6 bits at update 1, 23 at 10, 45 at 20 and 92 at 40 (about 2.3 bits per update). No norm is conserved.
INFERRED: over the integers, the only matrices that conserve the Euclidean norm are signed permutations. So exact-integer, norm-conserving, linear dynamics cannot mix basis states, which is what genuine quantum superposition requires.
Routes:
- (a) An integer leapfrog whose operator M has spectrum within [−2, 2]. It would conserve a non-Euclidean quadratic energy instead.
- (b) An exact ring containing 1/√2 and i, such as Clifford+T amplitudes. This leaves Rule3's integer contract.

## Phase 3: direction D6, "every cell in superposition" (owner's idea, interpretation B). SEPARATE LAW in `research/qca/`

**F21. VERIFIED (E06): H1 holds.** A local, 2O-covariant, exactly norm-conserving update exists that creates genuine superposition on the Universe24 lattice and labels.
Construction: U = S·C. S is the repo's free transport. C is an on-site "coin" in the group algebra C[2O] (right convolution), which makes U commute with the joint 2O action by construction.
- C[2O] in the 48-channel space splits into 8 blocks (irreps of dimension 1,1,2,2,2,3,3,4; Σd² = 48). The covariant unitary coins are exactly U(1)²×U(2)³×U(3)²×U(4), a 48-parameter family.
- The 8 projectors onto these blocks are exact in Z[√2]/48. Idempotence, orthogonality, completeness and symmetry were all checked in exact integer arithmetic.
  So coins C = Σ φ_ρ P_ρ with φ_ρ ∈ {1, i, −1, −i} are exactly unitary over Q(√2, i). That gives 65,536 exact coins.
- For every tested coin (2 exact special cases, 4 exact central-phase coins, 3 generic random covariant coins): unitarity error ≤ 2e−15, covariance error under all 48 group elements ≤ 9e−14, reversal error ≤ 1.2e−14, norm drift over 200 updates ≤ 9e−14.
- Genuine superposition: from one basis state, one update spreads amplitude to 1 slot (classical), 2 (C_z = (I + iR_z)/√2), and 36–48 slots for central-phase and generic coins.
- C = I reproduces the classical free transport bit-for-bit (classical shadow).
- C_z is a trivial case: it only mixes the two lifts ±g, which move identically, so the transport equals the classical one.

**F22. VERIFIED but PRELIMINARY (E06, H2 teaser).** Front anisotropy h_max/h_min was measured over the axis, face-diagonal and body-diagonal directions (1% mass quantile, t=12, symmetrized over 2O).
- Classical: 1.732 = √3 (the zigzag).
- Quantum coins: 1.061–1.155. Median over 64 random exact central-phase coins: 1.155; range 1.061–1.732.
- RMS speed falls from 0.577 (classical) to 0.31–0.40.

Caveats: a single t on a lattice gives quantized quantiles (1.0607 = 3/(2√2) is a lattice ratio), and there is no t-scaling or continuum limit yet.
INFERRED: quantum mixing makes the front much less anisotropic than the classical shadow. Whether it becomes isotropic in the continuum is H2 and is untested.
