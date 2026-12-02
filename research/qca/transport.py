"""Charge transport in the dilute sectors of the number-conserving Universe24-Q law (D6 step 3).

SEPARATE RESEARCH LAW (see qca/fermions.py for the law). Two exact solvers on lattices large
enough that nothing wraps around within the horizon (L >= 2T+1, coordinates centred at 0):
  one particle   psi[x, y, z, port]              (the law restricted to N=1: S . C1)
  two particles  first-quantised antisymmetric Phi[m1, m2], m = 6*cell + port
                 (amplitude of c^dag_{m1} c^dag_{m2}|0> for m1 < m2, Phi = -Phi^T)
"""
from __future__ import annotations
import numpy as np
from qca.fermions import FACES, NF, cell_hamiltonian, AXES
from qca.manybody import _expmi


def cell_blocks(params, variant='law'):
    t_adj, t_opp, U_adj, U_opp, V = params
    if variant == 'shadow':
        t_adj = t_opp = 0.0
    elif variant == 'free':
        U_adj = U_opp = V = 0.0
    U = _expmi(cell_hamiltonian(t_adj, t_opp, U_adj, U_opp))
    p1 = [1 << f for f in range(NF)]
    p2 = [q for q in range(64) if bin(q).count('1') == 2]
    return U[np.ix_(p1, p1)], U[np.ix_(p2, p2)], p2, V


def one_particle(params, L, T, variant='law', start_ports=range(NF)):
    """Density n[t, x, y, z] for one particle starting at the centre, averaged over start ports."""
    u1, _, _, _ = cell_blocks(params, variant)
    c = L // 2
    dens = np.zeros((T + 1, L, L, L))
    for f0 in start_ports:
        psi = np.zeros((L, L, L, NF), dtype=complex)
        psi[c, c, c, f0] = 1
        for t in range(T + 1):
            if t:
                psi = psi @ u1.T                                  # C
                for f in range(NF):                               # S: port f moves along FACES[f]
                    ax = int(np.flatnonzero(FACES[f])[0])
                    psi[..., f] = np.roll(psi[..., f], int(FACES[f][ax]), axis=ax)
            dens[t] += (np.abs(psi) ** 2).sum(-1)
    return dens / len(start_ports), psi


class TwoParticle:
    def __init__(self, params, L, variant='law'):
        self.L, self.N = L, L ** 3
        self.M = NF * self.N
        self.u1, self.U2, self.p2, V = cell_blocks(params, variant)
        coords = np.array(np.unravel_index(np.arange(self.N), (L,) * 3)).T
        self.coords = coords
        cell = lambda x: np.ravel_multi_index(tuple((x % L).T), (L,) * 3)
        self.pi = np.empty(self.M, dtype=np.int64)
        for f in range(NF):
            self.pi[np.arange(self.N) * NF + f] = cell(coords + FACES[f]) * NF + f
        # head-on pairs (x,+e) & (x+e,-e)
        self.ho = []
        for i in range(3):
            y = cell(coords + AXES[i])
            self.ho.append((np.arange(self.N) * NF + 2 * i, y * NF + 2 * i + 1))
        self.phaseV = np.exp(1j * V)
        self.pair_a = np.array([int(np.log2(q & -q)) for q in self.p2])
        self.pair_b = np.array([int(np.log2(q - (q & -q))) for q in self.p2])

    def step(self, Phi):
        N = self.N
        P = Phi.reshape(N, NF, N, NF)
        diag = P[np.arange(N), :, np.arange(N), :]                  # (N, 6, 6) same-cell blocks
        loc = diag[:, self.pair_a, self.pair_b]                      # (N, 15) local 2-particle amplitudes
        loc = loc @ self.U2.T
        P = np.einsum('ab,xbyc->xayc', self.u1, P, optimize=True)
        P = np.einsum('cd,xayd->xayc', self.u1, P, optimize=True)
        new = np.zeros((N, NF, NF), dtype=Phi.dtype)
        new[:, self.pair_a, self.pair_b] = loc
        new[:, self.pair_b, self.pair_a] = -loc
        P[np.arange(N), :, np.arange(N), :] = new
        Phi = P.reshape(self.M, self.M)
        for a, b in self.ho:
            Phi[a, b] *= self.phaseV
            Phi[b, a] *= self.phaseV
        out = np.empty_like(Phi)
        out[np.ix_(self.pi, self.pi)] = Phi
        return out

    def density(self, Phi):
        """expected particles per cell; sums to 2 for 0.5*sum|Phi|^2 = 1."""
        return (np.abs(Phi) ** 2).sum(1).reshape(self.N, NF).sum(1)


def width(dens, L):
    """sigma(t) of a density on the centred, unwrapped L-cube (sum of the 3 axis variances)."""
    c = L // 2
    g = np.arange(L) - c
    X, Y, Z = np.meshgrid(g, g, g, indexing='ij')
    d = dens.reshape(dens.shape[0], L, L, L) if dens.ndim == 2 else dens
    out = []
    for n in d:
        w = n / n.sum()
        mx, my, mz = (w * X).sum(), (w * Y).sum(), (w * Z).sum()
        out.append(float(np.sqrt((w * ((X - mx) ** 2 + (Y - my) ** 2 + (Z - mz) ** 2)).sum())))
    return np.array(out)


def classify(ts, sig, window):
    """least-squares slope alpha of log sigma vs log t over t in window; pre-registered classes."""
    ts = np.asarray(ts)
    m = (ts >= window[0]) & (ts <= window[1]) & (np.asarray(sig) > 0)
    alpha, _ = np.polyfit(np.log(ts[m]), np.log(np.asarray(sig)[m]), 1)
    if alpha >= 0.8:
        cls = 'ballistic'
    elif 0.4 <= alpha <= 0.6:
        cls = 'diffusive'
    elif alpha <= 0.2:
        cls = 'localized'
    else:
        cls = 'undetermined'
    return float(alpha), cls
