"""N9 (PREREG_D6_step8, as amended): linear sum-rule test on normalised cone coefficients x = (a_j/c, b_j/c), j = 1..4.
Modes (repo venv):
  normals            -> runs/E26_tnodes/n9_normals.json (sigma7/sigma8 left singular vectors of dx/dK at nodes 0, 4)
  probes <node> ...  -> runs/E26_tnodes/n9_probes_<node>.json
  analyse            -> runs/E26_tnodes/n9_result.json"""
import json, sys, time
import numpy as np
import e17_universal_cone as E17
import e19_second_order as E19
from e22_weyl_iso import band_coeffs
from e29_n6_tensor3 import tclusters, H1, OUT
from e32_n8_family import kernel_nogap, retract, gaps, cval

DIRS = [np.array([0, 0, 1.0]), np.array([1, 1, 0]) / np.sqrt(2), np.ones(3) / np.sqrt(3)]
S4 = np.array([1.0, 0.5, 1 / 3])
D4 = np.array([1, 2, 3]) / np.sqrt(14)          # sum k^4 = 1/2
REF = None


def log(*a):
    print(time.strftime('%H:%M:%S'), *a, flush=True)


def ref_clusters():
    global REF
    if REF is None:
        p0 = np.array(json.loads((E19.OUT / 'lm_tensor_0.json').read_text())['p'])
        REF = [(list(k['irreps'])[0], float(k['omega'])) for k in tclusters(E17.coin(p0[:48]))]
    return REF


def matched(C):
    tc = tclusters(C)
    if len(tc) != 4:
        return None
    out, used = [], set()
    for lab, w in ref_clusters():
        cand = [(abs(np.angle(np.exp(1j * (k['omega'] - w)))), n) for n, k in enumerate(tc) if list(k['irreps'])[0] == lab and n not in used]
        if not cand:
            return None
        n = min(cand)[1]; used.add(n); out.append(tc[n])
    return out


def cplus(C, k, d):
    e = np.linalg.eigvalsh(H1(k['B'], d))
    return band_coeffs(C, k['omega'], e[2], d, r=0.02, M=16)[3].real


def xvec(p, extra=False):
    C = E17.coin(p[:48]); tc = matched(C)
    if tc is None:
        return None
    c = cval(p); x, fitres, d4 = [], 0.0, []
    for k in tc:
        y = np.array([cplus(C, k, d) for d in DIRS]) / c
        A = np.stack([np.ones(3), S4], 1); ab, *_ = np.linalg.lstsq(A, y, rcond=None)
        fitres = max(fitres, float(np.abs(A @ ab - y).max())); x += list(ab)
        if extra:
            d4.append(float(cplus(C, k, D4) / c - (ab[0] + 0.5 * ab[1])))
    x = np.array(x)
    return (x, fitres, d4) if extra else x


def normals():
    res = {}
    for i in (0, 4):
        p = np.array(json.loads((E19.OUT / f'lm_tensor_{i}.json').read_text())['p']); K = kernel_nogap(p)
        J = np.array([(xvec(p + 1e-4 * K[:, j]) - xvec(p - 1e-4 * K[:, j])) / 2e-4 for j in range(K.shape[1])]).T
        U, s, _ = np.linalg.svd(J)
        res[str(i)] = {'sv': s.tolist(), 'n7': U[:, 6].tolist(), 'n8': U[:, 7].tolist(), 'x': xvec(p).tolist()}
        log('N9 normals', i, np.round(s, 7).tolist())
    (OUT / 'n9_normals.json').write_text(json.dumps(res, indent=1) + '\n')


