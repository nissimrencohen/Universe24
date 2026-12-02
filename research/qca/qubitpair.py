"""Control 2 for D6 step 3: a matched conserving / number-breaking qubit pair (SEPARATE LAW).

One Boolean mode per cell (hard-core boson = qubit, |1> = occupied) on the periodic L-cube.
One update = 3 axes x L offsets of edge layers, then an on-site kick:
  edge gate   G = exp(i [J (|01><10| + |10><01|) + V |11><11|])   number-conserving hop + density phase
  layer (i,o) = all edges (x, x+e_i) with x_i = o: disjoint, mutually commuting
  kick        conserving: exp(i h Z) on every cell   |   broken: exp(i h X) on every cell
Identical code and parameters for both members; the kick axis is the ONLY difference.
The fixed layer order is not cube-covariant (only the member-to-member comparison is meaningful),
and information can cross the lattice within one update (depth 3L circuit per update).
State vectors are full 2^N (times a reference factor dR), dtype as given.
"""
from __future__ import annotations
import os
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from qca.manybody import _expmi

NTHREADS = int(os.environ.get('QP_THREADS', '4'))
_POOL = ThreadPoolExecutor(NTHREADS)


def _chunks(shape):
    ax = int(np.argmax(shape))
    n = shape[ax]
    k = min(NTHREADS, n)
    edges = [n * i // k for i in range(k + 1)]
    out = []
    for i in range(k):
        sl = [slice(None)] * len(shape)
        sl[ax] = slice(edges[i], edges[i + 1])
        out.append(tuple(sl))
    return out


def _mix(x, y, m):
    """in place: (x, y) <- (m00 x + m01 y, m10 x + m11 y), threaded over chunks."""
    def work(sl):
        a, b = x[sl], y[sl]
        nx = m[0, 0] * a + m[0, 1] * b
        b *= m[1, 1]
        b += m[1, 0] * a
        a[...] = nx
    list(_POOL.map(work, _chunks(x.shape)))


def _scale(x, c):
    def work(sl):
        x[sl] *= c
    list(_POOL.map(work, _chunks(x.shape)))


class QubitPair:
    def __init__(self, L, J, V, h, broken, dtype=np.complex64):
        self.L, self.N, self.dtype, self.broken = L, L ** 3, dtype, broken
        H2 = np.zeros((4, 4), dtype=complex)
        H2[1, 2] = H2[2, 1] = J
        H2[3, 3] = V
        self.G = _expmi(H2).astype(dtype).reshape(2, 2, 2, 2)
        X = np.array([[0, 1], [1, 0]], dtype=complex)
        Z = np.diag([1.0, -1.0]).astype(complex)
        self.K = _expmi(h * (X if broken else Z)).astype(dtype)
        coords = [np.array(np.unravel_index(n, (L,) * 3)) for n in range(self.N)]
        cell = lambda x: int(np.ravel_multi_index(tuple(x % L), (L,) * 3))
        self.coords = coords
        self.layers = []
        for i in range(3):
            e = np.eye(3, dtype=int)[i]
            for o in range(L):
                self.layers.append([(n, cell(x + e)) for n, x in enumerate(coords) if x[i] == o])

    def _views(self, psi, a, b, dR):
        a, b = min(a, b), max(a, b)
        v = psi.reshape(2 ** a, 2, 2 ** (b - a - 1), 2, 2 ** (self.N - b - 1) * dR)
        return v[:, 0, :, 1, :], v[:, 1, :, 0, :], v[:, 1, :, 1, :]      # |01>, |10>, |11> (a, b)

    def _gate(self, psi, G, a, b, dR):
        """in place; G is block-structured (|00> fixed, {01,10} mixed, |11> phase) and swap-symmetric."""
        v01, v10, v11 = self._views(psi, a, b, dR)
        g = G.reshape(4, 4)
        _mix(v01, v10, g[1:3, 1:3])
        _scale(v11, g[3, 3])

    def _kick(self, psi, K, x, dR):
        v = psi.reshape(2 ** x, 2, 2 ** (self.N - x - 1) * dR)
        v0, v1 = v[:, 0, :], v[:, 1, :]
        if K[0, 1] == 0 and K[1, 0] == 0:
            _scale(v0, K[0, 0]); _scale(v1, K[1, 1])
            return
        _mix(v0, v1, K)

    def step(self, psi, dR=1, inverse=False, inplace=False):
        psi = psi if inplace else psi.copy()
        G = self.G if not inverse else np.conj(self.G.reshape(4, 4).T).reshape(2, 2, 2, 2)
        K = self.K if not inverse else np.ascontiguousarray(self.K.conj().T)
        if inverse:
            for x in range(self.N):
                self._kick(psi, K, x, dR)
            for layer in reversed(self.layers):
                for a, b in layer:
                    self._gate(psi, G, a, b, dR)
        else:
            for layer in self.layers:
                for a, b in layer:
                    self._gate(psi, G, a, b, dR)
            for x in range(self.N):
                self._kick(psi, K, x, dR)
        return psi

    def number_weights(self, psi, dR=1):
        """probability of each total particle number (summed over reference branches)."""
        p = (np.abs(psi.reshape(2 ** self.N, dR)) ** 2).sum(1)
        pc = np.zeros(2 ** self.N, dtype=np.int8)
        idx = np.arange(2 ** self.N, dtype=np.int64)
        for x in range(self.N):
            pc += ((idx >> x) & 1).astype(np.int8)
        del idx
        return np.bincount(pc, weights=p, minlength=self.N + 1)
