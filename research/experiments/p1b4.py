"""P1b4 (PREREG_LOCAL_composite_P1b4.md): is the slowness of tight pairs (P1b2, P1b3) universal over the certified
coins? Same model, roots, p0, CM velocity and refinement as p1b3.py (its job function is reused unchanged), on the
H-W2 coin families not tested yet: certify.json idx 26, 38, 34 (49 ~ 46 and 37 ~ 34 are near copies, skipped).
Usage: python p1b4.py windows|smoke|run|audit|analyze [procs]
"""
import p1b3 as R                  # imports p1b2 first (1 thread per process, EcoQoS opt-out)
import sys, json, os
import multiprocessing as mp
import numpy as np

Q, S = R.Q, R.S
OUT = S.RUNS / 'P1b4_composite'
COINS = [26, 38, 34]
PHIS = [np.pi * k / 6 for k in (1, 2, 10, 11)]      # the fastest phi of the P1b3 interim look, +-pi/6 and +-pi/3
NK = 8
WIN_MIN = np.pi / 3


def key(kind, idx, K, phi):
    return (kind, str(idx), tuple(np.round(K, 9)), round(phi, 9))


def windows(procs):
    Q.windows(procs, COINS)
    w = json.loads((Q.OUT / 'windows.json').read_text())
    for idx in COINS:
        S.log('window', idx, w[str(idx)], 'ok' if w[str(idx)]['width'] >= WIN_MIN else 'BELOW pi/3')


def _smoke(t):
    idx, K, phi = t
    _, C = Q.coin(idx)
    win = json.loads((Q.OUT / 'windows.json').read_text())[str(idx)]
    a = sorted(Q.tight(R.roots_K(C, K, 3, win, phi)['refined']), key=lambda x: x['E'])
    b = sorted(Q.tight(R.roots_K(C, K, 3, win, phi, refine_all=True)['refined']), key=lambda x: x['E'])
    d = max([abs(x['E'] - y['E']) for x, y in zip(a, b)], default=0.0) if len(a) == len(b) else None
    return idx, list(map(float, K)), phi, len(a), len(b), d


def smoke(procs):
    """review SHOULD-FIX 14: n = 3, 2 K, phi = pi/6 and 5 pi/3, each new coin: classifier tight set == refine-all set"""
    jobs = [(idx, K, phi) for idx in COINS for K in Q.kpoints(2, 7) for phi in (np.pi / 6, 5 * np.pi / 3)]
    with mp.get_context('spawn').Pool(procs, maxtasksperchild=1) as pool:
        rs = pool.map(_smoke, jobs, chunksize=1)
    for idx, K, phi, na, nb, d in rs:
        print(f'n=3 coin {idx} K={np.round(K, 2)} phi/pi={phi / np.pi:.3f}: tight classifier {na} refine-all {nb} max|dE| {d}', flush=True)
    assert all(d is not None and d < 1e-9 for *_, d in rs)
    print('SMOKE PASS')


def run(procs):
    OUT.mkdir(parents=True, exist_ok=True)
    w = json.loads((Q.OUT / 'windows.json').read_text())
    assert all(str(i) in w and w[str(i)]['width'] >= WIN_MIN for i in COINS), 'run windows first'
    jobs = [('main', idx, K, Q.N_MAIN, phi) for idx in COINS for K in Q.kpoints(Q.NK_MAIN, 1)[:NK] for phi in PHIS]
    f = OUT / 'p1b4_runs.json'
    res = json.loads(f.read_text()) if f.exists() else []
    done = {key(r['kind'], r['idx'], r['K'], r['phi']) for r in res}
    jobs = [j for j in jobs if key(j[0], j[1], j[2], j[4]) not in done]
    S.log('P1b4 jobs left', len(jobs), 'done', len(done))
    with mp.get_context('spawn').Pool(procs, maxtasksperchild=1) as pool:
        for r in pool.imap_unordered(R.job, jobs, chunksize=1):
            res.append(r)
            S.log('done', r['idx'], round(r['phi'], 4), round(r['sec']), r['res']['n_roots'], len(r['res']['refined']))
            tmp = f.with_suffix('.tmp'); tmp.write_text(Q.jdump(res)); os.replace(tmp, f)
    S.log('P1b4 saved', len(res))


