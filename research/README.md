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
| `STATE.md` | Environment, reproduction table, current status, next step |
| `FINDINGS.md` | Numbered findings with tags and evidence |
| `CLAIMS_LEDGER.md` | Every substantive README/docs claim → status → evidence |
| `GAPS.md` | Each PHYSICS.md criterion → why it fails → what would move it |
| `MENTAL_MODEL.md` | One-page plain-language model of the update rule and architecture |
| `IDEAS.md` | Phase 3 (not started) |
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

## Headline of the audit (details in FINDINGS.md)

Everything the README claims about mechanics and the headline numbers reproduces exactly.
Three things change how the numbers should be read:

1. The support series 25/137/32 is identical under unconditional free transport, at every update and every lattice size.
2. The "reconcentration" at update 12 is an effect of the periodic 7-lattice.
3. On fresh samples the capacity gate shows no statistically detectable dispersal advantage or disadvantage, and it does not relax localized preparations toward uniform over 3,000 updates.
