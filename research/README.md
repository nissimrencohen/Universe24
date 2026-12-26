# Universe24 research fork: independent audit

This branch (`research/audit` in `nissimrencohen/Universe24`, a fork of
`Closer24/Universe24`) is an independent audit of Universe24. Its goal is to
prepare evidence-backed, testable research directions. It does **not** modify
the engine: everything here lives in `research/` and imports the installed
`universe24` package.

* Audited upstream code: `0426970` (upstream `main` = fork `main`, verified 2026-12-02).
* Research code commit used for every cited number: `41f8075` (engine files byte-identical to `0426970`).
* Statement tags: **VERIFIED** (we ran it), **DOCUMENTED** (the repo says so, not yet checked by us),
  **INFERRED** (our reasoning), **SPECULATIVE** (an idea).

## Reproduce everything (≈3 minutes on one core)

```bash
uv venv --python 3.11 .venv && . .venv/bin/activate && uv pip install .
bash research/experiments/run_all.sh        # writes research/runs/ (gitignored)
```

## Layout

| Path | Content |
| --- | --- |
| `LEDGER.md` | One row per experiment, both sessions: what was tested, verdict, what is next |
| `STATE.md` | Environment, reproduction table, current status, next step |
| `FINDINGS.md` | Numbered findings with tags and evidence |
| `CLAIMS_LEDGER.md` | Every substantive README/docs claim → status → evidence |
| `GAPS.md` | Each PHYSICS.md criterion → why it fails → what would move it |
| `MENTAL_MODEL.md` | One-page plain-language model of the update rule and architecture |
| `IDEAS.md` | Phase 3 ideas |
| `qca/` | Universe24-Q (separate quantum research law), D6 pre-registrations |
| `harness/u24h.py` | Matched-control measurement harness (`compare(bits, L, steps)`) |
| `experiments/e0*.py` | One script per experiment, fixed seeds |
| `runs/` | Generated outputs (gitignored), one folder per experiment id |

## Harness in one line

```python
from harness.u24h import compare          # with research/ on sys.path
r = compare(bits, L=7, steps=24)          # capacity law vs unconditional free transport
r['Q_conserved'], r['S2_difference'], r['support_difference'], r['engine_seconds_per_update_L']
```

`compare` first checks its fast vectorized stepper against the real `Engine`
(6 updates by default) and refuses to run if they disagree. The stepper is an
independent re-implementation of the documented Boolean-sector map. It is used
only for measurement over long horizons and never feeds the Engine.

## D6: Universe24-Q, a separate quantum research law (owner's idea, interpretation B)

`research/qca/` holds a **separate** law, never pooled with the repo's
`capacity-scatter48`. In it every cell is a quantum system in superposition of
all its states.

* Step 1 (single particle, 48 channels, `qca/u24q.py`, E06):
  * a covariant, unitary, local quantum walk exists (F21);
  * its front is far less anisotropic than the classical one (F22, preliminary).
* Step 2 (many-body, d = 2–8 per cell, 8–27 cells, exact statevector, `qca/manybody.py`, E07/E08):
  * Pre-registered in `qca/PREREG_D6_step2.md` before any measurement.
  * Results are F23–F27.
  * **The pre-registered primary hypothesis fails in all five configurations.**
  * By the pre-registered OTOC and region criteria, the law scrambles for d ≥ 6 on 8 cells and for d = 2 on 27 cells. Information about a local initial condition leaves every single cell. It is held only collectively by any region larger than half the system.
  * That is the Holevo-consistent form of "information about the part is everywhere"; no single cell contains the whole.

* Step 3 (conserved charge: spinless fermions on the 6 face ports per cell, plus a matched qubit-pair control; E09–E14):
  * Pre-registered in `qca/PREREG_D6_step3.md` (951777c), with the addendum `qca/PREREG_D6_step3_ADDENDUM.md`, before any measurement.
  * Results are F28–F35.
  * **Step 2's collective encoding does not survive number conservation in the 6-port law** (H-collective-cal fails in all three configurations).
  * Information about a local initial state moves outward and large regions recover it. But regions well below half the system keep far more than a scrambler would, and at t=24 the law is still approaching the ideal.
  * **H-conserved fails:** the particle number is exact, but the two-particle spreading exponent falls between the registered classes.
  * **H-slowdown fails:** in a matched qubit pair that differs only in conservation, conservation slows scrambling at dilute filling but not at half filling.

* Step 4 (owner-redefined; `qca/dispersion.py`, E15/E16):
  * Pre-registered in `qca/PREREG_D6_step4.md` (c9ec343).
  * Results are F36–F41; the evidence summary for a proposal is in `PROPOSAL_EVIDENCE.md`.
  * **4A (primary).** The single-particle spectrum has massless Weyl (±1) and spin-1 (±2) cones, exactly isotropic at leading order. But the pre-registered isotropy hypothesis **fails**: spin-3/2-type cones stay anisotropic unless 4 parameters are tuned, and the species have no common speed.
  * **4B.** Pairwise mutual information reads out the lattice adjacency in the 27-qubit law at every time, and more sharply after scrambling. This reflects the law's locality, not emergent geometry.

* Round 5 (universal emergent light cone; `qca/SUMRULE_PROOF.md`, E17):
  * Pre-registered in `qca/PREREG_D6_step5.md` (a13d32a), with notes and stricter-only addenda. Fresh-context reviews are
    in `qca/REVIEWS_D6_step5.md`. Results are F42–F46.
  * **Proved:** in every irrep block, first-order couplings sum to zero. So all 14 massless species can never share one
    speed, and A1, A2 and E are always quadratic.
  * **Found:** coins in which 32 of 48 states share one isotropic first-order cone. The set has codimension 12.
  * **But:** the shared cone holds only for |k| ≲ 1e−3 (κ₁% ≈ 9e−4), and real-space packets fail the pre-registered test.
  * **Round 5 is NULL for significance.**

```bash
bash research/experiments/run_d6_step2.sh   # sequential, resumable; ~12 GB peak on a 15 GB machine, ~10 h
python research/experiments/e08_analyze.py  # applies the pre-registered criteria
bash research/experiments/run_d6_step3.sh            # step 3 (E09–E12), then:
bash research/experiments/run_d6_step3_addendum.sh   # E13/E14 + analyses; 13 GB guard, ~12.5 GB peak
python research/experiments/e15_dispersion.py        # step 4A, ~3 h, <1 GB
bash research/experiments/run_d6_step4.sh            # step 4B heavy jobs; then e16_info_geometry.py L2, e16_analyze.py
python research/experiments/e17_sumrule_check.py     # round 5: exact inputs of the sum-rule proof (seconds)
for c in U1 U1p U2 U0; do python research/experiments/e17_universal_cone.py $c; done   # ~1 h per restart per config
python research/experiments/e17_universal_cone.py merge && python research/experiments/e17_universal_cone.py recertify
python research/experiments/e17_packets.py all       # H5-obs, L=256, ~1.1 GB, ~5-10 min per coin
```

## Headline of the audit (details in FINDINGS.md)

Everything the README claims about mechanics and the headline numbers reproduces exactly.
Three things change how the numbers should be read:

1. The support series 25/137/32 is identical under unconditional free transport, at every update and every lattice size.
2. The "reconcentration" at update 12 is an effect of the periodic 7-lattice.
3. On fresh samples the capacity gate shows no statistically detectable dispersal advantage or disadvantage, and it does not relax localized preparations toward uniform over 3,000 updates.
