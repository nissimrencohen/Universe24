"""Can a degree-3 covariant N,P-conserving edge permutation with D0 a junta on V move b?  (PREREG_LOCAL_minfix.md)
Imports the cloud's momentum_gate / momentum_junta from research/runs/momentum_local. One line per run."""
import itertools, json, sys, time
from pathlib import Path
HERE = Path(__file__).resolve().parents[1] / 'runs' / 'momentum_local'
sys.path[:0] = [str(HERE), str(Path(__file__).resolve().parents[2])]
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
import momentum_gate as m, momentum_junta as J

kz = m.STAB.index(m.G.central)
Zb = [int(v) for v in m.PERM[kz]]
PAIRS = sorted({tuple(sorted((i, Zb[i]))) for i in range(16)})
assert len(PAIRS) == 8


def solve(V, limit, C=None):
    """unknowns = integer coefficients of D0 (degree <= 3); 0 <= w0 + D0 <= 1; fill an empty class 0."""
    C = J.C if C is None else C
    pos = {v: i for i, v in enumerate(V)}
    cols = [J.mi[c] for k in range(4) for c in itertools.combinations(V, k)]
    n, N = len(V), 1 << len(V)
    pts = np.array([[(w >> i) & 1 for i in range(n)] for w in range(N)])
    E = np.stack([pts[:, [pos[v] for v in J.monos[c]]].prod(1) if J.monos[c] else np.ones(N) for c in cols], 1)
    Cv = C[:, cols]; Cv = Cv[np.any(Cv, 1)]
    Cv = np.unique(Cv, axis=0)                               # exact integer rows (SVD rows gave a false 'infeasible')
    assert np.array_equal(Cv, np.rint(Cv))
    w0 = pts[:, pos[0]].astype(float)
    empty = (pts[:, pos[0]] == 0) & (pts[:, pos[Zb[0]]] == 0)
    res = milp(-E[empty].sum(0), integrality=np.ones(len(cols)), bounds=Bounds(-20, 20),
               constraints=[LinearConstraint(Cv, 0, 0), LinearConstraint(E, -w0, 1 - w0),
                            LinearConstraint(E[empty].sum(0)[None], 0, np.inf)],
               options={'time_limit': limit})
    out = dict(unknowns=len(cols), status=int(res.status), message=res.message,
               best=None if res.x is None else float(-res.fun))
    if res.x is not None and out['best'] > 0.5:
        x = np.rint(res.x)
        y = w0 + E @ x
        assert np.allclose(C[:, cols] @ x, 0) and np.isin(y, (0, 1)).all()
        out['delta'] = (E @ x).astype(int).tolist()
    return out


if __name__ == '__main__':
    size, limit, cap = int(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3])
    first = [p for p in PAIRS if 0 in p][0]
    rest = [p for p in PAIRS if p != first]
    out = HERE / f'milp_int_{size}.jsonl'
    t0, tally = time.time(), {}
    for combo in itertools.combinations(rest, size // 2 - 1):
        if time.time() - t0 > cap:
            tally['not_run'] = tally.get('not_run', 0) + 1
            continue
        V = tuple(sorted(sum(combo, first)))
        t = time.time()
        r = solve(V, limit)
        key = ('MOVES_B' if (r['best'] or 0) > 0.5 else
               'proven_no' if r['status'] == 0 else 'undecided')
        tally[key] = tally.get(key, 0) + 1
        with out.open('a') as f:
            f.write(json.dumps(dict(V=V, key=key, s=round(time.time() - t, 1), **r)) + '\n')
    print(f'size={size} {tally} seconds={time.time() - t0:.0f}')
