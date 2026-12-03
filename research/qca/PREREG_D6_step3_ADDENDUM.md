# Pre-registration ADDENDUM to D6 step 3 (base registration: commit 951777c)

The owner supplied this addendum after 951777c; the first copy of the instructions was truncated. Part A is committed before anything it covers is run, and so will Part B be.
**Nothing registered in 951777c is altered.** That covers configurations, parameters, regions, H-collective-abs, H-collective-cal, the survival verdict and H-conserved.
At commit time the 951777c queue (E10 B6 → A3 → robust → A4 → E11) is running and is not interrupted. Everything here is appended after it.

## Part A (committed now)

### A1. Feasibility of Control 2 (owner item 1), stated before any run

"The same law with number conservation broken" cannot be simulated exactly on the registered lattices:
* Any number-breaking on-site term creates particle pairs from empty cells, so the dilute initial state does not stay dilute.
* The reachable space is the whole even-parity Fock space: 2¹⁶¹ amplitudes for L=3 (162 modes) and 2⁴⁷ for L=2 (48 modes). Exact statevectors here stop near 2²⁸.

Control 2's concrete form is therefore fixed in Part B, after the owner chooses among feasible alternatives. Part B is committed before Control 2 runs. Until then Control 2 is **not run**, and H-slowdown has no verdict.

### A2. H-slowdown metrics (owner item 2), defined for any Control 2

