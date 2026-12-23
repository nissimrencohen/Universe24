# Next cloud items (2026-12-22)

score = P(meaningful) × value ÷ (CPU-h/10 + tokens/100k). Value: 5 = new testable prediction, 1 = reproduces known theory.
The CPU-h and token figures are estimates from this session's earlier runs, not measurements.

| # | item | CPU-h | tokens | P | value | score |
|---|---|---|---|---|---|---|
| 1 | Analytic: derive the wall and face force exponent (≈ f^−2) from the KKT envelope relation, then register numeric predictions for runs not yet read | 0.1 | 50k | 0.35 | 4 | **2.7** |
| 2 | N169: J1 wall, 0.0175 → 0.015 (needs N168's endpoint) | 1 | 60k | 0.75 | 2 | 2.1 |
| 3 | J3 floor sweep, a family not used in any fit (hold-out test of the exponent) | 4 | 90k | 0.50 | 5 | 1.9 |
| 4 | J0 long step 0.008 → 0.006 (out-of-sample test of the drift law) | 4 | 70k | 0.45 | 4 | 1.6 |

**Pick: #1.** It needs no core, and all four are taken by resumed runs (N164p2, N166, N167b, N168).
**CPU queue:** e49 for N161 on the first free core (required check, about 0.1 CPU-h), then #2 after N168 is scored (cap: 2 h wall).

## Update (N170 done)
- #1: partly closed. Leading exponent 2 has a closed form (57 % of the force); the cross term does not. Stopped within budget.
- Next, when N168 is scored: score H170a-d, then e49 for N161 and N168, then J3 hold-out (#3), then N169, then J0 long step.
- The hold-out should use J3 only if it is unused: J3 appears in N143-N150 fits, so pick a fit-free family before registering.
- PHYSICS.md tie: only the Lorentz-invariance row, and only as a limitation on Universe24-Q (N170 addendum). D1 census is the PC's; not duplicated here.

**Update 2026-12-23:** N166, N167 scored; N169, N171 unscored (wall caps). The cloud queue is empty. No PHYSICS.md row was closed; a new plan is needed before further runs.

Momentum search (2026-12-23): not found within cap, juntas ≤7 bits, not a proof (qca/PREREG_momentum.md).

Update 2026-12-23 (later): N172 scored on a marginal point (H172a met; H172b, H172c failed, provisional); N173 polishing
could not certify. No remaining candidate touches an open docs/PHYSICS.md row; no further run started.

Update 2026-12-23 (clocks): 3 carriers exhaustive none; 4-6 bounded none; plane route to a general proof fails.
Momentum combined verdict: waiting for the PC's sizes 12-16 (not in the repository yet).

## Row-closing items only (2026-12-23). score = P(meaningful) × value ÷ (CPU-h/10 + tokens/100k); estimates
| item | PHYSICS.md row | CPU-h | tokens | P | value | score | state |
|---|---|---|---|---|---|---|---|
| Free u-field theorem: proof + Engine falsification + review | massive bodies; proper clocks; momentum | 0.05 | 40k | 0.85 | 5 | 10.5 | **picked**; test passed, review running |
| Joint momentum verdict with the PC's sizes 12-16 | momentum | 0 | 5k | 0.5 | 2 | 20 | blocked: commit 8388627 not on the remote (checked once) |
| Cycles localized on a filled background that also move | proper clocks | 0.2 | 40k | 0.25 | 4 | 2.3 | next |
| Bell/Born: local deterministic reversible law cannot violate CHSH | quantum | 0 | 10k | 0.9 | 1 | 8.6 | textbook result; not run, listed only |
| N = 5 three singles search | clocks | 0.1 | 15k | - | - | - | dropped: decided by the theorem if it survives review |

Result: the u-field theorem survived review (sound with limits). No run started after it: the moving w-point item is
one-body motion in a free background (P of changing a row estimated 0.1), and the momentum verdict waits for the PC.
