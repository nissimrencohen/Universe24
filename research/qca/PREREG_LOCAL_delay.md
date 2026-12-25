# Pair-signal delay under the cloud's rank-1 change. Registered 2026-12-25, before running

**Source.** MIN_LAW_CHANGE.md (origin/research/audit 74fb1ce), rank 1: quartet gate that holds the opposite pair
(degree 3). Missing there: "any dynamics of scale or delay; probes that agree". Row: PHYSICS.md "Evolving common
geometric length/metric". The cloud is working on rank 2 (16-slot gates), not on this. Not Universe24.

**Setting.** Gate shifts (adj, opp, tri) with opp = 0, tri in {0, 2}: a full central pair alone, or met by one lone
carrier, keeps its node and only turns. So a set of such pairs is static matter, and a lone probe moves in it exactly:
held (c -> c q^-1, x fixed) if matter sits at its partner slots, else moves (c -> c h q^-1, x -> x + n_c).

**Question.** Can matter delay a probe without scattering it? Pure delay D: after the matter the probe has
x(t) = x_free(t - D), c(t) = c_free(t - D), D > 0. A metric needs the same D for every entry channel and offset.

**Stage 1 (exact, no matter yet).** Breadth-first search over all hold/move words: from each of the 48 channels, can
(channel, position) return to a free state after >= 1 hold? Bound |offset| <= 30 in L-infinity. If no word exists:
no pure delay exists for any matter; the line closes. Predictions: a word exists 0.7.
**Stage 2 (realisation).** Find static matter that produces such a word (no two pairs in one quartet). Then search
periodic slabs for a universal D. Prediction: universal D found 0.05.
**Controls.** The probe walk equals gates.step (cloud code) on probe + matter states; empty matter gives D = 0.
**Stop.** Stage 1 no word: close. Stage 2: time one batch, cap 2x, at most 8 h wall. Universal D found: verify with
gates.step, reviewer, report. Not found: report fraction of entries delayed, as a search result, not a proof.

**Stage 2b (registered before running): uniform medium, complete.** Every node carries the same set S of pair classes
(time-0 labels, no two in one quartet at any time). Then the probe sees a translation-invariant law and its drift per
period is exact. A refractive metric needs: for every entry channel and time phase, drift = lambda x free drift with one
lambda in (0,1). Enumerate every admissible S. Stop: none -> report the closest; extend to period-2 patterns.
Prediction: such an S exists 0.1.

**Stage 2b result (2026-12-25): none.** 15,625 admissible sets, complete for uniform media. Empty set: lambda = 1.
In the sets with matter a probe is either untouched (lambda = 1) or moves at half the free speed along another
direction. No probe is slowed along its own direction. Prediction 0.1: not met.

**Stage 2c (registered before running): periodic media, search.** Matter repeats with period P = 2 or 4 in each axis,
any admissible choice per node. Every probe orbit (channel, node mod P, time phase) has an exact drift. Score = fraction
of probe starts whose drift is lambda x free drift with one common lambda in (0,1). Hill climb with restarts (add or
remove one pair). Success: score 1. Cap: 4 h wall on 11 processes. Prediction: score 1 reached 0.03; score above 0.5: 0.2.

**Stage 1 result: a word exists** in all 48 channels (shortest: six holds in a row, which static matter cannot produce,
because matter repeats every six ticks).
**Stage 2a result (not reviewed; independent step check below still running).** For every channel there is static matter
of a few held pairs giving one lone probe a pure delay of 15 ticks (word hmmhmmmmhmmmhmmmh, experiments/delay2.py).
It is tailored to that one entry line; it is not a metric.

**Step check (done).** Under gates.step the 15-tick delay holds exactly for all 48 channels with tri = 0 (192/192).
With tri = 2 position and direction are the same and only the probe's central label differs (192/192).
**Stage 2c result (2026-12-25): not met.** 1.25e8 periodic media, 4 h, 10 processes (experiments/delay4.py; controlled
against a plain walker on uniform and non-uniform media). Period 2: no probe is ever slowed along its own direction.
Period 4: best score 0.266; in that medium the slowed probes all have lambda = 2/9, evenly across the four parity
classes; the rest are turned (53%), held at rest (17%), untouched (3%) or reversed (1%). Restarts reached 0.23-0.27.
This is a hill climb, not a proof. Predictions: score 1 (0.03) not met; above 0.5 (0.2) not met.
**Verdict.** The rank-1 change does make signals delayable, which the installed law forbids, but no medium found acts on
all signals alike, so no metric. No PHYSICS.md row moves.
