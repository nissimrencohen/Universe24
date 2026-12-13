"""E18 R4 (D6 round 6, pre-registered qca/PREREG_D6_step6.md Addendum A4): Dirac mass in the spinor block.
Derivation (qca/DERIVATION_D6_step6.md): on the E1/2 block, H - wbar = (delta/2) tau_W + (1/3)(k.sigma)(a.tau), so
E^2 = (m +- (cos phi/3)|k|)^2 + (sin^2 phi/9) k^2, m = delta/2, cos phi = tau_W . a; s = 0 <=> phi = pi/2 -> E^2 = m^2 + k^2/9.
Closed-form construction (no optimizer): build the block's commutant Pauli basis tau from the cluster projectors and the
G-averaged intertwiner, find the axis a from the rank-1 quadratic form f(n) = ||Q_n N'_z Q_n||^2, choose tau_W at angle phi.
SEPARATE LAW (Universe24-Q).  Usage: python e18_dirac_mass.py -> runs/E18_dirac_mass/result.json
"""
from _common import RUNS, provenance
import sys, json, time
import numpy as np
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[1]))
from qca.u24q import random_covariant_coin
from qca.dispersion import clusters, PT, LEFT, U_of_k, NPRIME, H1
import e15_dispersion as E15

OUT = RUNS / 'E18_dirac_mass'
DIRS = [np.array(d, float) / np.linalg.norm(d) for d in ([1, 0, 0], [1, 1, 0], [1, 1, 1], [1, 2, 3])]


def log(*a):
    print(time.strftime('%H:%M:%S'), *a, flush=True)


def block_paulis(cl, ir):
    i1, i2 = [i for i, k in enumerate(cl) if list(k['irreps']) == [ir]]
    Q1, Q2 = cl[i1]['B'] @ cl[i1]['B'].conj().T, cl[i2]['B'] @ cl[i2]['B'].conj().T
    X = np.random.default_rng(1).normal(size=(48, 48)) + 0j
    T = sum(LEFT[q] @ X @ LEFT[q].T for q in range(48)) / 48       # commutes with L
    T = Q1 @ T @ Q2                                                 # intertwiner cluster2 -> cluster1 (Hom_G = C)
    T /= np.sqrt(np.trace(T.conj().T @ T).real / 2)                 # T T^+ = Q1 (dim rho = 2)
    tz, tx, ty = Q1 - Q2, T + T.conj().T, -1j * (T - T.conj().T)
    return (i1, i2), Q1 + Q2, (tx, ty, tz)


def axis(P, taus):
    """a-hat from f(n) = ||Q_n N'_z Q_n||_F^2 = lambda (n.a)^2 (rank-1 quadratic form), Q_n = (P + n.tau)/2."""
    def f(n):
        Q = (P + sum(n[i] * taus[i] for i in range(3))) / 2
        M = Q @ np.diag(NPRIME[:, 2]) @ Q
        return np.sum(np.abs(M) ** 2)
    e = np.eye(3); M = np.zeros((3, 3))
    for i in range(3):
        M[i, i] = f(e[i])
    for i in range(3):
        for j in range(i + 1, 3):
            M[i, j] = M[j, i] = (f((e[i] + e[j]) / np.sqrt(2)) - (M[i, i] + M[j, j]) / 2)
    w, V = np.linalg.eigh(M)
    return V[:, -1], w


def build(seed, ir, m, phi):
    C0 = random_covariant_coin(seed); cl = clusters(C0)
    (i1, i2), P, taus = block_paulis(cl, ir)
    a, w = axis(P, taus)
    perp = np.cross(a, [1, 0, 0] if abs(a[0]) < 0.9 else [0, 1, 0]); perp /= np.linalg.norm(perp)
    n = np.cos(phi) * a + np.sin(phi) * perp
    Ntau = sum(n[i] * taus[i] for i in range(3))
    Qp, Qm = (P + Ntau) / 2, (P - Ntau) / 2
    others = [i for i in range(18) if i not in (i1, i2)]
    slots = 2 * np.pi * np.arange(17) / 17                          # equal spacing; the spinor pair shares slot 0
    wbar = 0.0
    U0 = np.exp(-1j * (wbar + m)) * Qp + np.exp(-1j * (wbar - m)) * Qm
    for j, i in enumerate(others):
        U0 = U0 + np.exp(-1j * slots[j + 1]) * cl[i]['B'] @ cl[i]['B'].conj().T
    C = np.linalg.inv(PT) @ U0
    cov = max(np.abs(LEFT[q] @ C - C @ LEFT[q]).max() for q in range(48))
    return C, wbar, {'a': a.tolist(), 'formeig': w.tolist(), 'cos_phi': float(np.dot(n, a)), 'cov': float(cov),
                     'unitarity': float(np.abs(C @ C.conj().T - np.eye(48)).max()),
                     'slope_check': float(np.abs(np.linalg.eigvalsh(H1(np.linalg.qr(Qp)[0][:, :2] if False else
                                                                          np.linalg.svd(Qp)[0][:, :2], np.eye(3)))).max())}


def test(C, wbar, m, cphi):
    sphi2 = 1 - cphi ** 2
    worst, rows = 0.0, []
    for kn in np.geomspace(m / 10, 10 * m, 21):
        for d in DIRS:
            w = -np.angle(np.linalg.eigvals(U_of_k(kn * d, C)))
            dd = np.angle(np.exp(1j * (w - wbar)))
            got = np.sort(dd[np.argsort(np.abs(dd))[:4]] ** 2)
            pred = np.sort([(m + s * cphi * kn / 3) ** 2 + sphi2 * kn ** 2 / 9 for s in (1, -1)] * 2)
            rel = float(np.abs(got - pred).max() / pred.max())
            worst = max(worst, rel); rows.append((float(kn), rel))
    return worst, rows


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    out = {'cases': []}
    for seed in (4000, 4001, 4002):
        for m in (1e-3, 1e-2):
            for label, phi in (('mass', np.pi / 2), ('control_phi0', 0.0), ('control_phi45', np.pi / 4)):
                if label != 'mass' and m != 1e-2:
                    continue
                C, wbar, info = build(seed, 'E1/2', m, phi)
                worst, rows = test(C, wbar, m, info['cos_phi'])
                by_k = {}
                for kn, rel in rows:
                    by_k[kn] = max(by_k.get(kn, 0), rel)
                case = {'seed': seed, 'm': m, 'label': label, **info, 'max_rel_err': worst,
                        'rel_err_by_k': sorted(by_k.items()), 'pass_1e-3': worst <= 1e-3}
                out['cases'].append(case)
                log(seed, m, label, 'cos_phi', round(info['cos_phi'], 12), 'cov', f"{info['cov']:.1e}",
                    'max rel err', f'{worst:.2e}', 'at k=m', f"{min(by_k.items(), key=lambda t: abs(t[0] - m))[1]:.1e}")
    mass = [c for c in out['cases'] if c['label'] == 'mass']
    out['R4_numeric_pass'] = bool(len({c['seed'] for c in mass if c['pass_1e-3']}) >= 3 and all(c['pass_1e-3'] for c in mass))
    (OUT / 'result.json').write_text(json.dumps({'provenance': provenance(), **out}, indent=1, default=E15._js) + '\n')
    log('R4 numeric pass (registered bar)', out['R4_numeric_pass'])


if __name__ == '__main__':
    main()
