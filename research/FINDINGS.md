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

### D6 step 2: many-body Universe24-Q, entanglement and scrambling (pre-registered in `qca/PREREG_D6_step2.md`, commit 7981e71)

Separate law, not the repo's. Cells are d-level quantum systems (tet2/diag4/face6/vert8, d = 2/4/6/8) on the periodic 2³ and 3³ lattices.
The update is U = W^{⊗N}·D: commuting rotation-invariant edge phases, then on-site mixing in the commutant. Exact statevectors.
What is lost relative to the 48-channel cell is listed in the pre-registration: permutation instead of regular representation, no spinor, no transport or conserved Q, L=2 below the repo minimum, Rule3 dropped.
Code: `qca/manybody.py`, `experiments/e07_*.py` (validation), `e08_qca_measure.py` (measurements), `e08_analyze.py` (pre-registered criteria). Outputs: `runs/E08_qca_measure/`.

**F23. VERIFIED (E07): the many-body law is valid as specified.**
- 2³ lattice, all four cells, complex128:
  - unitarity ≤ 6e−16
  - norm ≤ 1e−14
  - covariance under all 24 rotations (cells and labels jointly) ≤ 2e−16
  - one-edge light cone: violation ≤ 4e−15
  - classical shadow (W=I) freezes populations ≤ 1e−16
- Exact ζ₁₆ variant (tet2, J=θ=π/8, Z[ζ₁₆][1/2]): float vs exact ≤ 1.8e−14 over 12 updates, exact norm 1 at every step, at most 95-bit integers after 12 updates.
- 3³ lattice (tet2, 27 qubits; 3 rotations checked, since only those act within memory):
  - complex64: unitarity 1.2e−8, covariance 7.5e−9, shadow populations 6e−10, norm 0
  - complex128: light cone 1.8e−14
  - A first all-complex64 pass gave light-cone 2.4e−4. That was float32 accumulation over 2²⁶ terms in the marginal, and it vanished in complex128.
  - Two earlier attempts were OOM-killed at the 14 GB memory limit (complex128, too many full vectors held). The memory-lean rewrite reproduces the 2³ numbers bit-for-bit.
- VERIFIED: the OTOC between cell 0 and the far cell (graph distance 3) is zero to 1e−14 at t = 1, 2 and becomes nonzero at t = 3 in all four configurations, as the light cone requires.
- VERIFIED, extra symmetry: for tet2, applying the same label swap to every cell (without moving cells) commutes with U exactly.
  - The tet2 law is a kicked Ising model (Σ zz edge phases, then a transverse kick e^{iθX}), so it has a global Z₂ parity ∏X that the other cells lack.

**F24. VERIFIED (E08, main parameters): pre-registered verdicts.** Late window t ∈ [T−3, T], T=12 for 2³.

| config (d, qubits) | S̄/P1 | min cell/P1 | **H-sat** | min_y max_t D_y | OTOC_far max | **H-spread** | **PRIMARY** | controls | H-where strong | H-where scrambling |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A tet2 (2, 8) | 0.955 | 0.923 | pass | 0.101 | **0.745** | fail | **fail** | pass | fail | fail (|A|=5: 1.71 < 1.80) |
| B diag4 (4, 16) | 0.955 | **0.878** | fail | **0.0099** | 0.913 | fail | **fail** | pass | fail | fail (I(R:0) = 0.46 > 0.40) |
| C face6 (6, 20.7) | 0.986 | 0.970 | pass | **0.0114** | 0.935 | fail | **fail** | pass | fail | **pass** |
| D vert8 (8, 24) | 0.997 | 0.993 | pass | **0.0081** | 0.980 | fail | **fail** | pass | fail | **pass** |
| E tet2 L=3 (2, 27), T=8 | 0.9993 | 0.9988 | pass | **0.0022** | 0.996 | fail | **fail** | pass | fail | **pass** |

- **The owner's primary hypothesis, as pre-registered, fails in all five configurations.** H-sat holds for A, C, D and E. H-spread fails everywhere, for two different reasons:
  - In A the OTOC never reaches 0.9 by T=12 (0.68 at t=8, 0.745 at t=12, still rising).
  - In B, C, D and E the perturbation criterion D_y ≥ 0.05 fails (E: 0.0022), although the OTOC passes (0.91–0.996).
- Controls behave exactly as pre-registered:
  - The shadow (no mixing) has D_y < 4e−15 at distance ≥ 2, clock-OTOC < 2e−15, and shift-OTOC < 3e−15 at every t.
  - Without mixing, local information never leaves cell 0's neighbourhood.
- **The strong reading "every cell holds the information" is rejected in every configuration.**
  - At T, the largest single-cell I(R:y) is 0.46 bits out of a possible 4 (B, cell 0). For every other cell it is 0.0004–0.05 bits.
  - Distant-cell MI is small and of the order of the Haar value: law 0.060 / 0.0054 / 0.0015 / 0.0003 vs Haar 0.024 / 0.0026 / 0.0005 / 0.0002 (A–D).
- **The scrambling reading holds for C, D and E.**
  - The information about cell 0's initial state is almost absent from every single cell, but almost fully present in any region larger than half the system.
  - I(R:A) in D for |A| = 1..7 is 0.02, 0.04, 0.15, 3.02, 5.90, 6.00, 6.00 bits out of 6.
  - In E (27 qubits) I(R:A) for |A| = 1, 3, 6, 9, 12, 15, 18, 21, 24, 26 is 0.0001, 0.0002, 0.0006, 0.003, 0.14, 1.86, 2.00, 2.00, 2.00, 2.00 bits out of 2. Every single cell holds ≤ 1e-4 bits.
  - This is the Hayden–Preskill / Page pattern of a scrambler.
  - The E reference run is complex64 as pre-registered. Its I values exceed the maximum by up to 2e−4, which is the precision of that run.
- E's shadow control holds at 27 qubits: D_y at distance ≥ 2 < 4e−14, clock-OTOC < 2e−14, and I(R:0) at T = 1.88 of 2 bits stays in cell 0.
- E's late MI(0:far) is 1.4e−7, against a Page/Haar estimate of 4.8e−8. Its half-system entropy at T is 0.998 of Page.

- **Robustness (two further pre-registered parameter draws, A–D, M1 and M4 only):**

  | draw | A | B | C | D |
  | --- | --- | --- | --- | --- |
  | seed 20261203: S̄/P1, min cell/P1 → H-sat | 0.957, 0.872 → fail | 0.902, 0.778 → fail | 0.974, 0.960 → pass | 0.912, 0.763 → fail |
  | seed 20261204: S̄/P1, min cell/P1 → H-sat | 0.981, 0.955 → pass | 0.999, 0.999 → pass | 1.000, 0.999 → pass | 1.000, 1.000 → pass |
  | min_y max_t D_y (03 / 04) | 0.127 / 0.088 | 0.010 / 0.019 | 0.024 / 0.005 | 0.016 / 0.004 |

  - Entropy saturation depends on the parameters. It fails for 4 of the 8 extra draws, including D at seed 20261203 (θ = 0.76, 2.35, 1.57), and holds in all four at seed 20261204.
  - The D_y criterion fails for every d ≥ 4 draw (F25) and passes for every tet2 draw.
  - So the owner's hypothesis is not a property of "the law" as a family. At best it holds for some parameter choices.

**F25. VERIFIED + INFERRED: the D_y threshold is failed by the random-circuit control too.**
- The pre-registered control (ii), fresh Haar two-cell gates (a generic scrambler), gives min_y max_t D_y = 0.115 / 0.027 / 0.016 / 0.0098 for A–D. That fails the same 0.05 threshold in B, C and D. (VERIFIED)
- INFERRED: once cells approach the maximally mixed state I/d, a local perturbation changes single-cell marginals very little, even though the perturbation has spread. For d ≥ 4 the 0.05 bar is not a criterion that even a known scrambler meets on 8 cells.
- The threshold is not changed after the fact: PRIMARY stays **fail**.
- The scrambling-sensitive measures (OTOC, I(R:A)) are the informative ones, and on those C and D behave like scramblers.

**F26. VERIFIED: the law scrambles more slowly than a random circuit (L=2; no random-circuit control was pre-registered for E), and the classical shadow does not scramble at all.**
- Time to reach S̄ ≥ 0.9·P1, law vs random circuit: A 2 vs 2, B 6 vs 1, C 3 vs 1, D 4 vs 1.
- Late S̄/P1, law vs random circuit: 0.955 vs 0.998, 0.955 vs 1.000, 0.986 vs 1.000, 0.997 vs 1.000.
- Half-system entropy at T over Page: 0.875 / 0.926 / 0.966 / 0.994.
- Shadow late S̄/P1: 0.49–0.66 (entanglement from phases alone, no mixing); E: 0.52.
- Shadow I(R:0) at T: 1.57 / 2.96 / 3.43 / 3.15 bits; the information stays readable in cell 0.

**F27. INFERRED (Holevo-aware interpretation).** A d-level cell yields at most log2 d classical bits (Holevo bound), so a single cell cannot "contain all information about the whole".
This law does something that is physically possible and measurable:
- It moves the information about a local initial condition **out** of the cell and into correlations among many cells. Afterwards no single cell, and no region smaller than half the system, holds it; every region larger than half holds nearly all of it.
- This is "information about the part is everywhere, but only collectively", not "every cell contains the whole".
- A (tet2, 8 cells) fails the region part at |A|=5 and has the slowest OTOC. E is the same law with the same parameters on 27 cells, and it passes both: OTOC 0.996, regions ≥ 15 cells ≥ 1.86 of 2 bits.
  - VERIFIED: A's weakness is not a property of the tet2 law at these parameters.
  - INFERRED: it is a finite-size effect of the 8-cell doubled-edge lattice, which is below the repo's own L ≥ 3 minimum.
  - The global Z₂ parity of tet2 (F23) does not prevent scrambling at 27 cells.
- The robustness draws (F24) show parameter sets where single-cell entropy does not saturate on 8 cells (e.g. small mixing angle θ = 0.095 for B). Saturation is generic but not universal in the family.

### D6 step 3: conserved charge (pre-registered in `qca/PREREG_D6_step3.md`, commit 951777c; addendum Part A 543d60e, Part B dd6e112, B4 engineering notes 27abea5 and 6cf64aa)

This is a separate law, not the repo's. Spinless fermions occupy the 6 face ports of each cell (one mode per port, at most one particle per port). The update U = S·E·C has three parts:
* C: an on-site, number-conserving, rotation-covariant cell Hamiltonian, with port hopping t_adj/t_opp and interactions U_adj/U_opp/V;
* E: edge phases;
* S: the repo's free transport of ports.
Exact fixed-N statevectors with Jordan–Wigner signs.
Final criteria output: `runs/E10_qca_conserved/analysis.json` and `runs/E13_qubit_pair/analysis.json` (`H_slowdown_PRIMARY: false`).
Code: `qca/fermions.py`, `qca/transport.py`, `experiments/e09_*` (validation), `e10_*` (H-collective), `e11_*` (transport), `e12_*` (OTOC), `e13_*` (matched qubit pair), `e14_*` (slab), plus the `e10_analyze.py` and `e13_analyze.py` criteria.
What is lost against the 48-channel cell:
* 6 ports instead of 48 channels;
* no spinor or 2O lift, so the symmetry is the 24 proper rotations;
* Rule3 and the classical capacity gate are dropped;
* the occupation is quantum but Boolean per port (Pauli exclusion), not the repo's integer channel load.

**F28. VERIFIED (E09): the number-conserving law is valid as specified.**
Checked on L=3 with N=1, 2, 3 and on L=2 with N=4, at seed-7 random parameters:
* the cell unitary is block-diagonal in particle number (off-block ≤ 2e−15);
* unitarity ≤ 3e−16, norm ≤ 2e−15, total-number error ≤ 3e−14;
* covariance under all 24 rotations ≤ 8e−16;
* light cone: violation ≤ 2e−16;
* shadow (C = I) = the repo's free transport, exactly;
* free variant = Slater determinant (≤ 1.5e−14);
* fermionic entanglement entropy = the exact free-fermion formula (≤ 4e−15);
* the transport solvers agree with the Fock code.
All checks pass at ≤ 3e−14.

**F29. VERIFIED (E10): H-collective FAILS for the conserving law in every configuration. The pre-registered survival verdict is "does not survive".**

The owner's absolute criterion (registered verbatim as H-collective-abs) is failed even by the sector-Haar ideal in every sector, so it was labelled unattainable before any run. The primary criterion is H-collective-cal: |I_law − I_Haar| / Imax ≤ 0.10 on every region at T=24, and on ball regions at t=20.

| config (L, N, dim) | law max dev at T | shadow | free fermions | **H-collective-cal** | **SURVIVES** |
| --- | --- | --- | --- | --- | --- |
| A3 (3, 3, 695,520) | **0.360** | 1.000 | 0.403 | fail | **no** |
| A4 (3, 4, 27,646,920) | **0.666** | 1.000 | 0.486 | fail | **no** |
| B6 (2, 6, 12,271,512) | **0.546** | 1.000 | 0.729 | fail | **no** |
| A3 robustness, seed 20261211 | 0.256 | — | — | fail | — |
| A3 robustness, seed 20261212 | 0.529 | — | — | fail | — |

* **The failure is retention in small regions.** Ball I(R:A)/Imax at T for A3, law vs sector-Haar:

  | ball size | 1 | 3 | 6 | 9 | 13 | 14 | 18 | 21 | 26 |
  | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
  | law | 0.04 | 0.16 | 0.41 | 0.61 | 0.75 | 0.83 | 0.93 | 0.97 | 1.00 |
  | sector-Haar | 0.00 | 0.02 | 0.11 | 0.25 | 0.47 | 0.53 | 0.75 | 0.89 | 1.00 |

  - Large regions recover the information, but regions far below half the system still hold much of it.
  - A4 at T: ball_9 0.83 against Haar 0.17.
  - B6 at T: the single cell still holds 0.44.
* **It is slow, not frozen (INFERRED from the series).** The largest ball deviation from Haar falls monotonically with no sign of a floor:
  - A3: 0.75, 0.63, 0.54, 0.50, 0.43, 0.36, 0.36 (t = 2, 4, 8, …, 24);
  - A4: 0.80 → 0.67;
  - B6: 0.64 at t=12, 0.45 at t=24.
  - The registered horizon T=24 is not enough. The verdict stands as registered.
* **Interactions barely matter at these parameters.** The interacting law is only slightly closer to Haar than non-interacting free fermions in A3 and B6, and is further from it in A4. A3 at T: 0.36 vs 0.40; B6: 0.55 vs 0.73; A4: 0.67 vs 0.49.
  - Free fermions are not chaotic: their information profile oscillates, for example A4 ball_1 at 0.06, 0.34, 0.04 at t = 16, 20, 24.
* **Controls behave as registered.** The classical shadow never removes the information from the encoded cell (I/Imax = 1.00 on every region at every t).
* **Parameter dependence.** Across the three A3 draws the deviation ranges from 0.26 to 0.53. Neither weak adjacent-port mixing (main draw t_adj = 0.055) nor any single parameter orders them: seed 20261212 has t_adj = 1.02 and is the worst. This is SPECULATIVE beyond the three points.
* Particle number is exact in every run: largest error 2.1e−11, limit 1e−10.

**F30. VERIFIED (E11): H-conserved FAILS on its spreading clause. Conservation is exact.**
* (a) The largest particle-number error across E10 and E11 is 2.1e−11, below 1e−10. **Pass.**
* (b) Spreading, fit of log σ against log t:

  | | law α → class | free α | shadow α |
  | --- | --- | --- | --- |
  | N=1 (L=61, t ∈ [10,30]) | **0.965 → ballistic** | 0.965 | 1.000 |
  | N=2 (L=11, t ∈ [2,5]) | **0.727 → undetermined** | 0.724 | 1.088 |

* The registered pass needs ballistic or diffusive for both N=1 and N=2. **H-conserved = fail.**
* One particle is ballistic, as predicted, and equals free fermions exactly. This is required: with one particle the interactions have no partner.
* The two-particle exponent 0.73 falls in the registered gap between the classes. Free fermions give the same value (0.724), so the interaction does not cause the miss.
* INFERRED: the short N=2 window, flagged as low-power in the pre-registration, measures the early-time crossover of a ballistic spread rather than a distinct transport class.

**F31. VERIFIED (E12, context only): the conserving port law's OTOC is far from scrambled at T.**
C/C_ideal at t=24 is 0.199 (A3), 0.224 (A4) and 0.064 (B6). It still rises (A3: 0.006, 0.025, 0.069, 0.113, 0.199 at t = 8, 12, 16, 20, 24), and t90_otoc > T everywhere.
Port-law t90_rec (E10 ball series against sector-Haar) is also > T in A3, A4 and B6. Both are consistent with F29.

**F32. VERIFIED (E13): H-slowdown (PRIMARY) FAILS. In the matched qubit pair on 27 cells, conservation slows scrambling at dilute filling only.**
Control 2 as chosen by the owner:
* edge gate exp(i[J(|01⟩⟨10|+h.c.) + V|11⟩⟨11|]), then an on-site kick;
* the kick is e^{ihZ} for the conserving member and e^{ihX} for the broken member, and that is the only difference;
* parameters (J, V, h) = (1.075, 0.328, 2.130);
* complex64.

Each member is scored against its own Haar ideal (fixed-N subspace vs full space). Results:

