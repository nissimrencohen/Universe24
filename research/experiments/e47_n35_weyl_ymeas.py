"""N35 (PREREG_D6_step8): N26 rerun with y = c3/(measured axial slope s) (no p48 artefact, F79), plus the N33
closed-form terms for the Weyl cones.  -> runs/E26_tnodes/n35.json"""
import json, time
import e46_n33_axial as A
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


def yw(p, ref, r=0.02, M=16, order=3):
    C = E17.coin(p[:48]); ws = weyl(C); c = cval(p); out = []
    for w0 in ref:
        k = min(ws, key=lambda q: abs(np.angle(np.exp(1j * (q['omega'] - w0)))))
        if abs(np.angle(np.exp(1j * (k['omega'] - w0)))) > 1e-3:
            return None
        s = np.linalg.eigvalsh(H1(k['B'], Z))[1]
        out.append(band_coeffs(C, k['omega'], s, Z, r=r, M=M)[order].real / s)
    return np.array(out)


if __name__ == '__main__':
    res = {}
    for lab, f in PTS.items():
        p = np.array(json.loads(f.read_text())['p']); C = E17.coin(p[:48]); ref = [k['omega'] for k in weyl(C)]
        y = yw(p, ref); y01 = yw(p, ref, r=0.01, M=32); K = kernel_nogap(p)
        rows, rows2, nnone = [], [], 0
        for e in np.eye(49):
            a, b = yw(p + H * e, ref), yw(p - H * e, ref)
            a2, b2 = yw(p + H * e, ref, order=2), yw(p - H * e, ref, order=2)
            if a is None or b is None or a2 is None or b2 is None:
                nnone += 1; continue                                # amendment 2: record, skip that column
            rows.append((a - b) / (2 * H)); rows2.append((a2 - b2) / (2 * H))
        if nnone:
            print('N35', lab, 'FD None columns', nnone, flush=True)
        J = np.array(rows).T; J2 = np.array(rows2).T
        if nnone:                                                   # cannot project a partial Jacobian onto K
            res[lab] = {'failed': f'{nnone} FD columns None'}; continue
        ratio = np.linalg.norm(J @ K, axis=1) / np.linalg.norm(J, axis=1); c = cval(p)
        ratio2 = np.linalg.norm(J2 @ K, axis=1) / np.linalg.norm(J2, axis=1)
        cf = [A.decomp(C, k, Z, band=1) for k in weyl(C)]
        res[lab + '_closed'] = cf
        res[lab] = {'c': c, 'omega': ref, 'irreps': [str(list(k['irreps'])[0]) for k in weyl(C)], 'y3': y.tolist(),
                    'cauchy_r01_vs_r02': float(np.abs(y - y01).max()), 'lattice': [-1 / 6 + r['c'] ** 2 / 6 for r in cf], 'y3_vs_e38': float(np.abs(y - np.array([r['c3_e38'] / r['c'] for r in cf])).max()),
                    'full': np.linalg.norm(J, axis=1).tolist(), 'family': np.linalg.norm(J @ K, axis=1).tolist(), 'ratio': ratio.tolist(),
                    'n_unlocked': int(np.sum(ratio >= 0.2)), 'n_locked': int(np.sum(ratio <= 0.05)),
                    'class': ['locked' if x <= 0.05 else 'unlocked' if x >= 0.2 else 'intermediate' for x in ratio],
                    'null_ratio': float(np.sqrt(K.shape[1] / 49)), 'c2_ratio': ratio2.tolist(), 'fd_none': nnone}
        print(time.strftime('%H:%M:%S'), 'N35', lab, 'c %.4f' % c, 'y3', np.round(y, 4), 'ratio', np.round(ratio, 4), 'c2 ratio', np.round(ratio2, 3), 'cauchy %.1e' % res[lab]['cauchy_r01_vs_r02'], flush=True)
    ok = [l for l in PTS if 'failed' not in res[l]]
    res['H35a_met'] = bool(len(ok) == len(PTS) and all(res[l]['n_unlocked'] >= 3 for l in ok))
    res['lock_present'] = bool(len(ok) == len(PTS) and all(res[l]['n_locked'] >= 3 for l in ok))
    cf = [r for l in PTS for r in res.get(l + '_closed', [])]
    res['closed_identity_max'] = float(max(abs(r['c3_pred'] - r['c3_e38']) for r in cf))
    res['closed_Rin_max'] = float(max(abs(r['R_in']) for r in cf))
    res['H35b_frac'] = float(np.mean([abs(r['T2_K']) > abs(r['T0_c2over6']) + abs(r['T1_P0weight']) for r in cf]))
    res['H35b_met'] = res['H35b_frac'] >= 0.75                          # descriptive only (review)
    res['closed_rows'] = len(cf)
    (OUT / 'n35.json').write_text(json.dumps(res, indent=1, default=A.JD) + '\n')
    print('N35 DONE H35a(no lock)', res['H35a_met'], 'lock_present', res['lock_present'], 'H35b', res['H35b_met'], res['H35b_frac'],
          'identity %.1e Rin %.1e' % (res['closed_identity_max'], res['closed_Rin_max']), flush=True)
