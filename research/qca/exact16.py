"""Exact cyclotomic evolution of the tet2 model (d=2) at J = theta = pi/8.

Amplitudes live in Z[zeta16] / 2^k: integer coefficient vectors c[0..7] for
sum c_j zeta^j, zeta = exp(i pi/8), zeta^8 = -1, with one shared exponent k.
D: exp(i pi/8 a_x a_y) per edge = zeta^(sum over edges a_x a_y).
W = exp(i pi/8 X) = [(zeta + zeta^-1) I + (zeta - zeta^-1) X] / 2.
The pi/8 point is non-Clifford (pi/4 would give a Clifford, classically simulable circuit).
"""
import numpy as np


def rot(c, m):
    """multiply every element (rows of c, shape (n, 8)) by zeta^m."""
    m %= 16
    out = np.roll(c, m, axis=1)
    if m < 8:
        out[:, :m] *= -1
    else:
        out = -out
        out[:, : m - 8] *= -1
    return out


def evolve_exact(model, psi0_index, steps):
    """Exact evolution from a computational basis state; returns list of (int array (2^N, 8), k)."""
    N, n = model.N, 2 ** model.N
    signs = np.array([[1 - 2 * ((idx >> (N - 1 - j)) & 1) for j in range(N)] for idx in range(n)])  # a = +1 for label 0
    m = np.zeros(n, dtype=int)
    for x, y, e in model.edges:
        m += signs[:, x] * signs[:, y]
    c = np.zeros((n, 8), dtype=object); c[psi0_index, 0] = 1
    k, out = 0, [(c.copy(), 0)]
    for _ in range(steps):
        c = np.stack([rot(c[i:i + 1], int(m[i]))[0] for i in range(n)])
        for j in range(N):
            bit = 1 << (N - 1 - j)
            lo = np.array([i for i in range(n) if not i & bit]); hi = lo + bit
            p, q = c[lo], c[hi]
            plus = lambda v: rot(v, 1) + rot(v, 15)     # (zeta + zeta^-1) v
            minus = lambda v: rot(v, 1) - rot(v, 15)    # (zeta - zeta^-1) v
            c[lo], c[hi] = plus(p) + minus(q), minus(p) + plus(q)
            k += 1
        out.append((c.copy(), k))
    return out


def norm_exact(c, k):
    """sum |psi|^2 as an exact Z[zeta16] element, compared with 4^k (i.e. norm 1)."""
    acc = np.zeros(16, dtype=object)
    for row in c:
        for j in range(8):
            if row[j]:
                for l in range(8):
                    if row[l]:
                        acc[(j - l) % 16] += row[j] * row[l]
    red = acc[:8] - acc[8:]
    return bool(red[0] == 4 ** k and all(v == 0 for v in red[1:]))


def to_complex(c, k):
    z = np.exp(1j * np.pi * np.arange(8) / 8)
    return (c.astype(complex) @ z) / 2.0 ** k
