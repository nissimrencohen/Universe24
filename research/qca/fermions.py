"""Universe24-Q, number-conserving sector (D6 step 3). SEPARATE RESEARCH LAW.

Not the repository's capacity-scatter48 law; results are never pooled with it.

Modes. Every cell x of the periodic L-cube has six port modes f in {+x,-x,+y,-y,+z,-z}
(the face6 labels of step 2). Mode index m = 6*cell + f. Occupation is Boolean: the
particles are spinless fermions, c^dag_m creates one. Basis states of the N-particle
sector are sorted mode tuples c_0 < ... < c_{N-1} meaning c^dag_{c_0} ... c^dag_{c_{N-1}} |0>;
the state index is the colex rank sum_i binom(c_i, i+1).

One update U = S . E . C (all three conserve the particle number exactly):
  C  on-site, every cell: exp(i H_cell), H_cell = sum_{a!=b} t_{o(a,b)} c_a^dag c_b
                                         + sum_{a<b} U_{o(a,b)} n_a n_b,
     o(a,b) = 'adj' (perpendicular ports) or 'opp' (opposite ports). Rotation invariant.
  E  edge, diagonal: exp(i V n_{x,+e} n_{x+e,-e}) for every head-on pair across a face edge.
  S  ballistic shift c^dag_{x,f} -> c^dag_{x+f,f}: the classical free transport of a port
     carrier (a mode permutation, with the fermionic reordering sign).
Variants: 'law' (all terms), 'shadow' (t=0: no superposition is created from basis states;
populations follow classical free transport exactly), 'free' (U=V=0: non-interacting fermions).
Symmetry: the joint action of the 24 cube rotations on cells and ports commutes with U.
"""
from __future__ import annotations
import itertools
from math import comb
import numpy as np
from qca.manybody import ROTATIONS, AXES, Cell, _expmi

FACES = Cell('face6').labels            # +x,-x,+y,-y,+z,-z
NF = 6


def orbit(a, b):
    u, v = FACES[a], FACES[b]
    return 'opp' if np.array_equal(u, -v) else 'adj'


def binom_table(M, k):
    B = np.zeros((M + 2, k + 2), dtype=np.int64)
    for n in range(M + 2):
        for r in range(k + 2):
            B[n, r] = comb(n, r)
    return B


def colex_rank(c, B):
    """c: (n, k) sorted ascending local indices -> colex ranks."""
    r = np.zeros(c.shape[0], dtype=np.int64)
    for i in range(c.shape[1]):
        r += B[c[:, i], i + 1]
    return r


def _parity_of_rows(v):
    """(-1)^(number of inversions) of each row of v."""
    inv = np.zeros(v.shape[0], dtype=np.int64)
    k = v.shape[1]
    for i in range(k):
        for j in range(i + 1, k):
            inv += v[:, i] > v[:, j]
    return np.where(inv % 2 == 0, 1, -1).astype(np.int8)


def cell_hamiltonian(t_adj, t_opp, U_adj, U_opp):
    """64x64 H_cell in the local Fock basis (bit f = port f occupied), ascending JW order."""
    H = np.zeros((64, 64), dtype=complex)
    tt = {'adj': t_adj, 'opp': t_opp}
    UU = {'adj': U_adj, 'opp': U_opp}
    for s in range(64):
        occ = [(s >> f) & 1 for f in range(NF)]
        for a in range(NF):
            for b in range(a + 1, NF):
                if occ[a] and occ[b]:
                    H[s, s] += UU[orbit(a, b)]
        for b in range(NF):
            if not occ[b]:
                continue
            for a in range(NF):
                if a == b or occ[a]:
                    continue
                s1 = s & ~(1 << b)
                sign = (-1) ** (sum(occ[:b]) + sum(((s1 >> f) & 1) for f in range(a)))
                H[s1 | (1 << a), s] += tt[orbit(a, b)] * sign
    assert np.allclose(H, H.conj().T)
    return H


