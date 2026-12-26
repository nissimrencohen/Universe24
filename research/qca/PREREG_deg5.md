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

## Implementation error and corrected result (2026-12-26). Reviewed (one subagent): null holds, narrower scope
**Error (ours).** The "second partition" of deg5.cpp only relabelled the first, so the 4,853,760 laws above were 2,426,880
distinct laws run twice; deg5_check.py copied the same formula and could not see it. Fixed (end-preserving slots at the far
node), the check rewritten with its own placement and a test that the partitions differ (2,784 of 20,000 states), and the
second-partition half rerun: **2,426,880 laws, no hit**. The reviewer's independent rerun agrees; with the stages'
partitions swapped (not registered) also no hit. Positive control on the true second partition: 690 hit lines.
**Start count and coverage, corrected:** 334 + 1,012 starts. Not complete for 3 carriers: no full pair on two or three
nodes, no farther third carrier (reviewer's sample of radius-1 words x 1/7 of the laws: no hit, not registered).
**Allowed wording.** Two-stage laws from the 288 degree-3 edge gates (25,280 ordered pairs with no common one-way type;
both schedules; the two edge partitions; 48 turns): no strict two-way hit among three carriers started as a full pair plus
a third within radius 1, or all on one node (spread <= 12, period <= 600, free separation > 8 within 96 ticks). Pairs with
a common type are excluded by the lemma (positions only, not g/zg labels). Do not write "no clocked law binds".
Positive hits: the reviewer reproduced all 760 of the first control in an independent simulator (they include first-
partition copies). Not covered: 4+ carriers, other starts, 3+ stages, other Sylow or mixed block sizes, degree > 3.

## Deg-5b: four carriers, registered 2026-12-26 before the sweep
Same gates, pairs, schedules, partitions, turns and hit definition (deg5b.cpp = deg5.cpp with 4 carriers). **Starts:**
two full pairs within radius 1 (167), and a full pair plus two one-node singles of different pairs (1,012). Not complete
for 4 carriers. Seen before registering: a 60 s timing slice (91,882 laws, installed turn, no hit) and the positive
control (random any-degree gates: resting and moving hits). Same-type control, every 1,000th case: 0 expected.
**Cap** 30 min per shard on 4 cores (2x projection); unfinished laws reported open. **Predictions:** any hit 0.15.

**Deg-5b result (2026-12-26), not reviewed.** Sweep complete: 4,853,760 laws, **no hit** (270.6M bounded free-separating
cases, all split). Same-type control: 11,072 cases, 0 hits. Prediction (0.15) not met. The script's exit code 1 is only
`grep -c` counting zero hits. No claim beyond: none found in these four-carrier starts.

## Deg-5c: random sample of three-stage laws, registered 2026-12-26 before the run
deg5c.cpp: three gates drawn from the 288 with no type common to all three, stage 2 and 3 partitions random, schedule
"one stage per tick" (period 3) or "all three per tick", turn random (installed turn 1 in 3); Deg-5b starts. Controls seen
before registering: random any-degree gates give hits; same-type triples 0. **Stop:** 3,600 s on each of 4 cores; seeds
1 to 4. A null is a sample only (space about 10^9 laws), not a closure. **Predictions:** any hit 0.1.

**Deg-5c result (2026-12-26), not reviewed.** 22,937,076 sampled three-stage laws (cap reached): **no hit**. A sample,
not a closure. Prediction (0.1) not met.
**Extension, registered before running:** same binary, seeds 5 to 8, 7,000 s each; same hit rule. Prediction 0.03.

**Extension result (2026-12-26).** 41,994,422 more sampled laws (seeds 5 to 8): no hit. Deg-5c total 64,931,498; a
sample only. No further sampling: the three-stage line is stopped here.
