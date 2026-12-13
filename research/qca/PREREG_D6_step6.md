# D6 round 6: reverse engineering from the target (derivation track). Pre-registration

Written 2026-12-13, before any of the work below. SEPARATE LAW (Universe24-Q). The Engine is not touched.
- Context: round 5 is null for significance (F46). The structure is now known analytically: F42 sum rule; F47 Schur–Horn,
  free quasi-energies.
- Mode: derivation first, with numerics only as cross-checks. Cores are busy with the round-5 tail, so runs are
  single-thread and short.
- Every analytic statement is labelled PROVED or DERIVED (with the steps written out), and gets a numerical cross-check
  with the step-4/E17 code.

## Questions, and what counts as significant

**R1. Closed-form map of the first-order spectrum.**
- Questions:
  - the attainable joint set of the two G3/2 couplings (μ = 2), and where the doubled-Weyl line lies in it;
  - c_max, the largest shared speed for U1 and U1′;
  - a closed-form construction (no optimizer) of a U1 coin for any c in the feasible range.
- **Significant for R1 iff all of:**
  1. a closed-form U1 coin at three values of c passes the round-5 recertification (Addendum B2, note 5 tolerances);
  2. c_max is derived. A constructed coin at c_max − 1e−6 certifies. A proof shows that no U1 coin exists above c_max.
- Expected: c_max = min(1/3, g*), where g* comes from G3/2. This is not a criterion.

**R2. Second order by derivation: can the shared cone be extended?**
- Question: derive the O(k²) terms of the continued massless bands as explicit functions of the cluster bases and the 18
  free quasi-energies. They are particle–hole asymmetry plus anisotropy, from intra-cluster second-order terms and
  inter-cluster mixing ∝ 1/Δω.
- Then decide whether they can be nulled on the U1 set: count the independent second-order conditions and compare with
  the free parameters (18 quasi-energies plus the 37 − 18 = 19 remaining basis directions).
- **Significant for R2 iff either:**
  - (a) a proof, or an exact rank computation backed by the derivation, that second-order nulling on U1 is infeasible.
    This is a no-go for an extended cone in this family; or
  - (b) an explicit certified U1 coin whose κ₁% exceeds 9e−3, i.e. ≥ 10× the round-5 value.
    - Reaching κ₁% ≥ 0.05 would justify a new, separately pre-registered packet test. It would not be claimed here.
- A partial result, such as a reduced spread without the 10× gain, is reported as descriptive.

**R3. Do published QCA derivations embed in Universe24-Q?**
- Targets:
  - D'Ariano–Perinotti, "Derivation of the Dirac equation from principles of information processing" (PRA 90, 062106,
    2014): the 2-component Weyl QCA on the BCC lattice, and the 4-component Dirac QCA;
  - Bisio–D'Ariano–Perinotti on Lorentz covariance (PRA 94, 042120, 2016).
- Questions:
  - (i) **Exact embedding:** is there a covariant coin C and a k-independent isometry J: ℂ^m → ℂ^48 with U(k)J = J U_QCA(k)
    for all k? Or a proof that none exists, naming the blocking feature. Candidates: the label-diagonal shift with one
    displacement per label; the cubic, not BCC, neighbourhood; the fixed turn P_T; covariance.
  - (ii) **Long-wavelength embedding:** do the E1/2 clusters reproduce the Weyl QCA's first-order Hamiltonian, up to speed
    and frame? This is expected from F42/F47. Is there a Dirac mass term? That needs a k=0 coupling between opposite-
    chirality partners.
- **Significant for R3 iff either:**
  - (a) an explicit exact embedding, verified numerically to 1e−12 on a k-grid; or
  - (b) a proof of non-embedding that names the axiom, with a numerical check of the key step. One example would be: no
    nonzero subspace is invariant under all U(k).
- Result (ii) is descriptive.

## Controls and negatives

- Each derived formula is checked against the step-4 measurements: 200 coins of E15 speeds; E17 solutions.
- Each constructed coin goes through the unchanged round-5 recertification.
- Failed derivations, wrong guesses and negative answers are reported in full.

## Process

- A fresh-context reviewer critiques this pre-registration before work starts.
- A second fresh reviewer tries to break any result before it is called significant.
- Both reviews and the responses go to `qca/REVIEWS_D6_step6.md`.
- Outputs:
  - `qca/DERIVATION_D6_step6.md`;
  - small scripts `experiments/e18_*.py`, with outputs in `runs/E18_*`;
  - findings F48+.
