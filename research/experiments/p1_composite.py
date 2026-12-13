"""P1 (local, PREREG_LOCAL_composite.md): two-particle continuum gap vs light-cone speed across the covariant coin
family of the single-particle Universe24-Q law (SEPARATE RESEARCH LAW). Core measures only; the search driver is
added after the pre-run review.

Conventions (qca/dispersion.py): U(k) = P_T D(k) C, eigenvalue exp(-i w), band velocity <psi|N'|psi>.
L_z = left multiplication by the central -1 commutes with U(k): vector (+1) and spinor (-1) sectors, 24 + 24.
"""
from __future__ import annotations
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from qca.dispersion import U_of_k, LEFT, NPRIME, QUAT
from universe24.model import TAB
from e17_universal_cone import BASIS, coin, x_from_seed

TWO_PI = 2 * np.pi
NBIN = 8192                                   # circle resolution for the gap: 7.7e-4 rad
FLAT_H = (2, 5, 11, 20, 24, 27, 35, 38)       # review 0: U(k)^2 independent of k for C = R_h
Z = int(np.flatnonzero((np.abs(QUAT[:, 0] + 1) < 1e-12))[0])   # the central element -1


def Rh(h):
    """right multiplication |g> -> |g h> (covariant: commutes with every left multiplication)."""
    R = np.zeros((48, 48))
    for g in range(48):
        R[TAB[g][h], g] = 1
    return R


def _sector_bases():
    w, V = np.linalg.eigh(LEFT[Z].astype(float))
    return {'v': V[:, w > 0], 's': V[:, w < 0]}


SECT = _sector_bases()


def coin_from(h, y):
    """C = R_h exp(i sum_s y_s B_s); h=None means C = exp(i sum y B)."""
    E = coin(np.asarray(y, float))
    return E if h is None else Rh(h) @ E


def kgrid(n, shift=(0., 0., 0.)):
    i = np.arange(n)
    k = np.stack(np.meshgrid(i, i, i, indexing='ij'), -1).reshape(-1, 3).astype(float)
    return TWO_PI * (k + np.asarray(shift)) / n


def bands(C, k, with_vel=False):
    """per sector: quasi-energies w (nk, 24) in [0, 2pi) and optionally velocities (nk, 24, 3)."""
    U = U_of_k(k, C)
    out = {}
    for s, B in SECT.items():
        Us = B.conj().T @ U @ B
        lam, V = np.linalg.eig(Us)
        w = np.mod(-np.angle(lam), TWO_PI)
        if with_vel:
            psi = B @ V                                               # (nk, 48, 24), unit columns
            vel = np.einsum('kgb,gi->kbi', np.abs(psi) ** 2, NPRIME)
            out[s] = (w, vel)
        else:
            out[s] = w
    return out


def _largest_empty_arc(points):
    """largest arc of the circle with no point, at bin resolution 2pi/NBIN (conservative: a bin that holds a point
    counts as occupied, so the arc is underestimated by at most one bin)."""
    b = np.unique((np.mod(np.ravel(points), TWO_PI) * (NBIN / TWO_PI)).astype(np.int64) % NBIN)
    if b.size == 0:
        return TWO_PI
    gaps = np.diff(np.concatenate([b, [b[0] + NBIN]])) - 1
    return float(gaps.max()) * TWO_PI / NBIN


def continuum_gaps(W, n, Ks):
    """W: per-sector quasi-energies on the unshifted n^3 grid (C-order); Ks: list of integer triples (K/(2pi/n)).
    returns {(K, sigma): largest empty arc of {w_a(k) + w_b(K-k)}}, sigma in vv, vs, ss."""
    idx = np.arange(n ** 3).reshape(n, n, n)
    out = {}
    for K in Ks:
        i, j, l = np.meshgrid(*(np.arange(n),) * 3, indexing='ij')
        partner = idx[(K[0] - i) % n, (K[1] - j) % n, (K[2] - l) % n].ravel()
        for sig in ('vv', 'vs', 'ss'):
            a, b = W[sig[0]], W[sig[1]][partner]
            pts = a[:, :, None] + b[:, None, :]
            out[(tuple(K), sig)] = _largest_empty_arc(pts)
    return out


def speeds(C, n=16, shift=(0.37, 0.21, 0.13)):
    """v_rms^2 = (1/48) sum_a mean_k |grad w_a|^2 and v_max, on a shifted grid (off symmetry points)."""
    b = bands(C, kgrid(n, shift), with_vel=True)
    v2 = np.concatenate([np.sum(b[s][1] ** 2, axis=-1) for s in ('v', 's')], axis=1)   # (nk, 48)
    return float(np.sqrt(v2.mean())), float(np.sqrt(v2.max()))   # mean over k and the 48 bands


# ---------------------------------------------------------------- v2 measures (after pre-run review 1)
import scipy.linalg as _sl

FLAT_STARTS = (2, 5, 11, 20)                  # one per pair {h, z h}: R_{zh} = L_z R_h is a sector phase
DIRS = np.array([[1, 0, 0], [0, 1, 0], [0, 0, 1], [1, 1, 1], [1, 1, -1], [1, -1, 1], [-1, 1, 1],
                 [1, 1, 0], [1, -1, 0], [1, 0, 1], [1, 0, -1], [0, 1, 1], [0, 1, -1]], float)
