"""N18 (lemma check), N19 (axial specificity of the lock), N20 (fifth-order axial lock). PREREG_D6_step8.
usage: python e39_n18_20.py lemma | n19 | n20 [pt ...]   -> runs/E26_tnodes/n18.json, n19.json, n20_<pt>.json"""
import json, sys, time
import numpy as np
import e17_universal_cone as E17
import e19_second_order as E19
from e17_descriptives import DIRS26
from e22_weyl_iso import band_coeffs
from e33_n9_sumrule import matched, cplus, DIRS
from e32_n8_family import OUT, kernel_nogap, cval
from qca.dispersion import H1, clusters
import e38_n15_c3exact as X

PTS = {'T8': E19.OUT / 'lm_tensor_8.json', 'T16': E19.OUT / 'lm_tensor_16.json', 'N8end': OUT / 'n8_14.json',
       'N11end': OUT / 'n11_2_n8end_A.json', 'N10b': OUT / 'n8_g0.15_c0.06_end_14.json'}
JD = lambda o: o.item() if hasattr(o, 'item') else str(o)


def log(*a):
    print(time.strftime('%H:%M:%S'), *a, flush=True)


def loadp(lab):
    return np.array(json.loads(PTS[lab].read_text())['p'])


# ---------------- N18 ----------------
def lemma_cluster(C, k, allcl):
    """returns max rel commutator, max rel 3-invariant fit residual, gamma/beta, and claim-A max rel diff over DIRS26."""
    others = [(q['B'], q['omega']) for q in allcl if np.linalg.norm(q['B'].conj().T @ k['B']) < 1e-6]
    B, w = k['B'], k['omega']
    Hs = [E19.h_of(B, e) for e in np.eye(3)]
    comm, rows, rhs, A, Ash = 0.0, [], [], 0.0, 0.0
    for d in DIRS26:
        M = E19.mmat(B, w, others, d); h = E19.h_of(B, d)
        comm = max(comm, np.linalg.norm(M @ h - h @ M) / (np.linalg.norm(M) * np.linalg.norm(h) + 1e-300))
        Q3 = sum(d[i] ** 2 * Hs[i] @ Hs[i] for i in range(3))
        rows.append(np.stack([np.eye(3).ravel(), (h @ h).ravel(), Q3.ravel()], 1)); rhs.append(M.ravel())
        # claim A: e38 in-cluster psi' vs  -/+ M_{b'b}/(s - s')
        e, W = np.linalg.eigh(h)
        if np.min(np.diff(e)) > 1e-3:
            Bc = B @ W; Mb = W.conj().T @ M @ W
            for band in (0, 2):
                r = X.c123(C, k, d, band)
                pred = sum(Bc[:, j] * Mb[j, band] / (e[band] - e[j]) for j in range(3) if j != band)
                got = r['in1']                                   # error relative to |psi'| (the in-cluster part can be ~0)
                A = max(A, float(np.linalg.norm(got - pred) / r['psi1_norm']))
                Ash = max(Ash, float(np.linalg.norm(got) / r['psi1_norm']))
    R = np.concatenate(rows).astype(complex); y = np.concatenate(rhs)
    co, *_ = np.linalg.lstsq(R, y, rcond=None)
    fit = np.linalg.norm(R @ co - y) / np.linalg.norm(y)
    return {'comm': float(comm), 'fit3': float(fit), 'coef': [complex(c) for c in co],
            'gamma_over_beta': float(abs(co[2]) / max(abs(co[1]), 1e-300)), 'claimA': float(A), 'in_share_max': float(Ash)}


