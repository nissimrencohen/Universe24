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


def r3prime():
    """R3' descriptive run (amended after review 4)."""
    from e17_descriptives import DIRS26
    OUT.mkdir(parents=True, exist_ok=True)
    coins = [(f'generic_{sd}', random_covariant_coin(sd)) for sd in range(4000, 4005)]
    try:
        import e19_second_order as E19
        starts = json.loads((E19.OUT / 'starts.json').read_text())['starts'][:2]
        import e17_universal_cone as E17
        coins += [(s['name'], E17.coin(np.array(s['p'])[:48])) for s in starts]
    except Exception as ex:
        log('U1 coins unavailable', ex)
    out = {}
    from qca.dispersion import H1
    for name, C in coins:
        rows = []
        for k in clusters(C):
            ir = list(k['irreps'])[0]
            if ir not in ('E1/2', 'E5/2'):
                continue
            even2, even3, even4, odd1, odd3, q = [], [], [], [], [], []
            for kh in DIRS26:
                e = np.linalg.eigvalsh(H1(k['B'], kh))
                cp = band_coeffs(C, k['omega'], e[1], kh); cm = band_coeffs(C, k['omega'], e[0], kh)
                ev, od = (cp + cm) / 2, (cp - cm) / 2
                even2.append(ev[2]); even3.append(ev[3]); even4.append(ev[4]); odd1.append(od[1]); odd3.append(od[3])
                q.append(np.sum(kh ** 4))
            q = np.array(q); o3 = np.real(odd3)
            A = np.vstack([np.ones_like(q), q]).T
            (a, b), *_ = np.linalg.lstsq(A, o3, rcond=None)
            rows.append({'irrep': ir, 'omega': k['omega'], 's': float(np.real(odd1[0])),
                         'lam_mean': float(np.mean(np.real(even2))), 'lam_aniso': float(np.ptp(np.real(even2))),
                         'even_c3_max': float(np.abs(even3).max()), 'even_c4_range': [float(np.min(np.real(even4))), float(np.max(np.real(even4)))],
                         'odd_c1_aniso': float(np.ptp(np.abs(np.real(odd1)))), 'a': float(a), 'b': float(b),
                         'odd_c3_fit_resid': float(np.abs(A @ [a, b] - o3).max()), 'max_imag': float(max(np.abs(np.imag(even2)).max(), np.abs(np.imag(odd3)).max()))})
            log(name, ir, {kk: (round(v, 10) if isinstance(v, float) else v) for kk, v in rows[-1].items()})
        out[name] = rows
    (OUT / 'r3prime.json').write_text(json.dumps({'provenance': provenance(), **out}, indent=1, default=E15._js) + '\n')


if __name__ == '__main__' and len(sys.argv) > 1 and sys.argv[1] == 'r3prime':
    r3prime()
