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
