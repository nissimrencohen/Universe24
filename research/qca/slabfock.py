"""Secondary same-law check for D6 step 3: the 6-port fermion law on the periodic 2x2x1 slab,
in the FULL Fock space (24 modes, 2^24 amplitudes), with and without number conservation.

SEPARATE LAW, sanity check only. Same S . E . C as qca/fermions.py (verified against it in the
fixed-N sectors). Broken member: the on-site Hamiltonian gains
    Delta * sum_e (c^dag_{+e} c^dag_{-e} + h.c.)      (pairing across opposite ports)
which changes the particle number by 2 and keeps fermion parity. The fixed orientation (+e first)
is not invariant under rotations that reverse an axis; on the slab the symmetry is already reduced
to that of a square, and the pair term breaks it further. Finite size: 4 cells.
Index convention: bit m of the basis index = occupation of mode m = 6*cell + port;
|n> = prod_{m ascending} (c^dag_m)^{n_m} |0>.
"""
from __future__ import annotations
import numpy as np
from qca.fermions import NF, FACES, AXES, cell_hamiltonian
from qca.manybody import _expmi


def local_ops():
    """6 annihilators on the 64-dim cell Fock space, local JW order (bit f = port f)."""
    cs = []
    for f in range(NF):
        C = np.zeros((64, 64))
        for s in range(64):
            if (s >> f) & 1:
                sign = (-1) ** bin(s & ((1 << f) - 1)).count('1')
                C[s ^ (1 << f), s] = sign
        cs.append(C)
    return cs


def cell_unitary(params, variant, Delta=0.0):
    t_adj, t_opp, U_adj, U_opp, V = params
    H = cell_hamiltonian(t_adj, t_opp, U_adj, U_opp)
    if variant == 'broken':
        c = local_ops()
        for i in range(3):
            P = c[2 * i].T @ c[2 * i + 1].T            # c^dag_{+e} c^dag_{-e}
            H = H + Delta * (P + P.T)
    elif variant != 'law':
        raise ValueError(variant)
    return _expmi(H), V


