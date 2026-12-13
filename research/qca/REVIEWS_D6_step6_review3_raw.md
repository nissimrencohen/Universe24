# Review 3 of D6 round 6 (R1 significance): adversarial reviewer's report

Fresh-context reviewer, 13 Dec. Recorded as returned, lightly formatted. The reviewer's check scripts lived in the
session scratchpad. The exact Q(√2) check was kept as `experiments/e21_exact_check.py`.

**Verdict: MET WITH CAVEATS.** I could not break the mathematics. Every caveat is about how it is written up or how big a
deal it is, not about whether it is correct.

## 1. Is `recert` the same as Addendum B2?
Yes. It uses the same `residuals`, `certify` (V1–V3 ≤ 1e−12, V5 ≤ 1e−6, A ≤ 1+1e−8, speed ≤ 1e−8), the exact `PATTERN`
and the same zero-band code, with tolerances unchanged.
- It leaves out rewrap and polish. Leaving out polish is stricter. Rewrap is not needed, because `p_of` takes the
  principal log.
- It leaves out the gap counts and κ₁%, which are descriptive.
- Distinctness is trivial, since the coins have different c.
- `p_of` rebuilds the coin to 1e−14, and y² + 0.05 gives back c exactly.
- Minor: the residual is checked on `coin(p)` while `certify` runs on C. Both pass.

## 2. Real coins, or an artefact?
Real. Unitarity is 1e−14 and covariance 1.7e−14. There are 18 separate single-irrep clusters with quasi-energy gaps of
2π/18, so nothing merges.
- I checked independently with `U_of_k` eigenphases, using symmetric differences over 30–40 random directions (U1 at
  c = 0.1, 0.2, 0.3, 1/3−1e−6 and 1/3; U1′ at 0.2, 1/3−1e−6 and 1/3).
- U1 gives exactly 32 bands at |v| = c and 16 flat bands. U1′ gives 24 and 24.
- The deviation shrinks in step with the step size: 6e−5 at t = 2e−5 and 7e−7 at t = 2e−7. That is a pairing artefact
  of the finite differences, not a real deviation.

## 3. Is the proof of g* ≤ 1/3 valid?
Yes. `residuals()` does demand H₁² = c²I for all four G3/2 clusters under U1.
- A cluster's generator is h = ⟨A_Σ⟩Σ + ⟨B⟩Σ′ with real coefficients: h is Hermitian and the Hermitian vector operators
  span 2 real dimensions (the singular values confirm this).
- A complex combination cannot escape the bound: a Hermitian h must have real coefficients.
- Uniqueness, checked independently: the traceless part of {h_i, h_j} is linear in (a², ab, b²), and that map has rank 2
  (singular values 0.94, 0.77, 5e−15). So there is exactly one doubled-Weyl line.
- The bound itself is just "numerical range ≤ spectral norm". The Schur–Horn step is redundant but harmless.

## 4. Is spec A = ±1/3 exact, and is c_max = 1/3 fully proved?
Yes to both. Before my check, the doc had only floating-point evidence plus an explanation labelled INFERRED.
- I checked it exactly, in arithmetic over Q(√2), without choosing any basis:
  - Build Σ_z = i Σ_g z_g χ_E(g) L_g. This is σ⊗1 under G3/2 ≅ E1/2⊗E. It anticommutes correctly with the other two
    components to 6e−16, and it transforms as a vector with the same convention as N′ (error 0).
  - Then twirl(Σ_z P N′_z P)² = P/9 holds exactly for G3/2.
  - The same check holds exactly for E1/2, which makes the Weyl bound (F47) rigorous.
- So g* = 1/3 is exact in both directions, and c_max = 1/3 for U1 and U1′. It applies to every U1 coin, because U1
  requires 18 separate clusters.
- The "why 1/3" can be made rigorous in a few lines, and the doc should replace the INFERRED wording with this:
  - For E1/2, averaging the triple product over 2O gives the same as averaging over SU(2), because spin 2 restricted to
    O has no invariant. So the coupling is the SU(2) Clebsch–Gordan weight 1/3.
  - For G3/2, the trivial part of E*⊗E factorises, giving exactly the E1/2 coefficient matrix ⊗ 1. That is A_Σ, with
    spectrum ±1/3 twice each.
  - The scan over 20001 angles should be replaced by the rank-2 uniqueness argument.

## 5. Codimension 8 instead of 12
This is not a failure. The points satisfy every registered residual and check, so they are in the U1 set by definition.
- They are singular points of the constraint map. For example, the zero T-cluster is the null vector f₀ of A, where the
  gradient of ⟨v|A|v⟩ vanishes. At c = 1/3 the Weyl vectors are extremal, so the codimension drops further, to 5.
- Disclosing this is correct. But the sentence "the U1 set is no rarer than its codimension suggests" misuses a
  measurement taken at singular points. What the closed form actually shows is narrower: the c-range of 0.08–0.17 in
  round 5 was a limit of the solver, not of the structure.

## 6. Is "significant" overstated?
On the registered bar, as written with A1, the bar is met:
- three or more certified c values;
- a certified coin at 1/3 − 1e−6;
- an upper-bound proof;
- g* = 1/3 exactly, both ways, with an explanation;
- c_max for U1′.

Scientifically it is a modest representation-theory lemma of 2O.
- c ≤ 1/3 was already F47, and review 1 had g* ≈ 1/3 numerically.
- What is new: g* is exact, the doubled-Weyl line is unique, and there is an explicit family of coins for every c in
  (0, 1/3].
- It is first order only. It says nothing about κ₁% (about 1e−3), the size of k at which the shared cone stops holding,
  and R2 is unresolved. A sceptical physicist would accept "met the registered bar" but not "physically significant".
- "Closed form" also leans on a numerically computed reference basis (SVD and eigh). Only the rotation angles are truly
  closed form.

## Conditions before announcing
1. Replace the INFERRED "why 1/3" with the averaging argument above, and record the exact Q(√2) check.
2. Cite rank-2 uniqueness instead of the angle scan.
3. Remove or reword the codimension "no rarer" sentence.
4. Phrase the claim as "R1 met its pre-registered bar (first-order, group-theoretic)". Do not imply any progress on the
   emergent cone.
