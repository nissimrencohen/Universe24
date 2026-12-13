# Pre-registration: IDEAS_TOP5 cloud queue (13 Dec 2026, before any run)
The cloud runs light items #4, #2 and #1. The local PC runs #5 and #3. Outputs go to the ignored `runs/`.

**T4 (HaPPY, `experiments/t4_happy.py`).**
- {5,4} tiling built by reflections in the Poincaré disk. Layers = tiles that share a vertex with the previous layer.
  Two layers.
- Each tile is a 6-qubit perfect stabilizer tensor: the [[5,1,3]] Choi state. Edges are contracted by Bell
  post-selection (GF(2) tableau; signs are irrelevant to entropies).
- Holographic state: every bulk leg is projected onto Z.
- **Bar:**
  - S(A) = rank − |A| equals the graph min-cut for **every connected boundary interval** (100%).
  - Disconnected pairs of intervals: descriptive (fraction equal).
  - Erasure map (bulk legs kept, Choi): for each bulk qubit, the smallest connected interval A with I(b:A) = 2.
    Descriptive. The centre qubit is expected to need |A| > n/2.

**T2 (causal set, `experiments/t2_causet.py`).**
- Sprinkle N = 3×10⁴ points into a 3+1 Alexandrov interval, 5 seeds. Control: 1+1, N = 3×10⁴.
- **Bar 1:** the Myrheim–Meyer dimension, from the ordering fraction r(d) = Γ(d+1)Γ(d/2)/(2Γ(3d/2)), gives 4 ± 3σ
  (seed σ) for 3+1, and 2 ± 3σ for 1+1.
- **Bar 2:** for the smeared 4D Benincasa–Dowker operator, the interior-element mean of B_ε φ agrees with □φ within
  3 SE.
  - Test functions: φ = 1 (□ = 0) and φ = t² (□ = −2, signature −+++).
  - ε = 0.1 and 0.03, using points within the inner half of the interval.
- **Everpresent-Λ toy:** descriptive only. Run the stochastic ansatz Λ ~ α·ξ/√V in flat FRW, 10³ histories,
  α ∈ {0.01, 0.03, 0.1}. Report the fraction with Ω_Λ(today) in [0.6, 0.8].

**T1 (QCA ℓ = 3 vs ℓ = 4, `experiments/t1_ell.py`).**
- Cauchy coefficients (e22) over DIRS26 for 5 2O-covariant coins. **Positive control:** 5 coins covariant only under
  the 2T subgroup.
- Fit c₂ and the odd part of c₃ per Weyl cluster onto the ℓ = 0, 3 and 4 angular basis (1, k̂ₓk̂ᵧk̂_z,
  Σk̂⁴ − 3/5).
- **Bar:**
  - 2O coins: the ℓ = 3 weight is ≤ 1e−9 at both orders in all clusters.
  - 2T control: the ℓ = 3 weight is ≥ 1e−3 in at least one cluster, otherwise the test is void.
  - The ℓ = 4 weight is reported.

**Rules.** One reviewer reviews all three items now. A second reviewer is used only if significance is claimed.
Reports are ≤ 5 lines.

## Amendment after the review (before any registered run)
- **Disclosed dev test:** T4 at 1 layer (25 boundary qubits) gave connected S = min-cut in 500 of 600 intervals. Every
  mismatch had S = 3 against cut 4 at a stalled greedy cut.
- **T4.**
  - Hard bars: S(A) ≤ min-cut for every tested region, purity S(A) = S(Aᶜ), and the 6-leg tile tensor is perfect
    (every 3|3 cut gives S = 3).
  - Connected-interval equality is now **descriptive**. Each mismatch is checked for coincidence of the greedy
    geodesics of A and Aᶜ.
  - Bell post-selection never meets an operator already in the group (asserted), so no zero-norm projection occurs.
- **T2.**
  - σ = seed SD (n = 5) for the Myrheim–Meyer dimension.
  - BD bar: the seed mean of B_ε·1 lies within 3 SE of 0, with SE from the 5 seed means.
  - B_ε(t − t_x)² and B_ε(z − z_x)² are descriptive. They are reported against S = ερV(p,x) and against the asymptotic
    forms −2 + 9/S and 2, because the finite past interval biases them at these sizes.
  - Formula: B_εφ = (4/√6)√(ερ)[−φ(x) + εΣ_{y≺x} f(n,ε)φ(y)] with the review's f(n,ε).
  - Everpresent-Λ toy: **dropped** to save budget (it was descriptive only).
- **T1.**
  - xyz is fitted to the helicity-odd parts and {1, Σk̂⁴ − 3/5} to the even parts of c₂ and c₃. The basis is
    sphere-normalised (RMS 1). Fit residuals are reported.
  - The 2T control is void if no 2T cluster shows ℓ₃ ≥ 1e−3.
