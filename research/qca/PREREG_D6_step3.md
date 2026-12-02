# Pre-registration: D6 step 3, collective encoding with a conserved charge

Written and committed **before** running `experiments/e10_qca_conserved_measure.py` and `experiments/e11_qca_transport.py` with the parameters below.

Two kinds of run happened before this file, and neither involves the registered law:
* **Model validation (E09)** used random parameters (seed 7), because it is a correctness check, not a measurement.
* **Baseline calibration** used Haar-random states only. It is reported in the calibration section below.

Approved by the owner: step 3 asks whether the step-2 collective-encoding (scrambling) result survives when the law conserves particle number, as the original Universe24 law conserves occupation.

**SEPARATE LAW.** Universe24-Q (number-conserving) is not the repo's `capacity-scatter48` law. Results are never pooled with it.

## The law (`qca/fermions.py`)

* **Modes.** Every cell of the periodic L-cube has 6 port modes, one per face direction ±x, ±y, ±z. Occupation is Boolean and the particles are spinless fermions.
* **Update.** U = S·E·C, each factor conserving the particle number exactly:
  * **C, on-site.** exp(i H_cell), with H_cell = Σ_{a≠b} t_o(a,b) c†_a c_b + Σ_{a<b} U_o(a,b) n_a n_b, where o ∈ {adjacent, opposite} is the port pair's rotation orbit.
  * **E, edge.** exp(i V n_{x,+e} n_{x+e,−e}) for each head-on pair across a face edge, so the support is the target plus one face edge.
  * **S, shift.** A ballistic shift that moves port f of cell x to port f of cell x+f. This is the classical free transport of a port carrier.
* **Symmetry.** The law commutes with the joint action of the 24 cube rotations on cells and ports.
* **Validation (E09, VERIFIED).** E09 checked, all at machine precision (≤ 3e−14):
  * block-wise number conservation, unitarity, 24-rotation covariance and the one-edge light cone;
  * the shadow equals free transport;
  * the free variant equals the Slater determinants of the one-body walk, which validates every fermionic sign;
  * the fermionic entanglement entropy equals the exact free-fermion formula;
  * the transport solvers equal the Fock-space code.

### What is lost or added relative to Alon's model (stated before seeing results)

1. **Ports instead of slots.** 6 Boolean port modes per cell instead of 48 occupation slots (8 per face). The 2O orientation inside a face is dropped and there is no spinor.
2. **No capacity gate.** The Universe24 gate (hold a quartet with exactly 3 occupied slots) needs local triples. In the few-particle sectors used here it would almost never fire, which matches the repo's own finding that dilute preparations move as free transport (F4).
   The interaction is instead a set of density phases (U on-site, V head-on), the simplest number-conserving, covariant, local interaction.
3. **Fermion statistics are added structure.** The Boolean sector is classical bits. Hard-core bosons would be the alternative quantum lift and are untested.
4. **Dilute sectors only.** 3 or 4 particles in 162 modes (L=3), 6 particles in 48 modes (L=2). Finite density is out of reach of exact statevectors at sizes where widths can be fitted.
5. **Extra conserved quantities.** Translation invariance means total quasi-momentum is conserved too. The sector-Haar ideal below ignores that, so it is an upper benchmark.
6. **Lattice size.** L=2 (config B6) is below the repo's L ≥ 3 minimum and has doubled edges. It is kept only as the denser comparison.
7. **Arithmetic.** Rule3 is dropped as authorized. There is no exact cyclotomic variant in step 3: exp(i H_cell) of a non-commuting cell Hamiltonian is not in a fixed cyclotomic field. Machine precision is checked instead.

## Calibration of the information criterion (Haar baseline only, done before registration)

The ideal number-conserving scrambler maps the R-branches to 6 Haar-random orthonormal vectors in the fixed-N sector (seed 900). Its I(R:A)/I_max on ball regions grown from cell 0:

| sector | |A| → I/I_max |
| --- | --- |
| L=3, N=2 | 9 → 0.26, 14 → 0.53, 18 → 0.74, 21 → 0.87 |
| L=3, N=3 | 9 → 0.25, 13 → 0.47, 14 → 0.53, 18 → 0.75, 21 → 0.89 |
| L=3, N=4 | 3 → 0.004, 9 → 0.17, 13 → 0.46, 14 → 0.54, 18 → 0.83, 21 → 0.95 |
| L=2, N=4 | 2 → 0.06, 3 → 0.23, 4 → 0.50, 5 → 0.77, 6 → 0.94 |
| L=2, N=6 | 2 → 0.02, 3 → 0.16, 4 → 0.50, 5 → 0.84, 6 → 0.98 |

Random connected regions of the same size give the same values to ±0.003.

**Consequence (stated now).** With few conserved particles, even the ideal scrambler leaves the information tied to where the charge is.
I(R:A) rises gradually with |A| instead of jumping at half the system as in step 2. The owner's literal criterion (≥ 0.9 above half, ≤ 0.1 below a third) **fails for the ideal itself in every accessible sector**.
Step 2 taught that such a criterion is uninformative, so it is registered verbatim but labelled as not attainable. The calibrated form below is the informative test.

## Configurations (fixed now)

| id | L | particles N | modes | sector dim | horizon T |
| --- | --- | --- | --- | --- | --- |
| A3 | 3 | 3 | 162 | 695,520 | 24 |
| A4 | 3 | 4 | 162 | 27,646,920 | 24 |
| B6 | 2 | 6 | 48 | 12,271,512 | 24 |

**Parameters.** `default_rng(seed).uniform(0, π, 5)` in the order (t_adj, t_opp, U_adj, U_opp, V).