| filling | member | t90_rec | t90_otoc | C/C_ideal at t = 1, 2, 3, 4, 6, 8 |
| --- | --- | --- | --- | --- |
| dilute N=3 | conserving | **6** | **6** | 0.19, 0.56, 0.71, 0.83, 0.94, 0.96 |
| dilute N=3 | broken | **3** | **2** | 0.37, 0.92, 0.98, 1.00, 1.00, 1.00 |
| half N=13 | conserving | **2** | **3** | 0.21, 0.80, 0.95, 0.99, 1.00, 1.00 |
| half N=13 | broken | **2** | **2** | 0.37, 0.92, 0.98, 1.00, 1.00, 1.00 |

* **Dilute: slower on both metrics → H-slowdown holds at N=3.**
  - At t=12 the conserving member still holds ball_9 at 0.24 of Imax (ideal 0.20) and ball_3 at 0.031 (ideal 0.003).
  - The broken member's regions of ≤ 9 cells reach ≤ 0.001 by t=4.
* **Half filling: not slower → H-slowdown does not hold at N=13.**
  - Recovery reaches the registered t90 at t=2 in both members. A tie is not "slower" under the registered rule.
  - The OTOC lags by one update in the conserving member (3 vs 2). The rule requires both metrics, so this does not count.
  - At t=2 the conserving member's regions of ≤ 9 cells hold ≤ 0.006 of Imax, against 0.004 for the broken member.
  - With N=13 the fixed-N sector has 2.0×10⁷ states, and its Haar ideal is almost the full-space one (ball_14: 0.720 vs 0.729).
* **PRIMARY verdict (both fillings required): **FAIL.** Conservation slows scrambling at dilute filling, not at half filling.**
* Sanity checks:
  - At t=1 both members give identical I(R:A) on every region. This is required, because a single on-site unitary cannot change mutual information.
  - The conserving member stays at exactly N (weight 1.0). The broken member's number spreads binomially; dilute at t=12 is centred on N=13–14 with weight spanning N=4–23.
  - The broken member's OTOC is identical at both fillings, as it must be: its Haar reference state lives in the full space (same seed), so the filling enters only through the recovery probe.
  - The raw dilute OTOC values at t=8 (0.15 vs 1.00) are not comparable: the conserving N=3 ideal is only 0.156. The rule compares each member with its own ideal.
* Limitations (registered in B1):
  - The depth-9 circuit can carry information across the lattice in one update, so time units differ from the port law's.
  - The layer order is not exactly cube-covariant.
  - The pair is not the 6-port law. It isolates conservation as the only difference between the members.

**F33. VERIFIED (E14, SECONDARY, not counted): the same-law check on the 2×2×1 slab cannot discriminate.**
* In both members and at both fillings (N=3 and N=12), t90_rec and t90_otoc are > T (T = 12 for recovery, 8 for the OTOC). By the registered rule that is "not distinguishable", so slower = no.
* C/C_ideal at t=8 is ≤ 0.016 everywhere. The single cell 0 still holds 0.62–0.69 of Imax at t=12 in all four runs, against an ideal ≤ 0.08.
* The broken member does break number as designed (N=3 → weight on N = 1, 3, 5, …, 13), and parity is exact.
* INFERRED: on 4 cells, at the main step-3 parameters, the 6-port law scrambles too slowly within 8–12 updates for conservation to make a visible difference. Together with F29 and F31, the port law's slowness is not caused by conservation alone.
* Limitations (registered in B2): 4 cells, z-ports shifting onto themselves, square symmetry only, parity conserved by the broken member.

**F34. POST-HOC / EXPLORATORY (addendum A3, not counted toward any verdict): the step-2 outputs under the step-3 metric.**
Page-formula ideal; step 2 has regions only at T.

| step-2 config | H-collective-abs at T | max dev from Page ideal | H-collective-cal at T | first t with I(R:cell 0) ≤ ideal + 0.1·Imax |
| --- | --- | --- | --- | --- |
| A tet2 2³ | no | 0.090 | yes | 3 |
| B diag4 2³ | no | 0.186 | no | > T |
| C face6 2³ | yes | 0.080 | yes | 7 |
| D vert8 2³ | yes | 0.010 | yes | 5 |
| E tet2 3³ | yes | 0.001 | yes | 4 |

INFERRED: without number conservation the step-2 law matches the Haar ideal on 4 of 5 configurations. With conservation (step 3), the port law matches none.

**F35. INFERRED (synthesis of step 3).**
1. **Does step 2's collective encoding survive conservation in the 6-port law?** No, within the registered horizon (F29, F31).
   - The information about a local initial state does move outward, and large regions recover it.
   - But regions well below half the system keep far more than a scrambler would.
   - It approaches the ideal monotonically but too slowly to reach it by t=24.
2. **Is conservation itself the reason?** In the matched qubit pair (F32), conservation slows scrambling at dilute filling: t90 is 6 against 2–3.
   - At half filling it does not: both members recover at t=2, and only the OTOC lags by one update.
   - Under the registered rule, H-slowdown therefore **fails**.
   - INFERRED: conservation is a bottleneck when there are few carriers of the charge (3 particles in 27 cells must physically move). It is not a bottleneck when the conserved sector is a large fraction of the space.
   - The 6-port law in step 3 is dilute (N=3–6 on 8–27 cells), so conservation may contribute to its slowness. But E14 (both members slow) and E10 (free fermions as slow as the interacting law) indicate that conservation alone does not account for it. This is INFERRED, not tested beyond these runs.
3. **Transport (F30).** Charge spreads ballistically for one particle. The two-particle fit is undetermined at the registered window, and identical to free fermions.
4. **Nothing here bears on Einstein geometry, matter or a Big Bang.** These are information-theoretic properties of a separate quantum law on 8–27 cells.

### D6 step 4: emergent propagation (4A, primary) and geometry from information (4B, secondary)

Pre-registered in `qca/PREREG_D6_step4.md` (commit c9ec343), before any step-4 measurement.
Code: `qca/dispersion.py`, `experiments/e15_dispersion.py` (4A), `experiments/e16_info_geometry.py` and `e16_analyze.py` (4B); committed in c220af5 and later.
Outputs: `runs/E15_dispersion/result.json` and `runs/E16_info_geometry/`.
This is a separate law, not the repo's. Step 4 replaces the tensor-network plan, which was not approved.

**F36. VERIFIED (E15): the momentum-space step operator is exact.**
U(k) = P_T·D(k)·C, a 48×48 matrix, with D(k) = diag exp(−ik·n_g).
All validation checks passed on the three step-1 random coins, C_z, the classical shadow and generic seed 4000:
* V1: plane waves on the L=5 lattice match `u24q.step` to ≤ 5e−15.
* V2: unitarity ≤ 2e−15.
* V3: covariance under all 48 elements of 2O ≤ 4e−15.
* V5: first-order generator vs Richardson finite differences ≤ 1.2e−8.
* V4, classical shadow: 8 cycles of length 6, every drift velocity u ∈ {(±1, ±1, ±1)/3}, and every band is exactly ω = k·u + 2πj/6 (≤ 2e−15).

So the classical shadow is a perfectly linear but maximally anisotropic "light": signals move only along the 8 body diagonals at 1/√3. Its long-wavelength front-speed anisotropy is exactly √3.

**F37. VERIFIED (E15, PRIMARY): generic covariant coins give massless Weyl and spin-1 cones, but the long-wavelength limit is NOT isotropic and has NO single speed.**
Sample: 200 generic covariant coins (seeds 4000–4199).

* **Structure.** The k=0 spectrum splits exactly as the representation-theory prediction registered in advance. There are 18 clusters per coin:
  - A1, A2: 1 each;
  - E, E1/2, E5/2: 2 each;
  - T1, T2: 3 each;
  - G3/2: 4.

  The 14 linear (massless) clusters are E1/2, E5/2, T1, T2 and G3/2. The 4 quadratic clusters are A1, A2 and E ×2. This held in every coin.
* **H4A-lin: PASS (200/200).**
  - Every E1/2 and E5/2 cluster is a Weyl cone ±v·|k|, with Berry monopole charge ±1.
  - Every T1 and T2 cluster is a spin-1 cone {+v, 0, −v}·|k| with charge ±2 (reported).
  - These cones are isotropic to ≤ 8e−11 for every coin, as the symmetry forces.
* **H4A-iso (primary): FAIL (0/200 isotropic; threshold A ≤ 1.01).**
  - The G3/2 clusters break isotropy. Their front-speed anisotropy A ranges 1.0013–1.413 (median 1.163), and only 2.4% of the 800 G3/2 clusters are below 1.01.
  - Per coin, max A ranges 1.059–1.413 (median 1.223).
  - The fastest direction of the anisotropic G3/2 clusters is the cube axis in 603 of 800 and the body diagonal in 197.
  - Their axis front speed reaches 0.63, above the classical 1/√3.
* **H4A-universal: FAIL (0/200).**
  - Even the isotropic clusters of one coin do not share one speed: max/min is 2.75–5,010 across coins.
  - So there is no common "speed of light". The cones are many species with different speeds, which is not Lorentz-like.
* **Comparison with the classical shadow.** The anisotropy drops from √3 = 1.732 to a median of 1.22. The spinor and vector species become exactly isotropic at leading order. This is consistent with, and sharper than, F22's preliminary front measurement.
* **Exact central-phase coins (all 64) and C_z: anisotropic, A = √3.** These coins are not generic. Their k=0 clusters merge across irreps (accidental degeneracies), and some clusters lose their linear term.
  - INFERRED: such coins inherit the classical shadow's body-diagonal anisotropy at long wavelength.
  - This differs from F22's finite-time front ratio (1.06–1.73), which measures a different quantity, so the two are not in conflict.

**F38. VERIFIED (E15, ID4A): which mixing parameters make the long-wavelength limit isotropic.**
* **Blocks that are always isotropic.** Every E1/2, E5/2, T1 and T2 cone is isotropic at leading order for every coin (F37). A1 and A2 clusters are isotropic at order k²: their curvature spread across directions is ≤ 3e−3, a residual of κ=1e−3. The E clusters are anisotropic at order k² (median spread 0.49).
* **The G3/2 block is the only obstruction.** The space of covariant linear couplings in a G3/2 cluster is exactly two-dimensional:
  - the singular-value gap is 7.5e−15 against 9.8;
  - every generic cluster is in this space to 3e−13.

  Writing the coupling as an angle θ, the anisotropy A(θ) has three isotropic lines (mod π):
  - θ ≈ 0.741 and 1.669 rad: spin-3/2 cones, band speeds in ratio 3:1 (k·J type);
  - θ ≈ 2.776 rad: a doubled Weyl cone, ±v twice (k·σ⊗1 type).

  The A ≤ 1.01 tolerance windows around them are only 0.019–0.035 rad wide. Generic coins spread θ roughly uniformly.
* **Condition.** INFERRED: a coin is isotropic at leading order iff each of its 4 G3/2 clusters sits on one of the isotropic lines. That is 4 real conditions on the 16-parameter G3/2 block; every other block is free.
* **Construction.** Optimising only the G3/2 block of coin 4000 (20 restarts, pre-registered) gave a coin with max A = 1 + 1.1e−7 over 4,013 directions, which passes ≤ 1.001. Nine of the 20 restarts (4, 5, 6, 7, 10, 11, 13, 16, 18) reached an objective ≤ 1.5e−6; the other 11 stalled at 0.006–0.20.
* **Finite-k anisotropy of that isotropic coin grows with |k| (descriptive, κ = 0.01, 0.03, 0.1, 0.3, 1.0).**
  - Weyl clusters: A − 1 ∝ κ^p with p ≈ 1.1–1.8. Spinor clusters allow only an isotropic k² term, so the anisotropy enters later.
  - Spin-1 and G3/2 clusters: p ≈ 0.8–1.2.
  - At κ = 0.1, A − 1 = 2e−4 to 0.31.
  - So the isotropy is an emergent long-wavelength property, broken at short wavelength as in lattice QCAs generally.

**F39. VERIFIED + INFERRED (E15): massless vs massive, and Dirac.**
* **Massive-like modes.** A1, A2 and E clusters have zero group velocity at k=0 and quadratic dispersion (for coin 4000, curvatures of magnitude 0.03–2.2 per unit k²). They are non-relativistic "massive-like" bands, not Dirac masses.
* **Opposite-chirality pairs.** In every generic coin, the two E1/2 clusters have opposite chirality and equal speed (to 1e−13), and so do the two E5/2 clusters (200/200 each).
  - Each pair is therefore a massless Dirac fermion whose two Weyl nodes sit at different quasi-energies. The separation is 0.45–π for E1/2 (median 2.25) and 0.37–π for E5/2.
  - INFERRED: this is a Dirac equation with an axial energy offset (b₀γ⁰γ⁵-type), not a mass gap. Each node stays a gapless linear cone.
* **The pre-registered "Dirac-like pair" (|Δω| < 0.1) does not occur** within a spinor irrep in the sample.
  - The closest opposite-chirality pair overall (seed 4146, Δω = 0.021) is E1/2 with E5/2.
  - INFERRED from representation theory: E1/2⊗E5/2 contains no T1, so these two cannot couple at linear order, and its axis bands cross without a visible gap.
  - So no coin in the sample shows a massive Dirac dispersion ±√(m² + v²k²). Getting one would need tuning: two same-irrep opposite-chirality nodes brought together with an inter-node coupling.
* **Comparison with known QCA results (DOCUMENTED, literature).** D'Ariano & Perinotti (Phys. Rev. A 90, 062106, 2014; arXiv:1306.1934) derive Weyl automata whose large-scale limit is the Weyl equation, and couple two of them to get Dirac's equation at small k and small mass. Lorentz covariance is distorted at large k.
  - Here the same qualitative picture appears for the spinor species: isotropic Weyl cones at leading order and anisotropic corrections at finite k.
  - Universe24-Q differs in three ways. It carries 14 massless species with different speeds. It has spin-1 and spin-3/2 cones besides Weyl cones, analogous to the "multifold" fermions of chiral cubic crystals (literature, not re-checked here). And its isotropy is generic only for the spinor and vector species.
* **Brillouin zone (24³ grid, 200 coins).**
  - The fastest group speed per coin is 0.47–0.90 (median 0.66), always along a cube axis (it equals the largest single velocity component).
  - All speeds respect the light-cone bound of 1.
  - The fraction of states faster than the classical 1/√3 has median 0.2% and maximum 8.5%.
  - The classical shadow has speed exactly 1/√3 and components ≤ 1/3.
  - INFERRED: quantum interference lets some short-wavelength states outrun the classical zigzag along the axes. That axis preference is the anisotropy of the microscopic light cone (octahedron |x|+|y|+|z| ≤ t).

**F40. VERIFIED (E16, secondary): pairwise mutual information reads out the lattice adjacency at every t = 1…8 in the 27-qubit step-2 law, and the readout sharpens as the state scrambles. That contradicts the stated expectation for H4B-late.**
* **States.** The step-2 configuration E (tet2, 3³ lattice, 27 qubits) was recomputed. Its single-cell entropies equal `E08` exactly (max difference 0.0), for both the law and the shadow.
* **Measurement.** I_ij = S_i + S_j − S_ij on all 351 pairs, against the periodic graph distance (1: 6 cells, 2: 12 cells, 3: 8 cells).
* **Law, per t:**

  | t | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
  | --- | --- | --- | --- | --- | --- | --- | --- | --- |
  | adjacency precision P (chance 0.23) | 0.889 | 0.988 | 0.988 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
  | Spearman ρ(I, d) | −0.915 | −0.912 | −0.903 | −0.895 | −0.906 | −0.920 | −0.928 | −0.928 |
  | mean I at d=1 (bits) | 5.8e−2 | 2.1e−2 | 5.0e−3 | 1.8e−3 | 1.1e−3 | 8.6e−4 | 6.8e−4 | 5.5e−4 |
  | mean I at d=3 (bits) | 3e−14 | 1.2e−4 | 3.3e−5 | 7.1e−6 | 1.6e−6 | 4.6e−7 | 1.6e−7 | 8.7e−8 |

  Permutation p = 1e−4 (the floor of 10,000 relabellings) at every t ≥ 1.
* **H4B-geom: PASS** (window t = 1…8).
* **H4B-late: PASS**, against the pre-stated expectation of FAIL.
  - At t = 8 the far pairs are at about the Page level: 8.7e−8 bits against the step-2 Haar estimate of 4.8e−8.
  - Nearest neighbours still share 5.5e−4 bits, about 6,000× more.
  - Over t = 4…8, neighbour MI decays like t^−1.7 and far MI like t^−6.5, so the contrast grows from 150× (t=3) to 6,300× (t=8).
  - INFERRED: scrambling removes long-range pairwise correlation first. Residual short-range correlation from the local gates decays slowly, so within T=8 the geometry becomes *more* readable, not less.
* **MDS (descriptive).** The rank correlation of 3-D embedded distances with the graph distance is 0.47–0.54. The 3-torus does not embed in R³, so this is not a criterion.
* **Shadow control (W = I, edge phases only).**
  - MI is exactly zero at distance 3 (≤ 3e−14) at every t. Distance-2 pairs that share a neighbour do correlate, which corrects the stated expectation of "neighbours only".
  - MI oscillates without spreading (P = 0.78–0.96; it passes at t = 1, 3, 4, 5, 7, 8 and fails at t = 2 and 6).
  - It reads out geometry because its gates are local, and it never scrambles (F24).
* **Haar control (3 seeds).** P = 0.22–0.27 (chance), ρ = −0.02 to −0.14, max pair MI 1.3–1.5e−7 bits. No readout.
  - One seed has p = 0.006 for its weak ρ = −0.135. That is a reminder that ρ alone is not sufficient; the combined criterion rejects it.
