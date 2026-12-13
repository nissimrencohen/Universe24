"""P1b core: two particles of the 2O walk with an on-site interaction phase, bound states in the K-resolved
continuum gap (Green-function / Koster-Slater form).

Step V = W (U x U), W = 1 + (e^{i phi} - 1) P0, P0 = projector on x1 = x2 (all internal states of the sigma sectors).
Eigenvalue lambda = e^{-iE} in the gap of {w_a(k) + w_b(K-k)}. With theta = w_a + w_b,
  P0 U2 (lambda - U2)^{-1} P0 = -1/2 - (i/2) H(E),   H(E) = n^-3 sum_k sum_ab cot((theta - E)/2) |u_ab><u_ab|,
H Hermitian (576 x 576 for one sigma) and increasing in E inside the gap. Bound states: h_j(E) = cot(phi/2).
Particles are distinguishable here (no exchange symmetry)."""
import numpy as np
import scipy.linalg as sl
import p1_composite as P

TWO_PI = 2 * np.pi


def sector_eig(C, k, s):
    """orthonormal eigenvectors (nk, 24, 24) in the 24-dim sector coordinates, and phases w (nk, 24) in [0, 2pi)."""
    U = P.U_of_k(k, C)
    B = P.SECT[s]
    Us = B.conj().T @ U @ B
    nk = len(k)
    Zs = np.empty((nk, 24, 24), complex); w = np.empty((nk, 24))
    for i in range(nk):
        T, Zi = sl.schur(Us[i], output='complex')
        Zs[i] = Zi; w[i] = np.mod(-np.angle(np.diag(T)), TWO_PI)
    return w, Zs


class KSector:
    """eigen data of both particles for total momentum K on the n^3 grid k1 = 2 pi (i + shift)/n, k2 = K - k1."""

    def __init__(self, C, sig, K, n, shift=(0., 0., 0.)):
        self.sig, self.n, self.K = sig, n, np.asarray(K, float)
        k1 = P.kgrid(n, shift)
        self.k1 = k1
        self.w1, self.Z1 = sector_eig(C, k1, sig[0])
        self.w2, self.Z2 = sector_eig(C, self.K[None, :] - k1, sig[1])
        self.theta = self.w1[:, :, None] + self.w2[:, None, :]            # (nk, 24, 24)
        # A[k, a, (i,i')] = v_a[i] v_a*[i'] for particle 1
        self.A = np.einsum('kia,kja->kaij', self.Z1, self.Z1.conj()).reshape(len(k1), 24, 576)

    def gap(self):
        """largest empty arc (exact, sorted) of theta; returns (lo, hi) with the gap = (lo, hi) mod 2 pi."""
        t = np.sort(np.mod(self.theta.ravel(), TWO_PI))
        d = np.diff(np.concatenate([t, [t[0] + TWO_PI]]))
        j = int(np.argmax(d))
        return float(t[j]), float(t[j] + d[j])

    def H(self, E):
        """576 x 576 Hermitian H(E) in the (i of particle 1, j of particle 2) product basis."""
        c = 1.0 / np.tan(np.mod(self.theta - E, TWO_PI) / 2)            # (nk, a, b)
        # Q[k, a, (j,j')] = sum_b c[k,a,b] w_b[j] w_b*[j']
        Q = np.einsum('kjb,kab,klb->kajl', self.Z2, c, self.Z2.conj()).reshape(len(self.k1), 24, 576)
        # M[(i,i'),(j,j')] = sum_k sum_a A[k,a,(i,i')] Q[k,a,(j,j')]
        M = np.tensordot(self.A, Q, axes=([0, 1], [0, 1])) / len(self.k1)
        M = M.reshape(24, 24, 24, 24).transpose(0, 2, 1, 3).reshape(576, 576)   # -> [(i,j),(i',j')]
        return (M + M.conj().T) / 2, float(np.abs(M - M.conj().T).max())

    def bound_states(self, phi, tol=1e-10, edge=1e-6):
        """all E in the gap with an eigenvalue of H(E) equal to cot(phi/2). Each eigenvalue branch is increasing in E,
        so for the j-th sorted eigenvalue a root exists iff h_j(lo+) < target < h_j(hi-); found by bisection."""
        lo, hi = self.gap()
        target = 1.0 / np.tan(phi / 2)
        a, b = lo + edge, hi - edge
        ha = np.linalg.eigvalsh(self.H(a)[0]); hb = np.linalg.eigvalsh(self.H(b)[0])
        roots = []
        for j in np.flatnonzero((ha < target) & (hb > target)):
            x, y = a, b
            while y - x > tol:
                m = 0.5 * (x + y)
                if np.linalg.eigvalsh(self.H(m)[0])[j] < target:
                    x = m
                else:
                    y = m
            roots.append(0.5 * (x + y))
        return {'gap': (lo, hi), 'E': sorted(np.mod(roots, TWO_PI).tolist()), 'n_branches_crossing': len(roots)}

    def bound_vector(self, E, phi):
        """chi = null vector at r = 0; returns |psi(r)|^2 on the n^3 relative lattice (normalised)."""
        Hm = self.H(E)[0]
        h, V = np.linalg.eigh(Hm)
        chi = V[:, int(np.argmin(np.abs(h - 1.0 / np.tan(phi / 2))))].reshape(24, 24)
        # psi = (lambda - U2)^{-1} (e^{i phi} - 1) chi: psi(k)_ab = <u_ab(k)|chi> / (e^{-iE} - e^{-i theta}), u_ab = v_a (x) w_b
        g = 1.0 / (np.exp(-1j * E) - np.exp(-1j * self.theta))
        amp = np.einsum('kia,ij,kjb->kab', self.Z1.conj(), chi, self.Z2.conj()) * g
        psi_k = np.einsum('kia,kab,kjb->kij', self.Z1, amp, self.Z2)          # (nk, 24, 24) internal
        n = self.n
        psi_r = np.fft.ifftn(psi_k.reshape(n, n, n, 576), axes=(0, 1, 2))
        w = (np.abs(psi_r) ** 2).sum(-1)
        return w / w.sum()


def loc_weight(wr, R):
    """weight of |psi(r)|^2 with |r|_inf <= R on the periodic n^3 relative lattice."""
    n = wr.shape[0]
    d = np.minimum(np.arange(n), n - np.arange(n))
    D = np.maximum.outer(np.maximum.outer(d, d), d)
    return float(wr[D <= R].sum())
