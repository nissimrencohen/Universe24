# Pre-registration: smallest change to the step rule that gives momentum exchange (2026-12-23)
Source: queue item relayed from the user's other session. Research variant only: `universe24/` and its Engine are not changed; a variant found here is a different law, not Universe24 (AGENTS.md items 1, 2).

## Momentum
P = Σ p_g z_g with p_g = R_g(1,1,1): the only covariant per-channel vector (up to scale) that is constant for a free carrier. Limit of scope: additive, onsite, time-independent momenta only.

## Derived before registration (not a prediction)
With the present quartets and onsite turn, ANY particle-number-conserving, momentum-conserving quartet map moves the per-(site, direction) counts exactly as free transport: P_out − P_in = (q'_odd − q_even)(a − b) with a ≠ b forces q'_odd = q_even and q'_even = q_odd. So changing which quartet words are held cannot give scattering; at most it flips the 2O lift. This is checked numerically below.

## Question (next smallest class)
F_S = O∘Tr∘S. Tr is the unconditional quartet rotation. S is a permutation of the 16 occupation bits of one edge (8 channels facing along it at each end) that:
conserves N and P; is covariant under the edge stabiliser in 2O (order 16); has S and S⁻¹ integer multilinear of degree ≤ 3; and has target-plus-one-face support.
"Real exchange": S changes, for some word, the occupation counted per (site, direction), lifts forgotten.

## Method and stop rule
1. Linear conditions (N, P, degree ≤ 3, covariance) → nullspace of the difference S − identity.
2. If non-zero, search it for Boolean bijective solutions.
- Found: verify covariance, reversibility, P conservation and degree independently, then report the variant.
- Proven empty (nullspace zero or no Boolean point): record the negative result and stop.
- Cap 2 CPU-h or 80k tokens: report "not found within cap", which is not a proof. Stop.
No change to the degree bound, the symmetry contract or the momentum definition after seeing results.

## Prediction
P(a real-exchange degree-3 S exists) = 0.25. A one-off 4-bit controlled swap is degree 3 and conserves N and P; the doubt is whether its covariant images can coexist.