* **Exploratory (not counted).**
  - Step-3 A3 (3 fermions, 27 cells): no readout at any t (P = 0.36–0.46, ρ = −0.34 to −0.50). With 3 particles, MI sits around the particles, not along all edges.
  - 8-cell step-2 configurations: the law reads out at most times for B, C and D, and at no time for A (tet2, P ≤ 0.67). The 8-cell doubled-edge cube has only 3 distance shells.
* **Interpretation (registered in advance).** A PASS shows the law is local and the readout exists. It does **not** show that geometry emerges, because the lattice is built into the gates. The non-trivial findings are about structure in the law, not emergence:
  - the readout persists, and sharpens, into the scrambled regime;
  - the far pairs reach the Page level while near pairs do not.
* **Engineering events (no measurement or criterion changed).**
  - The pair entropies were moved to forked workers to save time.
  - One worker was OOM-killed because our estimate omitted a conj() copy. This is logged as an implementation error, and the run resumed from its checkpoint.
  - The final code (2 workers, copy-free Gram matrix) gives results identical to the serial code (checked on 20 qubits).
  - Peak memory measured for the cgroup was 11.4 GB, under the 13 GB guard.

**F41. INFERRED (synthesis of step 4).**
1. **The quantum lift turns the classical shadow's single-direction zigzag into genuine relativistic-looking cones.** These are Weyl (charge ±1) and spin-1 (charge ±2) cones that are exactly isotropic at leading order for every covariant coin.
   - It does **not** give one isotropic light cone. The spin-3/2-type species are anisotropic unless 4 conditions are tuned (F38), and the 14 species move at different speeds (F37).
   - A single "c" would need a selection principle for the coin that this law does not supply.
2. Spinor species come in opposite-chirality pairs of equal speed (massless Dirac with an axial offset). A mass gap is absent in the sample.
3. Geometry is readable from pairwise information in the scrambled 27-qubit state, more sharply over time. That reflects the law's locality, not an emergent metric.
4. None of this is Einstein geometry, the Standard Model, or a Big Bang.

## D6 round 5: universal emergent light cone (pre-registered `qca/PREREG_D6_step5.md`, a13d32a; Addenda A–C; reviews in `qca/REVIEWS_D6_step5.md`)

**F42. PROVED (theorem): first-order sum rule.**
- In every covariant Universe24-Q coin with non-degenerate k=0 clusters, the signed first-order couplings of the d clusters
  of an irrep sum to zero: Σ_j s_j^α = 0 for each coupling α.
