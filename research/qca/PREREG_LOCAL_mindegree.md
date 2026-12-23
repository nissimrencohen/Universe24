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
