"""T1 (PREREG_TOP5_cloud.md): l=3 (xyz) vs l=4 angular content of Weyl-cluster dispersion; 2O coins vs 2T control.
Usage: python t1_ell.py -> runs/T1_ell/result.json"""
import json, time
import numpy as np
from e22_weyl_iso import band_coeffs, OUT as _o
from e17_descriptives import DIRS26
from e19_second_order import LEFT, RUNS
from qca.u24q import random_covariant_coin
from qca.dispersion import clusters, H1

OUT = RUNS / 'T1_ell'
D = np.array(DIRS26)
_u = np.random.default_rng(1).normal(size=(200000, 3)); _u /= np.linalg.norm(_u, axis=1)[:, None]
N3 = 1 / np.sqrt(np.mean((_u[:, 0] * _u[:, 1] * _u[:, 2]) ** 2)); N4 = 1 / np.sqrt(np.mean(((_u ** 4).sum(1) - 0.6) ** 2))
EVEN = np.vstack([np.ones(26), N4 * ((D ** 4).sum(1) - 0.6)]).T                 # l=0, l=4 (sphere RMS 1)
ODD = np.vstack([np.ones(26), N3 * D[:, 0] * D[:, 1] * D[:, 2], N4 * ((D ** 4).sum(1) - 0.6)]).T   # odd part: 1, l=3, l=4


def two_t():
    """commutator subgroup of 2O (order 24) from the left-regular matrices."""
    idx = {LEFT[q].tobytes(): q for q in range(48)}
    inv = {q: idx[LEFT[q].T.copy().tobytes()] for q in range(48)}
    S = {idx[(LEFT[g] @ LEFT[h] @ LEFT[inv[g]] @ LEFT[inv[h]]).tobytes()] for g in range(48) for h in range(48)}
    while True:
        S2 = S | {idx[(LEFT[a] @ LEFT[b]).tobytes()] for a in S for b in S}
        if S2 == S:
            return sorted(S)
        S = S2


def coin_2t(seed, sub):
    rng = np.random.default_rng(seed)
    A = rng.normal(size=(48, 48)) + 1j * rng.normal(size=(48, 48)); H = (A + A.conj().T) / 2
    H = sum(LEFT[q] @ H @ LEFT[q].T for q in sub) / len(sub)
    w, V = np.linalg.eigh(H)
    return (V * np.exp(1j * w)) @ V.conj().T


def weights(C):
    out = []
    for k in clusters(C):
        if k['B'].shape[1] != 2:
            continue
        e = np.linalg.eigvalsh(H1(k['B'], np.eye(3)[2]))
        if abs(e[1]) < 1e-6:
            continue
        cp, cm = [], []
        for kh in DIRS26:
            ee = np.linalg.eigvalsh(H1(k['B'], kh))
            cp.append(band_coeffs(C, k['omega'], ee[1], kh)); cm.append(band_coeffs(C, k['omega'], ee[0], kh))
        cp, cm = np.real(cp), np.real(cm)
        row = {'omega': k['omega']}
        for n in (2, 3):
            for part, v in (('even', (cp[:, n] + cm[:, n]) / 2), ('odd', (cp[:, n] - cm[:, n]) / 2)):
                B = ODD if part == 'odd' else EVEN
                c, *_ = np.linalg.lstsq(B, v, rcond=None)
                row[f'c{n}_{part}'] = {'l0': float(c[0]), 'l3': float(c[1]) if part == 'odd' else 0.0,
                                       'l4': float(c[-1]), 'resid': float(np.abs(B @ c - v).max())}
        out.append(row)
    return out


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    sub = two_t(); assert len(sub) == 24, len(sub)
    res = {'2O': {}, '2T': {}}
    for sd in range(5000, 5005):
        res['2O'][sd] = weights(random_covariant_coin(sd))
        res['2T'][sd] = weights(coin_2t(sd, sub))
    l3 = {g: max((abs(r[f]['l3']) for c in res[g].values() for r in c for f in r if f != 'omega'), default=None) for g in res}
    l4 = {g: max((abs(r[f]['l4']) for c in res[g].values() for r in c for f in r if f != 'omega'), default=None) for g in res}
    ncl = {g: sum(len(c) for c in res[g].values()) for g in res}
    print(time.strftime('%H:%M:%S'), 'max |l3|', l3, 'max |l4|', l4, 'weyl clusters', ncl, flush=True)
    (OUT / 'result.json').write_text(json.dumps({'max_l3': l3, 'max_l4': l4, 'clusters': ncl, 'detail': res}, indent=1, default=str) + '\n')


if __name__ == '__main__':
    main()
