"""N21 (PREREG_D6_step8): axial c3 lock across the tensor-null family. usage: e40_n21_lockmap.py <base> [<base> ...]
bases: 8 10 12 16 18 n8end  -> runs/E26_tnodes/n21_<base>.json ; 'analyse' pools them -> n21.json"""
import json, os, sys, time
import numpy as np
import e17_universal_cone as E17
import e19_second_order as E19
from e33_n9_sumrule import matched, cplus, DIRS
from e32_n8_family import OUT, kernel_nogap, cval, retract, gaps

TS, PER, MAXTRY, H = tuple(float(x) for x in os.environ.get('N21_TS', '0.1,0.2,0.4').split(',')), int(os.environ.get('N21_PER', 2)), 20, 1e-5
CMIN = float(os.environ.get('N21_CMIN', 0.06)); TAG = os.environ.get('N21_TAG', 'n21')
if 'N21_GAP' in os.environ:                                   # N23 amendment 1: retraction / kernel gap floor
    E17.GAP = float(os.environ['N21_GAP'])
GAPACC = float(os.environ.get('N21_GAPACC', 0.15))            # N23 amendment 2: probe accept threshold (N21 default 0.15)


def log(*a):
    print(time.strftime('%H:%M:%S'), *a, flush=True)


def base_p(b):
    f = {'n8end': OUT / 'n8_14.json', 'n10b': OUT / 'n8_g0.15_c0.06_end_14.json'}.get(b, E19.OUT / f'lm_tensor_{b}.json')
    return np.array(json.loads(f.read_text())['p'])


def yz(p, with_omega=False):
    C = E17.coin(p[:48]); tc = matched(C)
    if tc is None:
        return None
    y = np.array([cplus(C, k, DIRS[0]) for k in tc]) / cval(p)
    return (y, np.array([k['omega'] for k in tc])) if with_omega else y


def cauchy_ok(p):
    """amendment 2a: r=0.01 (M=32) vs r=0.02 cplus agree to 1e-8 (in c3/c units)."""
    from e22_weyl_iso import band_coeffs
    from e29_n6_tensor3 import H1
    C = E17.coin(p[:48]); tc = matched(C); c = cval(p); d = 0.0
    for k in tc:
        e = np.linalg.eigvalsh(H1(k['B'], DIRS[0]))
        d = max(d, abs(band_coeffs(C, k['omega'], e[2], DIRS[0], r=0.01, M=32)[3].real - cplus(C, k, DIRS[0])) / c)
    return d <= 1e-8, d


YMEAS = os.environ.get('N21_YMEAS') == '1'                 # N30: y = c3 / measured + band slope (no p48 artefact)
if YMEAS and TAG == 'n21':
    raise SystemExit('N21_YMEAS=1 requires a non-default N21_TAG (would overwrite frozen n21 evidence)')


def ymeas(p, with_omega=False):
    from e29_n6_tensor3 import H1
    C = E17.coin(p[:48]); tc = matched(C)
    if tc is None:
        return None
    y = np.array([cplus(C, k, DIRS[0]) / np.linalg.eigvalsh(H1(k['B'], DIRS[0]))[2] for k in tc])
    return (y, np.array([k['omega'] for k in tc])) if with_omega else y


def measure(p):
    if YMEAS:
        return _measure(p, ymeas)
    return _measure(p, yz)


def _measure(p, yf):
    K = kernel_nogap(p); rows = []; _, w0 = yf(p, True)
    for e in np.eye(49):
        A, B = yf(p + H * e, True), yf(p - H * e, True)
        if A is None or B is None:
            return None
        if max(np.abs(np.angle(np.exp(1j * (A[1] - w0)))).max(), np.abs(np.angle(np.exp(1j * (B[1] - w0)))).max()) > 1e-3:
            return None                                                   # amendment 2b: cluster swap under FD
        rows.append((A[0] - B[0]) / (2 * H))
    J = np.array(rows).T
    g = gaps(p)
    return {'c': cval(p), 'y': yf(p).tolist(), 'ratio': (np.linalg.norm(J @ K, axis=1) / np.linalg.norm(J, axis=1)).tolist(),
            'dimK': int(K.shape[1]), 'min_gap': None if g is None else float(g.min())}


