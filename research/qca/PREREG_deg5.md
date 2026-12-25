# Deg-5: clocked and two-gate laws built from degree-3 edge gates (registered 2026-12-25 before any search; changed laws)
**Lemma (to be reviewed).** Every covariant block with an even-order stabilizer contains z, and free motion keeps the pair
{g, zg} together, so pair occupancies u, d, s are defined across partitions. Gates whose one-way form uses the same A
(A moved by a fixed position permutation, B permuted given A) are closed under composition, across any partitions and any
stage order: no two-way positional binding in such a law. **Only stages with no common A can do it.**
**Gate list.** The 288 degree-3 (both ways) edge gates of Deg-4, closed under Aut; types: s 138, d 40, u 40, all three 70.
25,280 ordered pairs have no common type (deg5_gates.py).
**Laws.** Each pair (S1, S2), with: schedule "alternate" (S1 even ticks, S2 odd, free motion each tick) or "both" (S1
then S2, then motion); partition of S2 the same as S1 or the reversed-edge one (end-preserving slots at the other node);
all 48 onsite turns. Not covered: other Sylow blocks, three or more stages, mixed block sizes.
**Starts (3 carriers, complete up to global covariance).** A full pair at the origin with a third carrier within radius 1
(322), and three one-node carriers, one fixed (1,081).
**Hit (deg5.cpp).** Free motion separates the carriers (spread > 8 within 96 ticks), the law keeps them bounded and
recurrent up to translation (spread <= 12, <= 600 ticks), and no proper subset, run alone, stays inside the whole orbit
modulo the pair label (8 periods). Moving = non-zero drift.
**Controls.** Same-type pairs (a sample of 2,000): hits must be 0. "Held but split" cases must occur (detector not blind).
**Stop.** Time 500 laws, cap the sweep at 2x the projection and 8 h at most; unfinished laws reported open.
**Predictions.** Some mixed pair holds two ways (hit) 0.6; a moving hit 0.35; a hit at the installed turn 0.4.

## Added after the sweep, before reading it as a result: positive control
The sweep reported no hit at all, so the detector must be shown able to report one. Control: random covariant reversible
number-conserving gates of **any degree** on the same block (lone carrier fixed), same binary, same starts (deg5_pos.py).
If it gives no hit either, the zero of Deg-5 is uninformative and will be reported as such.

## Result (2026-12-25), review pending
**Sweep complete:** 4,853,760 laws (25,280 mixed pairs x 2 schedules x 2 partitions x 48 turns): **no hit**. Bounded
orbits that free motion separates do occur (7.48M), all of them split into a part that evolves alone.
Same-type control (2,002 laws): 0 hits, as the lemma requires.
**Positive control:** random covariant reversible gates of any degree, same binary and starts: 1,904 hit lines in
100 s x 4, resting and moving. So the detector can report hits; the zero is not blindness. (Hit lines are one per law
and kind; the positive hits have not been re-verified by an independent simulator.)
**Predictions:** some mixed pair holds two ways 0.6, moving 0.35, at the installed turn 0.4: **all not met.**
**Scope:** 3 carriers only; two stages; the two named partitions. Not: 4+ carriers, other Sylow blocks, 3+ stages.
