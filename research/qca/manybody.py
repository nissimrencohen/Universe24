"""Universe24-Q many-body (SEPARATE RESEARCH LAW): every cell is a d-level quantum system.

Not the repository's capacity-scatter48 law; results are never pooled with it.

Cell space. The 48-channel Universe24 cell is the regular representation of 2O
(basis = the 48 group labels). Here a cell keeps a smaller *permutation* representation
of the cube group: its basis states are geometric objects that rotations permute:
  tet2  d=2  the two tetrahedra inscribed in the cube (sign representation)
  diag4 d=4  the four body diagonals
  face6 d=6  the six face directions (the six ports)
  vert8 d=8  the eight cube vertices (+-1,+-1,+-1)
A cell is in a superposition of ALL its d basis states (the owner's interpretation B).

One update U = W^{(x)N} . D:
  D  = product over every lattice edge (x, x+e) of exp(i phi(a_x, a_y, e)), diagonal and
       mutually commuting, so the product is order-free; phi is rotation invariant and
       endpoint-swap symmetric => strict one-edge locality and exact cube covariance.
  W  = exp(iH), H in the commutant of the cell permutation representation (on-site mixing).
Classical shadow control: W = I (no mixing): populations frozen, phases only.
Symmetry: the joint action A_k (permute cells by R_k, permute each cell's labels by R_k)
commutes with U for all 24 cube rotations. The central -1 of 2O acts trivially here.
"""
from __future__ import annotations
import itertools
import numpy as np
from universe24.model import G

ROTATIONS = []
for _k in range(48):
    _R = np.array(G.rotations[_k])
    if not any(np.array_equal(_R, Q) for Q in ROTATIONS):
        ROTATIONS.append(_R)
AXES = [np.eye(3, dtype=int)[i] for i in range(3)]


def _expmi(H):
    w, V = np.linalg.eigh(H)
    return (V * np.exp(1j * w)) @ V.conj().T


class Cell:
    def __init__(self, name):
        self.name = name
        if name == 'tet2':
            self.labels = [np.array((1, 1, 1)), np.array((-1, 1, 1))]
            self._key = lambda v: int(np.prod(v))
        elif name == 'diag4':
            self.labels = [np.array(v) for v in ((1, 1, 1), (1, 1, -1), (1, -1, 1), (1, -1, -1))]
            self._key = lambda v: tuple(v * np.sign(v[0]))
        elif name == 'face6':
            self.labels = [s * AXES[i] for i in range(3) for s in (1, -1)]
            self._key = tuple
        elif name == 'vert8':
            self.labels = [np.array(v) for v in itertools.product((1, -1), repeat=3)]
            self._key = tuple
        else:
            raise ValueError(name)
        self.d = len(self.labels)
        keys = [self._key(v) for v in self.labels]
        assert len(set(keys)) == self.d
        self._index = {k: i for i, k in enumerate(keys)}

    def perm(self, R):
        """label permutation p with p[i] = index of R . label_i."""
        return np.array([self._index[self._key(R @ v)] for v in self.labels])

    def orbitals(self):
        """Adjacency matrices of the nontrivial rotation orbits on label pairs (commutant basis)."""
        d, seen, mats = self.d, {}, []
        for i in range(d):
            for j in range(d):
                if i == j or (i, j) in seen:
                    continue
                M = np.zeros((d, d))
                for R in ROTATIONS:
                    p = self.perm(R)
                    M[p[i], p[j]] = 1
                    seen[(p[i], p[j])] = 1
                M = np.maximum(M, M.T)
                for a in range(d):
                    for b in range(d):
                        if M[a, b]:
                            seen[(a, b)] = 1
                mats.append(M)
        return mats

    def edge_phase_table(self, J, e):
        """phi[a, b] for an edge from this cell (label a) to the neighbour at +e (label b)."""
        d, L = self.d, self.labels
        T = np.zeros((d, d))
        for a in range(d):
            for b in range(d):
                u, v = L[a], L[b]
                if self.name == 'tet2':
                    T[a, b] = J[0] * np.prod(u) * np.prod(v)
                elif self.name == 'diag4':
                    if a == b:
                        T[a, b] = J[0]
                    else:
                        axis = int(np.flatnonzero(np.cross(u, v) == 0)[0])
                        T[a, b] = J[1] if abs(e[axis]) == 1 else J[2]
                elif self.name == 'face6':
                    T[a, b] = J[0] * (a == b) + J[1] * np.array_equal(u, -v) + J[2] * (u @ e == 1 and v @ e == -1)
                elif self.name == 'vert8':
                    T[a, b] = J[0] * (u @ v) + J[1] * (u @ e) * (v @ e)
        return T


