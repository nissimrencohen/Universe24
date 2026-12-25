# Proposed changes to docs/PHYSICS.md (not applied). Cloud session, 2026-12-25
**Scope of every theorem here: the installed law on prepared Boolean states (model.sector_map).** Not arbitrary Engine
(a,b,r) states. No row becomes "established"; each change narrows what remains open. PC files are on
research/local-census, cloud files on research/audit. "b" = a central pair {g, h^2 g} occupied; "d" = both occupied.

## Base theorems to add as a section (support and carried bit)
> The set of occupied pairs moves by unconditional transport in every state, so a site is occupied exactly when it would
> be without the capacity rule, and no difference visible in pair occupancy is ever delayed. The second bit of a full
> pair is carried by these pairs and exchanged between the two pairs of a quartet according to pair occupancy alone, so
> no set of carriers is held together by two-way interaction, in empty or filled space.

Evidence: THEOREM_LOCAL_blocking.md (203b357, 8643d14; one reviewer: holds, consequences narrowed);
THEOREM_LOCAL_dlinear.md (8e928b1, 00f4f7c; one reviewer: holds, narrower wording); ufield_check.py (4ce9d5a).

## Table rows
| Row | Proposed text | Evidence and verdict | What would still close it |
| --- | --- | --- | --- |
| Maxwell light, Lorentz invariance and physical momentum | Unestablished; the natural coarse momentum proxy fails at a capacity collision. In product equilibrium there is no propagating long-wavelength mode beyond free pair transport along fixed diagonals: the remaining full-pair field diffuses, D = (1-q)/(12 q) per update (q pair density) | NOTE_rows.md (2142d71), one reviewer: could not break, supplied the all-depth proof (not re-derived line by line by us). Momentum: blocking consequence 1. PC Monte Carlo of the same quantity pending | An isotropic propagating mode in a stated non-equilibrium or non-product state, plus a conserved momentum that interactions exchange |
| Evolving common geometric length/metric | Unestablished; local holding is not a measured geometric edge length, and pair-occupancy signals are never delayed by other carriers | blocking consequence 3 (reviewed) | A metric read from full-pair signals on which independent probes agree (D4 delay map failed this) |
| Massive bodies and ordinary/dark species | Unestablished; occupation and optical silence are not species identifiers, and no set of carriers is bound by two-way interaction, in empty or filled space. Six exact full-pair counts exist, but they are related by symmetry and source nothing | dlinear (reviewed); 6 counts: found by a reviewer, checked in dclass_check.py | A change of law, or a definition of body that does not require two-way binding, with inertia |
| Operational material proper clocks | Unestablished; retained cycles have no proper-time calibration, and no set of carriers has a period produced by two-way interaction | dlinear (reviewed); PREREG_clocks.md (independent reviewer: sound with limits) | A cycle whose period depends on motion or load as a clock must, with a calibration |
| Big Bang, cosmological expansion or bounces | Unestablished; the burst and halo are explicit initial data. On the infinite lattice the pair-occupancy second moment of any finite state is N t^2/3 + linear + constant at every sixth update: one smallest size, no late acceleration or recollapse; the occupation moment lies between one and two times it | NOTE_rows.md B (2142d71); expansion_check.py, 6 densities exact. **Not reviewed** | A dynamical scale factor (not the spread of a finite cloud) |
| Quantum detection, Born rule or Bell mechanism | Unestablished; no third-click interpretation. The update is local and deterministic, so CHSH <= 2 whenever settings are independent of the rest of the start state | NOTE_rows.md A; textbook, applied. **Not reviewed** | A stated, testable violation of setting independence, or another law |
| Global computational load balancing | No guarantee, and bounded: at every node and time the load is between 1/2 and 2 times that of unconditional transport from the same start | load_bound.py (1,350 states, both ends reached); follows from U <= Q <= 2U. **Not reviewed** | Balancing needs a rule that changes pair transport |

## Existing section "No bound interacting set in empty space"
Replace "It says nothing about periodic finite lattices ... or about infinite occupied backgrounds" by the two-way
statement above, which covers filled backgrounds; keep the sentence on periodic recurrence.

## Conservation (for the continuity row or a new row)
> In every Boolean state the number of occupied pairs of each velocity class is conserved, and so is the number of full
> pairs in each of six classes, up to the free relabelling in time. None of these is exchanged, so none is momentum.

Evidence: blocking consequence 1 (reviewed); dclass_check.py (720 states, 0 violations; 6 classes not separately reviewed
beyond the finding reviewer). The six counts give no further falsifiable prediction for an open row: they follow from the
proof, and full pairs act on nothing.

## Before applying
Review B, L and the six counts (not reviewed or only partly), and wait for the PC's tracer run.
