# PREREG (local) — W: can a coin have a wide composite window and fast constituents?

_v2, 2026-12-14 (v1 plus the pre-run review fixes; see `REVIEW_LOCAL_composite.md`), branch `research/local-composite`. Written before any run of the search below. Separate research law
(Universe24-Q, 2O coin family); the Engine is not touched._

## What was seen before this pre-registration (calibration only, stated openly)
- A 10-minute probe (`win_probe.py`, scratchpad) measured the largest two-particle gap window at 8 K points (n = 10)
  for the P1 top coin per σ and for 4 random coins. The window's lower edge, mod π, was the same at every K to ≈ 0.01.
- **Explanation (not new).** U(k + R) = −U(k), R = π(1,1,1). Let A be the smallest arc that holds spec(U_s(k)²)/2
  over all k (the "antipodal surrogate" already in `p1_composite.py`, review 1 S3(a)); its width is W/2. Then every
  single-particle phase lies in A ∪ (A + π), so the two-particle continuum at **every** K lies in
  (A + A) ∪ (A + A + π), a K-independent set. When the bands fill A + A (as seen, to ≈ 0.01), the gap window is
  K-independent too. This is why P1b closed: a composite band must stay inside a fixed window of width ≈ π − W.
- So there is a **trade-off** inside the whole family: composite window ≈ π − W, and constituent bandwidth ≤ W/2.

## Question and why it could be significant
- In nature a bound state (a proton, an atom) can move at any speed below c, as fast as its parts. On a lattice this is
  not automatic. If coins exist whose window is wide enough for composites to keep up with fast constituents, P1b
  reopens with a concrete target. If this search finds none, that is evidence (not a proof) against fast composite
  matter in this family. (v2: a local search cannot prove a no-go, and no interaction is defined here, so the window is
  only a necessary condition for a bound state.)
- P1 capped its gap objective at 0.2 × 1.5 = 0.30, so it never searched for wide windows. Its best certified K = 0 gap
  with fast constituents was 0.28 (ss).
- Prior work: two-particle bound states in interacting quantum walks (Ahlbrecht et al., NJP 14, 073050 (2012),
  "Molecular binding in interacting quantum walks"); slow lattice doublons with hopping ~J²/U (Winkler et al.,
  Nature 441, 853 (2006)). New here is only the K-independent window from U(k + R) = −U(k) and the family-wide search.

## Hypothesis and bars (registered, v2)
- Equal composite and constituent bandwidth caps need π − W = W/2, so W = 2π/3 and a window of **π/3 ≈ 1.047**.
  This compares two upper bounds, so it is a **sufficient** condition for "composites can keep up", not a necessary one.
- **H-W PASS:** at least one coin, in any σ, with
  - **certified all-K window** ≥ π/3: window = π − (W_a + W_b)/2, with W_s the arc of spec(U_s(k)²) on the n = 96 grid
    plus 4π/96 (phases of U² are 2-Lipschitz in the inf-norm; review MUST-FIX 4). This bounds the gap at every K.
  - the P1 speed bars at n = 8 (as P1 certification and the P1 calibration): v_rms ≥ the calibration median per sector,
    cone slope ≥ 0.25 per sector.
- **Otherwise: "not found by this search".** There is no FAIL bar and no no-go claim (v2: the v1 bar 0.6 was not
  derived and P1 data suggest the search would beat it).
- Always reported (descriptive): per coin the certified window, W/2, v_rms, v_max, the certified K = 0 gap; the
  frontier = best ratio window / (W_max/2) per v_rms bin.

## Method
- Reuse P1 code unchanged except the objective: `F = min(gap_sur / 1.05, v_rms/bar, cone/0.25)`, each term capped
  at 1.5. F ≥ 1 means every bar is met.
- Arm A: evolution strategy, 3 σ × 4 flat starts × 4 directions, 3000 evaluations each (as P1). New seeds
  (offset +50000 from P1), so it is not a replay.
- Arm B (straight lines R_h exp(iεH), ε = 0.05 … 1.0, 10 seeds per (σ, h)): kept for comparability with P1 only. It is
  not an informative baseline (in P1 no line coin that met the speed bars had a positive surrogate gap).
- Certification: every restart's final coin and the 3 kept coins with the widest surrogate gap among those that met the
  fast speed measure (n = 6); speeds re-measured at n = 8; the n = 96 certificates only if the n = 8 speed bars are met.
- Controls: the P1 calibration random coins (medians); flat coins R_h (gap ≈ π, speed 0) as the end point
  of the trade-off.
- Compute: 12 worker processes at 1 thread each, beside the last L2 run. Outputs in ignored `runs/P1W_composite/`.

## What would break a PASS (for the break-it review)
- Speeds measured at n = 8 only → re-check at n = 16 and other shifts.
- The certificate itself → an independent re-implementation at n = 96 and a finer n.
- The window is only necessary for a bound state → a PASS coin goes to P1b (with an interaction) before any claim.

## Result (2026-12-14, run 14:15–19:15 local)
- Search: 48 restarts (arm A) and 120 lines (arm B), rc 0. Certification: 87 candidates, 19 distinct coins met the n = 8
  speed bars and got the n = 96 certificates (all of them ss except 4 vv; no vs coin met the speed bars).
- Best certified all-K window: **ss 1.0434**, vv 0.7964, vs none. Bar π/3 = 1.0472. n_wide = 0 in every σ.
- **H-W: NOT FOUND by this search (not a no-go).** The best ss coin misses the bar by 0.004 (0.4 %).
- Descriptive: best ss coin W_cert = 2.098 (of which 4π/96 = 0.131 is grid slack), certified K = 0 gap 1.058;
  frontier ratio window/(W_max/2) ≈ 0.99 for ss, 0.68 for vv. Five distinct ss coins have certified windows 1.028–1.043.
- Reading: the miss is smaller than the grid slack, so a finer grid could decide it. That is a new test (H-W2,
  registered separately before any run); this H-W verdict stays NOT FOUND.
