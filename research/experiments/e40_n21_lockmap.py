"""N21 (PREREG_D6_step8): axial c3 lock across the tensor-null family. usage: e40_n21_lockmap.py <base> [<base> ...]
bases: 8 10 12 16 18 n8end  -> runs/E26_tnodes/n21_<base>.json ; 'analyse' pools them -> n21.json"""
import json, sys, time
import numpy as np
import e17_universal_cone as E17
import e19_second_order as E19
from e33_n9_sumrule import matched, cplus, DIRS
from e32_n8_family import OUT, kernel_nogap, cval, retract, gaps

TS, PER, MAXTRY, H = (0.1, 0.2, 0.4), 2, 20, 1e-5


def log(*a):
    print(time.strftime('%H:%M:%S'), *a, flush=True)


def base_p(b):
    f = (OUT / 'n8_14.json') if b == 'n8end' else (E19.OUT / f'lm_tensor_{b}.json')
    return np.array(json.loads(f.read_text())['p'])


def yz(p):
    C = E17.coin(p[:48]); tc = matched(C)
    return None if tc is None else np.array([cplus(C, k, DIRS[0]) for k in tc]) / cval(p)


def measure(p):
    K = kernel_nogap(p); rows = []
    for e in np.eye(49):
        a, b = yz(p + H * e), yz(p - H * e)
        if a is None or b is None:
            return None
        rows.append((a - b) / (2 * H))
    J = np.array(rows).T
    g = gaps(p)
    return {'c': cval(p), 'y': yz(p).tolist(), 'ratio': (np.linalg.norm(J @ K, axis=1) / np.linalg.norm(J, axis=1)).tolist(),
            'dimK': int(K.shape[1]), 'min_gap': None if g is None else float(g.min())}


def run(b):
    p0 = base_p(b); out = {'base': b, 'points': [], 'rejects': {}}
    m = measure(p0); m.update({'t': 0.0}); out['points'].append(m); log('N21', b, 'base', np.round(m['ratio'], 4), 'c %.4f' % m['c'])
    K0 = kernel_nogap(p0); rng = np.random.default_rng(2199 if b == 'n8end' else 2100 + int(b))
    for t in TS:
        acc, tries = 0, 0
        while acc < PER and tries < MAXTRY:
            tries += 1; v = K0 @ rng.normal(size=K0.shape[1]); v /= np.linalg.norm(v)
            q, u1, t2 = retract(p0 + t * v); cause = None
            if u1 > 1e-10 or t2 > 1e-10:
                cause = 'retraction'
            elif cval(q) < 0.06:
                cause = 'c<0.06'
            elif yz(q) is None:
                cause = 'clusters'
            else:
                g = gaps(q)
                if g is None or g.min() < 0.15:
                    cause = 'gap'
            if cause:
                out['rejects'][f'{t}:{cause}'] = out['rejects'].get(f'{t}:{cause}', 0) + 1; continue
            m = measure(q)
            if m is None:
                out['rejects'][f'{t}:fd-clusters'] = out['rejects'].get(f'{t}:fd-clusters', 0) + 1; continue
            m.update({'t': t, 'dist': float(np.linalg.norm(q - p0))}); out['points'].append(m); acc += 1
            log('N21', b, 't', t, np.round(m['ratio'], 4), 'c %.4f' % m['c'])
            (OUT / f'n21_{b}.json').write_text(json.dumps(out, indent=1) + '\n')
    (OUT / f'n21_{b}.json').write_text(json.dumps(out, indent=1) + '\n')
    log('N21 DONE', b, 'points', len(out['points']), 'rejects', out['rejects'])


def analyse():
    from scipy.stats import spearmanr
    pts = [m for b in ('8', '10', '12', '16', '18', 'n8end') for m in json.loads((OUT / f'n21_{b}.json').read_text())['points']]
    r = np.array([x for m in pts for x in m['ratio']]); c = np.array([m['c'] for m in pts for _ in m['ratio']])
    med, p90 = float(np.median(r)), float(np.percentile(r, 90))
    rho = spearmanr(c, r)
    alpha = float(np.polyfit(np.log(c), np.log(r), 1)[0])
    res = {'n_points': len(pts), 'median': med, 'p90': p90, 'max': float(r.max()), 'bar_met': bool(med <= 0.05 and p90 <= 0.10),
           'spearman_c': [float(rho[0]), float(rho[1])], 'alpha_loglog': alpha, 'c_range': [float(c.min()), float(c.max())],
           'null_ratio': float(np.sqrt(np.mean([m['dimK'] for m in pts]) / 49))}
    (OUT / 'n21.json').write_text(json.dumps(res, indent=1) + '\n'); log('N21 ANALYSE', res)


if __name__ == '__main__':
    if sys.argv[1] == 'analyse':
        analyse()
    else:
        for b in sys.argv[1:]:
            run(b)
