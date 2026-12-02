"""Universe24-Q: a single-particle quantum walk on the Universe24 lattice and 2O labels.

SEPARATE RESEARCH LAW. Not the repository's capacity-scatter48 law, not run by its
Engine, and its results must never be pooled with that law (AGENTS.md rule).

State: psi[g, x] complex, g in the 48 elements of 2O, x in the periodic L-cube.
One update U = S . C:
  C (coin, on-site):   psi'(g) = sum_s c(s) psi(g s)      (right convolution in C[2O])
  S (shift):           psi'(g T, x + n_g) = psi(g, x)       (the repo's free transport)
C commutes with the joint left 2O action A_k (cube rotation + label k*g), so U is
2O-covariant. U is unitary iff C is. C = identity reproduces the classical free
transport exactly (the classical shadow).
"""
from __future__ import annotations
from functools import lru_cache
import numpy as np
from universe24.model import G, TAB, FRAMES, TURN

N_LABELS = 48
INV = np.array(G.inverses)
CENTRAL = G.central


def right_rep(s):
    """48x48 permutation matrix of (R_s psi)(g) = psi(g s)."""
    M = np.zeros((48, 48))
    for g in range(48):
        M[g, TAB[g][s]] = 1
    return M


def left_perm(k):
    """index map for label part of A_k: new[k g] = old[g]."""
    return np.array([TAB[k][g] for g in range(48)])


@lru_cache(maxsize=1)
def conjugacy_classes():
    seen, classes = set(), []
    for s in range(48):
        if s in seen:
            continue
        cls = sorted({TAB[TAB[k][s]][INV[k]] for k in range(48)})
        seen.update(cls); classes.append(tuple(cls))
    return tuple(classes)


@lru_cache(maxsize=1)
def isotypic_projectors():
    """Numerical central idempotents of C[2O] in the right regular representation."""
    rng = np.random.default_rng(0)
    Z = sum(w * sum(right_rep(s) for s in cls) for w, cls in zip(rng.normal(size=8), conjugacy_classes()))
    Z = (Z + Z.T) / 2
    vals, vecs = np.linalg.eigh(Z)
    groups, start = [], 0
    for i in range(1, 49):
        if i == 48 or abs(vals[i] - vals[start]) > 1e-8:
            groups.append(vecs[:, start:i]); start = i
    return [V @ V.T for V in groups]


def characters():
    """chi_rho(s) = (48/d) P_rho[e, s]; recognised exactly as a + b*sqrt(2) with small integers."""
    out = []
    for P in isotypic_projectors():
        d = int(round(np.sqrt(np.trace(P))))
        raw = [48 / d * P[0, s] for s in range(48)]
        exact = []
        for x in raw:
            best = min(((a, b) for a in range(-4, 5) for b in (-1, 0, 1)), key=lambda ab: abs(ab[0] + ab[1] * 2**.5 - x))
            if abs(best[0] + best[1] * 2**.5 - x) > 1e-8:
                raise ArithmeticError('character not in Z[sqrt2]')
            exact.append(best)
        out.append((d, exact))
    return out


def coin_from_function(c):
    """C = sum_s c[s] R_s as a 48x48 complex matrix."""
    C = np.zeros((48, 48), dtype=complex)
    for g in range(48):
        for s in range(48):
            C[g, TAB[g][s]] += c[s]
    return C


def central_phase_coin(phases):
    """C = sum_rho phase_rho P_rho; exact over Q(sqrt2, i) when phases are in {1,i,-1,-i}."""
    return sum(p * P for p, P in zip(phases, isotypic_projectors()))


def random_covariant_coin(seed):
    """exp(iH), H = sum c_s R_s Hermitian (c_{s^-1} = conj c_s): generic covariant unitary."""
    rng = np.random.default_rng(seed)
    c = rng.normal(size=48) + 1j * rng.normal(size=48)
    c = (c + np.conj(c[INV])) / 2
    H = coin_from_function(c)
    w, V = np.linalg.eigh((H + H.conj().T) / 2)
    return (V * np.exp(1j * w)) @ V.conj().T


def step(psi, C):
    """psi shape (48, L, L, L) complex."""
    L = psi.shape[1]
    mixed = (C @ psi.reshape(48, -1)).reshape(psi.shape)
    out = np.empty_like(mixed)
    for g in range(48):
        d = FRAMES[g]
        axis = next(i for i in range(3) if d[i])
        out[TAB[g][TURN]] = np.roll(mixed[g], d[axis], axis=axis)
    return out


def act(psi, k):
    """Joint 2O action: (A_k psi)(k g, R_k x) = psi(g, x), coordinates mod L."""
    L = psi.shape[1]
    R = np.array(G.rotations[k])
    xyz = np.indices((L, L, L)).reshape(3, -1)
    dest = (R @ xyz) % L
    out = np.empty_like(psi)
    perm = left_perm(k)
    for g in range(48):
        out[perm[g]][tuple(dest)] = psi[g][tuple(xyz)]
    return out
