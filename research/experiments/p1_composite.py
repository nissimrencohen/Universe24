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
