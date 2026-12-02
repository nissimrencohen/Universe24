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