- Proof: Wigner–Eckart on each isotypic block, plus tr(N'·X) = 0 for every X in the left group algebra, which follows from
  Σ_h n_h = 0. See `qca/SUMRULE_PROOF.md`. Its exact inputs are asserted by `experiments/e17_sumrule_check.py`; all
  defects are 0.0.
- Corollaries, for every such coin:
  - A1, A2 and E are quadratic (T1 does not occur in ρ⊗ρ*);
  - the two Weyl species of an irrep have equal speed and opposite chirality. This upgrades F39 from INFERRED to proved;
  - three spin-1 clusters cannot share a nonzero speed;
  - **all 14 linear species can never share one speed (U0 impossible)**.
- Numerical U0 runs are consistent: 3/3 finished restarts stall at residual 2.4e−3, 2.0e−2 and 3.0e−3, with c pinned at
  the 0.05 floor.
- Step-4 residuals over 200 coins were ≤ 1.2e−12, consistent with exact zero.
- Review 1 (DOCUMENTED): this is a traceless-velocity identity related to chirality cancellation. Neat, but elementary.

**F43. VERIFIED: the maximal shared cone exists at codimension 12, but at the gap floor.**
- The richest configuration the sum rule allows is U1:
  - 32 of 48 states move on one isotropic first-order cone of speed c;
  - 4 helicity-0 states inside the cone clusters are flat;
  - 6 states in two zero spin-1 clusters are flat at first order;
  - 6 states (A1, A2, E) are quadratic.
- Solutions found (E17 Levenberg–Marquardt, then a smooth polish, notes 1 and 4; independent recertification, Addendum B2
  and note 5):

| Solution | c | Status |
|---|---|---|
| U1 restart 0 | 0.16983 | recertified |
| U1′ restart 0 | 0.11476 | recertified |
| U1′ restart 1 | 0.20787 | converged, residual 3.6e−13 |
| U2 restart 0 | 0.19193 | converged, residual 1.9e−13; descriptive only (A2) |

- The recertified solutions pass all of the following:
  - registered residual 1.9e−15 and 2.5e−15;
  - max A − 1 = 1.3e−14 and 1.5e−14 over 4,013 directions;
  - all nonzero band speeds within 1.6e−14 of c;
  - exact species pattern; exactly one helicity-0 band per linear spin-1 cluster;
  - V1–V3 ≤ 6e−15 and V5 ≤ 6.5e−10.
- **The codimension is exactly 12 for both U1 and U1′**: equality-row Jacobian rank, with a singular-value gap from
  4.8e−2 to 6.1e−9. This matches the analytic count (Weyl 2 + spin-1 4 + G3/2 6), so the solution set is 37-dimensional in
  49 parameters.
- Caveats:
  - About 10 of the 153 cluster gaps sit within 1e−6 of the imposed 0.25 floor. The tuning pushes clusters toward
    near-degeneracy.
  - The raw solver output failed V3 covariance at 1.2–1.6e−12, against the registered 1e−12. The cause was roundoff from
    generators of norm about 2–3e4. The same unitary was re-expressed with wrapped generator eigenvalues (coin change
    ≤ 1e−12) and passes with tolerances unchanged (note 5). The raw failure is kept.
- `certify` re-evaluates the same first-order algebra as the residual. It is an implementation cross-check; only V5
  touches U(k) directly (review 1).
- The formal H5-U count (≥ 3 distinct recertified among 20 restarts per configuration) was **still running** when this was
  written: U1 had 1 converged of 2 finished restarts; U1′ 2 of 2; U2 1 of 1.
- **Final formal H5-U count (added after all 20 restarts per configuration finished; Addendum B recertification,
  tolerances unchanged):** U1 **2** distinct recertified (fails ≥ 3); U1′ **9 of 9** (passes ≥ 3); U2 18 of 18. All have
  codim 12 (U2: 11–12). The largest κ₁% over all recertified coins is 1.9e−3 (U1′) and 7.2e−3 (U2), so the Addendum B1
  conjunct (≥ 0.05) fails everywhere and the F46 null is unchanged. U0: 20/20 restarts above 1e−3 (best 2.25e−3).

**F44. VERIFIED: the shared cone exists only at very long wavelength (κ₁% ≈ 1e−3).**
- The emergence scale κ₁% (spread max|v|/min|v| − 1 above 1%, over 26 directions) is **8.8e−4** for U1 and **7.6e−4** for
  U1′. The generic direction (1,2,3) gives the same.
- Speed spread on U1: 0.12% at k = 1e−4, 1.3% at 1e−3, 13% at 1e−2, 94% at 0.05, 520% at 0.1. This fits roughly
  S ≈ 11.5k + 147k², with further growth beyond.
- A generic coin (seed 4000) has spread ≥ 9 at every k.
- INFERRED: second-order terms cause it (particle–hole asymmetry, and inter-cluster mixing across gaps pinned at 0.25).
  Pushing κ₁% to the packet scale 0.05 would need the second- and third-order terms tuned away as well.
  - That is plausibly over-determined with 49 parameters.
  - It would also deepen the naturalness problem of emergent Lorentz invariance (Chadha–Nielsen; Volovik; Liberati et al.)
    rather than solve it (review C).

**F45. VERIFIED: H5-obs (registered real-space packets, L = 256, σ_k = 0.05) FAILS on the tuned coin. It could not have
confirmed the cone in any case.**

| χ seed | F_shell | R_prop |
|---|---|---|
| 5050 (registered) | 0.871 | 1.006 |
| 5051 | 0.840 | 1.020 |
| 5052 | 0.866 | 1.028 |

- The bar is F_shell ≥ 0.9 and R_prop ≤ 1.02.
- The probability shell is centred at r* = 100 = c·t (t = 588), so the packet sits on the tuned cone but is smeared by
  second-order dispersion (F44).
- Validity diagnostics (Addendum B4) also flag the run:
  - wrap-zone probability (upper bound) 4.4–5.4%, above 1%;
  - minimum continuation weight 0.883, below 0.9;
  - zero assignment failures.
- A disclosed generic timing run (seed 4000) gave F_shell 0.670 and R_prop 1.017. **R_prop alone does not discriminate.**
- **Controls (added 13 Dec).** The registered seed rule for generic controls is infeasible (P ≈ 5e−10 per seed, note 7).
  A disclosed substitute, which is **descriptive only**, uses seeds 4000–4009 with cluster bases kept and quasi-energies
  re-spaced to 2π/18.
  - All 10 fail: F_shell 0.67–0.81 (matched selection 0.66–0.80), R_prop 1.00–1.09. Wrap ≤ 1.3%; continuation weight
    ≥ 0.91.
  - The classical shadow has F_shell 0.913 but **no signal** off the body diagonals, so it fails as expected.
  - The tuned coin's F_shell (0.84–0.87) is above every generic control (max 0.81), but below the 0.9 bar. Tuning
    concentrates the packet shell measurably but not enough.

**F46. Round-5 verdict: NULL for significance (pre-registered bar not met).**
- The bar, made stricter in Addenda A and B before any certification or H5-obs result, needed three things:
  1. U1 or U1′ certified (met mathematically: F43);
  2. H5-obs passing (**failed**: F45);
  3. κ₁% ≥ 0.05 (**failed**: F44, 8.8e−4).
- Addendum C (a manifold search for larger κ₁%) was withdrawn unrun on a fresh review: its proxy could not reach the gate.
- What stands:
  - a symmetry theorem on the multi-species spectrum (F42);
  - the existence of a 37-dimensional family of coins in which 32 of 48 states share one isotropic cone at leading order (F43);
  - the quantitative fact that this shared cone holds only below |k| ≈ 1e−3 (F44).
- Novelty assessment (review 1, DOCUMENTED):
  - the cones follow from Wigner–Eckart;
  - the spin-3/2 family is known from multifold fermions in chiral cubic crystals;
  - in D'Ariano–Perinotti-type automata a single c is built in, whereas here it must be tuned at codimension 12.
- Not Lorentz invariance, not gravity, not the Standard Model.

**F47. PROVED + VERIFIED: Schur–Horn structure. This corrects the F43 caveat.** See `qca/SCHUR_HORN_NOTE.md`.
- The covariant coin is ⊕_ρ 1⊗C_ρ with C_ρ arbitrary. So the k=0 quasi-energies (18) and the cluster bases
  (30 parameters) are independent.
- First-order couplings are the diagonal entries of fixed matrices A_ρ in the coin's basis, so they lie in the Schur–Horn
  permutohedron of spec(A_ρ).
- Maximum speeds: Weyl 1/3 and spin-1 1/2 (exact block spectra). The measured maxima over 200 coins are 0.328 and 0.479.
- Consequences:
  - U1 needs c ≤ 1/3;
  - **the quasi-energies are free**: re-spacing the certified U1 coin's clusters to equal gaps of 2π/18 keeps it certified
    (A − 1 = 1.2e−14);
  - **F43's "gaps pinned at 0.25" was a solver artifact, not structure.**
- A relayed claim that the spin-1/2 speed is "fixed at exactly 1/3" is refuted for this law: 1/3 is the supremum.

**F48. Correction to F47 (block regime): VERIFIED for speed, DERIVED for mass.**
- F47 said the relayed claim ("spin-1/2 speed exactly 1/3 for every coin") was refuted. That holds **only** for the cluster
  slope (k ≪ the splitting δ inside the irrep).
- The quasi-energies are free, so the block regime δ ≪ k ≪ Δ_inter is reachable. There the spinor bands move at the
  coin-independent block speed 1/3, isotropically.
  - Coin 4000, E1/2 pair re-spaced to δ = 1e−3: |v| = 0.31–0.35 at k = 5e−3 to 1e−2, identical across 4 directions to 1e−3.
  - The scatter is linear in k, about ±6% at k = 0.01, from inter-irrep mixing (INFERRED).
- Spin-1 blocks move at 1/2. G3/2 is anisotropic (0.667/0.608/0.577, review 1 of round 6).
- The E1/2 block is a Dirac Hamiltonian with c = 1/3, m = δ/2 and chiral angle φ (s = c·cos φ). So a pure mass needs one
  condition per spinor irrep (DERIVED, to be verified in round 6 R4).
- Exact: U(k + π(1,1,1)) = −U(k), because every n_g = ±e_i.
- The relayed local-session claims look right in this regime.

## D6 round 6: reverse engineering by derivation (pre-registered `qca/PREREG_D6_step6.md`, abbe8f3 + Addendum A cdcce86)

**F49. R4 (Dirac mass): derivation DERIVED, registered numerical bar FAILED, so NOT significant.** See
`qca/DERIVATION_D6_step6.md`.
- **Derivation.** Wigner–Eckart, the sum rule (F42) and the exact block spectrum ±1/3 (F47) give, on the 4-dimensional
  E1/2 isotypic space (and likewise E5/2): P N′_i P = σ_i ⊗ (1/3) â·τ.
  - Hence H_V − ω̄ = (1/3) α·k + m β, the Dirac form, with α_i = σ_i ⊗ â·τ and β = 1 ⊗ n̂·τ, when n̂ ⊥ â.
  - In general, E² = (m ± (cos φ/3)|k|)² + (sin²φ/9)k².
  - c = 1/3 is a group constant. m = δ/2 is free. One angle condition per spinor irrep gives a pure mass.
  - Numerical checks: rank-1 quadratic form {0, 0, 2/9}, and slope = cos φ/3 to 1e−15.
- **Registered numbers.** Closed-form coins, seeds 4000–4002, relative error over k ∈ [m/10, 10m]:
  - m = 1e−3: 3.5e−3, 1.5e−2, 1.2e−3;
  - m = 1e−2: 3.8e−2, 1.5e−1, 1.4e−2;
  - bar 1e−3, so **FAIL**.
  - At k = m the error is 7e−5 to 4e−3.
- **Controls (s ≠ 0)** follow their own φ form to the same accuracy and miss the mass formula by 0.71–1.05.
- **Descriptive (post hoc).** At fixed k/m the error is linear in m (m = 1e−4 → 1e−2), so the Dirac form is the
  continuum limit, with O(m) lattice corrections.
  - The dominant piece is an isotropic band-centre shift β k², with β coin-dependent: 0.0107, −0.171, −0.0064.
- **Novelty (DOCUMENTED/INFERRED).** Dirac automata are known (D'Ariano–Perinotti 2014; Bisio–D'Ariano–Tosini 2015).
  - New here: the Dirac structure (spin from E1/2, particle/antiparticle from the multiplicity doublet) and c = 1/3 are
    forced by 2O covariance of the 48-slot node rather than designed.
  - Not Lorentz invariance of the whole spectrum (F44), not interacting matter, not about the Engine.

**F50. R1 met its pre-registered bar (first-order, group-theoretic): c_max = 1/3 for U1 and U1′; g* = 1/3 exactly;
closed-form U1 coins for every c ∈ (0, 1/3].** See `qca/DERIVATION_D6_step6.md` (R1) and review 3.
- **Structure.**
  - G3/2 has exactly one doubled-Weyl operator Σ = σ ⊗ 1_E, unique by a rank-2 argument.
  - Its multiplicity coupling A_Σ has spectrum exactly ±1/3 (twice each), as does E1/2. Checked **exactly** over Q(√2):
    twirl(Σ_z P N′_z P)² = P/9.
  - Reason: the SU(2) spin-½ Clebsch–Gordan weight 1/3, with E as a spectator.
- **Bounds.** g* ≤ 1/3 (numerical range ≤ spectral norm), so c ≤ 1/3 for every U1 or U1′ coin.
- **Construction.** Rotation angles: cos θ/3 = c (spinors), cos 2β/2 = c (T), cos 2α/3 = c (G3/2).
  - At c = 0.1, 0.2, 0.3, 1/3 − 1e−6 and 1/3, the coins recertify under Addendum B2 with residual ≤ 4e−15 and speed
    deviation ≤ 1.1e−13.
  - Holds in 3 independent reference bases.
  - Review 3 confirmed it independently with U_of_k eigenphases: 32 bands at c, 16 flat.
- **Caveats.**
  - The constructed points are singular points of the constraint map (smooth codimension 8 or 9, not 12).
  - Only the rotation angles are in closed form; the reference basis is computed numerically.
  - This is a first-order lemma about 2O. It does **not** change the emergence scale κ₁% (about 1e−3, F44) or the null
    of round 5.
  - The c range 0.08–0.17 found in round 5 was a limit of the optimizer, not of the structure.

**F51. R5 (descriptive): doubling and chirality.**
- W₃[U] = 0 for every coin (PROVED). U(k+π(1,1,1)) = −U(k) gives an exact doubler at π(1,1,1), shifted by π in
  quasi-energy.
- At k=0 the spinor sector is chirally balanced in 10/10 coins:
  - E1/2 and E5/2 pairs are (+1, −1), PROVED by the sum rule; so each Dirac block is chirally neutral;
  - G3/2 is (±3, ±3, ∓3, ∓3).
- The tensor sector is not balanced per irrep: three T clusters with charge ±2 each give net ±2 per irrep, and the
  sector total is 0 or ±4. So nodes away from k=0 must exist (INFERRED, not located).

**F52. R2: second-order nulling on U1. Registered bar NOT met (final).**
- **Exact structure.**
  - Spinor and tensor sectors decouple exactly.
  - The isotropic (trace) second-order terms of a whole sector vanish at the equilibrium of a log-gas on the
    quasi-energy circle: E = Σ S_cc′ log|sin(Δω/2)|, with ∂E/∂ω_c equal to the trace coefficient. That equilibrium
    always exists (DERIVED; verified to 1e−13).
  - This removes the common-mode βk² that broke R4. Any obstruction must therefore sit in the anisotropic terms.
- **Tensor sector: exactly nullable.**
  - LM reaches U1 residual 4e−14 with tensor k² coefficients at 1.9e−13 (finite differences ≤ 2e−9), on 9 of 20 starts (final tally below).
  - The T clusters are exactly h = c·S, the spin-1 matrices. This is a Riemann–Silberstein, Weyl-form Maxwell
    structure: helicity ±1 on the cone, a flat longitudinal mode. A unitary-CA Maxwell form is known from
    Bialynicki-Birula (1994).
- **Spinor sector: not nulled.**
  - Rank on the U1 tangent is 13 against 15 attainable conditions, at all 20 starts.
  - The LM minima of the spinor second-order residual are ≥ 3.8e−4, always off U1, and smallest at the c floor. The
    anisotropic G3/2 terms dominate.
  - ~~Obstruction INFERRED~~ **withdrawn** (note 4 and amendment 4a, after review 5). Of the 13 rank, the 3 deficit
    directions with c free are identities that the residual already satisfies at linear order. At fixed c the rank is
    12 and the residual is partly outside the image. The linear step is non-local. The rank deficit is neither a
    proof of obstruction nor evidence of a nearby zero. No analytic no-go, so bar (a) is not met.
- **Final LM tally (all 60 runs, 15:00 UTC).**
  - `tensor`: 20 runs; **9 exact on U1** (U1 ≤ 1e−10 and tensor k² ≤ 1e−10; minimum 5.1e−15): starts 0, 4, 6, 8, 10,
    12, 14, 16 and 18, all from the U1_0 basin. All base-1 runs stopped at 1e−6 to 2e−2.
  - `spinor`: 20 runs; 0 on U1; minimum spinor second order 3.8e−4 (off U1); 7 ended at the c floor.
  - `both`: 20 runs; 0 on U1; minimum combined 2.0e−3 (spinor 1.6e−4, off U1); 2 at the c floor.
  - All spinor and both endpoints are off U1 and below the gap rule, so these runs do not test spinor feasibility.
    The joint c-free Gauss–Newton (amendment 4a/4b/4c, `e23_spinor_gn.py joint`, 11 frozen starts, unguarded and
    gap-guarded) is that test.
  - **Joint test, 22 runs: bar (b) not met. 0 runs certify, so the independent E24 check was never triggered.**
    - Unguarded (11/11): the residual falls only through collapse of a pair gap (final min gap 8e−6 to 0.04) while
      c moves toward its floor (0.050–0.078; one run 0.246). The best spinor k² was 3.8e−3, off U1.
    - Guarded (11/11): starts pinned at the wall cannot move. Free starts hit the wall within 21 iterations and then
      stall at spinor k² 0.27–0.54.
    - Reading (evidence, not proof): spinor second-order nulling on U1 appears incompatible with the 0.25 gap rule.
      No analytic no-go exists, so bar (a) is not met either.
  - **R2 final status: registered bar not met. Tensor sector exactly nullable; spinor sector not achieved.** As
    committed in advance (amendment 4a, review 5 #10), even a success would not have changed F44/F46.
- Independent confirmation (`e24_cert.py`, Riesz-projector Cauchy, independent of the formula): tensor cone k²
  coefficients at lm_tensor 0 are zero to 2.7e−12.

**F53. R3′ (descriptive): Weyl-cluster dispersion to O(k⁴) under O symmetry. No bar; does not change the main conclusion.**
- Method: Cauchy (complex-t) Taylor extraction of each E1/2 and E5/2 band (`e22_weyl_iso.py r3prime`), 26 directions,
  5 generic coins (seeds 4000–4004) and 2 U1 coins, giving 28 Weyl clusters. Run output is in ignored `runs/E22_weyl_iso/`.
- **Sharp test met in 28/28 clusters (VERIFIED).** The helicity-even t³ coefficient is ≤ 1e−10 (relative ≤ 1e−11).
  Under O the xyz term is forbidden. That term is the O(k²) anisotropy ±k_xk_yk_z/|k| of the D'Ariano–Perinotti Weyl
  QCA under T; its normalisation was not checked because arxiv is blocked.
- The O(k²) term is isotropic (λ anisotropy ≤ 3e−12) and helicity-even, so it can be nulled per sector (F52 log-gas
  lemma). The O(k) speed s is isotropic to about 1e−13.
- **The leading anisotropy is O(k³) and helicity-odd:** ω± − ω₀ = ±(s t + (a + b Σk̂_i⁴) t³) + λt² + O(t⁴).
  - The fit residual of the form a + bΣk̂⁴ is ≤ 9e−11, which confirms Sym³T1 = A2 + 2T1 + T2.
  - b ≠ 0 in every cluster (|b| 0.0022 to 535, U1 coins included), so U1 does not remove it.
- Two clusters (seed 4003 E1/2 and seed 4004 E5/2) lie 0.030 and 0.0072 from another cluster. Their values at r = 0.02
  were outside the convergence radius. Rechecked at r = 0.004 and 0.002 with M = 32: clean, with a and b stable to
  10 digits (4004: a = 220.4, b = −535.2). This is a tool limit, not physics.
- Meaning: O symmetry pushes Weyl-cluster Lorentz violation from O(k²) (DP, under T) to O(k³). Tuning b to zero is
  standard O(k³) improvement (review 4). Novelty is low, and this is unrelated to the round-5 universal-cone null,
  which concerns all 48 bands sharing one cone.

**F54. A1 (round 7): can the gap rule alone forbid isotropic spinor k² nulling? Inconclusive. Neither registered branch met.**
- The log-gas maximiser over all 5040 chambers (S fixed at each of 43 U1 points) has min spinor gap G* = 0.58–0.75,
  far above 0.25. The spinor sector alone allows isotropic nulling.
- Placing that layout against the point's own tensor quasi-energies (free shift and reflection) gives an 18-cluster
  min gap of only 0.087–0.176, below 0.25 everywhere.
- Reading:
  - the gap tension is cross-sector crowding;
  - the analytic no-go route via the isotropic term fails (the PROVED branch was withdrawn by review: S varies with c);
  - the LP relaxation cannot give a no-go, because feasible points exist.
- This is a relaxation, not a proof: S and the tensor ω are held fixed. It is consistent with F52's gap-collapse stalls.
- Does not change the main conclusion. Details: `qca/PREREG_D6_step7.md`, Results.

**F55. I1 (descriptive): single-species O(k³)-isotropic Weyl inverse search. Null.**
- LM over 10 generic 2O-covariant coins (seeds 7000–7009, 300 iterations each), with the 0.25 gap rule as a penalty.
- Every run hit maxit with the min gap pinned at the wall.
- Best residuals: max|λ| 2.1e−3 and max|b| 2.6e−3 (seed 7008), against a 1e−8 target.
- Limits: b is fitted from 2 directions; finite-difference Jacobian. Descriptive only (review 4).
- Does not change the main conclusion.

**F56. R4′: second-order Dirac block, zero-parameter prediction. Registered scaling bar NOT met (1 of 9 slopes, at the float floor).**
- **Prediction P2.** The exact 4×4 E1/2 block H_eff (mass, first-order PKP, and the e19 second-order sum with
  symmetrised quasi-degenerate denominators) reproduces the bands with error ∝ m² at fixed k/m.
  - Slopes are 1.98–2.01 at x = 1 and 10 on all 3 coins. The pure Dirac form scales ∝ m, as does P2 without the
    helicity-odd ν term.
  - The one failing slope (1.77, seed 4002, x = 0.1) comes from errors at the 1e−11 float floor, which the bar did not
    exempt.
- **Physics.**
  - H₂ = k²(β + b·τ) exactly (σ-part 1e−14).
  - There is a coin-dependent common mode β and a helicity splitting ν ≈ −0.033 (seed 4000).
  - These are non-Lorentz O(k²) lattice terms. They fully account for F49's error: the R4 bar of 1e−3 is met at
    m = 1e−3 with zero fitted parameters.
- F49 stays FAIL. This explains it but does not overturn it. Does not change the main conclusion.
- **N3 (E5/2, same test, float-floor rule registered): PASS.** Slopes 1.99–2.00; M0 ≈ 1.0, no-ν ≈ 1.0–1.07.

**F57. T-nodes (descriptive): R2's exact tensor-nulling U1 coins form a smooth family of dimension ≈ 21, not isolated nodes.**
- The 9 exact points (U1_0 basin) are distinct: c = 0.146–0.207.
- The kernel of [U1 first order; tensor second order; active gaps] is 21–24, robust across step size and threshold.
- Random kernel steps re-solve to 1e−13, with off-kernel drift ∝ t². One of these directions is the global phase.
- A1's joint 18-cluster gap at the nodes is 0.12–0.14.
- Meaning: tensor nulling is cheap (8 conditions). Spinor nulling (F52) fails despite ~21 free directions, which is the
  input to N4.
- Does not change the main conclusion.

**F58. N4-KKT: R2's guarded stall points are not KKT points. The gap wall did not stop descent; the optimizer did.**
- At all 11 guarded stall points, the stationarity ratio s = ‖∇Φ − Gμ*‖/‖∇Φ‖ (μ* ≥ 0 by NNLS, scipy-checked) is
  0.78–1.00.
- At 10 of 11, a line search along the residual direction lowers Φ while all gaps stay ≥ 0.25. tensor16 is mixed: a
  second-order gap violation.
- **Reading.** F52's null for second-order nulling stands, but as an optimizer null. Neither the gap rule nor a local
  obstruction has been shown to cause it. N1 (gap-floor scan) is not run (its precondition failed).
- Next: N5, a proper constrained solver (registered separately).

**F59. N5/N5b: constrained Gauss–Newton SQP for full second-order nulling. Bar NOT met (third optimizer null).**
- Two registered solver variants, each with 22 runs. GN-SQP with all gaps ≥ 0.25. N5b adds a ρ-based trust region, an
  adaptive interior margin, a second-order correction and a final ε = 0 phase.
- Best result: max|R| = 2.4e−2 (Φ ≈ 8e−3), against 1e−10. Lowest at c ≈ 0.10–0.14 from the tensor-null starts.
- No obstruction evidence under the registered precedence rule (N5 endpoints are non-stationary, s ≥ 0.75).
- Descriptive: 4 N5b endpoints look like constrained stationary points on the gap wall (s ≤ 0.05, no decreasing
  feasible probe) with Φ ≈ 0.1–0.3.
- F52's null stands. Universal second-order nulling under the 0.25 gap rule is not found by three solver families
  (LM, guarded GN, GN-SQP). This line is closed for this round. Does not change the main conclusion.

## F60 — N6: third-order nulling of the 4 tensor cones not reached (round 8; corrected after review)
- **Setup.** LM on [U1 + gap penalty; tensor second order; 24 Re c₃] from 5 nodes of the ~21-dim tensor-null family
  (F57).
- **Result.** max|c₃| went from ~2e−2 to 6e−3–1e−2, against a 1e−8 bar.
- **Corrected reading (reviewer).** LM partly lowered c₃ by flattening a cone band (slope → 0.030, the detection
  cutoff), giving up U1 (~1e−2 ≈ c² − 0.03²). It stopped at the cutoff wall (cone count 4 → 3).
  - So N6 is a null with an artefactual trajectory, not evidence for or against third-order nulling.
- **Rank.** rank(J₃K) is 4–6 against 8 conditions, with 84–95% of c₃ first-order removable.
- **Follow-up.** N8 (family-constrained descent with U1 = 0 exactly). N6-KKT was withdrawn before running.

## F61 — N7: fixed-c profile of the best second-order residual (descriptive)
- Φ*(c) ≈ 0.008 for c = 0.06–0.20 (upper bounds, s = 0.09–0.53). At c = 0.25 and 0.30 it is stationary at 0.0145 and
  0.035. Two starts agree.
- Φ/c² grows as c → 0, so no sign of lattice-artefact scaling.
- This does not change F59.

## F62 — N8: family-constrained c₃ descent converges to one common non-null point (round 8)
- **Setup.** Projected TR-LM on r̃ = c₃/c along the tensor-null family, with U1 = tensor2 = 0 exactly. Starts: T-nodes
  14, 0, 4 and 6.
- **Result.** All four reach the same point: c = 0.113, max|c₃|/c = 0.1666, ‖r̃‖ 0.75 → 0.52, still creeping
  (s₃ = 0.07) at maxit. Bar not met.
- **Structural outcome.** No by the registered rule (rank 7 > 6). But the start-deficit projection of r̃ is conserved
  along each path.
- **Follow-up.** N9 (sum-rule test).

## F63 — N9: no linear sum rule on cone c₃/c found; the family image is thin (~4-dim)
- **Data.** 150 held-out family probes (5 nodes). The prespecified normals from N8 are not invariant (statistic
  0.02–0.05 ≫ 1e−3).
- **Image shape.** Cloud σ/σ₁: 1, 0.80, 0.21, 0.12, then ≤ 3.7e−3. The coverage gate fails, so the registered verdict
  is "inconclusive".
- **Form of c₃.** a + bΣk̂⁴ is exact to 7e−10, including on a generic direction.
- **Lower envelope.** The smallest max|c₃|/c seen is 0.173, compared with 0.1666 at the N8 point.

## F64 — N11: individual cone c₃/c components can vanish on the family (H11 rejected)
- Cluster 1, 111, + band: 0.0075 → 1.8e−5 at an accepted family point (c = 0.117).
- So there is no per-component sign-definite obstruction. The joint question (all 8 coefficients) remains open; the
  descents jam at ‖r̃‖ ≈ 0.51.

## F65 — N10: lowering the gap floor does not lower max|c₃|/c (inconclusive by registered rule)
- max|c₃|/c stays at 0.1666–0.1674 for gap floors 0.25, 0.20 and 0.15. ‖r̃‖ falls only 0.521 → 0.503.
- At floor 0.20 the descent creeps with no gap at the wall. At 0.15 it is c-floor confounded. N10b removes the
  confound.
- **F65 addendum (N10b).** With the c floor lowered to 0.06, c runs to the floor again, and max|c₃|/c = 0.1646. Over
  c = 0.146 → 0.060, max|c₃|/c ≈ 1/6 throughout, the lattice baseline. Still inconclusive by the registered rule.

## F66 — N13: the coin correction to cone c₃/c is O(1) in c along the descent path
- rms deviation from the lattice term is 0.041–0.042 for c = 0.113 → 0.060.
- The max component stays at the lattice-baseline z-band ≈ 1/6.

## F67 — N14: the family nearly locks the axial third-order coefficients **[ratios biased low — see F79]**
- The z-components of cone c₃/c have full-space gradients of 0.6–0.8, but within the tensor-null family only
  0.005–0.014 (1–2%).
- So the max component (≈ 1/6, at the lattice baseline) is nearly frozen on the family. This explains F60, F62 and
  F65.
- Not an exact identity, but third-order nulling would need ~12–33 units of family motion along z (linear extrapolation; explored scale ≲ 4).

## F68 — N17: independent eigenphase check confirms the N11 single-component zero
- Slope 4.03 against a control of 3.00. The fitted c₃ is within 3% of Cauchy.
- This is one component, not full third-order nulling.

## F69 — N15: exact c₃ formula verified; the family's axial lock is a cancellation, and in-cluster ψ′ vanishes on the family
- The perturbative c₃ formula matches Cauchy extraction to 9.3e−11 at 5 points × 24 values (bar 1e−8).
- Along the family, the z components' off-cluster ψ″ piece and ⟨ψ′|D|ψ′⟩ piece each vary (gradient ratio to the full
  space 0.05–0.32) with opposite sign. The total varies 0.006–0.025. The gauge piece varies ≤ 0.04.
- In-cluster ψ′ is ≤ 7e−13 at five family points, vs 0.45–0.94 at five generic coins. This is a structural property of
  the tensor-null family, a lead for an analytic proof of F67 (see PREREG N15 result). Not yet a proof.

## F70 — N18: on the tensor-null family the cone clusters' second-order operator commutes with first order (lemma), so in-cluster ψ′ = 0
- O-covariance gives M(k̂) = α·I + β·h² + γ·Σk̂_i²H_i² for any coin (fit residual ~1e−13).
- Tensor c₂ = 0 on the cone bands forces γ = 0 and α = −βc², so M ∝ (I − h²/c²) and [M, h] = 0. On the family:
  ‖[M,h]‖ ≤ 3e−11 and γ/β ≤ 6e−11. At generic coins: 0.02–1.3 and 0.04–81.
- With ψ′_{b′} = M_{b′b}/(s − s′) (verified to 4e−13 after correcting a basis-phase bug in the check; the registered
  bar failed on that bug), in-cluster ψ′ vanishes. This explains F69's zero; it is **not** a proof of F67.

## F71 — N19/N20: the third-order lock is near-axial and does not extend to fifth order
- The family/full gradient ratio of a + b·s is minimal at s = Σk̂⁴ ≈ 1 (6 of 8 at s = 1, others 0.967, 0.867).
  At 111 it rises to 0.04–0.36. a and b alone are not locked.
- Fifth-order axial y₅: ratio 0.05–0.30 (bar 0.05, not met), vs 0.006–0.025 for y₃. y₅ is not at the sin-law value.
- The lock is a third-order, axial near-degeneracy, not an all-orders axial structure.

## F72 — N21: the axial third-order lock holds across sampled neighbourhoods of the family, and weakens with c **[ratios biased low — see F79]**
- 42 family points (6 bases + 36 probes within distance ≲ 0.3): the family/full gradient ratio of the z c₃/c has
  median 0.018, p90 0.035, max 0.049 (null 0.77). Every base passes on its own.
- The ratio grows with c (Spearman 0.76, p ≈ 1e−4; pooled log-log slope 2.1, per cluster 0.7–3.2; c = 0.11–0.21).
- Cluster 2's axial c₃/c stays 0.04 off the lattice value −1/6 at all sampled c, so the lock is not simply
  "c₃/c → −1/6 as c → 0".

## F73 — N22: the axial lock is a diffuse cancellation among the six T clusters
- Exact cluster-pair decomposition of the axial c₃ (20 nonzero pairs, all among the six T clusters). Family gradients
  of individual pair terms are 7–16× the total's.
- The top 3 units carry only 28–54% of the gradient (prediction ≥ 80% not met) and do not self-cancel (0.23–0.35).
- So no few-pair reduced model explains the lock (in this frozen attribution convention). F67 stands as a collective
  near-degeneracy, supported by F70/F72, but without an analytic mechanism.

## F74 — N23: at c ≈ 0.06 the axial lock tightens for three of four cone clusters **[ratios biased low — see F79]**
- Near the N10b endpoint (c = 0.057–0.062, gap floor 0.15), the pooled median family/full ratio is 0.0077, vs 0.018
  at c = 0.11–0.21 (N21).
- Clusters 3 and 4 tighten ~4× (to 0.0035 and 0.0037) and cluster 1 1.4×. Cluster 2 loosens (0.025 → 0.039).
- Consistent with F72's c trend for three clusters. Cluster 2 is the exception both here and in its offset from −1/6.
  The gap-floor difference confounds the comparison.

## F75 — N25: the nearest opposite-irrep partner supplies only about half of a cone cluster's axial c₃
- The exact c₃ of the compressed two-cluster model (own + nearest opposite-irrep T partner) is −0.08 to −0.12 for
  clusters 3/4, vs the full −0.13 to −0.17 and the lattice value −1/6 + c²/6. The prediction ≤ 0.01 from the lattice
  value failed at all 7 points.
- For clusters 1 and 2 the partner gives ≤ 0.05. The lattice-like value of the axial c₃ is a multi-cluster effect,
  consistent with F73.

## F76 — N26: the axial lock is absent for the spinor (Weyl) cones; it is tied to the tensor second-order conditions
- On the family, the 4 Weyl cones' axial c₃/c have family/full gradient ratios 0.22–0.94 at three points, vs
  0.006–0.05 for the vector cones (F67, F72). Their second order is not constrained by the family.
- The Weyl clusters also have in-cluster ψ′ = 0 (by symmetry), so F70's zero is not sufficient. The lock follows from
  the tensor c₂ = 0 constraints of the family.
- The unconstrained spinor cones show large third-order terms (|c₃/c| = 0.17–4.4). Any physical reading of the family
  must address the spinor sector separately.

## F77 — N27: the spinor (Weyl) third order is reducible on the family (1.9 → 0.25) but not nulled before c hits its floor
- A descent of the 4 Weyl cones' c₃/c within the tensor-null family cuts max|c₃|/c from 1.85–1.91 to 0.25–0.26 at
  both starts. It stops when c reaches CMIN = 0.10 (bar ≤ 0.01 not met).
- The vector cones stay at ≈ 1/6 throughout (F67).
- The family's third-order obstruction is therefore sector-specific: locked for vectors, merely c-limited for spinors
  (so far).

## F78 — N24: the axial lock persists to distance ~2 from the bases, and its strength depends on c, not distance **[ratios biased low — see F79]**
- 23 family probes at t = 0.8 and 1.6 from 6 bases (distance 0.6–2.0): median family/full ratio 0.018–0.019, p90
  ≤ 0.035 (bar met).
- The ratio is uncorrelated with distance (Spearman −0.05) and strongly correlated with c (+0.94).
- With F72/F74, the axial third-order lock is a property of the tensor-null family at large, controlled by c, within
  the sampled region (c 0.06–0.21).

## F79 — N29 CORRECTION: the axial-lock ratios since N14 were biased low by a parameter artefact; the lock is real but weaker for clusters 1–2
- The ratio used y = c₃/c with c = 0.05 + p₄₈², a parameter the coin does not depend on. Its full gradient contained
  an artefact direction (p₄₈ off the family) worth 0.4–0.74 of the norm.
- With y_meas = c₃/(measured slope), the family gradient is unchanged (to 2e−9) but the full gradient is smaller. The
  corrected ratios (Euclidean, and coin metric, which agree within ~30%) at N8end, T8 and N10b are:
  - clusters 3–4: **0.008–0.044** (still strongly locked; null 0.78);
  - clusters 1–2: **0.085–0.15**, vs the 0.012–0.039 reported.
- F67's "1–2%" holds only for clusters 3–4. F72/F78's bars (median ≤ 0.05) were judged on biased ratios, and their
  medians would roughly triple to sextuple. The qualitative findings survive: a lock well below the null, near-axial,
  c-dependent, persisting with distance. The quoted numbers do not.
- F76 (Weyl unlocked) used the same y = c₃/c form, so its ratios are also biased low. Since they were already
  0.22–0.94, the "unlocked" reading strengthens.

## F80 — N30 (corrected N21): the family suppresses the axial c₃/c gradient ~9× overall and ~20× for clusters 3–4, not 50–100×
- On N21's 42 points, with y = c₃/(measured slope) (no p₄₈ artefact): median family/full ratio 0.086 and p90 0.129
  (null 0.77). The N21 bar fails on corrected ratios.
- Per-cluster medians are 0.114, 0.094, 0.038, 0.043. The c trend is weaker (Spearman 0.34).
- This supersedes F72's numbers. The axial third order is partially, not nearly, locked by the tensor-null family;
  the strong lock holds only for the mutual-partner clusters 3–4.

## F81 — N28: the spinor (Weyl) third order plateaus at ≈ 0.25 as c is lowered to 0.06
- Continuing the N27 Weyl descent with CMIN 0.06: c goes 0.10 → 0.06 while Weyl max|c₃|/c stays 0.25–0.27. Formally
  inconclusive (c at floor), but not c-limited. The vector cones' max rises to 0.26.

## F82 — N32 (corrected N19): the partial lock is axial
- With y = c₃/(measured slope), the minimising direction is s = 1 (pure axial) for 7 of 8 cluster×point cases, and
  s = 0.933 for the other (bar s ≥ 0.9; N19's biased run failed by that one cluster).
- s = 1 ratios reproduce N29's corrected values exactly. Off-axis ratios rise to 0.14–0.50.

## F83 — N33 (analytic F67): exact axial closed form; the in-cluster channel is closed by symmetry for every coin
- Along a cube axis, exactly: **c₃/c = −1/6 + c²/6 + (1 − m_b)/4 + ⟨Ku|(D − s)|Ku⟩/s**, where:
  - u = QDb is the out-of-cluster part of D acting on the band;
  - m_b = ⟨b|D²|b⟩;
  - K = ½cot((ω₀ − ω_m)/2) over the other bands.
  - The closed form matches the reference to 5e−14 on 52 family and 28 generic clusters.
- C₄ about the axis splits T and Weyl clusters into 1-dimensional sectors, so in-cluster mixing vanishes axially for
  every O-covariant coin (verified to 1e−23). F69/F70's mechanism is therefore not what holds the axial value.
- Near 1/6 means the coin term cancels the geometric term (T2 ≈ −T1 ≈ −0.14):
  - |c₃/c + 1/6| has a family median of 0.018 and a maximum of 0.046 (registered bar 0.02: **not met**);
  - the generic median is 0.30 (16×).
- This is an identity, not a proof that the cancellation must occur.

## F84 — N34: the partial axial lock is a suppression of the coin term, not mainly a cancellation
- dev's full gradient is ~all T2. The family cuts T2's gradient to 0.015–0.24 of full; T1 is unlocked but small.
- T1/T2 cancellation adds ≲ 3× for some clusters. Pre-registered H34 (cancellation-dominated) was not met.

## F85 — N35 (corrected N26): Weyl cones are unlocked; their geometric term exactly cancels the lattice 1/6
- With y = c₃/s, the Weyl family/full ratios are 0.33–0.99, so the "unlocked" result strengthens.
- Observed (not registered; 12 rows): m_b = 1/3 exactly for the Weyl + bands, so axial c₃/c = c²/6 + T2 (the coin
  term alone). For vector cones, T1 ≈ 0.14 and the family keeps T2 ≈ −T1 (F83).

## F86 — N37: symmetry lemma for the axial geometric weight (verified)
- Unit face shifts give Σ_axes D² = I. C₃ gives tr_V = dim/3; C₂ₓ gives m₊ = m₋. So every 2-dim spinor cluster has
  m = 1/3 exactly, and axial Weyl c₃/c = c²/6 + coin term (to 2e−15, generic coins).
- Vector cones: m₊ is free (0.16–0.47), so their near −1/6 (F83) is not a symmetry consequence.

## F87 — N31 (corrected N24): the partial lock persists over the explored family, strongly c-dependent
- At t = 1.6, the family/full ratio has median 0.079 and p90 0.129. The N24 bar (0.05 / 0.10) **fails**.
- No dependence on distance (to 2.2); Spearman(c) +0.92. Supersedes F78's numbers.

## F88 — N16: Pareto front of tensor second order vs cone third order (U1 exact)
- max|c₃|/c stays ≥ 0.165 while max|t₂| ≤ 6e−4. It falls to 0.151 at max|t₂| 6e−3, to 0.108 at 0.045, and to 0.077
  at 0.080. The best unconstrained point (λ ≤ 0.001) is ~0.08.
- No point gets near max|c₃|/c ≤ 0.01. The tensor-null constraint costs about 0.08–0.09 in max|c₃|/c, and U1 alone
  still leaves ~0.08 (local, 30 iterations per λ).

## F89 — N39: with U1 alone the cone third order stalls at max|c₃|/c ≈ 0.075
- 120 accepted LM iterations from the best N16 point leave max|c₃|/c flat at 0.0755 (H39 bar ≥ 0.04: met). The gap
  floor (0.25) is active.
- Together with F88: max|c₃|/c ≈ 0.075 is the local floor without the tensor constraint, and ≈ 1/6 with it.

## F90 — N40b/N42 (adversarially reviewed): the near-1/6 axial value is local; in the − direction the family moves it
- Within the tensor-null family, constrained descent pushes axial c₃/c **away from flatness**. Clusters are counted
  from 1 (N42's j = 3, 1, 2):

  | cluster | c₃/c | dev | c |
  |---|---|---|---|
  | 4 | −0.34 | −0.176 | 0.32 |
  | 3 | −0.34 | −0.173 | 0.32 |
  | 2 | −0.27 | −0.107 | 0.060 |

  - Conditions: U1 and tensor second order exact (≤ 2e−13), with the **gap floor active at 0.15**.
- **Verification.**
  - My direct eigenphase fit agrees with the exact formula to ≤ 4e−8.
  - The adversarial reviewer independently recomputed the values (odd-part eigenphase fit on 3 axes, to 1e−6).
  - It confirmed the same irreps, cone structure and constraint set, with no relabelling.
- **Scope.**
  - Only the − direction (|c₃/c| growing) passed |dev| 0.10. The + direction (toward third-order nulling) saturates
    near dev 0.06–0.075, so the obstruction to nulling (F60/F65/F88) is untouched.
  - The two largest values are at c ≈ 0.32, outside the c range sampled earlier (0.06–0.21), where the lock was
    already known to weaken with c. The in-range endpoint (c 0.060) clears 0.10 by only 0.007.
  - At floor A (gap ≥ 0.25) no point exceeded |dev| 0.07.
- **What changes.**
  - F83's family maximum (0.046) and F67's small family gradient hold only near the earlier descent endpoints; the
    gradient grows along the path (0.005 → 0.04–0.09).
  - F67 itself said "not an exact identity" and extrapolated 12–33 units of family motion. The observed drift (0.176
    over a path of ~14) is in line with that. So this localises F67's "nearly frozen" reading; it does not overturn
    an exact claim.

## F91 — N40/N44: the gap floor sets how far the axial value drifts (dose-response, one start)
- Cluster 4, − direction, from N8end, dev at iteration 40: −0.049 (gap ≥ 0.25), −0.067 (≥ 0.20), −0.100 (≥ 0.15).
- After 100 iterations: −0.058, −0.111 and −0.176.
- At gap 0.25 the drift saturates in 3 of 4 directions (N40). At 0.20 it continues at ~0.005 per unit path, with 5
  gaps at the wall.

## F92 — N41: the U1-only third-order plateau is only weakly gap-limited
- With the gap floor lowered to 0.15 (CMIN 0.06), max|c₃|/c falls from 0.0755 to 0.0636 in 120 iterations and
  stalls. 7 gaps are at the floor, and c (0.085) is not.
- Cone third-order flatness (≤ 0.01) is not approached, even without the tensor constraint.

## F93 — N45/N49/N52 (j = 3 and 2): the − drift grows faster than linearly as the gap floor falls
- j = 3, dev at iteration 40: −0.049 (gap 0.25), −0.067 (0.20), −0.100 (0.15), −0.156 (0.10); at gap 0.10 the
  solver's −0.20 target is reached by iteration 54. j = 2 at gap 0.20 replicates the grading (f@40 0.30 vs 0.35).
- j = 2 replicates (N52): −0.045, −0.058, −0.089, −0.144. The last increment ratio is 1.75 (j = 3: 1.72).
- The drift is carried by the coin term T2 (N48: 86–129% of Δdev on every − run).
- Direction: − makes |c₃/c| larger (up to 0.37 on the axis), i.e. away from third-order nulling.

## F94 — N47/N53: the + side stalls at an exact bound, c ≤ 1/3
- Lemma (verified on 52 endpoints to 1e−12): each Weyl cluster has m = ⟨b|D²|b⟩ = 1/3 per state, and the universal
  cone sets its axial speed s = c. D³ = D gives |s| ≤ m, so c ≤ 1/3 for every cone solution of an O-covariant coin.
- Hence T0 = c²/6 ≤ 1/54. The + runs gain mostly through T0 (N48) and stall with c within 1.4e−4 of 1/3. Lowering the
  gap floor to 0.10 moves the j = 0 + level only from 0.075 to 0.079 (N47).
- Consequence for nulling (dev = +1/6): with T0 capped, nulling needs T1 + T2 ≥ 1/6 − 1/54 ≈ 0.148. That means
  raising T2 by about 0.09 at fixed T1, which no descent has done. The obstruction to axial nulling is therefore not
  the gap floor. (One cluster at gap 0.10; the j = 1 run at gap 0.10 ended at CMIN while still rising, N50.)

## F95 — N55: the third-order cone is exactly a + b·Σk̂⁴; the drift is mostly cubic anisotropy
- Scope (N63 review): this exact form holds at tensor-null family points; off the family (U1-only coins) it fails
  (the [111] residual is 0.03–0.05).
- For every T cluster and point tested, c₃/c = a + b·Σk̂⁴ over z, [110] and [111], to 1e−15. The lattice baseline
  is a = 0, b = −1/6.
- Along the − descents, b reaches −0.30 to −0.50 (2–3× the lattice), while a moves the other way in 3 of 4 cases.
  Along the + descent (j = 0), b flips sign (+0.17) and a = −0.26.
- So "axial nulling" (a + b = 0, the F67/F94 target) is not the isotropic goal. An isotropic third order needs
  a = b = 0, and no descent so far moves toward both.

## F96 — N57/N58: removing the cubic anisotropy pushes the third order toward an isotropic −1/6, not toward zero
- Targeting b (one cluster, N57) or all four b_j (N58) lowers |b| (0.091 → 0.0009; max 0.235 → 0.102), while a_j + b_j
  (the axial value) stays near −1/6. The anisotropy is converted into the isotropic part a ≈ −0.12 to −0.16.
- Both runs end at the CMIN floor (c 0.06), but in N58 most of the loss (0.235 → 0.142) happened while c was rising
  (0.113 → 0.152); only the tail coincides with falling c. Joint isotropy is not reached (j = 2 holds out at b −0.10).
- N59 (c pinned at 0.113): max|b| reaches 0.079, better than N58, and stalls at the 0.15 gap floor. So the reduction
  does not need small c. a_j + b_j stays in −0.15 to −0.18, and j = 2 holds out (b −0.08).
- N60: lowering the gap floor to 0.10 (c pinned) improves this only 6% (0.080 → 0.075), so the isotropy stall is
  not mainly gap-set; j = 2 holds out (b −0.075).
- N62: with c pinned, j = 2's b can be zeroed exactly, but j = 1's b then rises to +0.31. The joint hold-out is a
  conflict between clusters, not a c trade-off.
- N61 (c pinned at 0.319, from the deep-− j = 3 endpoint, maxit 100): the best max|b| is 0.185, a 55% drop that then
  stalls. This is worse than at c 0.113, but the result is confounded with the start; N66 (c = 0.20 via a two-stage pin)
  is running to separate the two.
- N66 (c pinned at 0.200, from the same start as N59 via a two-stage pin): best 0.099. The joint anisotropy floor
  rises with c (0.079 → 0.099 → 0.185 at c 0.113 / 0.200 / 0.319), with the middle point below the chord.
- N70 (c pinned at 0.255, same two-stage protocol): best 0.146, inconclusive by the registered path-rate stall rule
  (a metric artefact after trust-region collapse; flat by iteration). Descriptively the joint floor is 0.079 / 0.099 /
  0.146 / 0.185 at c 0.113 / 0.200 / 0.255 / 0.319, rising convexly with c.
- N73: starting from N61's endpoint and bringing c down to 0.20 gives a joint floor of 0.107, against N66's 0.099
  from N8end (H73 met, start-independent within 0.015). This favours a genuine convex c effect.
- N76: bringing N8end up to c 0.318 gives 0.173, against N61's 0.185 from a different start (met, within 0.015).
  With N73, the joint isotropy floor is start-independent at two c values and rises convexly with c:
  0.079 / ~0.10 / 0.146 / ~0.18 at c 0.113 / 0.20 / 0.255 / 0.32.
- N79 (c 0.072): 0.0725, inconclusive by the stall rule but flat by iteration and floor-limited. The joint floor falls
  only slowly at low c (0.079 → 0.0725 from c 0.113 to 0.072), so it does not appear to vanish as c → 0.
- N65: relaxing j = 0 and j = 3 lets b₂ fall to 0.032 with b₁ ≈ 0. The anisotropy moves into j = 3 (+0.29) and
  j = 0 (−0.17), so the hold-out is not a strict pair conflict (inconclusive by its budget rule).
- Across N58–N66, Σ_j(a_j + b_j) stays within −0.61 to −0.68.

## F98 — N67/N69/N71/N74: at fixed c the axial value moves little (no null on any cluster); a/b trade on 3 of 4
- At N8end (cluster 1, c 0.113) the start Jacobian has cos(∇a, ∇b) = −0.999 along the family. |∇(a + b)| is 0.0135,
  against a leading singular value of 2.09.
- Descending toward an axial null at fixed c (dev → +1/6) raises dev only 0.039 → 0.057 over path 3.5, all through
  T2. In the same run the isotropic part a moves 0.081 → −0.001 and b moves −0.209 → −0.109.
- The run stalls at the 0.15 gap floor; N68 (gap 0.10) tests whether the lock is floor-set. [111] = a + b/3 to 3e−15.
  One start and one cluster.
- Second cluster (N69 review, start Jacobian at N8end, J = 3): the trade is weaker, with cos(∇a, ∇b) = −0.965 and
  |∇(a + b)|/|∇a| = 0.26 (against 0.05 at J = 1). The first-order freeze is therefore cluster-dependent. N69 is running.
- N68: lowering the gap floor to 0.10 at fixed c (cluster 1) moves dev only 0.057 → 0.060, as the first-order
  estimate predicted (< 0.005). The fixed-c lock is not materially gap-set over gap 0.10–0.15.
- N69 + N69b (cluster 3, fixed c, 200 iterations): dev rises only 0.000 → 0.018, then stalls at the gap floor.
  Meanwhile (a, b) moves (−0.026, −0.140) → (−0.447, +0.299). The freeze and the a/b trade replicate on a second
  cluster. This corrects an earlier N69-only line saying the trade was cluster-specific. The first-order ratio
  |∇(a + b)|/|∇a| still differs (0.26 against 0.05).
- N71 (cluster 2, fixed c): dev gain 0.010 with (a, b) (−0.075, −0.091) → (−0.175, +0.020). Freeze and trade on a
  third cluster.
- N72 (cluster 1 at c 0.20, from the ballc-shrunk N66 stage-1 point): gain 0.019, so the freeze holds at a second
  c. The a/b trade is small here (|Δa| 0.030, |Δb| 0.011), so the trade appears when |b| starts large.
- N75 (cluster 1 at c 0.255): gain 0.010 (floor-limited). The freeze holds at three c values for cluster 1: gains
  0.018 / 0.019 / 0.010 at c 0.113 / 0.200 / 0.255, against about 0.11–0.12 needed for a null.
- N74 (cluster 0): gain 0.065, graded, just above the 0.06 met bar, over the longest path (19.9). No a/b trade, and
  large displacement into j = 3 (b +0.74). So across all four clusters at c 0.113 the fixed-c gains are
  0.065 / 0.018 / 0.010 / 0.018 against 0.15–0.17 needed for a null. The hard freeze holds on three clusters; one
  moves 44% of the way.
- **N77 (adversarially reviewed): the freeze is one-sided.** At fixed c (0.113), the same start and cluster that gain
  only +0.018 upward (N67) fall by 0.211 downward (dev 0.039 → −0.172; c₃/c −0.128 → −0.339), through T2.
  - Independently verified: e49 eigenphase fit, and a reviewer's own fit giving c₃ −0.038338.
  - In the interior both directions move alike (first order is symmetric). The asymmetry appears once the 0.15 gap
    wall is reached: the − run slides along it, the + run stalls.
  - So the fixed-c obstruction to an axial null is an upper bound tied to the wall-constrained family geometry, not
    a stationarity. Replication: N80.
- **Replications of the one-sided freeze** (e49-verified endpoints):
  - N81 (cluster 1, c 0.20, a second start): Δ− 0.163 against Δ+ 0.013–0.019 (ratio 8–12).
  - N80 (cluster 2, c 0.113): Δ− 0.114 against Δ+ 0.010 (ratio 2.3 at matched path, 5.8 at iteration 80). The − run
    slides along the gap floor to path 24, where the + run stops at 6.9.
  - N83 (cluster 0, c 0.113): Δ− 0.178 against Δ+ 0.055–0.065 (ratio 3.1 at iteration 80, 2.75 at the end).
    The first-order prediction was a ratio of about 1. N83's endpoint is **not** a KKT point (projected gradient
    0.118), so its Δ− is only a lower bound: the run was stalled by step control, not by the wall.
- **KKT check (`kkt.py`):** the endpoints of N74, N77, N84 and N88 are exact KKT points of dev on the c-pinned
  gap-wall set (projected gradient ≤ 1.3e−8, multiplier signs correct). The window stall rule alone does not certify
  stationarity.
- **N88:** pushed back down from N84's + endpoint, cluster 1 stops at −0.1656, at a second KKT minimum 0.007 from
  N77's (|Δp| = 6.3). The − limit at floor B is a cluster of nearby minima, not one level.
  - In every case T2 carries the − move.
- **N84: the + ceiling is a level, not a point.** Pushed upward from N77's − endpoint (dev −0.172), cluster 1 returns
  to dev 0.0571, against N67's ceiling of 0.0566 approached from the other side (recovery fraction 1.000). It arrives
  at a different point: |Δp| = 3.9, with different (a, b). Floor B.
- N85 (cluster 3): Δ− 0.052, graded, against Δ+ 0.0135 (ratio 3.8). Δ−/Δ+ ≥ 2 on all four clusters (c 0.113,
  floor B).
- **N86: the − side is gap-limited.** From N77's endpoint, lowering the floor to 0.10 takes cluster 1 to the −0.3
  target in 21 iterations (gain ≥ 0.128, e49-verified).
  - The floor-B control from the same start, aiming at −0.3, moves 4e−6 (ctl88). So N77's −0.172 is a level for any
    target, and the gain is all gap release.
  - The + side gains only 0.003–0.005 for the same release (N68, N78). The asymmetry widens as the floor falls.
- **N87:** pushed up from N83's endpoint, cluster 0 returns to N74's ceiling to 2.5e−6 (KKT, e49-verified), at a
  different point. |Δp| = 8.2, and the non-T quasi-energies differ by up to 0.66 (exploratory N91). There are now two
  clusters whose + ceiling is reached again from the − side.
- **N89: the − level at gap 0.10 is finite.** L_D = −0.3224 (KKT: 8 active gaps, projected gradient 7e−8;
  e49-verified, c₃/c = −0.489), against L_B = −0.1725. The − limit falls about 3.0 per unit of gap floor. The +
  ceiling moves 0.06–0.10 per unit, so the wall acts about 30–50× more strongly on the − side.
- **N92: the − dose curve is nonlinear.** Cluster 1's KKT − level is −0.1117 / −0.1725 / −0.3224 at gap floors
  0.20 / 0.15 / 0.10 (e49-verified). The slope steepens from −1.2 to −3.0 per unit as the floor falls. My
  pre-registered band [−0.08, 0] for gap 0.20 failed.
- **N93: the accessible fixed-c interval (cluster 1, c 0.113)** is [−0.112, 0.051] at gap floor 0.20, [−0.172,
  0.057] at 0.15 and [−0.322, 0.060] at 0.10. All endpoints are first-order KKT points; the gap-0.20 + end carries
  the registered label "other wall" (retraction rejects).
  - The + ceiling barely moves (+0.05 to +0.12 per unit of floor), while the − end moves 1.2–3.0 per unit.
  - The obstruction to an axial null (+1/6) is not relieved by any gap floor tested.
  - **N96 (cluster 0) qualifies "barely moves".** J0's + ceiling is 0.036 at gap 0.20 against 0.0825 at 0.15 (KKT,
    e49-verified). That is more gap-sensitive than J1, probably on a different KKT branch, and the envelope trapezoid
    under-predicts the drop 4.6×. My prediction failed. Still far below +1/6.
  - **N98:** released back to floor 0.15, N96's maximum climbs to 0.082501, landing 0.48 from N74's point with the
    identical 10-gap active set and multipliers. So the C maximum is on a different branch.
    - J0's + ceiling of 0.0825 at floor B has now been reached from three starts, and is very likely the global one.
    - My same-branch prediction failed.
- **N90 replicates this on cluster 0.** The KKT − level is −0.1617 at gap 0.15 (ctl90) and −0.2892 at gap 0.10
  (e49-verified), a slope of −2.55. Both endpoints show 5 active gaps with 4 equal multipliers.
- **N95 (cluster 2):** the KKT − level moves −0.1133 → −0.1454 from gap 0.15 to 0.10, a slope of 0.64 per unit. That
  is gap-limited, but only just past the bar (0.032 against 0.03), and about 5× weaker than on clusters 0 and 1. My
  prediction band (0.08–0.15) failed.
- **N94 (cluster 3):** the KKT − level at gap 0.10 is −0.1012 (e49-verified), a gain of 0.049 over floor B
  (provisional, since the floor-B point is uncertified). All four clusters are now gap-limited on the − side, with
  slopes 3.0 / 2.55 / ≈ 1.0 / 0.64 per unit for J1 / J0 / J3 / J2.
- **Envelope reading (retrospective, reviewer-reproduced).** Each certified level's slope against the gap floor
  matches the trapezoid of its KKT gap-multiplier sums, within 0–25% on the − side and a factor of 2 on the + side.
  - The − side has Σλ 0.6–4.4; the + side |Σλ| 0.06–0.17.
  - So the one-sided freeze is quantitative: the + optimum's active gaps carry 10–30× smaller multipliers.
  - **N102 (J2 +, gap 0.15 → 0.10, prospective):** the first-order prediction (rise 0.0013) did not apply. After a rise of
    3.4e−4 one binding gap reopened and the other stopped binding, and the maximum became interior at fixed c (no
    binding gap, projected gradient 1e−8). By its registered rule the run is cross-branch and unscored; descriptively
    ρ = 0.26. J2's + ceiling at fixed c (0.0115) is intrinsic, not gap-set.
  - **N106 (J0 −, gap 0.08, prospective) and the adversarial review of the "power law".** N106 stays on J0's fixed
    four-gap face: L = −0.38610 (c-corrected) and Σλ 6.088, against the two-floor power-law prediction −0.38626 / 6.10.
    After adversarial review the claim is narrowed: on J0's fixed face Σλ ∝ f^−2.05 (f = 0.15, 0.10, 0.08), i.e.
    L ≈ C − A/f, which is the structurally expected envelope of an objective with a 1/gap term (T2's K ≈ 1/Δ); A/f² +
    const or fixed k = 2 fit equally well, while exp, 1/f, linear and pole forms are excluded (errors 5e−3 to 1.2e−2).
    On J1 the registered fit crossed a face change and hit only to 1.4e−3 (inside its c-correction); the two-floor fit
    missed by 3.5e−3. The exponent is cluster-specific (J2 ≈ 0.55). The registered bands were wide (±0.008), so the
    registered verdicts only rejected the pole.
  - **Why the exponent is 2 on J0 (analysis, `experiments/k2/`).** Only the unmatched T2 cluster carries the gap
    denominator (Δ = 4f; the four binding gaps are its spacers, hence four equal multipliers). The family constraint
    c2 = Σ κ_c w_c = 0 fixes q_T2 = κw at O(0.1) from distant clusters, so the coupling weight shrinks with the gap
    (w ≈ |q|Δ), the T2 diagonal goes as −|q|/Δ, and λ ≈ |q|/Δ²: Σλ ≈ |q|/(4f²). Fixed-w scaling would give 3. The same
    mechanism predicts cluster-specific exponents (J1 ≈ 1.7 for its T1|E group; J2 near-flat by cancellation), so no
    universal power law is expected.
  - **N103 (J1 −, gap 0.08, prospective):** a KKT minimum on the same 8-gap face as gap 0.10, L = −0.4287 (at N77's c)
    and Σλ 6.57. The power law fitted to Σλ over 0.10–0.20 (Σλ ∝ f^−1.9) predicted −0.4272 and Σλ 6.52; my pole model
    (−0.447, a branch end near 0.063) is refuted.
  - **New floor 0.08 (custom, via the e56 wrapper), two prospective tests:** J2 − (N104) follows the envelope on a fixed
    face, L = −0.16006 against −0.1596 to −0.1604 predicted (R 1.03, Σλ 0.713 → 0.759). J0 + (N105) refuted my
    saturation guess: U = 0.087919, matching the per-gap continuation (0.08791), with one gap (T1|E) still binding at
    an almost unchanged multiplier. Only J2's + maximum is interior (N102).
  - **N101 (J3 −, floor B, soft c-pin from N8end):** a certified KKT minimum at −0.05195 (c-corrected; Σλ 0.613,
    e49-verified). It has the value N85/N94a stalled at, with N94a's wrong-signed gap released. All four clusters now
    have certified floor-B − levels (J1 −0.1725, J0 −0.1617, J2 −0.1133, J3 −0.0519), and H94 (J3 gap-limited, 0.048
    from 0.15 to 0.10) is no longer provisional, though the two J3 levels lie on different active-set branches.
  - **N100 (J1 +, floor C → B release):** lands exactly on N67's KKT maximum (0.056625; identical axial signature
    and active set, |Δp| 0.057). The C → B trapezoid with N67's multipliers (Σλ −0.0675, corrected) predicted 0.0571 (ρ 0.91). My guess that
    it would join N84, by analogy with J0's N98, failed.
  - **Prospective test N97 (J2, gap 0.15 → 0.20): met.** Predicted −0.0847 from N80's multipliers alone; the
    certified KKT level is −0.0854 (rise ρ 0.98, e49-verified, same branch). This does not separate the envelope from
    the D → B secant (−0.0812). The companion prediction that Σλ falls with the floor failed (0.572 → 0.596).
- **N82 (gap adjacency predicts the side) is refuted.** 2 of 3 − endpoints are adjacent to an active gap.
- First-order survey at N8end (fixed c, all four T clusters): cos(∇a, ∇b) between −0.965 and −0.999, and
  |∇(a + b)|/|∇a| = 0.063, 0.05, 0.086, 0.26 for j = 0–3. The near-cancellation of the axial gradient is generic
  across the clusters at this start.
  Floor B, one start each.

- **N110 (J0 − at gap 0.07):** the predicted face change (E5/2|G3/2 binding) **failed**: that gap rose to 0.0816
  (non-monotone margin). The four-gap face persists, four equal λ 1.997 (per-gap exponent 2.04, as the T2 mechanism
  predicts); c-corrected L −0.45624 against the fixed-face extrapolation −0.4564 ± 0.0002 (a + b/f² −0.4562):
  consistent, not discriminating. Σλ 7.99.
- **N109 (J1 − at gap 0.06, the adversarial review's decisive test):** the 8-gap face persists; Σλ 10.82 is
  **graded** (between "power law refuted" ≤ 10.6 and "k 1.8–1.9" ≥ 10.9). My "steepening" prediction failed. The
  groups diverge: the J0-coupled group grows as f^−2.45 (predicted 2.50), T1|E slows (1.28), the J2 group is flat
  (−0.03). The aggregate exponent drifts down (1.83 → 1.73), as the mechanism analysis expected post hoc; no single
  power law describes J1.
- **N111 (J2 − at gap 0.06):** no growth, as predicted (Σλ 0.76 → 0.83, local exponent 0.33); ΔL −0.01576 against
  the predicted −0.01577. The mechanism's cancellation for J2 (T2[J3] diagonal vs cross term, ratio −2.35 vs −2.38 at
  0.08) persists; the J2-group per-gap λ (0.0493) is 18% above the mechanism's extrapolation. Low information
  (pre-declared).
- **Correction (N114 review):** the k = 2 analysis's J1 claim "T1|E's denominator Δ_N = f + 0.136 (not ∝ f)" was a
  one-floor snapshot and is wrong: Δ_N = T1|E + E|T2[J1] ≈ 2.2f + 0.04 (0.2623 / 0.2160 / 0.1735 at 0.10 / 0.08 / 0.06).
  T1|E's falling exponent (1.62 → 1.28) comes from a shrinking lever (dΔ_N/dg 0.645 → 0.493), not a constant offset.
- **N108r (replication):** J1's gap-0.08 minimum reached directly from N77 matches N103 (|ΔL| 9e−5 at common c, same
  8-gap face, groups within 1.2%): the minimum is path-independent.
- **N113 (J0 − at gap 0.05):** the four-equal face persists; per-gap λ 3.952 (local exponent 2.029, falling slowly
  from 2.055); of three registered forms a + b/f² is nearest (3.943; k = 2.04 3.97 failed, my prediction); |q_T2| grew
  less than projected (−0.118). L −0.68114 (c-corrected).
- **N112 (J3 − at gap 0.06):** Σλ grew ×1.72 (R₆ 1.31): "steepens", as the reviewer-registered T1[J2] (Δ = 3f)
  prediction said (ρ₆ 1.55–1.80); my trend extrapolation (×1.30) failed. Adversarial review: prospective and a hit
  against the trend, **not** against a naive "k = 2 like J0" model (1.76); the band was met partly by compensating
  errors (group 7.6% low; the unmodelled E|T2[J1] rose ×1.84).
- **Mechanism (adversarially reviewed; partly supported).** On faces where one D-coupled tensor cluster's spacer gaps
  bind, its separation from J is n·f by construction (n = 4 for J0, 3 for J3). Its coupling weight w shrinks roughly
  ∝ Δ because c2 = 0 keeps q = κw slowly varying (1% on J3; +34% from 0.15 to 0.05 on J0), so the diagonal term scales
  as |κ′(Δ)| ~ f^−2 and the per-gap λ follows |κ′(n·f)| times a fitted, cluster-specific factor (J0 ≈ 1.5 with q held
  fixed; J3 ≈ 1.73), giving local exponents near 2. J1 (lever, corrected post hoc) and J2 (cancellation, group 18% off)
  are post-hoc variants. No a priori amplitude or q-drift prediction: quantitative uses missed by 5–20%.
- **N115 (J0 − at gap 0.04; formally uncertified, projected gradient 1.03e−6 vs the 1e−6 bar):** descriptively the
  same four-equal face, per-gap λ 6.207 (k = 2.02 bin, as I predicted), local exponents 2.029 (0.07 → 0.05) and 2.023
  (0.05 → 0.04); L −0.879 at c₀. Not scored.
- **N114 (J1 − at gap 0.05):** face persists; T1|E's exponent keeps falling (1.62 → 1.28 → 1.10), "declining" as
  predicted (low news). The reviewer-registered lever decomposition hit all components prospectively: Δ_N 0.1534
  (band 0.150–0.157), lever 0.445 (0.44–0.45), λ/|dκ_N/dg| 0.134 (≈ 0.132). Unpredicted: the J2-coupled group now falls
  (0.529 → 0.420, local exponent −1.26). J0 group k 2.41. L −0.7255.
- **N116 (J0 − direct 0.15 → 0.05): implementation error, not a result.** It stopped at a non-minimum with T2[J3]|E
  pinned at the floor (wrong-sign λ −0.313) because e32 `trial()` never releases a pin that the unconstrained step
  lowers; a feasible descent was verified. Path independence at 0.05 is untested until a fixed optimizer reruns it.
- **N118 (J0 + at gap 0.04):** the + maximum moved only +0.0013 from 0.08 (U 0.08922 as predicted), held by the
  non-adjacent T1|E with a linearly decaying multiplier (0.0316): versus −0.49 on the − side (descriptive).
- **N121 (J1 + at gap 0.05, fixed optimizer):** the J1-adjacent spacer E|T2[J1] *released* instead of growing (my and
  the reviewer's "~1/f" predictions failed); the maximum is held by the non-adjacent E|E5/2 pair with a nearly constant
  multiplier (×1.10 from 0.10), as on J0's + side. U 0.06256 (+0.0029 from 0.10). The + maxima move little; the −
  minima move a lot.

- **N120r (J0 −, direct 0.15 → 0.05, fixed optimizer e57): graded (near-replication).** A certified minimum on N113's four-equal face; L at common c −0.6811350 vs N113 −0.6811349 (|ΔL| 1e−7); per-gap 3.94833 (N113 3.95215; equal after the Maxwell c-shift to 2e−5). The registered identity bar fails on raw axial a+b (J1/J2 differ 1.2e−4; c differs 4.9e−4; |Δp| 0.38), so not scored "replicates". 14 pin releases, including N116's stuck gap. N116's stall was our bug; J0's 0.05 level is path-independent in L.

- **N122 (J3 +, staged 0.15 → 0.08 → 0.05, e57): the four-gap spinor chain released** (already by 0.08; span − 4·floor 0.288). The maximum is held by T2|G3/2–G3/2|T1 (−0.00513 each, declining ×0.77 from 0.15) and T1|E (−0.0146, ×1.13). U 0.022122 (+0.0038 from 0.15). Third of three + maxima (J0, J1, J3) whose spacer groups release and whose multipliers stay flat or decline as the floor falls. A low-information test (the n·f condition was not met); my prediction met, the reviewer's "flat" failed.

- **N119 (J1 − at gap 0.04): J1's J2-coupled group is collapsing toward release.** A certified minimum on the same 8-gap face. J2-group per-gap λ 0.0507 (0.420 at 0.05: ×8.3 down in one step). Both registered predictions failed: mine 0.24, the reviewer's mechanism 0.18 (nearest of five models, all ≥ 3.5× too high). Δ_N 0.134, crossN 0.91 and E|T2[J1] 0.094 matched their registrations; the negative diag term outran its projection. L −0.91115 at c₀; T1|E 3.198; J0 group 4.930.

- **N123 (J2 − at gap 0.05): J2's J2-coupled group turns sharply up.** Per-gap λ 0.0795 (0.0493 at 0.06; local k 2.61 after −0.09 and 0.48): the "f^−2-like" bin. Mine (0.059) and the reviewer's (0.057) both failed. The diag/cross cancellation persists (crossN/diagN −2.13); the jump comes from T1 (+0.148) while restT2 fell (−0.170). The T1|E and J0 groups match linear-k extrapolations to about 1%. Together with N119 (J1's J2 group ×8.3 down at 0.04), the J2-coupled groups are the unpredictable part of the − faces at small gap.

- **N117 (J3 − at gap 0.05): J3's J2-group mechanism factor stays near-invariant.** F̄ = λ/(q·¼csc²(Δ/2)) = 1.689 (1.751 / 1.725 at 0.08 / 0.06; −3.6% drift, against J0's −20%), with Δ = 3f exactly. A certified minimum on N112's face: J2 group 1.1764 each, E|T2[J1] 1.0566, Σλ 4.586 (ρ 1.43). My "a J0-group gap binds" failed (both clear, by 0.7–2.2e−3). The reviewer's crossN (−0.16) and per-gap (1.21) projections missed (−0.27, 1.176). Not separable from a k ≈ 2 law.

- **N125 (J1 − 0.04 → 0.035, e57): target reached (uncertified).** dev −1.0700 at c = c₀ (e49 checks_ok: a genuine feasible point), ≥ 0.023 below the 8-gap face projection −1.047. The J2-group span released as predicted (T1[J2]|E1/2 lifted to 0.104). After that the J0-group gaps also left the floor and the descent steepened (−1.030 → −1.071 in one step, trust radius at its cap). The true minimum at 0.035 is unknown; the follow-up is N128.

- **N126 (J2 − at gap 0.04): J2's J2-coupled group keeps steepening** (per-gap 0.1656, local k 3.29 after 2.61): the "constant k" bin, as I predicted (reviewer 0.125 failed). The diag/cross cancellation is now weakening (crossN/diagN −2.13 → −1.63). Two of five registered term projections hit (dκ_N/dg, restT2). The J0 group went flat (k −0.02); T1|E slowed (k 0.89). L −0.19567 at c₀.

- **N127 (J3 − at gap 0.04): uncertified (marginal pg 2.3e−6; descriptive).** F̄ ≈ 1.66 (1.6633 at Δ_N, 1.6557 at 3f): still in the "invariant" band, drifting slowly (1.751 / 1.725 / 1.689 / 1.66). J2 group 1.8075 each, E|T2[J1] 1.6687, Σλ 7.09. G3/2|E1/2 touches the floor with λ ≈ 0; e57 pin-cycled on it (171 releases), which likely left the certificate marginal. L −0.28040 at c₀.

- **N129 (J2 − at gap 0.035): J2's J2-coupled group grows at a near-constant local exponent** (per-gap 0.2533, k 3.18 after 3.29): "constant k" (the reviewer's prediction met; my "still steepening" failed). The gauge-robust net cancellation N_net halved again (−0.66 → −0.33), "weakening continues". All registered term projections hit (T1, restT2, dκ_N/dg). Extrapolated, N_net crosses zero near f ≈ 0.03. The J0 group is slowly falling; T1|E slows. L −0.20240 at c₀.

- **N124 (J0 − staged to gap 0.03, e57): J0's f^−2 multiplier law holds out of sample.** Per-gap λ 11.0906 on the same four-equal face (certified, pg 1.7e−7), local k 2.0177 over 0.04 → 0.03, b = 0.01005. Constant k was the nearest law; the a + b/f² intercept model (my prediction, 11.06) was 0.03 low, and the reviewer's 11.091 was met. L at c₀ −1.21116. max|c − c₀| 9.1e−4 (valid, near the void line).

- **N131 (J2 − at gap 0.03, e57): the J2-group diag/cross cancellation broke.** N_net +0.198 (min-norm), positive in all 400 cond ≤ 9 metrics (p5 0.133); series −0.66 / −0.33 / +0.20. J2-group λ 0.3994 (certified, pg 9.6e−8): "constant k / quadratic". Both my predictions held. The local exponent now falls: 3.29 → 3.18 → 2.95. Face-level path derivatives N129 → N131: P_dev 1.679 (mean Σλ 1.695), P_N_net +0.53.

- **N133 (J2 − at gap 0.025, e57): J2's J2-coupled group exponent keeps falling at a steady rate.** λ 0.6537 (certified, pg 2.3e−7), local k 2.70 (series 3.29 / 3.18 / 2.95 / 2.70). My prediction (k ≈ 2.7, 0.656 ± 0.015) and the reviewer's (0.648 ± 0.014) were met. The sharp a + b/f² vs quadratic co-primary graded (outcome 2.8e−3 from the midpoint). N_net +1.07 (cond ≤ 9 5–95% [0.99, 1.15]). The J0 group on this face is falling faster (k −0.65).

- **N130 (J3 − at gap 0.035, e57): uncertified, descriptive only.** pg ≈ 2e−6 survives a pre-declared polishing restart, so the marginal certificate on J3's face looks structural. F̄ 1.654 (drift continues: 1.751 / 1.725 / 1.689 / 1.663 / 1.654). J2-group local k 1.96. The structural check holds: free-level gaps have |λ| < 1e−8, so "binds" was impossible, as the review found.

- **N132 (J0 − staged to gap 0.025, e57): J0's f^−2 law holds to 0.025; λf² rises linearly in f.** Per-gap λ 16.0118 (certified, pg 2.1e−7), local k 2.0142 (series 2.0187 / 2.0169 / 2.0142). The λf²-linear trend model was nearest (the reviewer's 16.012 met; my constant-k side failed). λf² 0.009931 / 0.009956 / 0.009982 / 0.010007 at 0.04 / 0.035 / 0.03 / 0.025. The c peak 9.63e−4 is close to the void line.

