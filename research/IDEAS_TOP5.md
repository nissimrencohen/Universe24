# Top 5: How reality could be simulated, and how to reverse-engineer it

Research pass, 2026-12-13. Short by request. Tags:
- **[LIT]**: established literature (sources linked).
- **[OURS]**: from this repo's own audit findings.
- **[SPEC]**: my speculation. This covers every "hypothetical run", cost and score.

Costs assume 4 cores and 32 GB on the local machine. Scores run 1–5: N is novelty (how revolutionary), F is
feasibility (how easy to simulate and reverse-engineer).

**Ranked by "revolutionary × reverse-engineerable":** #5 Space-from-Hilbert-space, #4 Holographic codes, #1 lattice
QCA, #3 Wolfram hypergraphs, #2 Causal sets. The numbering below follows the order of the sections.

---

### 1. Lattice quantum cellular automaton: the universe as a local unitary update rule (N 2 · F 5)
- **Core claim [LIT].** Free Weyl, Dirac and Maxwell fields emerge from a local, homogeneous, unitary QCA in the
  small-k limit.
  - Derivation from informational principles: D'Ariano–Perinotti; Bisio–D'Ariano–Perinotti–Tosini,
    [arXiv:1601.04832](https://arxiv.org/abs/1601.04832) and [arXiv:1608.02004](https://www.arxiv.org/pdf/1608.02004).
  - A simulated lattice leaves a cubic-symmetric fingerprint in the highest-energy cosmic rays: Beane–Davoudi–Savage,
    [arXiv:1210.1847](https://arxiv.org/abs/1210.1847).
- **Hypothetical run [OURS + SPEC].** This is what Universe24-Q already is: a 48-channel 2O-covariant walk. Extract the
  Weyl-branch dispersion to O(k³) for many coins. Cost: minutes (`e22_weyl_iso.py`).
- **Signature [OURS].**
  - Under cubic symmetry O, the O(k²) direction term of the D'Ariano–Perinotti walk (k_xk_yk_z/|k|, allowed by its
    tetrahedral symmetry T) is forbidden.
  - The leading Lorentz violation is O(k³), helicity-odd, with angular factor a + bΣk̂ᵢ⁴ (F53).
  - Read as particle speeds this is a direction-dependent quadratic (n = 2) violation, with an ℓ = 4 cubic-harmonic
    sky pattern. That pattern is distinct from the ℓ = 3 xyz pattern of the T-symmetric walk.
- **Reverse-engineering path [SPEC].**
  - The measured bound E_QG,2 > 1.3×10¹¹ GeV ([Vasileiou et al. 2013](https://arxiv.org/abs/1305.3463)) bounds
    |a|ℓ² and |b|ℓ², hence the lattice spacing ℓ.
  - A detected sky anisotropy would identify the symmetry group: an ℓ = 3 pattern means T, an ℓ = 4 pattern means O.
  - The group plus the dispersion fixes the coin up to the moduli found here (R1: c ≤ 1/3).
- **Caveat [OURS].** A universal light cone across all 48 bands holds only below |k| ≈ 1e−3 (F44). Fine-tuning grows
  with each order (F52).

### 2. Causal sets: spacetime as a random discrete partial order (N 3 · F 4)
- **Core claim [LIT].** Order plus counting gives geometry. Sorkin predicted Λ ~ 1/√V ≈ 10⁻¹²⁰ (Planck units)
  before 1998 ("Everpresent Λ", [astro-ph/0209274](https://arxiv.org/pdf/astro-ph/0209274)).
- **Hypothetical run [SPEC].**
  - Sprinkle N = 10⁴–10⁵ points into a 3+1 causal diamond, or grow by transitive percolation.
  - Compute the Myrheim–Meyer dimension and the discrete d'Alembertian.
  - Evolve an everpresent-Λ toy cosmology.
  - Cost: the O(N²) order matrix is about 10 GB of bits at N = 10⁵. Use 3×10⁴ for under an hour.
- **Signature [LIT/SPEC].** Λ fluctuates with magnitude ~1/√(number of elements) and keeps tracking the ambient
  density. That is a testable time-varying dark energy.
- **Reverse path [SPEC].** Fit the measured w(z) history to the fluctuation amplitude. That gives the discreteness
  scale, and the growth-law couplings follow from it.

### 3. Wolfram-type hypergraph rewriting (N 3 · F 4)
- **Core claim [LIT].** Causal invariance of a rewriting rule acts as discrete general covariance. Discrete Ricci
  curvature of the hypergraph gives Einstein-like equations ([Gorard 2020, arXiv:2004.14810](https://arxiv.org/abs/2004.14810);
  [arXiv:2011.12174](https://arxiv.org/abs/2011.12174)).
- **Hypothetical run [SPEC].**
  - Enumerate the small rule signatures (e.g. all 2→3 rules on binary edges, a few thousand).
  - Run 10–15 generations (≤10⁶ edges).
  - Measure the ball-growth dimension, the causal-graph dimension and causal invariance.
  - Cost: hours on 4 cores for the whole small-rule catalogue.
- **Signature.** Stable effective dimension 3+1, Lorentz-like causal-graph statistics, and curvature that tracks
  "matter" (edge-density) defects.
- **Reverse path [SPEC].** Filter the rule space by the observed constraints in turn: dimension 3, causal invariance,
  then isotropy of the causal graph (the same isotropy test as F44 here). The open problem is the absence of unique
  quantitative predictions [LIT].

### 4. Holographic quantum error-correcting codes and tensor networks (N 4 · F 4)
- **Core claim [LIT].** Bulk space is the code space of a quantum error-correcting code. Entanglement entropy equals
  minimal-cut area (Ryu–Takayanagi). The HaPPY code realises this exactly ([Pastawski–Yoshida–Harlow–Preskill,
  arXiv:1503.06237](https://arxiv.org/abs/1503.06237)).
- **Hypothetical run [SPEC].**
  - Build the HaPPY {5,4} tiling with 2–3 layers (25–100 boundary qubits) in the stabilizer formalism. This is
    polynomial and runs in seconds.
  - Verify that S(A) equals the min-cut for every contiguous region A.
  - Erase boundary qubits and map which bulk operators survive.
- **Signature.** An exact area law with corrections, entanglement-wedge reconstruction, and protection of the bulk
  against boundary erasure.
- **Reverse path [SPEC].** Starting from a measured entanglement pattern (mutual-information matrix), search code
  constructions such as perfect tensors with different tilings and bond dimensions for one that reproduces it.
  The limitation [LIT]: these codes model AdS (negative curvature). Our universe is close to de Sitter.

### 5. Space from Hilbert space: geometry from entanglement alone, no lattice (N 5 · F 3)
- **Core claim [LIT].** Start from a bare quantum state, factorise Hilbert space, and define distance from mutual
  information. Classical multidimensional scaling then recovers a spatial dimension and curvature. Entanglement
  perturbations obey a spatial analogue of Einstein's equations ([Cao–Carroll–Michalakis, arXiv:1606.08444](https://www.arxiv.org/abs/1606.08444);
  [arXiv:1712.02803](https://www.arxiv.org/abs/1712.02803)).
- **Related [LIT].** Quantum graphity: locality emerges from a complete graph through a "geometrogenesis" transition
  ([Konopka–Markopoulou–Severini, arXiv:0801.0861](https://www.arxiv.org/pdf/0801.0861)).
- **Hypothetical run [SPEC].**
  - Take ground states or time-evolved states of 20–26 qubits (a 2²⁶ complex state is 1 GB; Lanczos and Krylov
    methods fit in 32 GB). Use (a) local Hamiltonians and (b) random all-to-all Hamiltonians.
  - Compute the mutual-information matrix, then MDS, to get the emergent dimension and curvature.
  - Perturb a region and check whether the curvature response is Einstein-like.
  - Quantum graphity: Monte Carlo on K_N with N = 50–200.
  - Cost: hours.
- **Signature.** A low-dimensional MDS embedding emerges only for specific Hamiltonian classes, with a sharp
  transition in the emergent dimension as the couplings vary.
- **Reverse path [SPEC]. This is the most revolutionary option.** Invert the map: search Hamiltonian space for states
  whose entanglement geometry is 3-dimensional, nearly flat, and Einstein-responsive. The "rule of reality" is then
  the Hamiltonian class, not a lattice.
  - Feasibility is limited by about 26 qubits, which gives only a few sites per dimension.

---

**Recommendation for this repo [SPEC].**
- #1 is the direct continuation. Its sky-pattern prediction (ℓ = 4 for O, against ℓ = 3 for T) is cheap and concrete.
- #5, then #4, are the most revolutionary small runs that are feasible here. Each needs its own pre-registration and
  reviewer, as in rounds 5–6.
- None of these is evidence that reality *is* simulated. Each is a model class whose signatures can be bounded by
  experiment.