class Model:
    """Universe24-Q many-body law on the periodic L-cube (L=2 is the doubled-edge cube graph)."""

    def __init__(self, cell, L, J, theta, mixing=True, dtype=np.complex128):
        self.cell = Cell(cell) if isinstance(cell, str) else cell
        self.L, self.d, self.N, self.dtype = L, self.cell.d, L ** 3, dtype
        self.coords = [np.array(np.unravel_index(n, (L,) * 3)) for n in range(self.N)]
        self.edges = []
        for n, x in enumerate(self.coords):
            for e in AXES:
                y = int(np.ravel_multi_index(tuple((x + e) % L), (L,) * 3))
                self.edges.append((n, y, e))
        orb = self.cell.orbitals()
        H = sum(t * M for t, M in zip(theta, orb)) if mixing else np.zeros((self.d, self.d))
        self.W = _expmi(H).astype(dtype)
        self.J, self.theta, self.mixing = tuple(J), tuple(theta), mixing
        phase = np.zeros((self.d,) * self.N)
        for x, y, e in self.edges:
            shape = [1] * self.N
            T = self.cell.edge_phase_table(J, e)
            if x == y:
                raise ValueError('self edge')
            sh = [1] * self.N; sh[x] = self.d; sh[y] = self.d
            # broadcast T over axes x, y in the right order
            Tb = T if x < y else T.T
            sh2 = [1] * self.N; sh2[min(x, y)] = self.d; sh2[max(x, y)] = self.d
            phase += Tb.reshape(sh2)               # in place: same sums, same order, no copy
        phase = phase.reshape(-1)
        self.D = np.empty(phase.size, dtype=dtype)
        step = 1 << 22
        for s in range(0, phase.size, step):       # chunked: no full-size complex128 temporaries
            self.D[s:s + step] = np.exp(1j * phase[s:s + step])
        del phase

    # ----- dynamics on flat state vectors (optional trailing reference factor dR) -----
    def _onsite(self, psi, op, j, dR=1):
        d = self.d
        left, right = d ** j, d ** (self.N - j - 1) * dR
        v = psi.reshape(left, d, right)
        out = np.empty_like(v)
        for a in range(d):
            np.multiply(v[:, 0, :], op[a, 0], out=out[:, a, :])
            for b in range(1, d):
                if op[a, b] != 0:
                    out[:, a, :] += op[a, b] * v[:, b, :]
        return out.reshape(-1)

    def step(self, psi, dR=1):
        psi = (psi.reshape(-1, dR) * self.D[:, None]).reshape(-1)
        if self.mixing:
            for j in range(self.N):
                psi = self._onsite(psi, self.W, j, dR)
        return psi

    def step_inv(self, psi, dR=1):
        if self.mixing:
            Wd = self.W.conj().T
            for j in range(self.N):
                psi = self._onsite(psi, Wd, j, dR)
        return (psi.reshape(-1, dR) * self.D.conj()[:, None]).reshape(-1)

    def apply_local(self, psi, op, j, dR=1):
        return self._onsite(psi, op, j, dR)

    # ----- symmetry -----
    def act(self, psi, R):
        """A_R: cell at x -> R x (mod L), labels a -> R a. Memory-lean index map (int32/int64)."""
        p = self.cell.perm(R)
        d, N = self.d, self.N
        dest = [int(np.ravel_multi_index(tuple((R @ x) % self.L), (self.L,) * 3)) for x in self.coords]
        it = np.int32 if d ** N < 2 ** 31 else np.int64
        rem = np.arange(d ** N, dtype=it)
        new = np.zeros(d ** N, dtype=it)
        for x in range(N - 1, -1, -1):           # digit of cell x (C-order: cell 0 most significant)
            a = rem % d
            rem //= d
            new += p[a].astype(it) * it(d ** (N - 1 - dest[x]))
        del rem, a
        out = np.empty_like(psi)
        out[new] = psi
        return out


# ----- states and measurements -----
def random_product(model, rng):
    psi = np.ones(1, dtype=model.dtype)
    for _ in range(model.N):
        v = rng.normal(size=model.d) + 1j * rng.normal(size=model.d)
        psi = np.kron(psi, (v / np.linalg.norm(v)).astype(model.dtype))
    return psi


def haar_state(n, rng, dtype=np.complex128):
    v = (rng.normal(size=n) + 1j * rng.normal(size=n)).astype(dtype)
    return v / np.linalg.norm(v)


def reduced(psi, dims, keep):
    """Reduced density matrix on the axes `keep` of a state with local dimensions `dims`."""
    rest = [i for i in range(len(dims)) if i not in keep]
    t = psi.reshape(dims)
    dk = int(np.prod([dims[i] for i in keep]))
    M = np.ascontiguousarray(np.transpose(t, list(keep) + rest)).reshape(dk, -1)
    return M @ M.conj().T


def entropy(rho):
    w = np.linalg.eigvalsh((rho + rho.conj().T) / 2).real
    w = w[w > 1e-14]
    return float(-(w * np.log2(w)).sum())


def trace_distance(r1, r2):
    return float(0.5 * np.abs(np.linalg.eigvalsh(r1 - r2)).sum())


def page_entropy(dA, dB):
    """Average entanglement entropy (bits) of a Haar-random state, dA <= dB (Page 1993)."""
    if dA > dB:
        dA, dB = dB, dA
    def H(n):
        return float(np.sum(1.0 / np.arange(1, n + 1))) if n < 10 ** 6 else np.log(n) + 0.5772156649 + 1 / (2 * n)
    return (H(dA * dB) - H(dB) - (dA - 1) / (2 * dB)) / np.log(2)


def shift_op(d):
    return np.roll(np.eye(d), 1, axis=0)


def clock_op(d):
    return np.diag(np.exp(2j * np.pi * np.arange(d) / d))
