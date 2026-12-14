"""N26 (PREREG_D6_step8): is the axial third-order lock also present for the spinor (Weyl, 2-dim) cones, whose
second order the family does NOT constrain?  -> runs/E26_tnodes/n26.json"""
import json, time
import numpy as np
import e17_universal_cone as E17
import e19_second_order as E19
from e22_weyl_iso import band_coeffs
from e32_n8_family import OUT, kernel_nogap, cval
from qca.dispersion import clusters, H1

PTS = {'N8end': OUT / 'n8_14.json', 'T8': E19.OUT / 'lm_tensor_8.json', 'n10b': OUT / 'n8_g0.15_c0.06_end_14.json'}
Z = np.array([0, 0, 1.0]); H = 1e-5


def weyl(C):
    return sorted([k for k in clusters(C) if E19.is_spinor(k['B']) and k['dim'] == 2], key=lambda k: k['omega'])


def yw(p, ref, r=0.02, M=16):
    C = E17.coin(p[:48]); ws = weyl(C); c = cval(p); out = []
    for w0 in ref:
        k = min(ws, key=lambda q: abs(np.angle(np.exp(1j * (q['omega'] - w0)))))
        if abs(np.angle(np.exp(1j * (k['omega'] - w0)))) > 1e-3:
            return None
        s = np.linalg.eigvalsh(H1(k['B'], Z))[1]
        out.append(band_coeffs(C, k['omega'], s, Z, r=r, M=M)[3].real / c)
    return np.array(out)


if __name__ == '__main__':
    res = {}
    for lab, f in PTS.items():
        p = np.array(json.loads(f.read_text())['p']); C = E17.coin(p[:48]); ref = [k['omega'] for k in weyl(C)]
        y = yw(p, ref); y01 = yw(p, ref, r=0.01, M=32); K = kernel_nogap(p)
        J = np.array([(yw(p + H * e, ref) - yw(p - H * e, ref)) / (2 * H) for e in np.eye(49)]).T
        ratio = np.linalg.norm(J @ K, axis=1) / np.linalg.norm(J, axis=1); c = cval(p)
        res[lab] = {'c': c, 'omega': ref, 'irreps': [str(list(k['irreps'])[0]) for k in weyl(C)], 'y3': y.tolist(),
                    'cauchy_r01_vs_r02': float(np.abs(y - y01).max()), 'lattice': -1 / 6 + c ** 2 / 6,
                    'full': np.linalg.norm(J, axis=1).tolist(), 'family': np.linalg.norm(J @ K, axis=1).tolist(), 'ratio': ratio.tolist(),
                    'n_unlocked': int(np.sum(ratio >= 0.2)), 'n_locked': int(np.sum(ratio <= 0.05))}
        print(time.strftime('%H:%M:%S'), 'N26', lab, 'c %.4f' % c, 'y3', np.round(y, 4), 'ratio', np.round(ratio, 4), 'cauchy %.1e' % res[lab]['cauchy_r01_vs_r02'], flush=True)
    res['prediction_met'] = bool(all(res[l]['n_unlocked'] >= 3 for l in PTS))
    res['lock_present'] = bool(all(res[l]['n_locked'] >= 3 for l in PTS))
    (OUT / 'n26.json').write_text(json.dumps(res, indent=1) + '\n')
    print('N26 DONE prediction(no lock)', res['prediction_met'], 'lock_present', res['lock_present'], flush=True)