def lemma():
    out = {'family': {}, 'generic': []}
    for lab in PTS:
        C = E17.coin(loadp(lab)[:48]); allcl = clusters(C)
        out['family'][lab] = [lemma_cluster(C, k, allcl) for k in matched(C)]
        log('N18', lab, [{q: (round(v, 14) if isinstance(v, float) else None) for q, v in r.items() if q != 'coef'} for r in out['family'][lab]])
    rng = np.random.default_rng(7)
    for _ in range(5):
        C = E17.coin(rng.normal(size=48)); allcl = clusters(C)
        ks = [k for k in allcl if not E19.is_spinor(k['B']) and k['dim'] == 3 and list(k['irreps'])[0] in ('T1', 'T2')]
        out['generic'].append([lemma_cluster(C, k, allcl) for k in ks])
        log('N18 generic', [{q: (round(v, 6) if isinstance(v, float) else None) for q, v in r.items() if q != 'coef'} for r in out['generic'][-1]])
    # amendment 3: e38 c3 vs Cauchy at the generic coins (in1 = O(1) there)
    rng = np.random.default_rng(7); gd = 0.0
    for _ in range(5):
        C = E17.coin(rng.normal(size=48))
        for k in clusters(C):
            if E19.is_spinor(k['B']) or k['dim'] != 3 or list(k['irreps'])[0] not in ('T1', 'T2'):
                continue
            for d in DIRS:
                e = np.linalg.eigvalsh(H1(k['B'], d))
                if np.min(np.diff(e)) > 0.03:
                    for band in (0, 2):
                        gd = max(gd, abs(X.c123(C, k, d, band)['c3'] - band_coeffs(C, k['omega'], e[band], d, r=0.02, M=16)[3].real))
    out['generic_c3_exact_vs_cauchy'] = gd; log('N18 generic c3 exact vs Cauchy max diff %.2e' % gd)
    out['max_t2'] = {}
    for lab in PTS:
        p = loadp(lab); r2, mask = E19.so_residuals(p, E19.roles_full(p), with_mask=True)
        out['max_t2'][lab] = float(np.abs(r2[~mask]).max())
    out['fit_imag_max'] = float(max(abs(c.imag) for v in list(out['family'].values()) + out['generic'] for r in v for c in r['coef']))
    log('N18 max_t2', out['max_t2'], 'fit imag max %.2e' % out['fit_imag_max'])
    fam = [r for v in out['family'].values() for r in v]
    out['bar'] = {'comm_max': max(r['comm'] for r in fam),
                  'claimA_max': max(r['claimA'] for v in out['generic'] for r in v),
                  'fit3_max': max(r['fit3'] for r in fam + [r for v in out['generic'] for r in v])}
    out['bar_met'] = bool(out['bar']['comm_max'] <= 1e-9 and out['bar']['claimA_max'] <= 1e-9 and out['bar']['fit3_max'] <= 1e-9)
    (OUT / 'n18.json').write_text(json.dumps(out, indent=1, default=JD) + '\n')
    log('N18 DONE', out['bar'], 'bar', out['bar_met'])


# ---------------- N19 ----------------
YMEAS = __import__('os').environ.get('N19_YMEAS') == '1'     # N32: divide by the measured + band slope per direction


def yzx(p):
    """[y_z, y_111] for the + band of the 4 matched clusters (8 values)."""
    C = E17.coin(p[:48]); tc = matched(C); c = cval(p)
    if YMEAS:
        return np.array([cplus(C, k, d) / np.linalg.eigvalsh(H1(k['B'], d))[2] for k in tc for d in (DIRS[0], DIRS[2])])
    return np.array([cplus(C, k, d) / c for k in tc for d in (DIRS[0], DIRS[2])])


def n19(pts=('N8end', 'T8'), h=1e-5):
    res = {}
    for lab in pts:
        p = loadp(lab); K = kernel_nogap(p)
        J = np.array([(yzx(p + h * e) - yzx(p - h * e)) / (2 * h) for e in np.eye(49)]).T     # 8 x 49
        y = yzx(p); ss = np.linspace(1 / 3, 1, 21); cl = {}
        for j in range(4):
            gz, g1 = J[2 * j], J[2 * j + 1]
            ga, gb = (3 * g1 - gz) / 2, 3 * (gz - g1) / 2
            ratio = [float(np.linalg.norm((ga + s * gb) @ K) / np.linalg.norm(ga + s * gb)) for s in ss]
            cl[f'cl{j+1}'] = {'a': float((3 * y[2 * j + 1] - y[2 * j]) / 2), 'b': float(3 * (y[2 * j] - y[2 * j + 1]) / 2),
                              'ratio': ratio, 's_argmin': float(ss[int(np.argmin(ratio))]),
                              'flat_unresolved': bool(max(ratio) / min(ratio) < 2),
                              'ratio_a': float(np.linalg.norm(ga @ K) / np.linalg.norm(ga)),
                              'ratio_b': float(np.linalg.norm(gb @ K) / np.linalg.norm(gb))}
        res[lab] = cl; res[lab + '_dimK'] = int(K.shape[1]); res['null_ratio'] = float(np.sqrt(K.shape[1] / 49))
        log('N19', lab, {q: (round(v['s_argmin'], 3), round(min(v['ratio']), 4), round(v['ratio'][-1], 4), round(v['ratio'][0], 4)) for q, v in cl.items()})
    cls = [v for lab in pts for v in res[lab].values()]
    res['unresolved'] = [bool(v['flat_unresolved']) for v in cls]
    res['prediction_met'] = bool(all(v['s_argmin'] >= 0.9 for v in cls if not v['flat_unresolved']))
    res['ymeas'] = YMEAS
    (OUT / ('n32.json' if YMEAS else 'n19.json')).write_text(json.dumps(res, indent=1, default=JD) + '\n')
    log('N19 DONE prediction', res['prediction_met'])


