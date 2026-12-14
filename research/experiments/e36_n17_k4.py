"""N17 (PREREG_D6_step8): direct eigenphase check of the N11 zero (cluster 1 / 111 / + band, c3/c ~ 1.8e-5).
Residual |omega(k) - omega0 - c1 k - c2 k^2| from eigenphases of U(k); log-log slope vs k.
Run (repo venv): python e36_n17_k4.py -> runs/E26_tnodes/n17.json"""
import json
import numpy as np
import e17_universal_cone as E17
from e22_weyl_iso import band_coeffs
from e29_n6_tensor3 import H1
from e33_n9_sumrule import matched, DIRS
from e32_n8_family import OUT, cval
from qca.dispersion import U_of_k

KS = 10 ** np.linspace(-3, -1.5, 8)


def fit(C, k, d):
    e = np.linalg.eigvalsh(H1(k['B'], d)); s = e[2]
    co = band_coeffs(C, k['omega'], s, d, r=0.02, M=16)
    w0, c1, c2, c3, c4 = k['omega'], co[1].real, co[2].real, co[3].real, co[4].real
    res, gapk = [], []
    for kk in KS:
        lam = np.linalg.eigvals(U_of_k(kk * d, C)); w = -np.angle(lam)
        pred = w0 + c1 * kk + c2 * kk ** 2 + c3 * kk ** 3
        dist = np.abs(np.angle(np.exp(1j * (w - pred)))); o = np.argsort(dist); wb = w[o[0]]; gapk.append(float(dist[o[1]]))
        res.append(float(abs(np.angle(np.exp(1j * (wb - w0 - c1 * kk - c2 * kk ** 2))))))
    res = np.array(res); m = res > 1e-13
    slope = float(np.polyfit(np.log(KS[m]), np.log(res[m]), 1)[0]) if m.sum() >= 2 else None
    # signed residual / k^3 fit: c3 + c4 k + c5 k^2
    sg = []
    for kk in KS:
        lam = np.linalg.eigvals(U_of_k(kk * d, C)); w = -np.angle(lam); pred = w0 + c1 * kk + c2 * kk ** 2 + c3 * kk ** 3
        wb = w[np.argmin(np.abs(np.angle(np.exp(1j * (w - pred)))))]
        sg.append(float(np.angle(np.exp(1j * (wb - w0 - c1 * kk - c2 * kk ** 2)))) / kk ** 3)
    A = np.stack([np.ones_like(KS), KS, KS ** 2], 1)[m]; fc = np.linalg.lstsq(A, np.array(sg)[m], rcond=None)[0]
    return {'c1': c1, 'c2': c2, 'c3': c3, 'c4': c4, 'resid': res.tolist(), 'n_used': int(m.sum()), 'slope': slope,
            'fit_c3': float(fc[0]), 'fit_c4': float(fc[1]), 'fit_c3_rel_err': float(abs(fc[0] - c3) / abs(c3)),
            'k_star': float(abs(c3 / c4)) if c4 else None, 'track_gap_min': float(min(gapk))}


def main():
    p = np.array(json.loads((OUT / 'n11_2_n8end_A.json').read_text())['p']); C = E17.coin(p[:48]); tc = matched(C)
    out = {'c': cval(p), 'ks': KS.tolist(),
           'target_cl1_111': fit(C, tc[0], DIRS[2]), 'control_cl1_z': fit(C, tc[0], DIRS[0])}
    t, cc = out['target_cl1_111'], out['control_cl1_z']
    out['bar_met'] = bool(t['slope'] is not None and t['slope'] >= 3.8 and cc['slope'] is not None and 2.8 <= cc['slope'] <= 3.2
                          and t['fit_c3_rel_err'] <= 0.1 and t['k_star'] < KS[0])
    (OUT / 'n17.json').write_text(json.dumps(out, indent=1) + '\n')
    print('N17 target slope', t['slope'], 'c3/c', t['c3'] / out['c'], '| control slope', cc['slope'], 'c3/c', cc['c3'] / out['c'], '| fit c3 rel err', t['fit_c3_rel_err'], 'k*', t['k_star'], 'track gap', t['track_gap_min'], '| bar', out['bar_met'])


if __name__ == '__main__':
    main()
