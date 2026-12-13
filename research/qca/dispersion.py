"""Momentum-space single-particle step operator of Universe24-Q (SEPARATE RESEARCH LAW, step 1 / F21).

U(k) = P_T . D(k) . C, with D(k) = diag_g exp(-i k.n_g), P_T|g> = |g T>, C a covariant coin (48x48).
Quasi-energy convention: eigenvalue exp(-i omega); group velocity d omega / dk.
Exact identities used (derived in PREREG_D6_step4.md):
  dU/dk_i = -i N'_i U(k),   N' = P_T N P_T^{-1},   N = diag(n_g)
so a non-degenerate band has velocity <psi|N'|psi> (Hellmann-Feynman) and a k=0 cluster with
projector Q splits to first order as the eigenvalues of Q (k.N') Q.
"""
from __future__ import annotations
from functools import lru_cache
import numpy as np
from universe24.model import G, TAB, FRAMES, TURN

INV = np.array(G.inverses)
NVEC = np.array([FRAMES[g] for g in range(48)], dtype=float)          # n_g
PT = np.zeros((48, 48))
for _g in range(48):
    PT[TAB[_g][TURN], _g] = 1
_TINV = INV[TURN]
NPRIME = np.array([NVEC[TAB[h][_TINV]] for h in range(48)])          # N'_h = n_{h T^-1}
ROT = np.array([np.array(G.rotations[q], dtype=float) for q in range(48)])
_Q = np.array(G.quaternions, dtype=float)
QUAT = (_Q[..., 0] + _Q[..., 1] * np.sqrt(2)) / 2                  # (48, 4): w, x, y, z


def left_matrix(q):
    """Lambda_q: |g> -> |q g>."""
    M = np.zeros((48, 48))
    for g in range(48):
        M[TAB[q][g], g] = 1
    return M


LEFT = np.array([left_matrix(q) for q in range(48)])


def U_of_k(k, C):
    """48x48 step operator; k may be shape (3,) or (..., 3) (batched)."""
    k = np.asarray(k, dtype=float)
    ph = np.exp(-1j * (k @ NVEC.T))                                    # (..., 48)
    return PT @ (ph[..., :, None] * C)


def velocities(V):
    """band velocities <psi_b|N'_i|psi_b> for eigenvector columns V (..., 48, nb) -> (..., nb, 3)."""
    w = np.abs(V) ** 2
    return np.einsum('...gb,gi->...bi', w, NPRIME)


@lru_cache(maxsize=1)
def irreps():
    """Characters of the 8 irreps of 2O with names (E1/2 = SU(2) spin-1/2 via the quaternions)."""
    from qca.u24q import characters
    chars = []
    for d, ab in characters():
        chars.append((d, np.array([a + b * np.sqrt(2) for a, b in ab])))
    chi_half = 2 * QUAT[:, 0]
    trR = np.trace(ROT, axis1=1, axis2=2)
    z = G.central
    out = []
    for d, ch in chars:
        spinor = ch[z] < 0
        if d == 1:
            name = 'A1' if np.allclose(ch, 1) else 'A2'
        elif d == 3:
            name = 'T1' if np.allclose(ch, trR) else 'T2'
        elif d == 4:
            name = 'G3/2'
        elif not spinor:
            name = 'E'
        else:
            name = 'E1/2' if np.allclose(ch, chi_half) else 'E5/2'
        out.append((name, d, ch))
    return out


def clusters(C, tol=1e-8):
    """k=0 eigen-clusters of U(0): list of dict(omega, B (48 x m orthonormal), irrep content)."""
    U0 = U_of_k(np.zeros(3), C)
    w, V = np.linalg.eig(U0)
    om = np.mod(-np.angle(w), 2 * np.pi)
    order = np.argsort(om)
    om, V = om[order], V[:, order]
    groups, cur = [], [0]
    for i in range(1, 48):
        if abs(om[i] - om[cur[-1]]) < tol:
            cur.append(i)
        else:
            groups.append(cur); cur = [i]
    groups.append(cur)
    if len(groups) > 1 and abs(om[groups[0][0]] + 2 * np.pi - om[groups[-1][-1]]) < tol:   # wrap-around
        groups[0] = groups[-1] + groups[0]; groups.pop()
    out = []
    for gidx in groups:
        Uq, s, _ = np.linalg.svd(V[:, gidx], full_matrices=False)
        B = Uq
        # character of the left action on the cluster
        chi = np.einsum('qgm,gm->q', LEFT @ B, B.conj()).real                  # = tr(B^+ L_q B), vectorised
        content = {}
        for name, d, ch in irreps():
            m = round(float(np.dot(ch, chi) / 48), 6)
            if abs(m) > 1e-6:
                content[name] = m
        out.append({'omega': float(np.angle(np.exp(1j * om[gidx[0]]))), 'B': B, 'dim': len(gidx), 'irreps': content})
    return out


def H1(B, khat):
    """first-order generator(s) Q (k.N') Q in the cluster basis; khat (..., 3) -> (..., m, m)."""
    khat = np.asarray(khat, dtype=float)
    diag = khat @ NPRIME.T                                             # (..., 48)
    return np.einsum('gi,...g,gj->...ij', B.conj(), diag, B)


def fibonacci_sphere(n):
    i = np.arange(n) + 0.5
    phi = np.arccos(1 - 2 * i / n)
    th = np.pi * (1 + 5 ** 0.5) * i
    return np.stack([np.cos(th) * np.sin(phi), np.sin(th) * np.sin(phi), np.cos(phi)], 1)


def special_directions():
    ax = [np.eye(3)[i] * s for i in range(3) for s in (1,)]
    face = [v / np.sqrt(2) for v in ([1, 1, 0], [1, -1, 0], [1, 0, 1], [1, 0, -1], [0, 1, 1], [0, 1, -1])]
    body = [np.array(v) / np.sqrt(3) for v in ([1, 1, 1], [1, 1, -1], [1, -1, 1], [-1, 1, 1])]
    return {'axis': np.array(ax), 'face': np.array(face, dtype=float), 'body': np.array(body)}


def chern_numbers(B, nth=40, nph=80):
    """FHS Berry-flux of each sorted band of H1(khat) over the unit sphere (bands must not touch)."""
    th = np.linspace(0, np.pi, nth + 1)
    ph = np.linspace(0, 2 * np.pi, nph, endpoint=False)
    m = B.shape[1]
    vecs = np.empty((nth + 1, nph, m, m), dtype=complex)
    gap = np.inf
    for a, t in enumerate(th):
        for b, p in enumerate(ph):
            if (a in (0, nth)) and b > 0:
                vecs[a, b] = vecs[a, 0]; continue
            k = np.array([np.sin(t) * np.cos(p), np.sin(t) * np.sin(p), np.cos(t)])
            e, v = np.linalg.eigh(H1(B, k))
            gap = min(gap, float(np.min(np.diff(e))) if m > 1 else np.inf)
            vecs[a, b] = v
    ch = []
    for n in range(m):
        u = vecs[..., n]
        flux = 0.0
        for a in range(nth):
            for b in range(nph):
                b2 = (b + 1) % nph
                l = (np.vdot(u[a, b], u[a + 1, b]) * np.vdot(u[a + 1, b], u[a + 1, b2]) *
                     np.vdot(u[a + 1, b2], u[a, b2]) * np.vdot(u[a, b2], u[a, b]))
                flux += np.angle(l) if abs(l) > 1e-14 else 0.0
        ch.append(flux / (2 * np.pi))
    return ch, gap