- **N134 (J2 − at gap 0.02, e57): the J2-group exponent falls faster than every smooth extrapolation.** λ 1.1121 (certified, pg 3.1e−7), k 2.38 over 0.025 → 0.02 (series 3.18 / 2.95 / 2.70 / 2.38): below a + b/f² (1.1218). My predictions (1.145; revised 1.136) and the reviewer's (1.131 ± 0.010) failed. N_net +2.56 (cond ≤ 9 5–95% [2.49, 2.65]). The J0 group on this face falls faster each step (0.1297 → 0.0949). An index shift (T1 crossing ω = 0) broke the hardcoded gauge script, so a label-matched copy was used and disclosed.

- **N138 (J2 − at gap 0.0175, e57): the J0 group is still bound but falling faster; the J2 exponent keeps declining.** Certified (pg 3.5e−7). J0 group 0.0607 ("bound, strong"; drop ratio 2.57, at the doubling/accelerating edge). J2 group 1.4854, local k 2.17 (between the trend and a + b/f² laws: graded). N_net +3.73. E crossed ω = 0 as the reviewer predicted, shifting gap indices; label-based scoring and the self-checking gauge script handled it.

- **N139 (J0 − at gap 0.0225, e57; scored restart after a first-run void): the λf²-linear trend predicts J0's exponent to 1e−4.** Per-gap λ 19.7930 (certified, pg 4.4e−7), local k 2.01216 against the trend's 2.01226. Both my prediction and the reviewer's were met. Equivalently, (k − 2)/f ≈ 0.51 is constant, so the local exponent approaches 2 linearly in f. The first run voided at 1.034e−3; the endpoint restart (bounded drift) was valid.

