"""E17 descriptives (pre-registered in qca/PREREG_D6_step5.md, 'Descriptive'): emergence scale kappa_1%.
kappa_1% = smallest |k| at which the spread max|v|/min|v| - 1 of group speeds among the continued nonzero-slope
massless bands exceeds 1%, over 26 lattice directions (6 axis, 12 face, 8 body) [+ generic (1,2,3)/sqrt14 reported].
Continuation as in e17_packets (implementation note 3). Group speed = central difference d omega / d|k|."""
import sys, json
import numpy as np
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[1]))
from qca.dispersion import U_of_k, clusters, H1
from e17_packets import eig_unitary

DIRS26 = [np.array(v, float) / np.linalg.norm(v) for v in
          [(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)] +
          [(a,b,0) for a in (1,-1) for b in (1,-1)] + [(a,0,b) for a in (1,-1) for b in (1,-1)] + [(0,a,b) for a in (1,-1) for b in (1,-1)] +
          [(a,b,c) for a in (1,-1) for b in (1,-1) for c in (1,-1)]]
GENERIC = np.array([1, 2, 3.]) / np.sqrt(14)
KS = np.geomspace(1e-5, 0.3, 70)


def band_omegas(C, k, cl, lin):
    n = np.linalg.norm(k); kh = k / n
    w, V = eig_unitary(U_of_k(k, C))
    om = -np.angle(w)
    W = np.stack([np.sum(np.abs(c['B'].conj().T @ V) ** 2, axis=0) for c in cl])
    owner = W.argmax(0)
    out = []
    for i in lin:
        js = np.where(owner == i)[0]
        if len(js) != cl[i]['dim']:
            return None
        sl = np.sort(np.linalg.eigvalsh(H1(cl[i]['B'], kh)))
        d = np.sort(np.angle(np.exp(1j * (om[js] - cl[i]['omega']))))
        out.extend(d[np.abs(sl) >= 1e-6])
    return np.array(out)


def speeds(C, khat, kn, cl, lin, h=None):
    h = h or max(1e-7, 1e-3 * kn)
    a, b = band_omegas(C, (kn - h) * khat, cl, lin), band_omegas(C, (kn + h) * khat, cl, lin)
    if a is None or b is None or len(a) != len(b):
        return None
    return np.abs((b - a) / (2 * h))


def kappa1(C, dirs=DIRS26):
    cl = clusters(C)
    lin = [i for i, c in enumerate(cl) if np.abs(np.linalg.eigvalsh(H1(c['B'], np.eye(3)))).max() >= 1e-6]
    worst_k, profile = None, []
    for kn in KS:
        spread = 0.0
        for d in dirs:
            v = speeds(C, d, kn, cl, lin)
            if v is None:
                spread = np.inf; break
            spread = max(spread, v.max() / v.min() - 1)
        profile.append((float(kn), float(spread)))
        if worst_k is None and spread > 0.01:
            worst_k = float(kn)
    return worst_k, profile


if __name__ == '__main__':
    import e17_universal_cone as E
    from qca.u24q import random_covariant_coin
    coins = {}
    for arg in sys.argv[1:]:
        if arg.startswith('npy:'):
            coins[arg] = E.coin(np.load(arg[4:])[:48])
        else:
            coins['generic_' + arg] = random_covariant_coin(int(arg))
    for name, C in coins.items():
        k26, prof = kappa1(C)
        kg, profg = kappa1(C, [GENERIC])
        print(name, 'kappa1%(26 dirs)', k26, 'kappa1%(1,2,3)', kg)
        print('  spread at k=1e-4,1e-3,1e-2,0.05,0.1:', [round(s, 4) for k, s in prof if any(abs(k / x - 1) < 0.08 for x in (1e-4, 1e-3, 1e-2, 0.05, 0.1))])
