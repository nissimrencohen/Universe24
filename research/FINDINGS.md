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