- **N137p (J0, gap 0.02, polishing):** no step accepted; pg 2.68e−6 unchanged, so N137 stays uncertified and **unscored**. Descriptive k 2.01145 (nearest trend). The marginal pg survives polishing, as with J3 at N130.

- **N136 (J2, gap 0.015, one step from N133; polishing included): the J0 group released, uncertified.** Span excess S − 4g 3.36e−3 (4× threshold), J0 λ ≈ 0, pins cycling (181 releases); pg 6.6e−5 after polishing, so H136a/b are unscored. J2 group λ 2.019157, descriptive k 2.208 (keeps falling). My "bound, λ_J0 ≈ 0.03" is contradicted descriptively; the reviewer's J0 0.015 ± 0.03 and J2 2.17 ± 0.07 are consistent.

- **N140 (J0, gap 0.019, certified after a void restart): the λf²-linear trend again nearest.** Per-gap λ 27.805872, k(0.0225 → 0.019) 2.01046 (trend 2.01065; a + b/f² 2.00926; constant 2.01216); Maxwell-corrected 2.01047. My prediction (2.0105 ± 0.0006) and the reviewer's (2.0100 ± 0.0007) met. (k − 2)/f drifts slowly (0.515 → 0.504). E1/2|A2 margin 1.41e−3, closing faster than projected.

