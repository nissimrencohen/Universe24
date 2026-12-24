# Prereg: does the degree-5 variant have bound interacting sets in empty space? (2026-12-24)

Law: F_S of PREREG_LOCAL_mindegree (not Universe24): the one-end map S, then the free step. Infinite lattice.
**Object.** A finite set of N occupied slots. BOUND = its state returns to itself up to translation AND S changed
a word at least once in that period. Reversibility makes "bounded up to translation" the same as "returns".
ESCAPE (exact) = no two particles can ever again be in the same end of the same site under free motion.
Anything else after 600 updates = undecided.
**Domain.** N=2: all words of two bits in one end (complete: only those interact). N=3: all 3-bit words in one end,
and every colliding pair at the origin with a third slot at offset |x_i| <= R=4. N=4: all 4-bit words, and two
colliding pairs at offset |x_i| <= R=3. N>=5 and farther third bodies are not covered.
**PASS:** at least one BOUND set. Then check it on the array stepper and send it to a reviewer before any claim.
**FAIL:** none in the domain. That is not a proof outside it.
**Controls.** Particle stepper equals the array stepper on random lattices; a toy S (swap two one-bit words,
breaks P) must report BOUND for one particle; S = identity must report none.
**Prediction:** P(pass) = 0.3. **Cap:** time N=2 and a sample of N=3 first; hard cap 2x the estimate from it.
A pass closes no PHYSICS.md row: it is a different law.

# Prereg: shear transport at other box sizes (same law and method as PREREG_LOCAL_shear)
L in {48, 96}, p in {0.2, 0.5}, one seed, same modes m = 1, 2, 4; T <= 8000.
**HOLDS:** z in [1.7, 2.3] in all four runs. Otherwise the L=64 pass is size-dependent. Control S = identity at
L=48: z in [0.85, 1.15]. Time L=48 first; hard cap 2x the scaled estimate.

# Amendment to PREREG_LOCAL_minfix: 14 bits
The 3 open 14-bit sets (2 not run, 1 undecided), one process each, limit 3600 s each, no retry.
16 bits is not rerun: 900 s gave not even a feasible point, so there is no estimate of when it would end.

## Amendment (before any result beyond N=2)
First control run: toy BOUND 0/12. Cause: a bug (a lone particle was labelled escaped before it could return).
Fixed. The "same velocity pair" control was also mis-specified: a pair that can never meet is labelled escape,
which is correct, so it is dropped as a control. N=2 is rerun after the fix.
