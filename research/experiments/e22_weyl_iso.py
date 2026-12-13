"""E22 (D6 round 6): R3' descriptive Weyl-band expansion and I1 inverse search (pre-registered in qca/PREREG_D6_step6.md).
Taylor coefficients of a Weyl band along a ray are obtained by a Cauchy integral in complex t: the band branch
w_b(t) = w_c + s t + lam t^2 + g3 t^3 + ... is analytic near t = 0 (non-degenerate for t != 0), so sampling
U_of_k(t khat) at t = r e^{i theta_j} and FFT-ing i log(eigenvalue) gives the coefficients with roundoff ~ eps / r^n.
Band form (claims 2-3): lam isotropic, g3(khat) = +-(a + b * sum khat_i^4).
SEPARATE LAW (Universe24-Q).
"""
from _common import RUNS, provenance
import sys, json, time
import numpy as np
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[1]))
from qca.dispersion import clusters, NVEC, PT
from qca.u24q import random_covariant_coin
import e15_dispersion as E15

OUT = RUNS / 'E22_weyl_iso'


def log(*a):
    print(time.strftime('%H:%M:%S'), *a, flush=True)


def U_c(k, C):
    """U(k) for complex k (analytic continuation of U_of_k)."""
    return PT @ (np.exp(-1j * (NVEC @ k))[:, None] * C)


def band_coeffs(C, w0, s, khat, r=0.02, M=16, nmax=5):
    """Taylor coefficients c_0..c_nmax of the branch with w(t) ~ w0 + s t, along khat (s != 0, non-degenerate)."""
    th = 2 * np.pi * np.arange(M) / M
    ts = r * np.exp(1j * th)
    vals = np.empty(M, complex)
    for j, t in enumerate(ts):
        lam = np.linalg.eigvals(U_c(t * khat, C))
        w = 1j * np.log(lam)                                  # complex quasi-energy, U = e^{-i w}
        w = w0 + np.angle(np.exp(1j * (w.real - w0))) + 1j * w.imag
        vals[j] = w[np.argmin(np.abs(w - (w0 + s * t)))]
    co = np.fft.fft(vals) / M                                  # c_n r^n e^{i n th}
    return np.array([co[n] / r ** n for n in range(nmax + 1)])


def weyl_clusters(C):
    out = []
    for k in clusters(C):
        if list(k['irreps'])[0] in ('E1/2', 'E5/2'):
            h = np.einsum('gi,g,gj->ij', k['B'].conj(), NVEC_PRIME_Z(), k['B'])
            out.append(k)
    return out


def NVEC_PRIME_Z():
    from qca.dispersion import NPRIME
    return NPRIME[:, 2]


def weyl_data(C, dirs):
    """for each E1/2/E5/2 cluster and direction: slopes s (+-), coefficients lam (c2), g3 (c3), c4."""
    from qca.dispersion import H1
    res = []
    for k in clusters(C):
        ir = list(k['irreps'])[0]
        if ir not in ('E1/2', 'E5/2'):
            continue
        for kh in dirs:
            e = np.linalg.eigvalsh(H1(k['B'], kh))
            for s in e:
                co = band_coeffs(C, k['omega'], s, kh)
                res.append({'irrep': ir, 'omega': k['omega'], 'khat': kh.tolist(), 's': float(s),
                            'c1': complex(co[1]), 'lam': complex(co[2]), 'g3': complex(co[3]), 'c4': complex(co[4])})
    return res


if __name__ == '__main__':
    pass
