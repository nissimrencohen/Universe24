"""N15 registered run. Step 1 (bar): exact c3 vs band_coeffs on 24 cone values at 5 family points, max diff <= 1e-8;
r=0.01 vs 0.02 logged. Step 2 (descriptive): z-component pieces' family vs full gradients; in-cluster psi' norm, family
vs 5 generic coins. -> runs/E26_tnodes/n15.json"""
import json, time
import numpy as np
import e17_universal_cone as E17
import e19_second_order as E19
from e22_weyl_iso import band_coeffs
from e33_n9_sumrule import matched, DIRS
from e32_n8_family import OUT, kernel_nogap, cval
from qca.dispersion import H1, clusters
import e38_n15_c3exact as X

PTS = [('T8', E19.OUT / 'lm_tensor_8.json'), ('T16', E19.OUT / 'lm_tensor_16.json'), ('N8end', OUT / 'n8_14.json'),
       ('N11end', OUT / 'n11_2_n8end_A.json'), ('N10b', OUT / 'n8_g0.15_c0.06_end_14.json')]


def step1():
    rows = []; worst = 0.0
    for lab, f in PTS:
        p = np.array(json.loads(f.read_text())['p']); C = E17.coin(p[:48]); tc = matched(C); dmax = 0.0; emax = 0.0
        for k in tc:
            for d in DIRS:
                e = np.linalg.eigvalsh(H1(k['B'], d))
                for band in (0, 2):
                    ex = X.c123(C, k, d, band)['c3']
                    a = band_coeffs(C, k['omega'], e[band], d, r=0.02, M=16)[3].real
                    b = band_coeffs(C, k['omega'], e[band], d, r=0.01, M=32)[3].real
                    dmax = max(dmax, abs(ex - a)); emax = max(emax, abs(a - b))
        rows.append({'pt': lab, 'c': cval(p), 'max_diff_exact_vs_cauchy': dmax, 'cauchy_r01_vs_r02': emax}); worst = max(worst, dmax)
        print(time.strftime('%H:%M:%S'), 'N15 step1', rows[-1], flush=True)
    return rows, worst


def zparts(p, j):
    C = E17.coin(p[:48]); tc = matched(C)
    if tc is None:
        return None
    r = X.c123(C, tc[j], DIRS[0], 2); c = cval(p)
    return np.array([r['parts']['gauge'], r['parts']['out'], r['parts']['psi1Dpsi1'], r['c3']]) / c


def step2():
    res = {}
    for lab, f in PTS[2:3] + PTS[0:1]:
        p = np.array(json.loads(f.read_text())['p']); K = kernel_nogap(p); h = 1e-5; out = {}
        for j in range(4):
            J = np.array([(zparts(p + h * e, j) - zparts(p - h * e, j)) / (2 * h) for e in np.eye(49)]).T     # 4 x 49
            out[f'cl{j+1}'] = {'value': zparts(p, j).tolist(), 'full': np.linalg.norm(J, axis=1).tolist(),
                               'family': np.linalg.norm(J @ K, axis=1).tolist()}
        res[lab] = out
        print(time.strftime('%H:%M:%S'), 'N15 step2', lab, {k: [np.round(v['value'], 4).tolist(), np.round(np.array(v['family']) / np.array(v['full']), 3).tolist()] for k, v in out.items()}, flush=True)
    # in-cluster psi' structural test
    inc = {'family': [], 'generic': []}
    for lab, f in PTS:
        p = np.array(json.loads(f.read_text())['p']); C = E17.coin(p[:48]); tc = matched(C)
        inc['family'].append(max(X.c123(C, k, d, 2)['in1_norm'] / X.c123(C, k, d, 2)['psi1_norm'] for k in tc for d in DIRS))
    rng = np.random.default_rng(7)
    for _ in range(5):
        C = E17.coin(rng.normal(size=48)); vals = []
        for k in clusters(C):
            if not E19.is_spinor(k['B']) and k['dim'] == 3 and list(k['irreps'])[0] in ('T1', 'T2'):
                for d in DIRS:
                    e = np.linalg.eigvalsh(H1(k['B'], d))
                    if np.min(np.diff(e)) > 0.03:
                        r = X.c123(C, k, d, 2); vals.append(r['in1_norm'] / r['psi1_norm'])
        inc['generic'].append(max(vals) if vals else None)
    print(time.strftime('%H:%M:%S'), 'N15 in-cluster psi1 share', inc, flush=True)
    return res, inc


if __name__ == '__main__':
    rows, worst = step1()
    out = {'step1': rows, 'step1_worst': worst, 'bar_met': worst <= 1e-8}
    (OUT / 'n15.json').write_text(json.dumps(out, indent=1, default=lambda o: o.item() if hasattr(o, 'item') else str(o)) + '\n')
    print('N15 STEP1', 'worst %.2e' % worst, 'bar', out['bar_met'], flush=True)
    if out['bar_met']:
        out['step2'], out['in_cluster'] = step2()
        (OUT / 'n15.json').write_text(json.dumps(out, indent=1, default=lambda o: o.item() if hasattr(o, 'item') else str(o)) + '\n')
    print('N15 DONE', flush=True)
