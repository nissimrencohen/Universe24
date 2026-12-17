"""P1b4 (PREREG_LOCAL_composite_P1b4.md): is the slowness of tight pairs (P1b2, P1b3) universal over the certified
coins? Same model, roots, p0, CM velocity and refinement as p1b3.py (its job function is reused unchanged), on the
H-W2 coin families not tested yet: certify.json idx 26, 38, 34 (49 ~ 46 and 37 ~ 34 are near copies, skipped).
Usage: python p1b4.py windows|run|audit|analyze [procs]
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
    """2 K x 4 phi of coin 26: every root with p0_cls in [0.3, 0.4) refined; none may be tight"""
    jobs = [('audit', 26, K, Q.N_MAIN, phi) for K in Q.kpoints(Q.NK_MAIN, 1)[:2] for phi in PHIS]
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
    out, passed = {'per': {}}, []
    for idx in COINS:
        vr, vm = Q.constituent_speed(idx)
        for phi in PHIS:
            rs = [r for r in res if r['kind'] == 'main' and r['idx'] == idx and abs(r['phi'] - phi) < 1e-9]
            perK, m, sw = R.stats(rs, Q.P0_TIGHT)
            perK6, m6, _ = R.stats(rs, R.P0_STRICT)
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
    out['passed'] = passed
    out['H_P1b4'] = ('bars met by ' + ', '.join(passed) + ' -> fresh K (seed 2), n = 12, break-it') if passed else 'FAIL'
    (OUT / 'analysis.json').write_text(Q.jdump(out, indent=1))
    S.log('H-P1b4', out['H_P1b4'])
    for k, v in out['per'].items():
        S.log(k, round(v['phi_over_pi'], 3), 'tight/K', v['tight_perK'], 'rms', round(v['mean_perK_rms'], 4),
              'rms06', round(v['mean_perK_rms_p0ge06'], 4), 'bar', round(v['free_pair'], 4),
              'ratio', round(v['ratio_to_constituent'], 3), 'vmax', round(v['vmax'], 3))


if __name__ == '__main__':
    cmd = sys.argv[1]
    procs = int(sys.argv[2]) if len(sys.argv) > 2 else 12
    {'windows': windows, 'run': run, 'audit': audit, 'analyze': lambda p: analyze()}[cmd](procs)