- **N141 (J0, gap 0.0175; restart + polishing): uncertified (pg 4.4e−6, polishing made no step), unscored.** Descriptively the face persists (E1/2|A2 margin 3.41e−4), λ 32.801181, k 2.00998 (trend nearest). J0's marginal pg recurs at 0.02 and 0.0175 but not at 0.0225/0.019. The margin series decelerates in log, suggesting E1/2|A2 approaches the floor asymptotically.

- **N143 (J3, gap 0.03; fully certified, pg 4.9e−7): J3's face exponent keeps rising below 2, decelerating.** On the effective span (pin buffer corrected), k_eff 1.9055 / 1.9444 / 1.9669 / 1.9741 (0.06 → 0.03): increments shrinking fast, consistent with leveling off below 2, a mirror of J0's approach from above. J2-group λ 3.1797592; E|T2[J1] 2.86389 with local k falling (1.935 → 1.833). My prediction (1.980 ± 0.010) and the reviewer's (1.981 ± 0.010) met.

- **N142 (J2, gap 0.015, short step from certified N138): released again, not converged; unscored.** Span excess 6.46e−3 (N136p 3.36e−3), J0 λ ≈ 0, pin cycling (246 releases), pg 1.65e−4, dev still falling. dev_corr is 1.6e−5 below N136p's, so N136 was unconverged (one released branch, not two minima). The J0 release at 0.015 is path-robust, against every smooth extrapolation of the certified path. J2 λ 2.062 (+2.1% vs N136), so k(0.025 → 0.015) ≥ 2.249 descriptively.

