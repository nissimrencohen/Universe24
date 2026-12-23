"""Checks for THEOREM_LOCAL_blocking.md. Prints one line."""
import p1w_search  # noqa: F401
import numpy as np
from d4_delay import step, pair_or, check, TAB, Z, DISP

ZG = [TAB[Z][g] for g in range(48)]
assert all(np.array_equal(DISP[g], DISP[ZG[g]]) for g in range(48))


def P(x):
    return (x.reshape(48, -1).sum(1)[:, None] * DISP).sum(0)


check()
rng = np.random.default_rng(5)
n = bad_b = bad_supp = bad_p = changed_p = 0
for L in (3, 4, 5, 7):
    for _ in range(20):
        x = (rng.random((48, L, L, L)) < rng.random()).astype(np.uint8)
        cap, free, b = x, x, pair_or(x)
        for t in range(3 * L):
            prev = cap
            cap, free, b = step(cap), step(free, free=True), step(b, free=True)
            d0, d1 = prev & prev[ZG], cap & cap[ZG]
            n += 1
            bad_b += not np.array_equal(pair_or(cap), b)
            bad_supp += not np.array_equal(cap.any(0), free.any(0))
            dP = P(cap) - P(prev)
            bad_p += not np.allclose(dP, (P(d1) - P(d0)) / 2)   # d counted once per pair
            changed_p += bool(np.any(dP))
print(f'updates={n} b_not_free={bad_b} support_differs_from_free={bad_supp} dP_not_in_d={bad_p} updates_with_dP={changed_p}')
