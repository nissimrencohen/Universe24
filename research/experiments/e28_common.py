"""shared helpers for N5 (no scipy)."""
import numpy as np
import e17_universal_cone as E17
from qca.dispersion import clusters


def adj_gaps(p):
    cl = clusters(E17.coin(p[:48]))
    if len(cl) != 18:
        return None
    w = np.sort(np.mod([k['omega'] for k in cl], 2 * np.pi))
    return np.diff(np.concatenate([w, [w[0] + 2 * np.pi]]))


def fd(f, p, h=1e-6):
    cols = []
    for a in range(len(p)):
        e = np.zeros_like(p); e[a] = h
        fp, fm = f(p + e), f(p - e)
        if fp is None or fm is None:
            return None
        cols.append((fp - fm) / (2 * h))
    return np.array(cols).T
