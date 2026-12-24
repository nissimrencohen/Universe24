# Prereg: does ANY one-end map give bound interacting sets? (2026-12-24)

**Why.** Bound sets are what the current rule provably lacks. The degree-5 map had none, but it is one map.
**Family.** F_S = free step after S; S any bijective, covariant, N- and P-conserving permutation of the 8 bits of
one end (PREREG_LOCAL_mindegree, any degree). Not Universe24. BOUND as in PREREG_LOCAL_bound.
**N=2, exhaustive.** Only S on words of weight 1 and 2 matters: 2 x 64 = 128 maps. All 168 two-body configs each.
**N=3, exhaustive maps, restricted start.** 128 x 15360 = 1,966,080 maps, three slots in one end, one word per
symmetry orbit (uses 2O covariance; control below).
**N=3, sampled maps, wider start.** 500 random maps (seed 5): a colliding pair at the origin plus a third slot at
|x_i| <= 2.
**Control.** For 200 random maps the orbit-representative verdict equals the verdict over all 6 x 56 one-end words.
**PASS:** a BOUND set; then check on the array stepper and review before any claim. **FAIL:** none in the domain.
**Prediction:** P(pass) = 0.5. **Cap:** time a sample; hard cap 2x. A pass is a candidate rule, not a PHYSICS.md row.

## First run (2026-12-24)
N=2 exhaustive: all 128 maps, no BOUND. N=3 did **not finish** in the 70 min cap (rc=124, no partial output; my
35 min estimate was wrong). No N=3 verdict from it. The PermissionError lines in that log come from workers
losing their killed parent.

## Amendment before the second method
Same family, same PASS/FAIL. Instead of listing maps, follow one trajectory and choose S(w) only when the word w is
first met, branching over its admissible images. This is exact over **all** maps of the family (any weight) for the
starting set, so the sampled wide domain is replaced by the full one:
N=2 one-end words; N=3 one-end words, and pair + third slot |x_i| <= 2; N=4 one-end words, and pair + pair |x_i| <= 1.
Start words are one per symmetry orbit in one end (2O covariance).
**Positive control:** drop momentum conservation (keep N, bijective, covariant): the search must find BOUND sets.
**Cap:** time a sample, hard cap 2x. A start that exceeds 20,000 branches is reported as not finished.

## Amendment 2 (after a first on-demand run; post hoc, its hits are void)
First on-demand run: 748 "BOUND" in N3 wide. Flaw: S may change a lone slot (swap within a central pair). The code
counted that as interaction, and its escape test followed the unmodified free path. Fixed: the lone-slot action is
part of free motion (two cases, branched first), and only a change to a word of two or more slots counts as
interaction. A hit must also be **irreducible**: removing any one slot must not leave a smaller BOUND set plus a
spectator. family.py's N=2 result had the same flaw and is replaced by this run. PREREG_LOCAL_bound is not
affected (its map fixes lone slots, checked).

## Result (on-demand search after amendment 2; not reviewed)
| Start domain | starts | branches | BOUND | unfinished |
|---|---|---|---|---|
| N=2 one end | 4 | 42 | 0 | 0 |
| N=3 one end | 7 | 150 | 0 | 0 |
| N=3 pair + third slot, \|x_i\| <= 2 | 23,992 | 255,784 | 0 | 0 |
| N=4 one end | 10 | 256 | 0 | 0 |
| N=4 pair + pair, \|x_i\| <= 1 | 18,092 | 629,908 | 0 | 0 |
**FAIL:** no map of the one-end family has a bound interacting set from these starts. Each is exact over all maps
for that start. Positive control (momentum dropped): 4 of 5 starts give BOUND. The 748 hits of the previous run were
all artifacts of the lone-slot flaw. The old toy control (a lone-slot swap) now correctly reports none.
Not covered: N >= 5, wider starts, two-end maps, infinite backgrounds. Prediction P(pass) = 0.5: wrong.