def probes(i, ts=(0.05, 0.1, 0.2), per=10, maxtry=60):
    p0 = np.array(json.loads((E19.OUT / f'lm_tensor_{i}.json').read_text())['p']); K = kernel_nogap(p0)
    x0, fr0, d40 = xvec(p0, True)
    out = {'node': i, 'x0': x0.tolist(), 'fitres0': fr0, 'dir4_0': d40, 'probes': [], 'rejects': {}}
    rng = np.random.default_rng(1000 + i)
    for t in ts:
        acc, tries = 0, 0
        while acc < per and tries < maxtry:
            tries += 1; v = K @ rng.normal(size=K.shape[1]); v /= np.linalg.norm(v)
            q, u1, t2 = retract(p0 + t * v)
            cause = None
            if u1 > 1e-10 or t2 > 1e-10:
                cause = 'retraction'
            elif cval(q) < 0.10:
                cause = 'c<0.10'
            else:
                xr = xvec(q, True)
                if xr is None:
                    cause = 'clusters'
            if cause:
                out['rejects'][f'{t}:{cause}'] = out['rejects'].get(f'{t}:{cause}', 0) + 1; continue
            x, fr, d4 = xr; g = gaps(q); acc += 1
            out['probes'].append({'t': t, 'x': x.tolist(), 'fitres': fr, 'dir4': d4, 'c': cval(q), 'dist': float(np.linalg.norm(q - p0)),
                                  'min_gap': None if g is None else float(g.min())})
        log('N9 probes', i, 't', t, 'accepted', acc, 'tries', tries)
        (OUT / f'n9_probes_{i}.json').write_text(json.dumps(out, indent=1) + '\n')


def analyse(nodes=(8, 10, 12, 16, 18)):
    nm = json.loads((OUT / 'n9_normals.json').read_text())
    data = [json.loads((OUT / f'n9_probes_{i}.json').read_text()) for i in nodes]
    X = np.array([pr['x'] for d in data for pr in d['probes']])
    X0 = np.array([d['x0'] for d in data])
    dup = float(min(np.linalg.norm(X0[a] - X0[b]) for a in range(len(X0)) for b in range(a + 1, len(X0))))
    Xc = X - X.mean(0); rms = float(np.sqrt((Xc ** 2).sum(1).mean()))
    U, s, Vt = np.linalg.svd(Xc, full_matrices=False)
    tests = {}
    for i in ('0', '4'):
        for key in ('n7', 'n8'):
            w = np.array(nm[i][key]); y = X @ w
            stat = float(y.std() / rms); off = float(abs(y.mean()) / max(y.std(), 1e-300))
            tests[f'{key}@{i}'] = {'stat': stat, 'mean': float(y.mean()), 'std': float(y.std()), 'offset_over_std': off,
                                   'supported': bool(stat <= 1e-3 and off >= 100)}
    cover = float(s[5] / s[0]) if len(s) > 5 else 0.0
    rejected = all(tests[f'{k}@{i}']['stat'] >= 1e-2 for i in ('0', '4') for k in ('n8',)) and s[7] / s[0] >= 1e-2
    supported = any(v['supported'] for v in tests.values())
    verdict = 'inconclusive (coverage)' if cover < 1e-2 else ('H9 supported' if supported else ('H9 rejected' if rejected else 'inconclusive'))
    ab = X.reshape(len(X), 4, 2)
    res = {'n_probes': int(len(X)), 'nearest_node_pair_dx': dup, 'sigma': s.tolist(), 'sigma_over_s1': (s / s[0]).tolist(),
           'coverage_s6_over_s1': cover, 'tests': tests, 'verdict': verdict,
           'svd_normal_s8': Vt[-1].tolist(), 'svd_normal_s7': Vt[-2].tolist(),
           'baseline_dev_a': [float(np.abs(ab[:, j, 0]).max()) for j in range(4)],
           'baseline_dev_b_plus_1_6': [float(np.abs(ab[:, j, 1] + 1 / 6).max()) for j in range(4)],
           'b_mean': [float(ab[:, j, 1].mean()) for j in range(4)], 'a_mean': [float(ab[:, j, 0].mean()) for j in range(4)],
           'max_fitres': float(max(pr['fitres'] for d in data for pr in d['probes'])),
           'max_dir4_dev': float(max(abs(v) for d in data for pr in d['probes'] for v in pr['dir4'])),
           'min_max_c3_over_c': float(min(np.abs(np.stack([ab[:, :, 0] + ab[:, :, 1] * s4 for s4 in S4])).max(axis=(0, 2)))),
           'rejects': {str(d['node']): d['rejects'] for d in data}}
    (OUT / 'n9_result.json').write_text(json.dumps(res, indent=1) + '\n')
    log('N9 RESULT', {k: v for k, v in res.items() if not k.startswith('svd_normal')})


if __name__ == '__main__':
    m = sys.argv[1]
    if m == 'normals':
        normals()
    elif m == 'probes':
        for a in sys.argv[2:]:
            probes(int(a))
    else:
        analyse()