class SlabFock:
    def __init__(self, params, variant, Delta=0.0, shape=(2, 2, 1)):
        self.shape = tuple(shape)
        self.N = int(np.prod(shape))
        self.M = NF * self.N
        self.D = 2 ** self.M
        self.Uc, V = cell_unitary(params, variant, Delta)
        coords = [np.array(np.unravel_index(n, shape)) for n in range(self.N)]
        cell = lambda x: int(np.ravel_multi_index(tuple(x % np.array(shape)), shape))
        self.coords = coords
        idx = np.arange(self.D, dtype=np.int64)
        # head-on pairs (x,+e) & (x+e,-e), as in qca/fermions.Law
        cnt = np.zeros(self.D, dtype=np.int64)
        for n, x in enumerate(coords):
            for i in range(3):
                a, b = NF * n + 2 * i, NF * cell(x + AXES[i]) + 2 * i + 1
                cnt += ((idx >> a) & 1) & ((idx >> b) & 1)
        self.E = np.exp(1j * V * cnt)
        pi = np.empty(self.M, dtype=np.int64)
        for n, x in enumerate(coords):
            for f in range(NF):
                pi[NF * n + f] = NF * cell(x + FACES[f]) + f
        self.dest, self.sign = self.mode_perm(pi)

    def mode_perm(self, pi):
        """Fock image of c^dag_m -> c^dag_{pi[m]}: index map and reordering sign."""
        idx = np.arange(self.D, dtype=np.int64)
        dest = np.zeros(self.D, dtype=np.int64)
        for m in range(self.M):
            dest |= ((idx >> m) & 1) << pi[m]
        inv = np.zeros(self.D, dtype=np.int64)
        for m1 in range(self.M):
            for m2 in range(m1 + 1, self.M):
                if pi[m1] > pi[m2]:
                    inv += ((idx >> m1) & 1) & ((idx >> m2) & 1)
        return dest, np.where(inv % 2 == 0, 1.0, -1.0)

    def cell_perm(self, order):
        """Fock image of moving cell order[j] to cell position j (6-bit blocks). The fermionic sign is
        (-1)^(sum over cell pairs whose relative order flips of n_c1 * n_c2)."""
        idx = np.arange(self.D, dtype=np.int64)
        blocks = [(idx >> (NF * c)) & 63 for c in range(self.N)]
        cnt = [np.zeros(self.D, dtype=np.int64) for _ in range(self.N)]
        for c in range(self.N):
            for f in range(NF):
                cnt[c] += (blocks[c] >> f) & 1
        dest = np.zeros(self.D, dtype=np.int64)
        for j, c in enumerate(order):
            dest |= blocks[c] << (NF * j)
        pos = {c: j for j, c in enumerate(order)}
        par = np.zeros(self.D, dtype=np.int64)
        for c1 in range(self.N):
            for c2 in range(c1 + 1, self.N):
                if pos[c1] > pos[c2]:
                    par += cnt[c1] * cnt[c2]
        return dest, np.where(par % 2 == 0, 1.0, -1.0)

    def apply_cells(self, psi, U, dR):
        t = psi.reshape((64,) * self.N + (dR,))            # axis 0 = highest cell
        for c in range(self.N):
            ax = self.N - 1 - c
            t = np.moveaxis(np.tensordot(U, t, axes=([1], [ax])), 0, ax)
        return np.ascontiguousarray(t).reshape(-1)

    def step(self, psi, dR=1):
        psi = self.apply_cells(psi, self.Uc, dR).reshape(self.D, dR)
        psi = psi * self.E[:, None]
        out = np.empty_like(psi)
        out[self.dest] = psi * self.sign[:, None]
        return out.reshape(-1)

    def step_inv(self, psi, dR=1):
        psi = psi.reshape(self.D, dR)[self.dest] * self.sign[:, None]
        psi = psi * self.E.conj()[:, None]
        return self.apply_cells(psi.reshape(-1), self.Uc.conj().T, dR)

    def entropy(self, psi, cellsA, R_with_A, dR):
        """von Neumann entropy (bits) of the cells A (plus the reference if R_with_A); fermionic:
        modes are reordered so that A's cells come first (lowest bits), with the reordering sign."""
        rest = [c for c in range(self.N) if c not in cellsA]
        order = list(cellsA) + rest                      # new cell position j <- old cell order[j]
        dest, sign = self.cell_perm(order)
        v = np.empty((self.D, dR), dtype=psi.dtype)
        v[dest] = psi.reshape(self.D, dR) * sign[:, None]
        nA = 64 ** len(cellsA)
        nB = self.D // nA
        # index = low bits (A) + high bits (rest) * nA  ->  T[rest, A, R]
        T = v.reshape(nB, nA, dR) / np.sqrt(dR)
        del v
        # both members conserve fermion parity, so the Schmidt matrix is block diagonal in the
        # parity of A's occupation (the rest's parity is then fixed per block)
        pa = np.array([bin(a).count('1') % 2 for a in range(nA)])
        pb = np.array([bin(b).count('1') % 2 for b in range(nB)])
        S = 0.0
        for par in (0, 1):
            ia = np.flatnonzero(pa == par)
            for pbv in (0, 1):
                ib = np.flatnonzero(pb == pbv)
                blk = T[np.ix_(ib, ia)]                                  # (rest, A, R)
                if float(np.vdot(blk, blk).real) < 1e-20:      # wrong total parity: numerically empty
                    continue
                Mx = (np.transpose(blk, (1, 2, 0)).reshape(len(ia) * dR, -1) if R_with_A
                      else blk.transpose(1, 0, 2).reshape(len(ia), -1))
                G = Mx @ Mx.conj().T if Mx.shape[0] <= Mx.shape[1] else Mx.conj().T @ Mx
                w = np.linalg.eigvalsh((G + G.conj().T) / 2).real
                w = w[w > 1e-14]
                S -= float((w * np.log2(w)).sum())
        return S

    def mutual_info_R(self, psi, cellsA, dR):
        return np.log2(dR) + self.entropy(psi, cellsA, False, dR) - self.entropy(psi, cellsA, True, dR)

    def number_weights(self, psi, dR=1):
        p = (np.abs(psi.reshape(self.D, dR)) ** 2).sum(1)
        idx = np.arange(self.D, dtype=np.int64)
        pc = np.zeros(self.D, dtype=np.int64)
        for m in range(self.M):
            pc += (idx >> m) & 1
        return np.bincount(pc, weights=p, minlength=self.M + 1)
