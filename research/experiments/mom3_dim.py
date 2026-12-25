"""Degree-3 momentum gates on the 16-slot edge: dimension of the linear solution space per 10-slot input set."""
import io, contextlib, sys, itertools, collections
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'runs' / 'momentum_local'))
with contextlib.redirect_stdout(io.StringIO()):
    import momentum_gate as m
PERM, P = m.PERM, m.P
SLOT = [int(PERM[a][0]) for a in range(16)]                  # the slot a.0
assert sorted(SLOT) == list(range(16))
W = [np.concatenate([[1], P[SLOT[a]]]) for a in range(16)]   # number and momentum weight of output a.0
def pull(a, w): return sum(1 << i for i in range(16) if w >> int(PERM[a][i]) & 1)      # a^-1 w
REPS = sorted({min(sum(1 << int(PERM[a][i]) for i in c) for a in range(16)) for k in (2, 3) for c in itertools.combinations(range(16), k)})
PULL = [[pull(a, w) for a in range(16)] for w in REPS]
def system(J):
    """rows A c = b over coefficients c_T (2 <= |T| <= 3, T in J); lone words are unchanged (f(e_j) = [j = 0])."""
    T = [sum(1 << J[p] for p in c) for k in (2, 3) for c in itertools.combinations(range(len(J)), k)]
    T = np.array(T); A = []; b = []
    for w, pl in zip(REPS, PULL):
        V = np.array(pl)
        inc = ((T[None, :] & V[:, None]) == T[None, :]).astype(np.int64)      # (16, unknowns)
        lin = np.array([v & 1 for v in pl])                                    # linear part of f: slot 0
        for r in range(4):
            wt = np.array([W[a][r] for a in range(16)])
            want = sum(W[a][r] for a in range(16) if w >> SLOT[a] & 1)          # conserved quantity of w
            A.append(wt @ inc); b.append(want - wt @ lin)
    return np.array(A), np.array(b), T
if __name__ == '__main__':
    others = [i for i in range(16) if i != 0]; dims = collections.Counter(); infeas = 0
    for rest in itertools.combinations(others, 9):
        J = (0,) + rest; A, b, T = system(J)
        r = np.linalg.matrix_rank(A.astype(float)); r2 = np.linalg.matrix_rank(np.column_stack([A, b]).astype(float))
        if r2 > r: infeas += 1
        else: dims[len(T) - r] += 1
    print(f'10-slot sets 5005: linearly infeasible {infeas}; solution-space dimensions {dict(sorted(dims.items()))}')