def run(b):
    p0 = base_p(b); out = {'base': b, 'points': [], 'rejects': {}, 'ymeas': YMEAS}
    m = measure(p0)
    if m is None:
        out['base_failed'] = True; (OUT / f'{TAG}_{b}.json').write_text(json.dumps(out, indent=1) + '\n'); log('N21 DONE', b, 'base measure failed'); return
    g0 = gaps(p0); ok0, dc0 = cauchy_ok(p0)
    out['base_accept'] = {'c': cval(p0), 'min_gap': None if g0 is None else float(g0.min()), 'gap_ok': bool(g0 is not None and g0.min() >= GAPACC),
                          'c_ok': bool(cval(p0) >= CMIN), 'cauchy_diff': dc0, 'cauchy_ok': bool(ok0)}   # N23 amendment 3 (recorded only)
    m.update({'t': 0.0}); out['points'].append(m); log('N21', b, 'base', np.round(m['ratio'], 4), 'c %.4f' % m['c'])
    K0 = kernel_nogap(p0); rng = np.random.default_rng(int(os.environ['N21_SEED']) if 'N21_SEED' in os.environ else 2199 if b == 'n8end' else 2100 + int(b))
    for t in TS:
        acc, tries = 0, 0
        while acc < PER and tries < MAXTRY:
            tries += 1; ndraw = out.setdefault('ndraw', 0); out['ndraw'] = ndraw + 1
            v = K0 @ rng.normal(size=K0.shape[1]); v /= np.linalg.norm(v)
            q, u1, t2 = retract(p0 + t * v); cause = None
            if u1 > 1e-10 or t2 > 1e-10:
                cause = 'retraction'
            elif cval(q) < CMIN:
                cause = f'c<{CMIN}'
            elif yz(q) is None:
                cause = 'clusters'
            else:
                g = gaps(q)
                if g is None or g.min() < GAPACC:
                    cause = 'gap'
            if not cause:
                ok, dc = cauchy_ok(q)
                if not ok:
                    cause = 'cauchy'
            if cause:
                out['rejects'][f'{t}:{cause}'] = out['rejects'].get(f'{t}:{cause}', 0) + 1; continue
            m = measure(q)
            if m is None:
                out['rejects'][f'{t}:fd-clusters'] = out['rejects'].get(f'{t}:fd-clusters', 0) + 1; continue
            m.update({'t': t, 'dist': float(np.linalg.norm(q - p0)), 'draw': ndraw, 'v': v.tolist(),
                      'dist_kernel0': float(np.linalg.norm(K0.T @ (q - p0))),
                      'dist_coin': float(np.linalg.norm(E17.coin(q[:48]) - E17.coin(p0[:48])))}); out['points'].append(m); acc += 1
            log('N21', b, 't', t, np.round(m['ratio'], 4), 'c %.4f' % m['c'])
            (OUT / f'{TAG}_{b}.json').write_text(json.dumps(out, indent=1) + '\n')
    (OUT / f'{TAG}_{b}.json').write_text(json.dumps(out, indent=1) + '\n')
    log('N21 DONE', b, 'points', len(out['points']), 'rejects', out['rejects'])


def spearman(x, y, nperm=10000, seed=0):
    def rank(a):
        o = np.argsort(a, kind='mergesort'); r = np.empty(len(a)); r[o] = np.arange(len(a))
        for v in np.unique(a):                                            # average ties
            m = a == v
            if m.sum() > 1:
                r[m] = r[m].mean()
        return r
    rx, ry = rank(np.asarray(x, float)), rank(np.asarray(y, float))
    rho = float(np.corrcoef(rx, ry)[0, 1]); rng = np.random.default_rng(seed)
    null = np.array([np.corrcoef(rx, rng.permutation(ry))[0, 1] for _ in range(nperm)])
    return rho, float((np.sum(np.abs(null) >= abs(rho)) + 1) / (nperm + 1))