class Sector:
    """Fixed-N fermion sector on the periodic L-cube with 6 ports per cell."""

    def __init__(self, L, Np, shape=None):
        """periodic L-cube, or a periodic box `shape` = (Lx, Ly, Lz) (used for the 2x2x1 slab check)."""
        self.shape = tuple(shape) if shape is not None else (L,) * 3
        self.L, self.Np, self.N = L, Np, int(np.prod(self.shape))
        self.M = NF * self.N
        self.coords = [np.array(np.unravel_index(n, self.shape)) for n in range(self.N)]
        self.B = binom_table(self.M, Np)
        self.dim = comb(self.M, Np)
        cfg = np.fromiter(itertools.chain.from_iterable(itertools.combinations(range(self.M), Np)),
                          dtype=np.int16, count=self.dim * Np).reshape(self.dim, Np)
        r = colex_rank(cfg, self.B)
        self.configs = np.empty_like(cfg)
        self.configs[r] = cfg
        del cfg, r
        self._rows = {}

    def cell_of(self, x):
        return int(np.ravel_multi_index(tuple(np.asarray(x) % np.array(self.shape)), self.shape))

    # ----- mode permutations (shift, rotations) -----
    def perm_map(self, pi):
        """Fock-space image of the mode permutation c^dag_m -> c^dag_{pi[m]}: (dest, sign)."""
        new = pi[self.configs]
        sign = _parity_of_rows(new)
        new.sort(axis=1)
        dest = colex_rank(new, self.B).astype(np.int32 if self.dim < 2 ** 31 else np.int64)
        return dest, sign

    def shift_perm(self):
        pi = np.empty(self.M, dtype=np.int16)
        for n, x in enumerate(self.coords):
            for f in range(NF):
                pi[NF * n + f] = NF * self.cell_of(x + FACES[f]) + f
        return pi

    def rotation_perm(self, R):
        p = Cell('face6').perm(R)
        pi = np.empty(self.M, dtype=np.int16)
        for n, x in enumerate(self.coords):
            y = self.cell_of(R @ x)
            for f in range(NF):
                pi[NF * n + f] = NF * y + p[f]
        return pi

    @staticmethod
    def apply_perm(psi, dest, sign):
        out = np.empty_like(psi)
        out[dest] = psi * (sign[:, None] if psi.ndim == 2 else sign)
        return out

    @staticmethod
    def apply_perm_inv(psi, dest, sign):
        return psi[dest] * (sign[:, None] if psi.ndim == 2 else sign)

    # ----- on-site operators -----
    def rows(self, c):
        """For cell c: {k: int array (n_rest, C(6,k))} of basis indices, local patterns ascending."""
        if c in self._rows:
            return self._rows[c]
        lo = NF * c
        cf = self.configs.astype(np.int64)
        inside = (cf >= lo) & (cf < lo + NF)
        p = np.where(inside, np.left_shift(1, np.clip(cf - lo, 0, NF - 1)), 0).sum(1)
        j = (cf < lo).sum(1)
        kk = inside.sum(1)
        del cf, inside
        Np = self.Np
        # T[q, j] = sum_t binom(lo + q_t, j + t + 1) for local pattern q placed after j particles
        T = np.zeros((64, Np + 1), dtype=np.int64)
        for q in range(64):
            bits = [f for f in range(NF) if (q >> f) & 1]
            for jj in range(Np + 1):
                if jj + len(bits) <= Np:
                    T[q, jj] = sum(self.B[lo + b, jj + t + 1] for t, b in enumerate(bits))
        idx = np.arange(self.dim, dtype=np.int64)
        base = idx - T[p, j]
        out = {}
        it = np.int32 if self.dim < 2 ** 31 else np.int64
        for k in range(0, min(NF, Np) + 1):
            pats = [q for q in range(64) if bin(q).count('1') == k]
            sel = (kk == k) & (p == pats[0])
            out[k] = (base[sel][:, None] + T[np.array(pats)][:, j[sel]].T).astype(it)
        self._rows[c] = out
        return out

    def apply_cell(self, psi, c, blocks):
        """blocks[k]: C(6,k) x C(6,k) block of the cell operator (local patterns ascending)."""
        for k, r in self.rows(c).items():
            Uk = blocks[k]
            if Uk.shape == (1, 1):
                if Uk[0, 0] != 1:
                    psi[r[:, 0]] *= Uk[0, 0]
                continue
            psi[r] = Uk @ psi[r] if psi.ndim == 2 else (psi[r] @ Uk.T)
        return psi

    # ----- observables -----
    def cell_density(self, psi):
        """expected particle number per cell (sum over R branches, divided by their count)."""
        prob = (np.abs(psi) ** 2).reshape(self.dim, -1).sum(1)
        cells = (self.configs // NF).astype(np.int64)
        return np.bincount(cells.ravel(), weights=np.repeat(prob, self.Np), minlength=self.N)

    def _split(self, cellsA):
        mA = np.zeros(self.M, dtype=bool)
        for c in cellsA:
            mA[NF * c:NF * c + NF] = True
        locA = np.cumsum(mA) - 1
        locB = np.cumsum(~mA) - 1
        return mA, locA, locB

    def blocks(self, psi, cellsA, R_side):
        """Yield the Schmidt matrices (one per particle number q in A) of the pure state
        |Psi> = sum_r |r> (x) psi[:, r] / sqrt(nR) across A | B, with R attached to R_side.
        Fermionic: modes are reordered A-first, with the reordering sign."""
        psi = psi.reshape(self.dim, -1)
        nR = psi.shape[1]
        mA, locA, locB = self._split(cellsA)
        MA, MB = int(mA.sum()), self.M - int(mA.sum())
        cf = self.configs.astype(np.int64)
        inA = mA[cf]
        kA = inA.sum(1)
        cnt = np.zeros(self.dim, dtype=np.int64)          # pairs (B before A)
        for i in range(self.Np):
            for j in range(i + 1, self.Np):
                cnt += (~inA[:, i]) & inA[:, j]
        sgn = np.where(cnt % 2 == 0, 1.0, -1.0)
        del cnt
        BA, BB = binom_table(MA, self.Np), binom_table(MB, self.Np)
        for q in range(0, self.Np + 1):
            sel = np.flatnonzero(kA == q)
            if sel.size == 0:
                continue
            c = cf[sel]; a = inA[sel]
            ra = colex_rank(locA[c[a].reshape(-1, q)], BA) if q else np.zeros(sel.size, dtype=np.int64)
            rb = colex_rank(locB[c[~a].reshape(-1, self.Np - q)], BB) if q < self.Np else np.zeros(sel.size, dtype=np.int64)
            nA, nB = comb(MA, q), comb(MB, self.Np - q)
            vals = psi[sel] * sgn[sel, None] / np.sqrt(nR)
            if R_side == 'A':
                Mx = np.zeros((nA * nR, nB), dtype=psi.dtype)
                for r in range(nR):
                    Mx[ra * nR + r, rb] = vals[:, r]
            else:
                Mx = np.zeros((nA, nB * nR), dtype=psi.dtype)
                for r in range(nR):
                    Mx[ra, rb * nR + r] = vals[:, r]
            del c, a, ra, rb, vals, sel
            yield q, Mx

    def entropy(self, psi, cellsA, R_side):
        """von Neumann entropy (bits) of A (R_side='B') or of A u R (R_side='A')."""
        S = 0.0
        for _, Mx in self.blocks(psi, cellsA, R_side):
            G = Mx @ Mx.conj().T if Mx.shape[0] <= Mx.shape[1] else Mx.conj().T @ Mx
            w = np.linalg.eigvalsh((G + G.conj().T) / 2).real
            w = w[w > 1e-14]
            S -= float((w * np.log2(w)).sum())
        return S

    def mutual_info_R(self, psi, cellsA):
        nR = psi.reshape(self.dim, -1).shape[1]
        return np.log2(nR) + self.entropy(psi, cellsA, 'B') - self.entropy(psi, cellsA, 'A')

    def cell_rho(self, psi, c):
        """64x64 reduced density matrix of one cell (local Fock basis, bit f = port f)."""
        rho = np.zeros((64, 64), dtype=complex)
        for q, Mx in self.blocks(psi, [c], 'B'):
            pats = [p for p in range(64) if bin(p).count('1') == q]
            rho[np.ix_(pats, pats)] = Mx @ Mx.conj().T
        return rho


class Law:
    def __init__(self, sector, params, variant='law'):
        t_adj, t_opp, U_adj, U_opp, V = params
        if variant == 'shadow':
            t_adj = t_opp = 0.0
        elif variant == 'free':
            U_adj = U_opp = V = 0.0
        elif variant != 'law':
            raise ValueError(variant)
        self.sec, self.variant = sector, variant
        self.params = (t_adj, t_opp, U_adj, U_opp, V)
        self.Hcell = cell_hamiltonian(t_adj, t_opp, U_adj, U_opp)
        self.Ucell = _expmi(self.Hcell)
        self.blocks = self._blocks(self.Ucell)
        self.blocks_inv = self._blocks(self.Ucell.conj().T)
        # single-particle cell unitary (k=1 block) for the free-fermion check
        self.u1 = self.blocks[1]
        sec = sector
        self.S = sec.perm_map(sec.shift_perm())
        # head-on pairs: (x,+e) with (x+e,-e)
        HO = np.zeros((sec.M, sec.M), dtype=bool)
        for n, x in enumerate(sec.coords):
            for i in range(3):
                fp, fm = 2 * i, 2 * i + 1                        # +axis, -axis
                y = sec.cell_of(x + AXES[i])
                HO[NF * n + fp, NF * y + fm] = HO[NF * y + fm, NF * n + fp] = True
        cf = sec.configs.astype(np.int64)
        cnt = np.zeros(sec.dim, dtype=np.int64)
        for i in range(sec.Np):
            for j in range(i + 1, sec.Np):
                cnt += HO[cf[:, i], cf[:, j]]
        self.E = np.exp(1j * V * cnt)
        self.HO = HO

    @staticmethod
    def _blocks(U):
        out = {}
        for k in range(NF + 1):
            pats = [q for q in range(64) if bin(q).count('1') == k]
            out[k] = np.ascontiguousarray(U[np.ix_(pats, pats)])
        return out

    def step(self, psi, inplace=False):
        if psi.ndim == 2:                       # R branches one at a time (memory)
            out = psi if inplace else np.empty_like(psi)
            for r in range(psi.shape[1]):
                out[:, r] = self.step(psi[:, r])
            return out
        sec = self.sec
        psi = psi.copy()
        for c in range(sec.N):                  # shadow: blocks are diagonal (on-site U phases)
            sec.apply_cell(psi, c, self.blocks)
        psi *= self.E
        return sec.apply_perm(psi, *self.S)

    def step_inv(self, psi):
        if psi.ndim == 2:
            out = np.empty_like(psi)
            for r in range(psi.shape[1]):
                out[:, r] = self.step_inv(psi[:, r])
            return out
        sec = self.sec
        psi = sec.apply_perm_inv(psi, *self.S)
        psi *= self.E.conj()
        for c in range(sec.N - 1, -1, -1):
            sec.apply_cell(psi, c, self.blocks_inv)
        return psi

    def single_particle_unitary(self):
        """6N x 6N one-body unitary S1 . C1 (valid for the free variant)."""
        sec = self.sec
        U1 = np.zeros((sec.M, sec.M), dtype=complex)
        for n in range(sec.N):
            U1[NF * n:NF * n + NF, NF * n:NF * n + NF] = self.u1
        pi = sec.shift_perm()
        P = np.zeros((sec.M, sec.M))
        P[pi, np.arange(sec.M)] = 1
        return P @ U1


def basis_index(sec, modes):
    c = np.array(sorted(modes), dtype=np.int64)[None, :]
    return int(colex_rank(c, sec.B)[0])


def slater(sec, orbitals):
    """Fock amplitudes of the Slater determinant c^dag(phi_1) ... c^dag(phi_k)|0>."""
    phi = np.asarray(orbitals)                       # (k, M)
    cf = sec.configs.astype(np.int64)
    A = phi[:, cf]                                   # (k, dim, k): A[i, s, j] = phi_i[c_j]
    return np.linalg.det(np.transpose(A, (1, 0, 2)))
