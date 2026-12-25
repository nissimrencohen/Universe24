"""Fit the histories of sound.py: rho_k(t)/rho_k(0) = a + exp(-g t)((1-a) cos(w t) + s sin(w t))."""
import json, sys
from pathlib import Path
import numpy as np
from scipy.optimize import least_squares

KS = ((1, 0, 0), (0, 1, 1), (1, 1, 1))


def model(q, t):
    a, g, w, s = q
    return a + np.exp(-g * t) * ((1 - a) * np.cos(w * t) + s * np.sin(w * t))


def fit(y, k):
    t = np.arange(len(y))
    best = None
    for c in (0.15, 0.25, 1 / 3, 0.45, 0.55):
        for g in (0.05, 0.3):
            r = least_squares(lambda q: model(q, t) - y, [0.0, g * k * k, c * k, 0.0],
                              bounds=([-1, 0, 0, -1], [1, 1, 2, 1]), x_scale=[0.5, k * k, k, 0.5])
            if best is None or r.cost < best.cost:
                best = r
    return best.x, float(np.sqrt(2 * best.cost / len(y)))


for f in sorted((Path(__file__).resolve().parents[1] / 'runs' / 'sound').glob('*.json')):
    d = json.loads(f.read_text())
    h = np.array(d['hist'])
    out = []
    for i, n in enumerate(KS):
        k = 2 * np.pi * float(np.linalg.norm(n)) / d['L']
        (a, g, w, s), rms = fit(h[:, i] / h[0, i], k)
        out.append(f'{"".join(map(str, n))}: c={w / k:.4f} a={a:+.2f} g={g:.2e} rms={rms:.3f}')
    print(f.stem, f'T={len(h) - 1}', ' | '.join(out))