Each law is scored against **its own calibrated ideal**:
* For the conserving law, the ideal is the sector-Haar isometry from 951777c.
* For a non-conserving control, it is the Haar isometry in its full space (computed numerically where it fits, otherwise from Page's formula).

**Collective-recovery time t90_rec.** The first recorded t at which both of these hold for the ball regions grown from the encoded cell:
* every region with |A| ≥ ⌊N_cells/2⌋+1 has I_t(A) ≥ 0.9·I_ideal(A), **and**
* every region with |A| ≤ ⌊N_cells/3⌋ has I_t(A) ≤ I_ideal(A) + 0.1·I_max.

The first condition says the whole recovers the information. The second says small regions have lost it.

**OTOC time t90_otoc.** The first recorded t at which C(t) ≥ 0.9·C_ideal.
* C(t) = 1 − Re⟨ψ|V W(t) V W(t)|ψ⟩. V and W are the involutions 1 − 2n on one port of the encoded cell and of the far cell (1,1,1), port +x for both.
* ψ is a Haar-random state in the law's own space (seed 7). For the conserving law that space is the fixed-N sector, so ψ is an infinite-temperature state within the sector.
* C_ideal is the Haar-unitary average (1 − v²)(1 − w²), where v = tr V / D and w = tr W / D. In the N-particle sector v = w = 1 − 2N/M exactly.
* A non-conserving control uses its own analogous local involutions. These are fixed in Part B.

**"Slower" (decision rule).** H-slowdown holds for a configuration iff, comparing the conserving law with Control 2 on the same lattice:
* t90_rec(conserving) > t90_rec(control 2), **and**
* t90_otoc(conserving) > t90_otoc(control 2).

If a law never reaches 90% by its horizon, its t90 is recorded as > T. Two such values count as "not distinguishable", not as "slower".

**New measurement E12 (OTOC of the conserving law).** Configurations A3, A4 and B6 with the main parameters.
* Recorded times: the E10 series times plus every t ≤ 8 for L=2.
* Ball-region I(R:A) for t90_rec comes from the E10 series already registered.
* E12 is appended to the queue after the 951777c runs.

### A3. Exploratory, post hoc, never counted toward any verdict (owner item 3)

The step-2 outputs (E08: A–E) are re-analysed with the step-3 mutual-information metric:
* H-collective-abs, H-collective-cal and t90_rec, applied to the step-2 I(R:A) data;
* the ideal I_ideal(A) = S(R) + S(A) − S(AR), taken from Page averages for a Haar-random isometry from R into the d^N space.

Step 2 recorded region data only at t=T, and the single-cell data over time. So t90_rec can be evaluated only partly, and the report says which part.
Every output of this analysis is labelled **POST-HOC / EXPLORATORY**.

### A4. Engineering rule (owner item 4)

* Before every run of this addendum, the runner prints an estimate of peak memory (state vectors, index caches, entropy blocks).
* It refuses to start any run estimated above **13 GB** and records it as NOT RUN.
* Any OOM kill, external kill or container restart during a run is logged as **INCONCLUSIVE (hardware)**, never as FAIL. The resumable runner then continues from the last checkpoint.
* This also applies retroactively to how the step-2 OOM events are described.

## Part B (committed before Control 2 or the slab check runs)

The owner chose the **matched qubit pair** as Control 2 and added a secondary same-law check on the 2×2×1 slab. Nothing in 951777c or Part A is altered.

### B1. Control 2 = matched qubit pair (PRIMARY for H-slowdown). Code `qca/qubitpair.py`, run `experiments/e13_qubit_pair.py`

* **Lattice and modes.** The periodic 3³ lattice (27 cells), with one Boolean mode (qubit) per cell.
* **Update.** 9 edge layers (axis i ∈ {x,y,z}, offset o ∈ {0,1,2}: all edges (x, x+e_i) with x_i = o, which are disjoint), then an on-site kick.
  * **Edge gate:** G = exp(i[J(|01⟩⟨10| + |10⟩⟨01|) + V|11⟩⟨11|]). It conserves number and is symmetric under swapping its two qubits.
  * **Kick:** exp(ihZ) for the **conserving** member, exp(ihX) for the **broken** member. This is the only difference between them.
* **Parameters.** `default_rng(20261215).uniform(0, π, 3)` gives (J, V, h) = (1.075248, 0.327568, 2.130362). Both members use the same values.
* **Limitations (stated now):**
  * Within one update the depth-9 circuit can carry information across the lattice. Its time unit is therefore not the port law's.
  * The fixed layer order is not exactly cube-covariant.
  * The pair is not the 6-port law. It isolates conservation as the only difference.
* **Precision.** complex64 for every run of both members, for memory. Validated against an independent tensordot implementation and checked for unitarity to ≤ 1e−15 in complex128 on the 2³ lattice.
* **Fillings.**
  * dilute: N = 3, the A3 particle count and 1/9 per cell;
  * half: N = 13.
* **Initial state.** A reference R of dimension 2 encodes the particle's position: branch 0 has it at cell 0, branch 1 at cell 1 = (0,0,1). N−1 spectators sit at fixed cells drawn with `default_rng(20261216)` from cells ∉ {0,1}:
  * dilute: cells 14, 15;
  * half: cells 2, 4, 6, 9, 10, 13, 18, 20, 21, 23, 25, 26.
* **Measurements.**
  * **Recovery:** I(R:A) on ball regions from cell 0 (graph distance, ties by index), sizes 1, 3, 6, 9, 14, 18, 21, at t ∈ {0, 1, 2, 3, 4, 6, 8, 12}. The number distribution is recorded at the same times.
  * **OTOC:** t ∈ {1, 2, 3, 4, 6, 8}, with V = Z on cell 0 and W = Z on the far cell (1,1,1). ψ is Haar-random (seed 7) in the member's own space: the fixed-N subspace for the conserving member, the full 2²⁷ space for the broken one.
* **Ideals (seed 900).**
  * Recovery: conserving member, a Haar isometry of R into the fixed-N subspace; broken member, a Haar isometry into the full space. Both are evaluated on the same regions.
  * OTOC: C_ideal = (1 − (1 − 2N/27)²)² for the conserving member, and 1 for the broken one.
* **Metrics.** t90_rec and t90_otoc exactly as in Part A2, with N_cells = 27: big regions ≥ 14 cells, small regions ≤ 9.
* **H-slowdown (PRIMARY).**
  * For each filling: H-slowdown holds iff t90_rec(conserving) > t90_rec(broken) **and** t90_otoc(conserving) > t90_otoc(broken), with the Part A2 rule for values > T.
  * **Primary verdict:** H-slowdown holds at **both** the dilute and the half filling. Each filling is also reported separately.
  * Context only, not part of the verdict: the registered port law's t90_rec (E10 ball series against its sector-Haar ideal) and t90_otoc (E12).

### B2. SECONDARY, not counted toward any verdict: the same 6-port law on the 2×2×1 slab. Code `qca/slabfock.py`, run `experiments/e14_slab_pair.py`

* **Model.** The exact S·E·C of `qca/fermions.py`, in the full Fock space of 24 modes. It is verified against the fixed-N sector code: dynamics to 4e−17 and I(R:A) to 1e−10.
* **Parameters.** The main step-3 draw (seed 20261210).
* **Broken member.** Adds Δ Σ_e (c†₊ₑc†₋ₑ + h.c.) to H_cell, with Δ = 0.319837 from `default_rng(20261217)`. It changes the particle number by 2 and keeps fermion parity, verified on a test state.
* **Limitations (stated now):**
  * only 4 cells;
  * z-ports shift onto themselves (L_z = 1), and the doubled edges of the 2-lattice apply;
  * the symmetry is reduced to that of a square, and the pair term's fixed +e/−e orientation breaks it further;
  * fermion parity is still conserved by the broken member.
* **Fillings.** N = 3 and N = 12 (half).
* **Initial state.** R of dimension 6 is maximally entangled with the port of a particle in cell 0. Spectators sit in modes of cells 1–3 drawn with `default_rng(20261218)`:
  * N=3: modes 19, 20;
  * N=12: modes 7, 8, 9, 10, 11, 12, 14, 16, 17, 20, 22.
* **Measurements.**
  * **Recovery:** I(R:A) on ball regions {cell 0} and {cells 0, 1, 2} at t ∈ {0, …, 8, 10, 12}. 2-cell regions are skipped because they cost about 5 min each and the t90 rule for N_cells = 4 (big ≥ 3, small ≤ 1) does not use them.
  * **OTOC:** t ∈ {1, …, 8}, with V = 1 − 2n on (cell 0, +x) and W = 1 − 2n on (cell 3, +x). ψ is Haar-random in the fixed-N sector (conserving) or the parity sector (broken).
* **Ideals.**
  * Recovery: a Haar isometry in the same subspaces.
  * OTOC: C_ideal = (1 − v²)², where v is the exact mean of V over that subspace.
* **Metrics.** The same t90 rule and the same "slower" rule. The result is reported as **SECONDARY / sanity check**.

### B3. Queue and engineering

* **Queue.** `experiments/run_d6_step3_addendum.sh` waits until the 951777c runner has finished. It then runs, strictly one at a time:
  * E12 A3, B6, A4;
  * E13 dil_cons, dil_brok, half_cons, half_brok;
  * E14 3_cons, 3_brok, 12_cons, 12_brok;
  * the analysis (`experiments/e13_analyze.py`).
* **Memory.** `experiments/_memguard.py` estimates peak memory before each job (E12 ≤ 5.8 GB, E13 11.0 GB, E14 10.5 GB) and refuses anything above 13 GB.
* **Kills.** Any kill (exit 137/143/139) is logged INCONCLUSIVE (hardware) and resumed once from its checkpoint.
* **Post-hoc analysis.** The step-2 re-analysis of Part A3 is in the same analysis script, labelled POST-HOC / EXPLORATORY.

### B4. Engineering deviation (recorded 2026-12-03, before any E13 output exists)

* **What happened.** The first eight E13 attempts were killed by the out-of-memory killer: all four ids, twice each. Each was killed at about 14 GB resident, during the t=0 entropy of the 14-cell ball region, before any measurement had been written. Under rule A4 they are logged INCONCLUSIVE (hardware).
* **Root cause.** The fault was ours, not the machine's. The B3 memory estimate (11.0 GB) left out the 2¹⁴×2¹⁴ reduced-density-matrix copies made by the generic `reduced()`/`entropy()` path: Hermitisation, normalisation and the eigensolver's internal copy.
* **Fix (implementation only).**
  * `e13_qubit_pair.S_side` now forms the Gram matrix once and promotes it to complex128. It normalises in place and calls `eigvalsh` without an explicit Hermitisation copy.
  * Checked against the original routine on a 19-qubit + R random state: |ΔS| ≤ 1.3e−6 bits. The difference is the original's complex64 eigensolve; the new path is the more accurate one.
  * Measured peak at full size: 8.5 GB. The guard estimate is revised to 12.5 GB, which is conservative.
* **Unchanged.** Measurements, regions, times, parameters, ideals, metrics and decision rules are all unchanged. E12 and E14 were unaffected and are not rerun.
* **Second engineering change (2026-12-03, before any E13 half_brok output exists).**
  * Container restarts at about 13:07 and 13:40 UTC killed E13 half_brok twice in its 2-hour trajectory stage. Both are logged INCONCLUSIVE (hardware).
  * The trajectory now checkpoints after every recorded time: the state vector goes to disk with an atomic rename, and the partial records go to JSON.
  * A run killed at t=2 and resumed was checked against an uninterrupted run on the 2³ lattice. Its records were identical (bit-for-bit JSON).
  * No measurement or rule changed. The three finished E13 runs are not rerun.

### Relabel note (2026-12-03, owner request, after all step-3 results)

The eight E13 out-of-memory kills (B4 deviation above) are relabelled **implementation error**, not hardware.
They were caused by our own memory estimate, not by the machine. The A4 rule ("INCONCLUSIVE (hardware), never FAIL")
was meant for external events, and these kills were not external.
No verdict is affected: every killed E13 attempt was rerun in full after the 27abea5 fix, and no result comes from a killed attempt.
The three container restarts remain INCONCLUSIVE (hardware). `runs/hardware_events.log` was updated accordingly.
That log is local and gitignored, as are all run outputs.
