"""Independent re-implementation helpers (break-it review). Imports p1w_search first (threads + EcoQoS)."""
import sys
sys.path.insert(0, r'C:/Research/U24-composite/research/experiments')
sys.path.insert(0, r'C:/Research/U24-composite/research')
import p1w_search  # noqa: sets 1 thread, EcoQoS opt-out
import json
import numpy as np
from universe24.model import G, TAB, FRAMES, TURN
from e17_universal_cone import BASIS

TWO_PI = 2 * np.pi
CERT = json.loads(open(r'C:/Research/U24-composite/research/runs/P1W_composite/certify.json').read())

# own constructions from the definitions
NV = np.array([FRAMES[g] for g in range(48)], dtype=float)                 # n_g
PTm = np.zeros((48, 48))
for g in range(48):
    PTm[TAB[g][TURN], g] = 1                                                # |g> -> |g T>
Q = np.array(G.quaternions, dtype=float)
QW = (Q[..., 0] + Q[..., 1] * np.sqrt(2)) / 2
ZC = [q for q in range(48) if abs(QW[q, 0] + 1) < 1e-12]
assert len(ZC) == 1
ZC = ZC[0]
LZ = np.zeros((48, 48))
for g in range(48):
    LZ[TAB[ZC][g], g] = 1                                                   # |g> -> |z g>


def right(h):
    R = np.zeros((48, 48))
    for g in range(48):
        R[TAB[g][h], g] = 1
    return R


def sector_basis(sign):
    """orthonormal basis of the L_z = sign eigenspace via QR of the projector (not eigh)."""
    Pr = (np.eye(48) + sign * LZ) / 2
    q, r = np.linalg.qr(Pr)
    keep = np.abs(np.diag(r)) > 1e-8
    # QR without pivoting may not pick a full-rank set; fall back to SVD of the projector
    u, s, _ = np.linalg.svd(Pr)
    return u[:, s > 0.5]


BS = {'s': sector_basis(-1), 'v': sector_basis(+1)}


def my_coin(entry):
    """C = R_h exp(i P H P), H = sum y BASIS (Hermitian part), P = projector on the sectors of sig."""
    y = np.array(entry['y']); h = entry['h']; sig = entry['sig']
    Pj = sum((np.eye(48) + (1 if s == 'v' else -1) * LZ) / 2 for s in set(sig))
    H = np.tensordot(y, BASIS, axes=1); H = (H + H.conj().T) / 2
    H = Pj @ H @ Pj
    w, V = np.linalg.eigh(H)
    E = (V * np.exp(1j * w)) @ V.conj().T
    return right(h) @ E


def myU(k, C):
    """U(k) = P_T diag(exp(-i k.n_g)) C, batched over k (m,3)."""
    ph = np.exp(-1j * (k @ NV.T))                     # (m, 48)
    return np.einsum('ab,mb,bc->mac', PTm, ph, C, optimize=True)


def sector(Um, s):
    B = BS[s]
    return np.einsum('ga,mgh,hb->mab', B.conj(), Um, B, optimize=True)


def grid_chunk(n, a, b, shift=(0, 0, 0)):
    j = np.arange(a, b)
    i3 = np.stack([j // (n * n), (j // n) % n, j % n], -1).astype(float)
    return TWO_PI * (i3 + np.asarray(shift)) / n
