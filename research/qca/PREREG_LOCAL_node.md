# Prereg: does any whole-node collision rule give bound interacting sets? (2026-12-24)

**Why.** Every one-end map fails (PREREG_LOCAL_family). The cloud's scorecard covers edge gates; this is not them.
**Family.** F_S = free step after S, S any bijective, 2O-covariant permutation of the occupation word of all 48
channels of one node that conserves N and P (P = sum of the three-step displacement). Contains the one-end family.
A lone slot's action is part of free motion (6 cases). Not Universe24.
**BOUND.** Returns up to translation, a word of >= 2 slots was changed in the period, and irreducible (no slot can be
removed leaving a smaller BOUND set plus a spectator).
**Method.** On-demand branching as in PREREG_LOCAL_family amendment (exact over the family for each start).
**Domain.** N=2: all one-node pairs (complete for two-body interaction, one per orbit). N=3: all one-node triples per
orbit, then pair + third slot at |x_i| <= 1 if the sample says it fits in 1 h.
**Controls.** Momentum dropped: must find BOUND sets. S = identity on multi-slot words: none. Any hit is replayed on
the array stepper.
**Prediction:** P(pass, N<=3) = 0.55. **Cap:** 1 h total; 20,000 branches per start, else reported unfinished.
A pass is a candidate rule for bound states, not a PHYSICS.md row, and needs a reviewer before any claim.

## Amendment (after the first run; post hoc, stricter)
First run: controls pass; N=2 8 hits (5 starts unfinished), N=3 one node 360 hits; N=3 wide skipped (est. over cap).
Two weaknesses of the BOUND test: (1) a multi-slot word mapped exactly as its slots move alone counted as
interaction; (2) slots that all have the same velocity stay together without any binding. Now **interaction** means
S(w) differs from the union of the lone-slot images, and a hit is **BINDING** only if at some moment of the period
the slots do not all have the same three-step displacement (so free motion would separate them forever).
Only BINDING hits count. Each is replayed by separate code (node_verify.py) with S completed to a full table.

## Result (before review)
Controls pass. N=2 (24 starts, one per orbit): **5 BINDING bound pairs** (periods 1, 1, 4, 4, 8); 5 starts
unfinished (branch cap). N=3 one node: 359 starts end "undecided" at 300 steps, which is not a bound set, and the
search stops there, so N=3 is **open**. N=3 wide skipped (estimate over cap).
Replay (`node_verify.py`, separate code, S completed on all 1- and 2-slot words, identity above): all 5 bijective,
covariant, N and P conserved; on a 31^3 lattice for 240 steps the pair stays within gap 2, and with only the
lone-slot action the same start separates. So bound pairs exist in this family. The family is large (S on pairs is
nearly free inside each momentum class), so existence is weak evidence by itself. Not Universe24; no PHYSICS.md row.
Not checked: motion of the pair, stability when something hits it, a simple local form of S.

## Review (one reviewer, subagent) and my check
Holds only in narrower words: the 5 rules are valid and the pairs are bound, but binding by construction is easy
(period-1 hits just glue two slots; the reviewer built one by hand), and the conserved P does **not** set the pair's
motion. Checked by me: per update the hits move e.g. (0,0,1) where P predicts (0,0,1/3). So P here is a conserved
velocity label, not momentum, and existence of these pairs is not evidence of physics. Hit 5 is not separated by the
"identity on pairs" control. The same caveat on "momentum" applies to the degree-5 variant results.

# Prereg 2: bound pairs when momentum does set the motion (2026-12-24, after the review)
Same family, plus: S conserves the **sum of the hop vectors at each of the three phases**. Then the centre of mass of
any set moves exactly as under free motion, at every update.
**Domain.** N=2, one start per orbit (complete for two-body), branch cap 20,000. N=3 one node if N=2 has a hit.
**PASS:** a BINDING pair (PREREG_LOCAL_node amendment), verified by the array replay including the centre of mass.
**FAIL:** none, with no start unfinished. Unfinished starts make it open. **Prediction** P(pass) = 0.35.
**Cap:** 15 min.

Prereg 2, N=3 addition (after the first run): leaves that reach 300 updates without returning and with span > 40
sites are labelled "spread" and the search goes on. This is not an exact proof of separation.

## Result of prereg 2 (not reviewed)
N=2: 24 starts, 498 branches, 0 unfinished, **no binding pair: FAIL**. Exact over the family.
So in node rules, two slots can be bound only if the rule also moves the pair differently from free motion.
N=3 one node: 363 starts, 79,578 branches, none bound ("spread" label used, not exact).
Controls: momentum dropped finds a BOUND set (1 of 6 starts), identity none. Prediction P(pass) = 0.35.
N=3 wide is added next (same rules, estimate gate 30 min).
N=3 wide: 31,056 starts, 1,051,696 branches, 0 bound, 0 unfinished.

N=4 one node is added (same rules, one start per orbit, estimate gate 30 min, hard cap 1 h). Prediction P(pass) = 0.15.

N=4 one node, amendment before running: the sample (33 starts: 0 bound, 0 unfinished) estimates 10,455 s, over the
30 min gate, so it was not run. New cap: 2x estimate = 21,000 s. No result exists yet beyond the sample.

N=4 one node, result: 4,064 starts, 7,955,174 branches, 0 bound, **16 starts unfinished** (branch limit of 20,000 per
start reached). So N=4 is **undecided**, not FAIL.
Amendment before the next run: finish only these 16 starts, same rules, branch limit 10^7 per start, wall cap 7,200 s.
Same bar: any BOUND or "undecided" leaf is reported; 0 hits and 0 unfinished = FAIL. Starts not finished at the cap are
reported as unfinished.

N=4 finishing run: all 16 open starts finished (760,592 branches, at most 47,666 per start), 0 hits.
**N=4 one node: FAIL** (0 bound, 0 unfinished). "spread" leaves are not an exact proof of separation. Not reviewed.
