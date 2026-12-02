# One-page mental model of Universe24 (INFERRED from code at `0426970`, checked by experiments)

## The arithmetic every channel runs

Each node of a periodic L×L×L cube holds 48 **channels**, labelled by the 48
elements of the binary octahedral group 2O (unit quaternions double-covering
the 24 cube rotations). Each channel keeps three integers `(a, b, r)`:
`b` is "now", `a` is "previous", `r` a carry in 0..5. One update, for every
channel at once, reading only the old snapshot:

```
u            = fixed cubic polynomial of neighbouring b's (672 monomials, target + ≤1 face edge)
ell, r_next  = divmod(2*u + r, 6)
a_next, b_next = b, ell - a
```

This is a second-order "leapfrog" recurrence, so it is exactly invertible:
given `(a_next, b_next, r_next)` you recover `b = a_next`, then `u`, then `r`
and `a`. Reversibility therefore holds for *any* integer polynomial `u` that
reads only `b`. It is a property of the scheme, not evidence about physics.

## What the one built-in law actually does (the Boolean sector)

The polynomial is chosen so that, when `b = 1 + z` with `z ∈ {0,1}`
("occupied or empty") and `a` is prepared as the previous step's value, the
recurrence reduces to a **reversible cellular automaton on 48·L³ bits**:

1. **Edge stage.** The bits are partitioned into *quartets*, each holding two slots at node x and two at a neighbour.
   If exactly 3 of the 4 slots are occupied, the quartet is held. Otherwise its 4 bits rotate cyclically, so every bit crosses the edge.
2. **Onsite turn.** A fixed relabelling of the 48 channels at each node changes which face each bit will use next.

The arithmetic is then trivial: `r` never changes, `a,b ∈ {1,2}`, integers stay at 2 bits, and every click is class C0.
"Capacity feedback" means exactly one thing: rule 1's hold on 3-occupied quartets.

**Free transport** is the same automaton without the hold. Then every bit is an independent carrier.
It hops one edge per update, cycles through the three body axes (net displacement R_g(1,1,1) per 3 updates), and returns after 6 turns.
On L=7 the whole state returns after 42 updates (VERIFIED). The capacity law differs from free transport only where 3-occupied quartets occur.

## Architecture map

| Layer | Files | Role |
| --- | --- | --- |
| Group algebra | `algebra/group_2o.py`, `algebra/coupling.py` | Exact 2O quaternions, cube rotations, routing tables |
| Engine | `core/engine.py`, `core/tensor.py`, `core/lattice.py` | Generic exact Rule3 on any validated tensor (int64 with exact Python-int fallback); staged inverse |
| Contracts | `core/symmetry.py`, `core/reciprocity.py`, `core/reversors.py` | 2O covariance certificate (mandatory), reciprocity check, audit reversors |
| Model | `model.py` | The one law: quartet gate + onsite turn compiled into 672 monomials; preparations (burst/pulse/vacuum/arbitrary) |
| System | `system/bundle.py`, `runtime.py`, `decoder.py`, `checks.py` | Immutable hashed bundles, run + full replay + rewind, click decoding, scalar oracle smoke |
| Observation | `observer.py`, `board.py`, `node.py`, `load.py` | Passive click reader, calibrated reconstruction, HTML board, face/node views, load/concentration metrics |
| CLI | `runtime.py` (`python -m universe24`) | status, prepare, prepare-model, run, verify, observe-clicks, board |

## The three quantities not to confuse (repo is careful here; so are we)

* **Q** = number of occupied slots, conserved exactly. It is a count, not energy.
* **Integer bits**: always 2 in this sector, so traffic never makes arithmetic "heavier".
* **CPU work**: a fixed schedule of 672 monomials, 1,440 factor reads and 48 divmods per node per update, independent of occupation.
  Measured Engine time is ≈0.026 s per update at L=7 on this host.

So the code makes no link between "load" and "computational cost", and the repo says so explicitly.