| seed | role | t_adj | t_opp | U_adj | U_opp | V |
| --- | --- | --- | --- | --- | --- | --- |
| 20261210 | main | 0.054651 | 0.488689 | 2.849367 | 2.318991 | 0.612025 |
| 20261211 | robustness (A3 only) | 0.959242 | 0.873113 | 2.69296 | 2.748258 | 0.166939 |
| 20261212 | robustness (A3 only) | 1.024877 | 2.00319 | 1.380996 | 2.440317 | 2.394556 |

The main draw has a small t_adj, so it mixes between axes weakly. This is stated before any measurement. It is not redrawn.

**Initial state.** A reference R of dimension 6 is maximally entangled with *which port* a particle in cell 0 occupies. Branch r has that particle at (cell 0, port r) plus N−1 spectator particles in a fixed Fock configuration (`default_rng(20261213)`: distinct cells ≠ 0, random ports):
* A3: (2,1,0) port +x, (0,0,2) port −y
* A4: (1,0,0) port −x (head-on with branch +x), (2,0,2) port +z, (0,0,2) port −z
* B6: (1,0,1) +y, (0,0,1) −x, (1,1,0) +x, (0,1,0) +x, (1,0,0) −x

I_max = 2·log2 6 = 5.17 bits.

## Measurements (E10)

* **M1. I(R:A).** Defined as log2 6 + S(A) − S(A∪R), with fermionic (A-first) partial traces.
  * **Ball series:** ball regions grown from cell 0 (graph distance, ties by index) at the listed times.
    * A3: sizes 1, 3, 6, 9, 13, 14, 18, 21, 24, 26 at t ∈ {0, 2, 4, 8, 12, 16, 20, 24}.
    * A4: sizes 1, 6, 9, 14, 18, 21, 26 at t ∈ {0, 4, 8, 16, 20, 24}.
    * B6: sizes 1–7 at t ∈ {0, 1, 2, 3, 4, 6, 8, 12, 16, 20, 24}.
  * **At t = T only,** also:
    * the same sizes grown from the far cell (1,1,1);
    * 4 random connected regions per size (`default_rng(20261214)`; growth from a random cell by uniformly random boundary cells). Sizes are 3, 6, 9, 14, 18, 21 for L=3 and 2, 3, 5, 6 for L=2.
* **M2.** Cell densities n(x,t) at every t, and the total-particle error.
* **Controls,** run on the same initial state and regions:
  * (i) classical shadow (t_adj = t_opp = 0): populations follow free transport;
  * (ii) free fermions (U = V = 0);
  * (iii) sector-Haar ideal, on the same regions, at T.
* **Comparator:** step 2 config E (same lattice, no conservation).

## Hypotheses and decision criteria

**H-collective-abs** (the owner's wording, registered verbatim; calibration predicts failure even for the ideal). At t = T:
* every tested connected region with |A| ≥ ⌊N_cells/2⌋+1 (14 for L=3, 5 for L=2) has I/I_max ≥ 0.9, **and**
* every tested region with |A| ≤ ⌊N_cells/3⌋ (9 for L=3, 2 for L=2) has I/I_max ≤ 0.1.

**H-collective-cal (primary, calibrated).** For every tested region at t = T, |I_law(A) − I_Haar(A)|/I_max ≤ 0.10 against the sector-Haar ideal on the same region. The same must hold for every ball region at the previous recorded time (t = 20), which checks stability.

**Verdict "collective encoding survives conservation"** = H-collective-cal holds for the law **and fails for the classical shadow**.
* The free-fermion control's H-collective-cal is reported without a prediction. If it also passes, the conclusion is that interactions are not needed in this dilute sector.
* Robustness: A3 under the two extra draws, law only, at T, on the ball and far-ball regions.

**H-conserved.**
* **(a) Exact conservation.** The particle-number error is ≤ 1e−10 at every t in every E10/E11 run. The block-diagonality of the cell unitary is already VERIFIED in E09.
* **(b) Spreading.** Charge spreads ballistically or diffusively. E11 measures it:
  * **N=1:** one particle on L=61, T=30, averaged over the 6 start ports at the centre.
  * **N=2:** two particles on L=11, T=5. Particle 1 starts at the centre, in each port (averaged). Particle 2 starts at centre+(1,0,0), port −x.
  * No wrap-around occurs within the horizon (L ≥ 2T+1).
  * σ(t) is the root of the summed axis variances of the density on the centred, unwrapped lattice.
* **Fit.** Least-squares slope α of log σ against log t over t ∈ [10, 30] (N=1) or t ∈ [2, 5] (N=2). The N=2 window is short, so it has low power; this is stated now.
* **Classes:** α ≥ 0.8 ballistic; 0.4 ≤ α ≤ 0.6 diffusive; α ≤ 0.2 localized; anything else undetermined.
* **Pass condition:** H-conserved = (a) ∧ the law's class is ballistic or diffusive for both N=1 and N=2.
* **Prediction:** ballistic. Dilute sectors have no mechanism for diffusion; diffusion needs finite density, which this step cannot reach.
* **Also reported, without a class:**
  * the free and shadow classes (the shadow is exactly ballistic: σ = t);
  * at finite density on L=3, the late uniformity Σ_x |n(x,T) − N/27|.

## Run order and policy

E10 B6 → A3 → robust → A4, then E11, then `experiments/e10_analyze.py`.
* Every stage is checkpointed.
* Any configuration that cannot run is reported as not run.
* No configuration, parameter set or threshold is changed after seeing results.
* Deviations, such as memory-driven precision changes, are recorded in FINDINGS.