def stats(r):
    r = np.asarray(r); return {'n': int(len(r)), 'median': float(np.median(r)), 'p90': float(np.percentile(r, 90)),
                               'pass': bool(np.median(r) <= 0.05 and np.percentile(r, 90) <= 0.10)}


def analyse():
    B = ('8', '10', '12', '16', '18', 'n8end'); D = {b: json.loads((OUT / f'{TAG}_{b}.json').read_text()) for b in B}
    pts = [m for b in B for m in D[b]['points']]
    r = np.array([x for m in pts for x in m['ratio']]); c = np.array([m['c'] for m in pts for _ in m['ratio']])
    probes = {b: [m for m in D[b]['points'] if m['t'] > 0] for b in B}
    nprobe = sum(len(v) for v in probes.values())
    inconclusive = bool(nprobe < 24 or min(len(v) for v in probes.values()) < 3)
    pooled = stats(r)
    res = {'n_points': len(pts), 'n_probes': nprobe, 'pooled': pooled, 'bar_met': pooled['pass'] and not inconclusive,
           'inconclusive': inconclusive,
           'pooled_probes_only': stats([x for v in probes.values() for m in v for x in m['ratio']]),
           'per_base': {b: stats([x for m in D[b]['points'] for x in m['ratio']]) for b in B},
           'per_cluster': {f'cl{j+1}': stats([m['ratio'][j] for m in pts]) for j in range(4)},
           'rejects': {b: D[b]['rejects'] for b in B},
           'spearman_c': spearman(c, r), 'alpha_loglog': float(np.polyfit(np.log(c), np.log(r), 1)[0]),
           'c_range': [float(c.min()), float(c.max())], 'null_ratio': float(np.sqrt(np.mean([m['dimK'] for m in pts]) / 49))}
    res['bases_passing'] = int(sum(v['pass'] for v in res['per_base'].values()))
    res['ymeas'] = YMEAS or bool(all(D[b].get('ymeas') for b in B))
    if TAG != 'n21':                                       # N30 amendment 3: same points as N21 (c to 1e-10)
        ref = {b: [m['c'] for m in json.loads((OUT / f'n21_{b}.json').read_text())['points']] for b in B}
        cur = {b: [m['c'] for m in D[b]['points']] for b in B}
        res['same_points_as_n21'] = bool(all(len(ref[b]) == len(cur[b]) and np.allclose(ref[b], cur[b], atol=1e-10, rtol=0) for b in B))
    (OUT / f'{TAG}.json').write_text(json.dumps(res, indent=1) + '\n'); log('N21 ANALYSE', TAG, res)


def analyse_n23():
    """N23 decision (frozen before run): pooled median (base + probes x 4 clusters) <= 0.018 AND >= 3 of 4 clusters with
    median below their own N21 median; inconclusive if < 6 probes accepted."""
    d = json.loads((OUT / 'n23_n10b.json').read_text()); pts = d['points']
    B = ('8', '10', '12', '16', '18', 'n8end')
    n21 = [m for b in B for m in json.loads((OUT / f'n21_{b}.json').read_text())['points']]
    ref = [float(np.median([m['ratio'][j] for m in n21])) for j in range(4)]
    per = [float(np.median([m['ratio'][j] for m in pts])) for j in range(4)]
    r = [x for m in pts for x in m['ratio']]; nprobe = sum(1 for m in pts if m['t'] > 0)
    below = sum(per[j] < ref[j] for j in range(4)); med = float(np.median(r))
    res = {'n_points': len(pts), 'n_probes': nprobe, 'inconclusive': nprobe < 6, 'pooled_median': med,
           'pooled_p90': float(np.percentile(r, 90)), 'per_cluster_median': per, 'n21_per_cluster_median': ref,
           'clusters_below_n21': int(below), 'c_values': [m['c'] for m in pts], 'base_accept': d.get('base_accept'), 'rejects': d['rejects'],
           'bar_met': bool(nprobe >= 6 and med <= 0.018 and below >= 3)}
    (OUT / 'n23.json').write_text(json.dumps(res, indent=1) + '\n'); log('N23 ANALYSE', res)


