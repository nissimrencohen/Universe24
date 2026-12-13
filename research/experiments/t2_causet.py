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