- **N145 (J3, gap 0.025; marginal-certified after mandatory polishing): J3's exponent turned down; no registered law fits.** k_eff 1.96494, 9.2e−3 below the nearest (constant) law; series 1.9055 / 1.9444 / 1.9669 / 1.9741 / 1.9649 (peak between 0.035 and 0.025). E|T2[J1]'s exponent falls faster (1.941 → 1.833 → 1.695) while T2[J1]|E5/2 closes (0.067 → 0.049), (not a face rearrangement: E5/2 is a free level, so that gap can only touch; the N147 review traced the sub-2, falling k_eff to cross terms, with J2's diagonal term scaling as pure k = 2). My prediction (1.9765 ± 0.003, trend) failed; the reviewer's nearest-law call (constant) was met but their value (1.9748 ± 0.004) failed.

- **N147 (J3, gap 0.02; marginal-certified): J3's exponent keeps falling, faster.** k_eff 1.93624 (series … 1.9741 / 1.9649 / 1.9362; second differences ≈ −0.016 to −0.020, a smooth crossover rather than scaling). E|T2[J1] own-gap k 1.5461 (1.94 → 1.83 → 1.70 → 1.55). My k_eff prediction (1.956 ± 0.006, linear-or-slower) failed; my and the reviewer's H147c (accelerating decline) met; the reviewer's accelerating-fall bin was right.

- **N144 (J0, gap 0.015; marginal-certified, first run did not void): the λf²-linear trend nearest again.** Per-gap λ 44.699981, k(0.019 → 0.015) 2.008242 (trend 2.00859; a + b/f² 2.00699; constant 2.01046). The fifth certified J0 step in a row where the trend law wins; (k − 2)/f drifts 0.515 → 0.485. My prediction and the reviewer's (2.0084 ± 0.0005) met. Free-level E1/2|A2 stays clear (6.3e−4).

- **N148 (J3, gap 0.015; fully certified): J3's exponent falls with steepening curvature.** k_eff 1.87988, nearest the ln Δ-quadratic law (just 5e−4 past the f-quadratic edge; class abscissa-dependent). Series 1.974 → 1.965 → 1.936 → 1.880, second differences −0.016 / −0.020 / −0.028. E|T2[J1] own-gap k 1.403 (drop slowed slightly). My predictions (f-quadratic; k_E quadratic side) failed narrowly: my third J3 underestimate of the downturn in a row.

- **N146 (J2, gap 0.016; fully certified after polishing): J2's J0 group is still bound.** λ_J0 0.0289 (series 0.146 / 0.130 / 0.095 / 0.061 / 0.029, accelerating fall); smooth fits now reach zero at 0.0146–0.0149, so a near-continuous vanishing just below 0.015 is nearly consistent with the uncertified 0.015 releases. J2-group k fell 2.168 → 1.945 in one step. My modal prediction (released, 0.55) and the reviewer's (released, 0.50) failed; the reviewer's conditional bound value (0.028 ± 0.008) met.

- **N150 (J3, gap 0.0125; valid, not score-eligible: polished pg 1.04e−5 > 1e−5): J3's exponent fall stopped steepening (descriptive).** k_eff 1.8332, in the "linear or slower" bin, 4.5e−3 from its edge (δk 1.7e−4); dk/df per step 1.8 / 5.7 / 11.2 / 12.4 on the measured-Δ_N abscissa, i.e. the curvature vanished there; on the uniform-buffer and nominal abscissae dk/df instead rose to ≈ 22 (N152 review), so this reading is abscissa-dependent. My 1.806 ± 0.010 (bias-corrected toward steeper) and the reviewer's 1.813 ± 0.007 would both have failed, now in the opposite direction. pg is extremely sensitive near this face (a 1e−9 move changes pg tenfold). T2[J1]|E5/2 stayed clear (0.016).

- **N151 (J2, gap 0.0155; maxit, pg 2.5e−4): indeterminate, unscored.** After 448 iterates the J0-group span excess is still closing slowly (6.4e−4 vs the bound baseline ≈ 3.8e−4; it took ≈ 225 iterates at 0.016); the unconverged J0 multipliers are ≈ 0 but unresolved (δλ ≈ 0.025). Neither my prediction (bound, λ_J0 0.016) nor the reviewer's can be scored. The J0 group appears to be at the edge of release near 0.0155; a continuation is needed.

- **N152 (J3, gap 0.01; valid, not score-eligible: pg 2.3e−5 after polishing; abscissa-sensitive): J3's fall resumed steepening (descriptive).** k_eff 1.7911 ("steady" bin, 4.5e−3 above the acceleration edge; nominal 1.802, uniform-buffer 1.818); dk/df 11.2 → 12.4 → 16.8, so the N150 "stop" was a pause, not a regime change. Two-step k from certified N148: 1.810. G3/2|E1/2 and E1/2|T2 left the floor. My 1.806 ± 0.012 and the reviewer's 1.805 ± 0.010 were each ≈ 1.3σ high (unscored). Below 0.015 this face no longer certifies to 1e−5.

- **N149 (J0, gap 0.0125; marginal-certified after void restart and polishing): trend and a + b/f² now tie (graded).** k 2.006339, 2.3e−4 above the trend / a + b/f² midpoint (inside ±3e−4; trend nearest at −4.9e−4); (both-ended Maxwell-corrected 2.006341; an earlier one-ended 2.005647 was an artefact, corrected after the N156 review). (k − 2)/f 0.515 → 0.461, drift accelerating, as predicted. My value (2.0066 ± 0.0005) and the reviewer's (2.0064 ± 0.0004) met; the class is graded, so neither law call scores.

- **N153 (J2, gap 0.0155; continuation of N151, fully certified): J2's J0 group still bound, on the smooth curve.** λ_J0 0.01506 (series 0.146 / 0.130 / 0.095 / 0.061 / 0.029 / 0.015); fits now cross zero at 0.0150–0.0152 (power law g* 0.01516, β 0.72): a continuous vanishing right at the uncertified 0.015 releases. My revised prediction (bound, 0.016 ± 0.006) and the reviewer's (bound, 0.019 ± 0.006) met. J2-group k fell to 1.814.

- **N156 (J0, gap 0.01; marginal-certified after void restart): the drift law predicted k.** k 2.004824 (both-ended Maxwell 2.004830), in the pre-declared "drift law" bin (λf² quadratic in f): 1.6e−4 from its value, against 5.9e−4 (a + b/f²) and 6.0e−4 (trend). (k − 2)/f 0.515 → 0.429, falling faster. My 2.0049 ± 0.0004 and the reviewer's 2.00490 ± 0.00020 met. A curvature extrapolation, not an independent mechanism.

- **N155 (J2, gap 0.015 from the nearest certified bound start N146p; uncertified, pg 9.5e−5): released, with a large, growing span excess.** S − 4g 4.8e−3 and rising (E1/2|T2 +3.6e−3, T1[J0]|A1 +7.9e−4: the same two gaps as N142). With N153 certified bound at 0.0155 (λ_J0 0.0151), this is the pre-declared first-order signature; caveat: the released endpoint is unconverged, and the bound-side fits put the zero at 0.0150–0.0152. Both modal predictions (indeterminate) failed; released was each forecast's second choice. N157 at 0.01525 is the decider.

- **N157 (J2, gap 0.01525 from bound N153; valid, maxit after 800 + 800 iterates, pg 6.4e−5): indeterminate, unscored.** The J0-group span excess closed 1.41e−3 → 7.62e−4 without reopening (still −2.1e−7 per iterate); E1/2|T2 stays 3.6e−4 off the floor, and the floor multipliers (≈ 1e−6) are not λ_J0. dev_corr −0.2608910 equals the bound-branch projection. Descriptively this leans to g_b < 0.01525 (as all smooth fits say) and against the β = ½ fit; the closure is trust-radius-limited, so it is not a certificate. My modal (weak/bound) failed; the reviewer's (indeterminate) met.

- **N158 (J0, gap 0.009; marginal-certified after a void restart and polishing): the drift law predicted k again, now to 1.2e−5.** Per-gap λ 124.493968, k(0.01 → 0.009) 2.003802 (both-ended Maxwell 2.003817), in the pre-declared "drift law" bin. The quadratic drift of (k − 2)/f gave 2.00379; a + b/f² (2.00345) and the trend (2.00436) missed on opposite sides. (k − 2)/f_mid = 0.400. The gap was moved from 0.0075 to 0.009 before launch, because the review projected a face change. E5/2|T1[J0] is now 0.0099 above the floor (falling faster than projected), so the four-gap J0 face should end near f ≈ 0.0085. This is a curvature extrapolation, not a mechanism. Both predictions were met.

- **N128 (J1 − level, gap 0.035, pinned descent ladder from N125; certified KKT minimum, pg 1.3e−7): the minimum is at −2.0918, on the N-span wall.** Level at c₀ −2.091782, in the (−2.3, −2.0] bin: the reviewer's modal bin and inside their projection. My registered "moderate" (−1.30, −1.12] failed; it had been made near-impossible by the review's disclosed probe. Active: the J0 group (λ 2.148 each), T1|E and E|T2[J1] (λ ≈ 30.4 / 30.3), whose span is exactly 2·floor, and E|E5/2–E5/2|T1[J0] (0.091 each). The descent ends on floor geometry (N and J1 two floor gaps apart), not on a smooth balance; the level is wall-set. Rungs t120–t200 all reached target; t210 collapsed at the minimum.

- **N162 (J1 − level, gap 0.035 → 0.03 from N128's wall minimum; certified KKT minimum, pg 2.0e−7): the wall-set minimum deepens as f^−2.** Level at c₀ −2.496958, in the pre-declared "≈ f^−2" bin (exact-integral reference −2.4975). Σλ 69.55 → 94.50 gives a local exponent of 1.99. The wall pair (T1|E, E|T2[J1]: λ 42.13 / 42.11, span exactly 2·floor) carries 89% of Σλ and scales as f^−2.1. The J0 group binds weakly (1.09) and the E|E5/2 pair is releasing. The two-ended envelope check closes to 0.005. My revised modal bin and point estimate were met; the original modal (≈ f^−1) and the reviewer's modal (≈ f^−1) failed narrowly, though both point estimates held. One step.

- **N159 (J2, gap 0.015 from the nearest certified bound point N153; uncertified, pg 4.5e−5): released, same branch, same basin.** The J0-span excess reopened from row 8 and is accelerating (3.04e−3 at the end). T1[J0]|A1 (+5.1e−4) and E1/2|T2 (+2.3e−3) are off the floor, the same two gaps as N142/N155. dev_corr −0.2624153 is within 8e−6 of N155's. Four paths to 0.015 all release onto one branch, and there is no hysteresis from the bound side. This was shown only from high excess (S ≳ 2.6e−3 after transients, per the N164 review); at 0.015 the late rate falls linearly with S toward zero near S ≈ 2.2e−3, so release from low excess is untested. Together with N157 (closing at 0.01525) and N160's descriptive drift null (≈ 0.01509), the bound face loses stability at g_b ≈ 0.0150–0.0151 on this path. The large released excess so close to g_b leans first-order, but the released states are unconverged. Both predictions were met.

- **N163 (J1 − level, gap 0.03 → 0.025, ladder from N162; certified KKT minimum, pg 3.4e−7; e49 ok): the wall force is ≈ f^−2.1 nominally.** Level at c₀ −3.077628. k_Σ is 2.0917 ("≈ f^−2", graded at the 2.10 edge). The wall-pair exponent is 2.110 ("steady"; N162 2.117), and the J0 group's exponent rose 1.09 → 1.99 as E|E5/2 released. On the true wall span (0.0602 → 0.0501) the wall exponent is 2.095, after 2.124 at N162: a possible drift toward 2 that the nominal values (2.117 / 2.110) hide. This corrects my first "effective" 2.1177, which had the wrong sign of correction, per the N165 review. The registered two-ended envelope check fired (residual −0.0087 > 0.003). Per-gap power-law bookkeeping leaves −0.0043; ΔL lies inside the per-gap [power-law, trapezoid] bracket. My first decomposition (−0.0062 from pin buffers) did not reproduce. Predictions on k_Σ and k_W were met; the reviewer's L prediction missed (1.6σ deeper).

## F98 — N164 (J2, gap 0.01505): span quasi-static; registered "opening" prediction failed (flat or mixed)
- From N160's first-run endpoint, the J0 span at 0.01505 opened by only +6.0e−6 (row 200 → end) and +2.0e−6 (last 200 rows). Both are below the ±1e−5 thresholds, so H164 is "flat or mixed": no reading beyond N160 (registered matrix).
- The opening was steady at ≈ +1e−8 per row (normalised +0.005), about 10× slower than the interpolation predicted. Both modal "opening" predictions failed.
- The endpoint class is indeterminate (marginal pg 2.7e−6; E1/2|T2 detached by 1.4e−3; J0 multipliers ≈ 0). The registered polishing was refused by the frozen driver's preflight (a): the stored endpoint is 1.7e−10 off its retraction, above the 1e−10 tolerance. It is deferred to a re-retracted start.
- Descriptively, the drift is near zero over 0.01505–0.0151 at S ≈ 1.5–1.7e−3, a quasi-static band rather than a sharp release point. Details: PREREG N164 result.

## F98 — N165 (J1 − wall, gap 0.025 → 0.02): certified; span-effective wall exponent 2.081 ("steady"), drift slowing
- Certified KKT minimum (pg 6.8e−7); the wall persists (λ 97.42 / 98.27), all four J0 gaps are active, and E5/2|T1[J0] released.
- Span-effective k_W is 2.081, in the "steady" bin (just outside grading). The series 2.124 / 2.095 / 2.081 shows its drift halving. Nominal k_W is 2.053, and the original nominal-basis prediction (2.11) failed.
- k_Σ 1.972 ("≈ f^−2") came in below every point prediction (2.10, −2 to −2.6σ). The cause is the J0 group's slow growth this step (k 1.22; series 1.09 / 1.99 / 1.22), not the wall.
- The level is −3.931521, 1.9σ shallower than predicted. The per-gap two-ended bookkeeping closes it to 5e−4, so there is no branch flag. e49 is pending. Details: PREREG N165 result.

## F98 — N161 (J0 + 0.008): drift law holds to 8e−6; the projected face change did not happen
- Marginal-certified (pg 4.2e−6). The four-gap k is 2.003236 against the drift law's 2.003244.
- E5/2|T1[J0] reaches the floor with zero multiplier ("touches"). Both "binds" predictions (0.80 / 0.83) failed.
- Level −4.899006. The e49 check is pending.

## F98 — N170 (analytic): the J1 wall force has an exact q/Δ² leading term, but it is only 57 % of the force
- One near partner (T1 at the wall span Δ; E decouples). The constraint c2 = 0 keeps q = κw finite, and the near
  diagonal term is −q/Δ, so it alone forces exponent 2.
- The near–far cross term supplies the other ~43 % and is not derived. Empirically L = C − a/Δ, a = 0.1736.
- Retrospective on N162/N163/N165. Predictions for N168 are registered (PREREG N170). No physics row is closed.

## F98 — N168 (J1 − wall, gap 0.02 → 0.0175): certified; wall exponent 2.051 ("drifting toward 2", graded)
- Series of span-effective exponents 2.124 / 2.095 / 2.081 / 2.051. The modal "steady" predictions failed; the point
  predictions held within their ranges.
- N170's four registered predictions for this endpoint were met (q = 0.0903, ratio to q/Δ² 1.76, level off by 8e−4).
  The level test does not separate the constant-a law from a plain k = 2 reference. e49 passed (as did N161's).

## F98 — N164 polishing: still marginal and indeterminate (pg 2.8e−6); span quasi-static over 800 more rows (+6.4e−6)

## F98 — N169 (J1 wall, floor 0.015): stopped at the 2 h cap; level ≤ −5.35, predictions unscored

## F98 addendum (N166): J2 at gap 0.015 from low excess opens, barely
H166 "opening": J0 span +2.9e-5 over rows 200-800 and +1.01e-5 over the last 200 (threshold 1e-5, a margin of 1e-7). H166b indeterminate (pg 1.9e-5). No barrier seen at S ~ 1.9e-3; descriptive, not certified, no significance claim.

## F98 addendum (N167): J2 at gap 0.0149 opens and is released
H167 "opening" (+1.19e-4 over rows 200-800); H167b "released" (uncertified, pg 7.6e-5; the dev_corr-over-last-100 condition not checkable from logs). Modal class predictions (indeterminate) missed. Opening was expected either way, so only weak information. Descriptive.

## F98 addendum (N171): J0 face at gap 0.007, uncertified
H171 unscored (pg 2.6e-5; polishing cut at the wall cap). Descriptively k4 = 2.00276 (predicted 2.00274 +- 0.0002), lambda 205.9505, level -5.6196: the exponent follows the drift above 2 rather than sitting at 2. Not certified.

## F98 addendum (momentum search): no real momentum exchange found in the smallest step-rule changes
Research-only variants, not Universe24. Changing which quartet words are held cannot scatter while N and P are conserved (derived; 0 violations in 3360 word pairs). Replacing the edge map by O∘Tr∘S: no covariant disjoint swap family; no real-exchange S with S − identity depending on ≤7 bits. Size 8 cut by the cap, so not a nonexistence proof. See qca/PREREG_momentum.md.

## F98 addendum (retained-cycle clocks): no material cycle found
Installed law on Z^3. Fewer than 3 carriers are never held. 3 carriers: no cycle with a hold (exhaustive). 4-6 carriers: none in a bounded search. A single-plane argument for general nonexistence fails. The "proper clocks" row of PHYSICS.md stays Unestablished. See qca/PREREG_clocks.md.

## F98 addendum (free u field): "at least one of {g, g h^2}" moves by free transport in every state
Installed law. Proof, Engine test and independent review (qca/PREREG_clocks.md). Consequences: (a) no finite set of carriers on an empty Z^3 both stays bounded and ever holds, so no vacuum material cycle or bound interacting body, for any N; (b) 8 exact degree-2 counts N_v, not physical momentum; (c) U(x) <= Q(x) <= 2U(x), with U from free transport; the occupied-node set is that of free transport (proves F4 in general). PHYSICS.md rows stay Unestablished (narrowed for clocks and massive bodies). Not shown: infinite backgrounds, tori, other notions of clock or body.

## F97 — N56/N43/N51: the + ceiling and the U1-only plateau are not gap-floor effects
- N56 (j = 1): with the falling-c route closed, the + run drives c onto the exact bound 1/3 (to 2e−8) and stops at
  dev 0.073, against +1/6 needed for axial nulling. F94 replicates on a second cluster.
- N43 (partial, interrupted): starting from dev −0.176, the + direction climbs back only to +0.017 and stalls.
- N51: the U1-only cone plateau is 0.0677 / 0.0613 / 0.0573 at gap floors 0.25 / 0.15 / 0.10 (ℓ₈). That is linear in
  the gap and extrapolates to about 0.05 at gap 0.
