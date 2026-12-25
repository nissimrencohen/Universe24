"""One 10-slot set: can a degree-3 momentum-conserving gate change counts per (site, direction)? usage: INDEX... CAP_S"""
import sys, itertools, time
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import csr_matrix
from mom3_dim import *
H = [int(PERM[a][0]) for a in range(16)]
CLASS = {}                                                   # outputs grouped by (site, direction): equal momentum, equal end
for a in range(16):
    lab = m.labels[SLOT[a]]; CLASS.setdefault((lab[0], tuple(P[SLOT[a]])), []).append(a)
assert sorted(map(len, CLASS.values())) == [2]*8
SETS = [(0,)+r for r in itertools.combinations(range(1, 16), 9)]
def solve(J, cap, control=False):
    A, b, T = system(J); n = len(T); N = 1024                 # variables: n coefficients, N values of f
    rows = np.zeros((N, n+N)); rhs = np.zeros(N)
    Tloc = [sum(1 << J.index(i) for i in range(16) if t >> i & 1) for t in T]
    for x in range(N):
        for j, t in enumerate(Tloc):
            if t & x == t: rows[x, j] = 1
        rows[x, n+x] = -1; rhs[x] = -(x & 1)                  # y - sum c = linear part (slot J[0] = 0)
    cons = [LinearConstraint(csr_matrix(rows), rhs, rhs)]
    if not control:
        cons.append(LinearConstraint(csr_matrix(np.hstack([A, np.zeros((len(A), N))])), b, b))
    obj = np.zeros(n+N)
    for w, pl in zip(REPS, PULL):
        for key, outs in CLASS.items():
            if any(w >> SLOT[a] & 1 for a in outs): continue
            for a in outs: obj[n+sum(1 << p for p in range(10) if pl[a] >> J[p] & 1)] -= 1
    lb = np.concatenate([np.full(n, -8.0), np.zeros(N)]); ub = np.concatenate([np.full(n, 8.0), np.ones(N)])
    integ = np.concatenate([np.zeros(n), np.ones(N)])
    r = milp(obj, constraints=cons, bounds=Bounds(lb, ub), integrality=integ, options={'time_limit': cap})
    return r
if __name__ == '__main__':
    cap = float(sys.argv[-1])
    for i in map(int, sys.argv[1:-1]):
        J = SETS[i]; A, b, T = system(J); d = len(T) - np.linalg.matrix_rank(A.astype(float)); t = time.time()
        r = solve(J, cap)
        print(f'set {i} dim {d}: status {r.status} ({r.message[:40]}) max exchange {None if r.x is None else -r.fun} bound {getattr(r, "mip_dual_bound", None)} {time.time()-t:.0f}s', flush=True)
