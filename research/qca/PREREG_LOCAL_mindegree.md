# Prereg: smallest degree of a one-end momentum-exchange fix (2026-12-23)

New question, not a change to the cloud's degree-3 contract.
**Family.** S permutes the 8 bits at one edge end (the other end by covariance), conserves N and P, is covariant
under that end's stabiliser. Bijective by construction (binary orbit-image variables).
**Question.** Smallest integer-multilinear degree d of S - identity for which some S fills an empty (site, direction)
class, i.e. b does not move freely.
**Method.** MILP feasibility for d = 3, 4, ... 8; for a solution, verify bijection, covariance, N, P, b change, degree
of S and of its inverse by direct enumeration of all 256 words.
**Prediction.** d = 3 none (matches the 12-bit result); smallest d between 4 and 7.
**Cap.** Estimate 10 min, hard cap 20 min.

## Result (before review)
227 binary choices, 36 orbits. d <= 3: none. d <= 4: none. d <= 5: found; verified on all 256 words: bijective,
covariant, N and P conserved, degree 5, inverse degree 5, 192 words changed, 56 of them change b.
"None" at 3 and 4 is HiGHS (max fill 0 is optimal, identity feasible), not an exact certificate; brute force is too large
(3e18 maps). Prediction (d between 4 and 7) holds. Not checked: the variant law on a lattice.

## Review and lattice check
One reviewer: claim holds. d <= 4 is now **exact** (their meet-in-the-middle: 1172 maps of degree <= 4, none changes b
or even per-class counts). `mindeg_exact.py` is not a check (prints "too large"). Lattice (reviewer): each channel is in
exactly one end; 2O covariance holds. Lattice (`mindeg_lattice.py`, F_S = free step after S, 360 updates): P and N
conserved, reversible, b not free in 355. The reviewer's doubt about P applies to the gated current step, not to F_S.
Scope: a different law; one-end family only; two-end degree <= 4 not decided.