def audit(procs):
    """1 K x 4 phi x 3 coins (review SHOULD-FIX 8): every root with p0_cls in [0.3, 0.4) refined; none may be tight"""
    jobs = [('audit', idx, K, Q.N_MAIN, phi) for idx in COINS for K in Q.kpoints(Q.NK_MAIN, 1)[:1] for phi in PHIS]
    with mp.get_context('spawn').Pool(procs, maxtasksperchild=1) as pool:
        rs = pool.map(R.job, jobs, chunksize=1)
    aud = [x for r in rs for x in r['res']['refined'] if 0.3 <= x['p0_cls'] < 0.4]
    out = {'n_jobs': len(rs), 'n_audited': len(aud),
           'n_tight_among_skipped': sum(Q.good(x) and x['p0'] >= Q.P0_TIGHT for x in aud),
           'max_p0_among_skipped': max([x['p0'] for x in aud], default=None)}
    (OUT / 'audit.json').write_text(Q.jdump(out, indent=1))
    S.log('audit', out)


def analyze():
    res = json.loads((OUT / 'p1b4_runs.json').read_text())
    keys = [key(r['kind'], r['idx'], r['K'], r['phi']) for r in res]
    assert len(keys) == len(set(keys)), 'duplicate jobs'
    aud = json.loads((OUT / 'audit.json').read_text())
    out, passed, incomplete = {'per': {}, 'audit': aud, 'classifier_err': {}}, [], []
    for idx in COINS:
        vr, vm = Q.constituent_speed(idx)
        for phi in PHIS:
            rs = [r for r in res if r['kind'] == 'main' and r['idx'] == idx and abs(r['phi'] - phi) < 1e-9]
            perK, m, sw = R.stats(rs, Q.P0_TIGHT)
            perK6, m6, _ = R.stats(rs, R.P0_STRICT)
            if len(rs) != NK:
                incomplete.append(f'{idx}_{phi / np.pi:.3f}')
            ok1 = len(rs) == NK and min(k['n_tight'] for k in perK) >= 1
            ok1s = len(rs) == NK and min(k['n_tight'] for k in perK6) >= 1
            ok2, ok2s = ok1 and m >= vr / np.sqrt(2), ok1s and m6 >= vr / np.sqrt(2)
            out['per'][f'{idx}_{phi:.6f}'] = {
                'phi_over_pi': phi / np.pi, 'n_K': len(rs), 'tight_perK': [k['n_tight'] for k in perK],
                'mean_perK_rms': m, 'mean_perK_rms_p0ge06': m6, 'free_pair': vr / np.sqrt(2), 'constituent_vrms': vr,
                'constituent_vmax': vm, 'ratio_to_constituent': m / vr, 'vmax': max([k['vmax'] for k in perK], default=0.0),
                'swap_tight_hist': np.histogram(sw, bins=[-1.0001, -0.5, 0.5, 1.0001])[0].tolist(),
                'n_excluded': sum(not Q.good(x) for r in rs for x in r['res']['refined']),
                'bar1': ok1, 'bar2': ok2, 'bar1_p0ge06': ok1s, 'bar2_p0ge06': ok2s}
            if ok2 and ok2s:
                passed.append(f'{idx}_{phi:.6f}')
        ref = [x for r in res if r['idx'] == idx and r['kind'] == 'main' for x in r['res']['refined'] if Q.good(x)]
        out['classifier_err'][str(idx)] = max([abs(x['p0_cls'] - x['p0']) for x in ref], default=None)
    out['passed'] = passed
    if incomplete:
        out['H_P1b4'] = 'INCOMPLETE: ' + ', '.join(incomplete)
    elif aud.get('n_tight_among_skipped', 1) != 0:
        out['H_P1b4'] = 'VOID: audit found tight roots among skipped ones'
    else:
        out['H_P1b4'] = ('bars met by ' + ', '.join(passed) + ' -> fresh K (seed 2), n = 12, break-it') if passed else 'FAIL'
    (OUT / 'analysis.json').write_text(Q.jdump(out, indent=1))
    S.log('H-P1b4', out['H_P1b4'])
    for k, v in out['per'].items():
        S.log(k, round(v['phi_over_pi'], 3), 'tight/K', v['tight_perK'], 'rms', round(v['mean_perK_rms'], 4),
              'rms06', round(v['mean_perK_rms_p0ge06'], 4), 'bar', round(v['free_pair'], 4),
              'ratio', round(v['ratio_to_constituent'], 3), 'vmax', round(v['vmax'], 3))
    S.log('classifier max|p0_cls - p0|', out['classifier_err'], 'audit', aud)


if __name__ == '__main__':
    cmd = sys.argv[1]
    procs = int(sys.argv[2]) if len(sys.argv) > 2 else 12
    {'windows': windows, 'smoke': smoke, 'run': run, 'audit': audit, 'analyze': lambda p: analyze()}[cmd](procs)