# ---------------- N20 ----------------
R5, M5 = 0.05, 32


def y5z(p, r=None, M=None):
    """[y3_z, y5_z] of the + band of the 4 matched clusters (8 values)."""
    r = r or R5; M = M or M5
    C = E17.coin(p[:48]); tc = matched(C); c = cval(p); out = []
    for k in tc:
        e = np.linalg.eigvalsh(H1(k['B'], DIRS[0]))
        co = band_coeffs(C, k['omega'], e[2], DIRS[0], r=r, M=M)
        out += [co[3].real / c, co[5].real / c]
    return np.array(out)


def n20(lab, h=1e-4):
    p = loadp(lab); c = cval(p)
    a, b = y5z(p), y5z(p, r=0.04, M=32)
    xchk = float(np.max(np.abs(a - b)[1::2]))
    log('N20', lab, 'cross-check r=0.05 vs 0.04 (y5):', '%.2e' % xchk)
    out = {'xcheck_y5': xchk, 'c': c}
    if xchk > 1e-6:
        out['stopped'] = 'cross-check failed'; (OUT / f'n20_{lab}.json').write_text(json.dumps(out, indent=1, default=JD) + '\n')
        log('N20 STOP', lab); return
    K = kernel_nogap(p)
    J = np.array([(y5z(p + h * e) - y5z(p - h * e)) / (2 * h) for e in np.eye(49)]).T     # 8 x 49
    base5 = 1 / 120 - c ** 2 / 12 + 3 * c ** 4 / 40
    for j in range(4):
        out[f'cl{j+1}'] = {'y3': float(a[2 * j]), 'y5': float(a[2 * j + 1]), 'sinlaw_y5': base5, 'sinlaw_y3': -1 / 6 + c ** 2 / 6,
                           'ratio_y3': float(np.linalg.norm(J[2 * j] @ K) / np.linalg.norm(J[2 * j])),
                           'ratio_y5': float(np.linalg.norm(J[2 * j + 1] @ K) / np.linalg.norm(J[2 * j + 1])),
                           'full_y5': float(np.linalg.norm(J[2 * j + 1])), 'family_y5': float(np.linalg.norm(J[2 * j + 1] @ K))}
    ref = {'N8end': [json.loads((OUT / 'n14.json').read_text())['N8end'][q][3 * j] for j in range(4) for q in ('family', 'full')],
           'T8': None}
    if lab == 'N8end':
        ctl = [ref['N8end'][2 * j] / ref['N8end'][2 * j + 1] for j in range(4)]
    else:
        s2 = json.loads((OUT / 'n15.json').read_text())['step2']['T8']
        ctl = [s2[f'cl{j+1}']['family'][3] / s2[f'cl{j+1}']['full'][3] for j in range(4)]
    out['control_ref_y3'] = ctl
    out['control_ok'] = bool(all(abs(out[f'cl{j+1}']['ratio_y3'] / ctl[j] - 1) <= 0.10 for j in range(4)))
    out['dimK'] = int(K.shape[1]); out['null_ratio'] = float(np.sqrt(K.shape[1] / 49))
    out['bar_point'] = bool(all(out[f'cl{j+1}']['ratio_y5'] <= 0.05 for j in range(4)))
    (OUT / f'n20_{lab}.json').write_text(json.dumps(out, indent=1, default=JD) + '\n')
    log('N20', lab, {f'cl{j+1}': [round(out[f"cl{j+1}"][q], 4) for q in ('y5', 'ratio_y5', 'ratio_y3')] for j in range(4)}, 'sinlaw y5 %.5f' % base5)
    log('N20 DONE', lab, 'bar_point', out['bar_point'], 'control_ok', out['control_ok'], ctl)


if __name__ == '__main__':
    m = sys.argv[1]
    if m == 'lemma':
        lemma()
    elif m == 'n19':
        n19()
    elif m == 'n20':
        for lab in sys.argv[2:] or ('N8end', 'T8'):
            n20(lab)
