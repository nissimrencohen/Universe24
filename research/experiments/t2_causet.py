"""T2 (PREREG_TOP5_cloud.md): causal-set sprinkling in an Alexandrov interval; Myrheim-Meyer dimension;
smeared Benincasa-Dowker d'Alembertian in 4D; everpresent-Lambda toy.  Usage: python t2_causet.py [mm|bd|lam]"""
import json, sys, time
import numpy as np
from math import gamma, sqrt

from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / 'runs' / 'T2_causet'


def log(*a):
    print(time.strftime('%H:%M:%S'), *a, flush=True)


def sprinkle(N, d, rng):
    """uniform points in the Alexandrov interval between (-1,0) and (1,0) in d spacetime dims."""
    out = np.empty((0, d))
    while len(out) < N:
        t = rng.uniform(-1, 1, 4 * N)
        x = rng.uniform(-1, 1, (4 * N, d - 1))
        r = np.sqrt((x ** 2).sum(1))
        ok = (r < 1 - np.abs(t)) & (r <= 1)
        out = np.vstack([out, np.column_stack([t[ok], x[ok]])])
    return out[:N]


def related(P, Q):
    """matrix [i,j]: P_i strictly precedes Q_j (timelike or null, future-directed)."""
    dt = Q[None, :, 0] - P[:, None, 0]
    dx2 = ((Q[None, :, 1:] - P[:, None, 1:]) ** 2).sum(2)
    return (dt > 0) & (dt * dt >= dx2)


def ordering_fraction(X, block=1000):
    N = len(X); R = 0
    for i in range(0, N, block):
        R += int(related(X[i:i + block], X).sum())
    return R / (N * (N - 1) / 2)


def mm_dim(r):
    f = lambda d: gamma(d + 1) * gamma(d / 2) / (2 * gamma(3 * d / 2)) - r
    lo, hi = 1.01, 10.0
    for _ in range(100):
        mid = (lo + hi) / 2
        if f(lo) * f(mid) <= 0:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2


def run_mm():
    out = {}
    for d in (4, 2):
        dims = []
        for sd in range(5):
            X = sprinkle(30000, d, np.random.default_rng(100 * d + sd))
            dims.append(mm_dim(ordering_fraction(X)))
            log('d', d, 'seed', sd, 'MM dim', round(dims[-1], 4))
        out[d] = {'dims': dims, 'mean': float(np.mean(dims)), 'sd': float(np.std(dims, ddof=1))}
    return out


if __name__ == '__main__':
    OUT.mkdir(parents=True, exist_ok=True)
    mode = sys.argv[1]
    if mode == 'mm':
        r = run_mm()
        (OUT / 'mm.json').write_text(json.dumps(r, indent=1) + '\n')
        log(r)


def f_bd(n, eps):
    a = eps / (1 - eps)
    return (1 - eps) ** n * (1 - 9 * a * n + 8 * a ** 2 * n * (n - 1) - (4 / 3) * a ** 3 * n * (n - 1) * (n - 2))


def run_bd(N=30000, ntest=40):
    V = np.pi * 2 ** 4 / 24; rho = N / V
    res = {}
    for sd in range(5):
        X = sprinkle(N, 4, np.random.default_rng(400 + sd))
        tau = np.sqrt(np.maximum((X[:, 0] + 1) ** 2 - (X[:, 1:] ** 2).sum(1), 0))
        r = np.sqrt((X[:, 1:] ** 2).sum(1))
        cand = np.where((r < 0.25) & (X[:, 0] > 0.0) & (X[:, 0] < 0.5))[0]
        pick = cand[np.linspace(0, len(cand) - 1, ntest).astype(int)]
        rows = []
        for i in pick:
            x = X[i]
            P = X[related(X, x[None])[:, 0]]
            M = related(P, P)
            n = M.sum(1)
            del M
            for eps in (0.1, 0.03):
                w = eps * f_bd(n, eps); pre = 4 / np.sqrt(6) * np.sqrt(eps * rho)
                b1 = pre * (-1 + w.sum())
                bt = pre * (w * (P[:, 0] - x[0]) ** 2).sum()
                bz = pre * (w * (P[:, 1] - x[1]) ** 2).sum()
                S = eps * rho * np.pi * tau[i] ** 4 / 24
                rows.append({'eps': eps, 'S': float(S), 'B1': float(b1), 'Bt2': float(bt), 'Bz2': float(bz), 'm': int(len(P))})
        res[sd] = rows
        log('seed', sd, {e: [round(np.mean([r[k] for r in rows if r['eps'] == e]), 3) for k in ('S', 'B1', 'Bt2', 'Bz2')] for e in (0.1, 0.03)})
    return res


if __name__ == '__main__' and sys.argv[1] == 'bd':
    OUT.mkdir(parents=True, exist_ok=True)
    r = run_bd()
    (OUT / 'bd.json').write_text(json.dumps(r, indent=1) + '\n')
    for e in (0.1, 0.03):
        m = [np.mean([x['B1'] for x in r[s] if x['eps'] == e]) for s in r]
        log('eps', e, 'B1 seed means', np.round(m, 3), 'mean', round(float(np.mean(m)), 4), 'SE', round(float(np.std(m, ddof=1) / np.sqrt(5)), 4))
