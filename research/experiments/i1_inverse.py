"""I1 (PREREG_D6_step6.md, downgraded to descriptive): LM on generic 2O-covariant coins to null lambda_c (even c2)
and the cubic anisotropy b_c (odd c3 = a + b sum khat^4) of the 4 Weyl clusters, gap rule >= 0.25 as penalty.
Finite-difference Jacobian (no autodiff installed). Usage: python i1_inverse.py <seed> -> runs/I1_inverse/<seed>.json"""
import json, sys, time
import numpy as np
import e17_universal_cone as E17
from e22_weyl_iso import band_coeffs
from qca.dispersion import clusters, H1
from _common import RUNS

OUT = RUNS / 'I1_inverse'
ZH = np.array([0, 0, 1.0]); DH = np.ones(3) / np.sqrt(3)


def resid(x, full=False):
    C = E17.coin(x); cl = clusters(C)
    om = np.sort(np.mod([k['omega'] for k in cl], 2 * np.pi))
    gaps = np.diff(np.concatenate([om, [om[0] + 2 * np.pi]]))
    wl = sorted([k for k in cl if list(k['irreps'])[0] in ('E1/2', 'E5/2')], key=lambda k: k['omega'])
    lam, bb = [], []
    for k in wl:
        g = {}
        for name, kh in (('z', ZH), ('d', DH)):
            s = np.linalg.eigvalsh(H1(k['B'], kh))
            cp, cm = band_coeffs(C, k['omega'], s[1], kh), band_coeffs(C, k['omega'], s[0], kh)
            g[name] = ((cp[2] + cm[2]).real / 2, (cp[3] - cm[3]).real / 2)
        lam.append(g['z'][0]); bb.append((g['z'][1] - g['d'][1]) / (1 - 1 / 3))
    r = np.concatenate([lam, bb, 10 * np.maximum(0, 0.25 - gaps)])
    if full:
        return r, {'lam': lam, 'b': bb, 'mingap': float(gaps.min()), 'nweyl': len(wl)}
    return r


def lm(x, maxit=300, h=1e-6):
    r = resid(x); mu = 1e-3; hist = []
    for it in range(maxit):
        J = np.array([(resid(x + h * e) - r) / h for e in np.eye(len(x))]).T
        while True:
            dx = -np.linalg.solve(J.T @ J + mu * np.eye(len(x)), J.T @ r)
            xn = x + dx; rn = resid(xn)
            if len(rn) == len(r) and rn @ rn < r @ r:
                x, r, mu = xn, rn, max(mu / 3, 1e-12); break
            mu *= 4
            if mu > 1e8:
                return x, hist, 'stalled'
        hist.append(float(np.abs(r).max()))
        if hist[-1] < 1e-10:
            return x, hist, 'converged'
    return x, hist, 'maxit'


def main(seed):
    OUT.mkdir(parents=True, exist_ok=True); t = time.time()
    x0 = E17.x_from_seed(seed); _, d0 = resid(x0, True)
    x, hist, st = lm(x0.copy()); _, d = resid(x, True)
    res = {'seed': seed, 'status': st, 'iters': len(hist), 'start': d0, 'final': d,
           'max_lam': float(np.abs(d['lam']).max()), 'max_b': float(np.abs(d['b']).max()), 'x': x.tolist(),
           'secs': time.time() - t}
    print(time.strftime('%H:%M:%S'), seed, st, len(hist), 'lam %.1e b %.1e gap %.3f' % (res['max_lam'], res['max_b'], d['mingap']), flush=True)
    (OUT / f'{seed}.json').write_text(json.dumps(res, indent=1) + '\n')


if __name__ == '__main__':
    main(int(sys.argv[1]))
