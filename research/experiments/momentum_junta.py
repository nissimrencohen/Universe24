"""Coefficient-level conservation restricted to juntas (PREREG_momentum.md)."""
import itertools, collections, numpy as np
import momentum_gate as m
monos = [c for d in range(4) for c in itertools.combinations(range(16), d)]
mi = {c: i for i, c in enumerate(monos)}
C = np.zeros((4*len(monos), len(monos)))
for a in range(16):
    # D_c(w) = D_0(k^-1 w): monomial S in D_0 becomes monomial k(S) in D_c, c = PERM[a][0]
    c = m.PERM[a][0]; weight = [1, *m.P[c]]
    for j, mono in enumerate(monos):
        t = mi[tuple(sorted(int(m.PERM[a][i]) for i in mono))]
        for r in range(4): C[r*len(monos)+t, j] += weight[r]
def null(V):
    cols = [mi[c] for d in range(4) for c in itertools.combinations(V, d)]
    u, s, vt = np.linalg.svd(C[:, cols][np.any(C[:, cols], 1)], full_matrices=False)
    return cols, vt[s < 1e-9*max(s[0], 1)].T
if __name__ == '__main__':
    for size in range(4, 13):
        dims = collections.Counter(null(V)[1].shape[1] for V in itertools.combinations(range(16), size))
        print(size, dict(sorted(dims.items())), flush=True)
