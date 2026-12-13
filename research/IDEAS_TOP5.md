# Top 5: How reality could be simulated, and how to reverse-engineer it

Research pass, 2026-12-13. Short by request. One review pass was made; its corrections are applied.

Tags:
- **[LIT]**: established literature (sources linked).
- **[OURS]**: this repo's audit findings.
- **[SPEC]**: my speculation or inference. This covers every hypothetical run, cost and score.

Costs assume 4 cores and 32 GB on the local machine. Scores run 1–5: N is novelty (how revolutionary), F is
feasibility (simulate and reverse-engineer).

**Ranked by N×F [SPEC]:**
1. #4 holographic codes (16)
2. #5 space from Hilbert space (15)
3. #2 causal sets (12)
4. #3 causal dynamical triangulations (12)
5. #1 lattice QCA (10). Lowest on novelty, but the cheapest and the direct continuation of this repo.

---

### 1. Lattice quantum cellular automaton: the universe as a local unitary update rule (N 2 · F 5)
- **Core claim [LIT].** Free Weyl, Dirac and Maxwell fields emerge from a local, homogeneous, unitary QCA in the
  small-k limit.
  - D'Ariano–Perinotti, PRA 90, 062106 (2014), arXiv:1306.1934.
  - Bisio–D'Ariano–Perinotti–Tosini, [arXiv:1601.04832](https://arxiv.org/abs/1601.04832).
  - Review: [arXiv:1608.02004](https://www.arxiv.org/pdf/1608.02004).
- **Related [LIT].** 't Hooft's cellular-automaton interpretation (arXiv:1405.1548).
- **Proposed signature [LIT].** A simulated lattice would leave a cubic-symmetric anisotropy in the
  highest-energy cosmic rays. This signature has not been observed. The GZK argument bounds the inverse lattice
  spacing at ≳ 10¹¹ GeV ([Beane–Davoudi–Savage, arXiv:1210.1847](https://arxiv.org/abs/1210.1847)).
- **Hypothetical run [OURS + SPEC].** This is what Universe24-Q already is (a 48-channel 2O-covariant walk). Extract the
  Weyl-branch dispersion to O(k³) for many coins. Cost: minutes (`e22_weyl_iso.py`).
- **Signature [OURS].**
  - An isotropic, helicity-even λk² term is present. It gives linear (n = 1) Lorentz violation unless it is nulled
    per sector (F52, log-gas).
  - The leading **anisotropy** is O(k³), helicity-odd, with angular factor a + bΣk̂ᵢ⁴ (F53).
  - Cubic symmetry O forbids the O(k²) xyz term that the D'Ariano–Perinotti walk has under T. Its normalisation was
    not checked, so this comparison is qualitative.
- **Reading [SPEC].**
  - An ℓ = 3 (xyz) component at n = 1 would exclude O and point to T.
  - An ℓ = 4 pattern (Σk̂⁴ = 3/5 + an ℓ = 4 cubic harmonic) at n = 2 is allowed by both T and O. It indicates O only
    if the ℓ = 3 component is bounded away.
  - The cubic-axis orientation and the lattice rest frame are extra fit parameters.
- **Reverse path [SPEC].**
  - Time-of-flight bounds (Vasileiou et al. 2013, [arXiv:1305.3463](https://arxiv.org/abs/1305.3463): photons,
    GRB 090510, subluminal, 95% CL; E_QG,1 > 7.6 E_Pl and E_QG,2 > 1.3×10¹¹ GeV) constrain only the helicity-even
    part (λ, linear), along single lines of sight.
  - The helicity-odd a and b terms are constrained by birefringence (polarization) limits.
  - Mapping either onto the lattice spacing ℓ also assumes that the QCA's Weyl mode is the photon.
  - Newer bounds (e.g. LHAASO GRB 221009A) may supersede these; not checked.
- **Caveat [OURS].** A shared light cone across all 48 bands holds only below |k| ≈ 1e−3 (F44). Nulling order by order
  is fine-tuning, and the spinor sector has not been nulled (F52).

### 2. Causal sets: spacetime as a random discrete partial order (N 3 · F 4)
- **Core claim [LIT].** Order fixes the conformal geometry (Hawking–King–McCarthy, Malament) and counting supplies
  volume. That a causal set fixes a unique continuum (the Hauptvermutung) is conjectured.
  - Sorkin's heuristic (late 1980s, published 1990–91) anticipated Λ ~ 1/√V ~ 10⁻¹²⁰ in Planck units (V the spacetime
    4-volume) before 1998.
  - Everpresent-Λ model: Ahmed–Dodelson–Greene–Sorkin, PRD 69, 103523 (2004),
    [astro-ph/0209274](https://arxiv.org/pdf/astro-ph/0209274).
- **Related [LIT].** Wolfram-type hypergraph rewriting connects here. Gorard argues that causal invariance plus
  continuum-limit conditions give the vacuum Einstein equations ([arXiv:2004.14810](https://arxiv.org/abs/2004.14810)),
  and links rewriting to causal sets and the Benincasa–Dowker action ([arXiv:2011.12174](https://arxiv.org/abs/2011.12174)).
  It still lacks unique quantitative predictions.
- **Hypothetical run [SPEC].**
  - Sprinkle N = 10⁴–10⁵ points into a 3+1 diamond, or grow by transitive percolation.
  - Compute the Myrheim–Meyer dimension and a *smeared* (nonlocal) d'Alembertian. At this N there are only 10–18
    elements per dimension, so boundary effects dominate.
  - Run an everpresent-Λ toy cosmology.
  - Cost: the order matrix takes about 1.25 GB as packed bits at N = 10⁵. Interval counting is ~N³/64 word operations,
    about an hour on 4 cores. At 3×10⁴ it takes minutes.
- **Signature [LIT/SPEC].** Λ fluctuates with amplitude ~1/√(number of elements) and keeps tracking the ambient
  density. That is a time-varying dark energy.
- **Reverse path [SPEC].** Fit the w(z) history to the fluctuation amplitude to get the discreteness scale. The fit is
  limited by the degeneracy between the free O(1) amplitude and the scale, and by cosmic variance (one history).

### 3. Causal dynamical triangulations: simulate a quantum spacetime and measure it (N 3 · F 4)
- **Core claim [LIT].** A path integral over causally glued simplices, with a positive cosmological constant,
  dynamically produces a macroscopic four-dimensional world ([Ambjørn–Jurkiewicz–Loll, PRL 93, 131301 (2004),
  hep-th/0404156](https://arxiv.org/abs/hep-th/0404156)).
  - Later work, cited from memory and not verified here: a spectral dimension running from 4 at large scales to
    about 2 at short scales (hep-th/0505113), and a de Sitter-like global shape (arXiv:0712.2485).
- **Hypothetical run [SPEC].** Monte Carlo with Pachner moves on about 10⁵ four-simplices. Measure the spatial-volume
  profile, the spectral dimension from diffusion, and the phase diagram. Cost: hours to a day on 4 cores.
- **Signature [LIT].** A dimensional reduction toward 2 at short scales, which is a candidate signature in
  high-energy dispersion and spectra. The global shape matches the de Sitter minisuperspace.
- **Reverse path [SPEC].**
  - Map the observed large-scale isotropy and expansion onto the CDT phase diagram (κ₀, Δ, κ₄).
  - The short-scale spectral-dimension profile then becomes a prediction to test.
- Answers #4's AdS limitation. It is quantitative where hypergraph models are not.

### 4. Holographic quantum error-correcting codes and tensor networks (N 4 · F 4)
- **Core claim [LIT].** Bulk space is the code space of a quantum error-correcting code, and entanglement entropy
  equals minimal-cut area (Ryu–Takayanagi).
  - The HaPPY code realises this exactly for single connected boundary regions in the holographic state.
  - With bulk logical inputs, or for disconnected regions, the greedy wedge and the min-cut can differ
    ([Pastawski–Yoshida–Harlow–Preskill, arXiv:1503.06237](https://arxiv.org/abs/1503.06237)).
- **Hypothetical run [SPEC].**
  - HaPPY on the {5,4} tiling, 2–3 layers (≈25–100 boundary qubits).
  - Use the stabilizer formalism (perfect tensors from [[5,1,3]]), so entropies are GF(2) ranks and runs take seconds.
  - Check S(A) against the min-cut for every connected region, then erase boundary qubits and map which bulk operators
    survive.
- **Signature [LIT].**
  - Exact min-cut (RT) entropies for connected regions, with a flat entanglement spectrum (all Rényi entropies equal).
    That flat spectrum is a known non-gravitational artifact.
  - Entanglement-wedge reconstruction, and protection of the bulk against boundary erasure.
- **Reverse path [SPEC].** Starting from a measured mutual-information pattern, search code constructions (tensors,
  tilings, bond dimension) for one that reproduces it.
- **Limitation [LIT].** These codes model AdS (negative curvature), while our universe is close to de Sitter.

### 5. Space from Hilbert space: geometry from entanglement alone, no lattice (N 5 · F 3)
- **Core claim [LIT].** Start from a bare quantum state, factorise Hilbert space, and define distance from mutual
  information. Classical multidimensional scaling then recovers a dimension and curvature. For "redundancy-constrained"
  states, and assuming an entanglement first law, perturbations satisfy a linearised, spatial Einstein-like relation.
  - [Cao–Carroll–Michalakis, arXiv:1606.08444](https://www.arxiv.org/abs/1606.08444).
  - Cao–Carroll, [arXiv:1712.02803](https://www.arxiv.org/abs/1712.02803).
- **Related [LIT].** Quantum graphity: locality emerges through a "geometrogenesis" transition on the complete graph
  ([Konopka–Markopoulou–Severini, arXiv:0801.0861](https://www.arxiv.org/pdf/0801.0861)).
- **Hypothetical run [SPEC].**
  - Ground states or time-evolved states of 20–26 qubits (a 2²⁶ complex state is 1.07 GB; Lanczos fits in 32 GB),
    from (a) local and (b) random all-to-all Hamiltonians.
  - Compute the mutual-information matrix, then MDS, to get the emergent dimension and curvature.
  - Perturb a region and test for an Einstein-like curvature response.
  - Quantum graphity: classical (edge-occupation) Monte Carlo on K_N with N = 50–200.
  - Cost: hours.
- **Signature [SPEC].** A low-dimensional embedding appears only for specific Hamiltonian classes, with a sharp
  transition in the emergent dimension as the couplings vary.
- **Reverse path [SPEC]. This is the most revolutionary option.** Search Hamiltonian space for states whose
  entanglement geometry is 3-dimensional, nearly flat and Einstein-responsive. The "rule of reality" is then the
  Hamiltonian class, not a lattice. The limit is about 26 qubits, which gives only a few sites per dimension.

---

**Recommendation [SPEC].**
- #1 is the cheapest next step here. A concrete prediction: an ℓ = 3 component at n = 1 would exclude cubic symmetry O.
- #5, then #4, are the most revolutionary small runs that are feasible here. Each needs its own pre-registration and
  reviewer, as in rounds 5–6.
- None of these is evidence that reality *is* simulated. Each is a model class whose signatures experiment can bound.