DIRS /= np.linalg.norm(DIRS, axis=1, keepdims=True)


def sector_block(M, s):
    B = SECT[s]
    return B.conj().T @ M @ B


def sector_speeds(C, s, n=8, shift=(0.37, 0.21, 0.13)):
    """v_rms and v_max of the 24 bands of sector s, Hellmann-Feynman with orthonormal complex Schur vectors."""
    k = kgrid(n, shift)
    Us = sector_block(U_of_k(k, C), s)            # (nk, 24, 24) via broadcasting
    Ns = np.array([sector_block(np.diag(NPRIME[:, i]).astype(complex), s) for i in range(3)])
    v2 = np.empty((len(k), 24))
    for i in range(len(k)):
        T, Z_ = _sl.schur(Us[i], output='complex')  # normal matrix: T diagonal, Z_ orthonormal eigenvectors
        vel = np.einsum('ab,xbc,ca->ax', Z_.conj().T, Ns, Z_).real
        v2[i] = (vel ** 2).sum(axis=1)
    return float(np.sqrt(v2.mean())), float(np.sqrt(v2.max()))


def cone_slope(C, s, tol=1e-6):
    """largest first-order k=0 cluster slope in sector s: max over clusters and DIRS of |eig Q (khat.N') Q|."""
    Us = sector_block(U_of_k(np.zeros(3), C), s)
    T, Z_ = _sl.schur(Us, output='complex')
    w = np.mod(-np.angle(np.diag(T)), TWO_PI)
    order = np.argsort(w); w, Z_ = w[order], Z_[:, order]
    Ns = np.array([sector_block(np.diag(NPRIME[:, i]).astype(complex), s) for i in range(3)])
    # clusters on the circle
    cuts = np.flatnonzero(np.diff(np.concatenate([w, [w[0] + TWO_PI]])) > tol)
    groups, start = [], (cuts[-1] + 1) % 24 if len(cuts) else 0
    idx = [(start + j) % 24 for j in range(24)]
    cur = [idx[0]]
    for a, b in zip(idx[:-1], idx[1:]):
        if abs(((w[b] - w[a]) + np.pi) % TWO_PI - np.pi) > tol:
            groups.append(cur); cur = []
        cur.append(b)
    groups.append(cur)
    best = 0.0
    for g in groups:
        Q = Z_[:, g]
        for d in DIRS:
            M = Q.conj().T @ np.tensordot(d, Ns, axes=1) @ Q
            best = max(best, float(np.abs(np.linalg.eigvalsh((M + M.conj().T) / 2)).max()))
    return best


def antipodal_surrogate(C, sig, n=8, shift=None):
    """review 1 S3(a): W_s = smallest arc holding spec(U_s(k)^2) over the grid. Gap lower estimate for every K:
    pi - W (vv, ss), pi - (W_v + W_s)/2 (vs). Grid-based, so a search heuristic, not a certificate."""
    k = kgrid(n, shift if shift is not None else (0., 0., 0.))
    Wd = {}
    for s in set(sig):
        U = sector_block(U_of_k(k, C), s)
        lam = np.linalg.eigvals(U @ U)
        Wd[s] = TWO_PI - _largest_empty_arc(np.mod(-np.angle(lam), TWO_PI))
    return np.pi - (Wd[sig[0]] + Wd[sig[1]]) / 2


def certified_gap_K0(C, sig, n=96, chunk=4096):
    """rigorous lower bound on the K=0 continuum gap of sector pair sig: G_n - 4 pi / n.
    Every n_g = +-e_i, so dU = -i (dk.N') U with ||dk.N'|| = ||dk||_inf; eigenphase branches are 1-Lipschitz in the
    inf-norm. Each true continuum point lies within 2 * (pi/n) of a grid sum; the arc shrinks at both ends."""
    k = kgrid(n)
    occ = np.zeros(NBIN, bool)
    neg = (-np.round(k * n / TWO_PI).astype(int)) % n
    pidx = (neg[:, 0] * n + neg[:, 1]) * n + neg[:, 2]
    W = {}
    for s in set(sig):
        w = np.empty((len(k), 24))
        for a in range(0, len(k), chunk):
            U = sector_block(U_of_k(k[a:a + chunk], C), s)
            w[a:a + chunk] = np.mod(-np.angle(np.linalg.eigvals(U)), TWO_PI)
        W[s] = w
    for a in range(0, len(k), chunk):
        pts = W[sig[0]][a:a + chunk, :, None] + W[sig[1]][pidx[a:a + chunk], None, :]
        occ[np.unique((np.mod(pts.ravel(), TWO_PI) * (NBIN / TWO_PI)).astype(np.int64) % NBIN)] = True
    b = np.flatnonzero(occ)
    g = (np.diff(np.concatenate([b, [b[0] + NBIN]])) - 1).max() * TWO_PI / NBIN
    return float(g), float(g - 4 * np.pi / n)


def phase_distance(C1, C2, sects):
    """min over a global phase per sector of ||C1_s - e^{i phi} C2_s||_F / sqrt(24), averaged over sects."""
    d = []
    for s in sects:
        A, B = sector_block(C1, s), sector_block(C2, s)
        ip = np.vdot(B, A)
        d.append(np.sqrt(max(0.0, 2 * 24 - 2 * abs(ip))) / np.sqrt(24))
    return float(np.mean(d))
