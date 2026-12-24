"""Claim: on every state, d (doubly occupied pairs) moves by a permutation that depends only on u (pair occupation).
Checked on model.sector_map with fully random states: (1) the formula, (2) d of a union = union of d's."""
import random
import numpy as np
from universe24 import model as M
import background as G


def ud(bits):
    return np.array([bits[r] | bits[G.MATE[r]] for r in G.PAIRS]), np.array([bits[r] & bits[G.MATE[r]] for r in G.PAIRS])


def formula(u, d, L):
    """u, d: arrays (24, L^3). new d from d by a map built from u alone."""
    out = np.zeros_like(d)
    at = {r: i for i, r in enumerate(G.PAIRS)}
    for i, r in enumerate(G.PAIRS):
        for s in np.flatnonzero(u[i]):
            x = np.unravel_index(s, (L, L, L))
            y = int(np.ravel_multi_index(tuple((int(x[k]) + G.F[r][k]) % L for k in range(3)), (L, L, L)))
            held = u[at[G.PARTNER[r]], y]                  # partner pair present (its d does not matter)
            j, site = (at[G.KEEP[r]], s) if held else (at[G.FREE[r]], y)
            assert not out[j, site] or not d[i, s], 'not a permutation'
            out[j, site] |= d[i, s]
    return out


rng = np.random.default_rng(5)
bad_formula = bad_union = steps = 0
for trial in range(300):
    L = int(rng.choice((3, 4, 5))); p = float(rng.uniform(0.05, 0.95))
    bits = (rng.random((48, L**3)) < p).astype(int)
    for t in range(6):
        u, d = ud(bits)
        new = M.sector_map(bits + 1, L) - 1
        bad_formula += not np.array_equal(ud(new)[1], formula(u, d, L))
        # same u, d split into two random halves: the two results must add up
        part = d & (rng.random(d.shape) < 0.5)
        outs = []
        for dd in (part, d - part):
            b = np.zeros_like(bits)
            for i, r in enumerate(G.PAIRS):
                b[r] = u[i]; b[G.MATE[r]] = dd[i]
            outs.append(ud(M.sector_map(b + 1, L) - 1)[1])
        bad_union += not np.array_equal(outs[0] + outs[1], ud(new)[1])
        bits = new; steps += 1
print(f'formula_mismatch={bad_formula}/{steps} union_mismatch={bad_union}/{steps}')
