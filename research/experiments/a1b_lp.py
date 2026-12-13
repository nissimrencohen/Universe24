"""A1b (qca/PREREG_D6_step7.md amendment): LP relaxation of isotropic spinor k^2 nulling under the 0.25 gap rule.
Needs scipy (scratch env). Usage: python a1b_lp.py <c> -> runs/A1_loggas/lp_c<c>.json"""
import json, sys, time
from pathlib import Path
import numpy as np
from scipy.optimize import linprog, minimize

OUT = Path(__file__).resolve().parents[1] / 'runs' / 'A1_loggas'
TYPES = ['a', 'a', 'b', 'b', 'g', 'g', 'g', 'g']          # E1/2 x2, E5/2 x2, G3/2 x4
PAIRS = [(i, j) for i in range(8) for j in range(i + 1, 8) if {TYPES[i], TYPES[j]} != {'a', 'b'}]


def infeas(w, c):
    """phase-I LP: min sum of slacks on the gradient equations; 0 iff feasible."""
    rs = np.array([2 / 3 - 2 * c * c if t in 'ab' else 4 / 3 - 4 * c * c for t in TYPES])
    nP = len(PAIRS)
    Ar = np.zeros((8, nP)); Ag = np.zeros((8, nP))
    for k, (i, j) in enumerate(PAIRS):
        ct = 0.5 / np.tan((w[i] - w[j]) / 2)
        Ar[i, k] = Ar[j, k] = 1
        Ag[i, k] = ct; Ag[j, k] = -ct
    # variables: S (nP), slack+ (8), slack- (8)
    A = np.hstack([np.vstack([Ar, Ag]), np.vstack([np.zeros((8, 16)), np.hstack([np.eye(8), -np.eye(8)])])])
    b = np.concatenate([rs, np.zeros(8)])
    cost = np.concatenate([np.zeros(nP), np.ones(16)])
    r = linprog(cost, A_eq=A, b_eq=b, bounds=(0, None), method='highs')
    return r.fun / rs.sum() if r.status == 0 else np.inf


def mingap(w):
    s = np.sort(np.mod(w, 2 * np.pi)); return np.diff(np.concatenate([s, [s[0] + 2 * np.pi]])).min()


def sample(rng):
    while True:
        w = np.concatenate([[0], rng.uniform(0, 2 * np.pi, 7)])
        if mingap(w) >= 0.25:
            return w


def main(c, nsamp=200000):
    OUT.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(int(c * 1e4))
    best = []
    for _ in range(nsamp):
        w = sample(rng); f = infeas(w, c)
        best.append((f, w))
        if f < 1e-10:
            break
    best.sort(key=lambda t: t[0])
    found = best[0][0] < 1e-10
    pen = lambda x: infeas(np.concatenate([[0], x]), c) + 1e3 * max(0, 0.25 - mingap(np.concatenate([[0], x])))
    polished = []
    if not found:
        for f0, w0 in best[:20]:
            r = minimize(pen, w0[1:], method='Nelder-Mead', options={'maxiter': 4000, 'xatol': 1e-9, 'fatol': 1e-12})
            polished.append(float(r.fun))
    res = {'c': c, 'samples': len(best), 'feasible_found': bool(found), 'best_infeas_sampled': float(best[0][0]),
           'best_w': best[0][1].tolist(), 'best_mingap': float(mingap(best[0][1])),
           'polished_min_infeas': min(polished) if polished else None}
    print(time.strftime('%H:%M:%S'), json.dumps({k: v for k, v in res.items() if k != 'best_w'}), flush=True)
    (OUT / f'lp_c{c:.4f}.json').write_text(json.dumps(res, indent=1) + '\n')


if __name__ == '__main__':
    main(float(sys.argv[1]))
