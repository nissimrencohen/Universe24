# Degree-3 momentum exchange on the whole 16-slot edge. Registered 2026-12-25, before the full run

**Question** (PREREG_momentum, left "not settled"): is there a covariant gate on one edge (16 slots) with degree <= 3,
conserving number and momentum P = sum R_g(1,1,1), that changes the counts per (site, direction)?
**Reduction** (cloud PREREG_deg3, checked here by hand). Covariance: S_{a.0}(x) = f(a^-1 x), one Boolean f of degree
<= 3. F = 1-2f has integer Fourier numbers k_T/4 with sum k^2 = 16; number conservation gives sum of the linear k = 4;
so total influence <= 40/16, and a used variable has influence >= 1/4: f uses at most 10 slots. Momentum forces a lone
carrier to stay or flip its lift; the flip commutes with everything, so take it unchanged: slot 0 is one of the 10.
**Run.** All C(15,9) = 5005 slot sets. Per set: all f values binary (HiGHS MILP), conservation linear, maximise the number
of 2- and 3-carrier words where an empty (site, direction) class gets a bit. Zero optimum with bound 0 = no exchange.
Degree <= 3 makes words of weight <= 3 enough. Reversibility and the inverse degree are not imposed (weaker assumptions).
**Controls.** Same code (1) without conservation of momentum, (2) with momentum x only: both must find exchange.
**Seen before writing this:** sets 700 and 4600 give optimum 0, control (1) gives 62.
**Stop.** Cap 600 s per set, 3 h total; unsolved sets are reported as open. Any exchange: verify on all 65,536 words.
**Limits fixed now.** Solver-based (floating point), not an exact certificate. One edge, one stage, this additive momentum.
**Prediction.** No exchange in any set 0.95.

## Result (2026-12-25): no exchange. Reviewed (one subagent): holds as worded; now exact
HiGHS: 5005/5005 sets optimum 0 (230 s). Control with momentum x only finds exchange (set 700: 37; set 4600: 0).
The plain LP relaxation is **not** 0 (652 sets positive), so integer branching is needed.
**Exact proof** (reviewer's code, experiments/mom3_exact/; rerun by me): 8 momentum-compatible symmetries give 762 set
classes; all 762 proved zero by branch and bound, each leaf closed by an integer-arithmetic dual bound (about 90 s).
Independent rebuild of slots and momenta; the known degree-5 gate is reported as exchanging by the same pipeline.
**Completeness of the test** (reviewer): the 8 momenta are cube corners, no three in a line, so any count change on 2 or
3 carriers fills an empty class; degree <= 3 then covers all words.
**Theorem.** A map on the 16 bits of one edge that is covariant, of degree <= 3 and conserves number and momentum
sum R_g(1,1,1) leaves every (site, direction) count unchanged. Reversibility is not used. Gates on sub-blocks of one
edge (quartet, Q8 cosets, one end) are special cases. So within degree 3 a one-edge gate then free crossing exchanges no
momentum, and there is no sound-like mode of this momentum. Prediction 0.95: met.
**Not covered:** other block supports (all channels of a node, face blocks), several stages or clock-dependent gates,
laws that are not block gates, gates that change number, other momenta (non-additive, non-onsite), degree >= 4 (the known
exchange has degree 5).
**Proposed for MIN_LAW_CHANGE rank 3 (cloud file, not edited):** "one-edge gates of degree <= 3 cannot exchange momentum
(PREREG_LOCAL_mom3, exact)". PHYSICS.md Maxwell row stays Unestablished, narrowed.
