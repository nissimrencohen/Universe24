# C2b premise check: inverse Anderson at flat coins of U24-Q (another law, not capacity-scatter48)

Not preregistered: a structural check done before spending the planned CPU time. Not independently reviewed.

**Found** (`experiments/c2b_flatcoins.py`): 16 single-element coins delta_s have k-independent spectrum (flat bands).
176 multi-term coins delta_s * u (u a unitary function of one other element r) are flat too.
In every one of them the real-space hopping graph from any basis state is finite (8, 16 or 48 states).

**Consequence (argument, not only numerics).** On-site phase or potential disorder multiplies U by a diagonal
matrix, which keeps the zero pattern. So each finite block stays invariant: for these coins, at any disorder
strength, a state never leaves its block. Inverse Anderson (disorder delocalises) is impossible there. The planned
20 CPU-h run near these points was not started.

**Not covered:** flat coins outside this family; disorder that changes the coin from site to site (it breaks the
zero pattern); coins near but not at a flat point.