def analyse_n24():
    """N24 decision (frozen): pooled median of probes at t = 1.6 (all bases x 4 clusters) <= 0.05 AND p90 <= 0.10; inconclusive if < 9
    t = 1.6 probes. Descriptive: medians per t (0.8, 1.6) and distance, Spearman(distance, ratio) over probes."""
    B = ('8', '10', '12', '16', '18', 'n8end'); T24 = 'n24' if TAG == 'n21' else TAG     # N31: tag-aware
    pts = [m for b in B for m in json.loads((OUT / f'{T24}_{b}.json').read_text())['points'] if m['t'] > 0]
    by_t = {t: [x for m in pts if m['t'] == t for x in m['ratio']] for t in (0.8, 1.6)}
    n16 = sum(1 for m in pts if m['t'] == 1.6)
    dist = [m['dist'] for m in pts]; r = [float(np.median(m['ratio'])) for m in pts]; cc = [m['c'] for m in pts]   # per-probe median
    res = {'n_probes': len(pts), 'n_t16': n16, 'inconclusive': n16 < 9,
           'median_by_t': {str(t): (float(np.median(v)) if v else None) for t, v in by_t.items()},
           'p90_by_t': {str(t): (float(np.percentile(v, 90)) if v else None) for t, v in by_t.items()},
           'dist_range': [float(min(dist)), float(max(dist))] if dist else None,
           'spearman_dist': spearman(dist, r) if len(r) > 3 else None, 'spearman_c': spearman(cc, r) if len(r) > 3 else None,
           'dist_kernel0': [m.get('dist_kernel0') for m in pts], 'dist_coin': [m.get('dist_coin') for m in pts], 'c': cc,
           'rejects': {b: json.loads((OUT / f'{T24}_{b}.json').read_text())['rejects'] for b in B},
           'bar_met': bool(n16 >= 9 and by_t[1.6] and np.median(by_t[1.6]) <= 0.05 and np.percentile(by_t[1.6], 90) <= 0.10)}
    if T24 != 'n24':                                     # N31 amendment 1: per base, N24's probes are a prefix of N31's
        pref = {}; sub = []
        for b in B:
            r24 = [m for m in json.loads((OUT / f'n24_{b}.json').read_text())['points'] if m['t'] > 0]
            r31 = [m for m in json.loads((OUT / f'{T24}_{b}.json').read_text())['points'] if m['t'] > 0]
            ok = len(r24) <= len(r31) and all(a.get('draw') == q.get('draw') and abs(a['c'] - q['c']) <= 1e-10 for a, q in zip(r24, r31))
            pref[b] = bool(ok); sub += [x for q in r31[:len(r24)] if q['t'] == 1.6 for x in q['ratio']]
        res['n24_prefix_ok'] = pref
        res['n24_matched_subset_t16'] = {'n': len(sub), 'median': float(np.median(sub)) if sub else None,
                                         'p90': float(np.percentile(sub, 90)) if sub else None}
        res['ymeas'] = bool(YMEAS or all(json.loads((OUT / f'{T24}_{b}.json').read_text()).get('ymeas') for b in B))
    (OUT / f'{T24}.json').write_text(json.dumps(res, indent=1) + '\n'); log('N24 ANALYSE', T24, res)


if __name__ == '__main__':
    if sys.argv[1] == 'analyse':
        analyse()
    elif sys.argv[1] == 'analyse_n23':
        analyse_n23()
    elif sys.argv[1] == 'analyse_n24':
        analyse_n24()
    else:
        for b in sys.argv[1:]:
            run(b)
