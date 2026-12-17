"""P1b3 (PREREG_LOCAL_composite_P1b3.md): interaction-strength scan of P1b2. Same model, roots, p0 and CM velocity as
p1b2.py; 11 values of phi; faster refinement: one exact H, H' evaluation at the interpolated root classifies it
(p0 from the exact slope), and only candidates are refined by Newton with the exact slope (fallback: Brent).
Usage: python p1b3.py tests|run|analyze [procs]
"""
import p1b2 as Q                 # first: 1 thread per process, EcoQoS opt-out (via p1w_search)
import sys, json, time, os
import multiprocessing as mp
import numpy as np
from scipy.optimize import brentq

S, P, B = Q.S, Q.P, Q.B
OUT = S.RUNS / 'P1b3_composite'
TWO_PI = 2 * np.pi
PHIS = [np.pi * k / 6 for k in (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11)]     # +-pi/6 ... pi (pi/6 steps), fixed
COINS = {46: 8, 17: 4}            # coin -> number of K (seed 1; same K as P1b2 for the first ones); 17 has only 4 K
FLAT_K = 1                        # flat-coin control: 1 K x 11 phi (review SHOULD-FIX 6)
P0_STRICT = 0.6                   # a PASS must also hold with this cut (review MUST-FIX 2)
P0_CAND = 0.4                     # refine if p0 from the exact slope at the interpolated root >= this (tight cut 0.5)
TOL_H = 1e-11


def H_dH(ks, E):
    """H(E) and dH/dE in one pass (c = cot((theta - E)/2), dc/dE = 1/(2 sin^2((theta - E)/2)))."""
    x = np.mod(ks.theta - E, TWO_PI) / 2
    out = []
    for c in (1.0 / np.tan(x), 0.5 / np.sin(x) ** 2):
        Qm = np.einsum('kjb,kab,klb->kajl', ks.Z2, c, ks.Z2.conj()).reshape(len(ks.k1), 24, 576)
        M = np.tensordot(ks.A, Qm, axes=([0, 1], [0, 1])) / len(ks.k1)
        M = M.reshape(24, 24, 24, 24).transpose(0, 2, 1, 3).reshape(576, 576)
        out.append((M + M.conj().T) / 2)
    return out


def refine(pr, j, t, Ea, Eb, E0, first=None):
    """Newton on h_j(E) = t with the exact slope u^+ H' u; Brent if Newton leaves the bracket. Returns E, slope, evals."""
    E, ev = E0, 0
    for it in range(8):
        if it == 0 and first is not None:
            Hm, dH = first                                        # review SHOULD-FIX 4: reuse the cached evaluation
        else:
            Hm, dH = H_dH(pr.ks, E); ev += 2
        h, V = np.linalg.eigh(Hm)
        s = float(np.real(V[:, j].conj() @ dH @ V[:, j]))
        if abs(h[j] - t) < TOL_H:
            return E, s, ev
        En = E - (h[j] - t) / s
        if not (Ea < En < Eb):
            break
        E = En
    Er = brentq(lambda x: pr.eig(x)[j] - t, Ea, Eb, xtol=1e-12, rtol=1e-12, maxiter=60)
    return Er, None, ev + 30


def roots_K(C, K, n, win, phi, refine_all=False, audit=None):
    pr = Q.Pair(C, K, n)
    lo, width = win['lo'], win['width']
    Es = lo + width * (0.5 - 0.5 * np.cos(np.pi * (np.arange(Q.NE) + 0.5) / Q.NE))
    hs = np.array([np.linalg.eigvalsh(pr.ks.H(E)[0]) for E in Es])
    t = 1.0 / np.tan(phi / 2)
    rows, n_br, n_ev, cls = [], 0, 0, []
    cache = {}
    for j in range(hs.shape[1]):
        for i in np.flatnonzero((hs[:-1, j] < t) & (hs[1:, j] >= t)):
            n_br += 1
            Ea, Eb = Es[i], Es[i + 1]
            E0 = Ea + (t - hs[i, j]) * (Eb - Ea) / (hs[i + 1, j] - hs[i, j])
            if E0 not in cache:
                cache.clear(); cache[E0] = H_dH(pr.ks, E0); n_ev += 2
            Hm, dH = cache[E0]
            h, V = np.linalg.eigh(Hm)
            s = float(np.real(V[:, j].conj() @ dH @ V[:, j]))
            p0_cls = 1.0 / (2 * np.sin(phi / 2) ** 2 * s)
            cls.append(p0_cls)
            if p0_cls < P0_CAND and not refine_all and not (audit and audit[0] <= p0_cls < audit[1]):
                continue
            Er, _, ev = refine(pr, j, t, Ea, Eb, E0, cache[E0]); n_ev += ev
            r = pr.analyse(Er, phi); n_ev += 1
            r['j'] = j; r['p0_cls'] = p0_cls
            rows.append(r)
    return {'n_roots': n_br, 'refined': rows, 'n_evals': n_ev,
            'p0_cls_hist': np.histogram(cls, bins=[0, .1, .2, .3, .4, .5, .6, .7, .8, .9, 1.0, 1e9])[0].tolist()}


def job(t):
    return Q.retry_mem(_job, t)


def _job(t):
    kind, idx, K, n, phi = t
    _, C = Q.coin(idx)
    win = json.loads((Q.OUT / 'windows.json').read_text())[str(idx)]
    t0 = time.time()
    r = roots_K(C, K, n, win, phi, audit=(0.3, 0.4) if kind == 'audit' else None)
    return {'kind': kind, 'idx': idx, 'K': list(map(float, K)), 'n': n, 'phi': phi, 'res': r, 'sec': time.time() - t0}


def run(procs):
    OUT.mkdir(parents=True, exist_ok=True)
    jobs = []
    for idx, nk in COINS.items():
        for K in Q.kpoints(Q.NK_MAIN, 1)[:nk]:
            for phi in PHIS:
                jobs.append(('main', idx, K, Q.N_MAIN, phi))
    for K in Q.kpoints(Q.NK_MAIN, 1)[:FLAT_K]:
        for phi in PHIS:
            jobs.append(('flat', Q.FLAT, K, Q.N_MAIN, phi))
    S.log('P1b3 jobs', len(jobs))
    res = []
    f = OUT / 'p1b3_runs.json'
    if f.exists():                                              # resume after a crash: skip finished jobs
        res = json.loads(f.read_text())
        done = {(r['kind'], str(r['idx']), tuple(np.round(r['K'], 9)), round(r['phi'], 9)) for r in res}
        jobs = [j for j in jobs if (j[0], str(j[1]), tuple(np.round(j[2], 9)), round(j[4], 9)) not in done]
        S.log('resume: skip', len(done), 'left', len(jobs))
    with mp.get_context('spawn').Pool(procs, maxtasksperchild=1) as pool:
        for r in pool.imap_unordered(job, jobs, chunksize=1):
            res.append(r)
            S.log('done', r['idx'], round(r['phi'], 4), round(r['sec']), r['res']['n_roots'], len(r['res']['refined']),
                  r['res']['n_evals'])
            tmp = f.with_suffix('.tmp'); tmp.write_text(Q.jdump(res)); os.replace(tmp, f)   # atomic (SHOULD-FIX 5)
    S.log('P1b3 saved', len(res))


def stats(rs, cut):
    perK, sw = [], []
    for r in rs:
        tt = [x for x in r['res']['refined'] if Q.good(x) and x['p0'] >= cut]
        sw += [x['swap'] for x in tt]
        perK.append({'n_tight': len(tt), 'rms': Q.rms([x['speed'] for x in tt]),
                     'vmax': max([x['speed'] for x in tt], default=0.0),
                     'p0_median_tight': float(np.median([x['p0'] for x in tt])) if tt else None})
    m = float(np.mean([k['rms'] for k in perK])) if perK else 0.0
    return perK, m, sw


def analyze():
    res = json.loads((OUT / 'p1b3_runs.json').read_text())
    keys = [(r['kind'], str(r['idx']), tuple(np.round(r['K'], 9)), round(r['phi'], 9)) for r in res]
    assert len(keys) == len(set(keys)), 'duplicate jobs in p1b3_runs.json'          # SHOULD-FIX 5
    out = {'per': {}, 'flat': {}, 'speed_vs_p0': {}}
    passed = []
    for idx, nk in COINS.items():
        vr, vm = Q.constituent_speed(idx)
        allrows = []
        for phi in PHIS:
            rs = [r for r in res if r['kind'] == 'main' and r['idx'] == idx and abs(r['phi'] - phi) < 1e-9]
            perK, m, sw = stats(rs, Q.P0_TIGHT)
            perK6, m6, _ = stats(rs, P0_STRICT)
            ok1 = len(rs) == nk and min(k['n_tight'] for k in perK) >= 1
            ok2 = ok1 and m >= vr / np.sqrt(2)
            ok1s = len(rs) == nk and min(k['n_tight'] for k in perK6) >= 1
            ok2s = ok1s and m6 >= vr / np.sqrt(2)
            excl = sum(not Q.good(x) for r in rs for x in r['res']['refined'])
            allrows += [x for r in rs for x in r['res']['refined'] if Q.good(x)]
            out['per'][f'{idx}_{phi:.6f}'] = {
                'phi_over_pi': phi / np.pi, 'n_K': len(rs), 'perK': perK, 'mean_perK_rms': m,
                'mean_perK_rms_p0ge06': m6, 'free_pair': vr / np.sqrt(2), 'constituent_vrms': vr,
                'ratio_to_constituent': m / vr, 'vmax': max([k['vmax'] for k in perK], default=0.0),
                'swap_tight_hist': np.histogram(sw, bins=[-1.0001, -0.5, 0.5, 1.0001])[0].tolist(),
                'n_excluded': excl, 'p0_cls_hist_sum': np.sum([r['res']['p0_cls_hist'] for r in rs], 0).tolist() if rs else None,
                'bar1': ok1, 'bar2': ok2, 'bar1_p0ge06': ok1s, 'bar2_p0ge06': ok2s}
            if ok2 and ok2s:
                passed.append(f'{idx}_{phi:.6f}')
        bins = np.arange(0.0, 1.05, 0.1)
        p0s = np.array([x['p0'] for x in allrows]); sp = np.array([x['speed'] for x in allrows])
        out['speed_vs_p0'][str(idx)] = [{'p0_bin': [float(a), float(b)], 'n': int(((p0s >= a) & (p0s < b)).sum()),
                                        'rms': Q.rms(sp[(p0s >= a) & (p0s < b)])} for a, b in zip(bins[:-1], bins[1:])]
    for phi in PHIS:
        rs = [r for r in res if r['kind'] == 'flat' and abs(r['phi'] - phi) < 1e-9]
        perK, m, _ = stats(rs, Q.P0_TIGHT)
        out['flat'][f'{phi:.6f}'] = {'n_tight': [k['n_tight'] for k in perK], 'rms': m}
    out['passed_bars_1_2_both_cuts'] = passed
    out['H_P1b3'] = ('bars 1-2 met (p0 >= 0.5 and >= 0.6) by ' + ', '.join(passed) +
                     ' -> next: fresh-K replication (seed 2, 8 K), n = 12 convergence, break-it') if passed else 'FAIL'
    (OUT / 'analysis.json').write_text(Q.jdump(out, indent=1))
    S.log('H-P1b3', out['H_P1b3'])
    for k, v in out['per'].items():
        S.log(k, round(v['phi_over_pi'], 3), 'tight/K', [x['n_tight'] for x in v['perK']], 'rms', round(v['mean_perK_rms'], 4),
              'rms06', round(v['mean_perK_rms_p0ge06'], 4), 'ratio', round(v['ratio_to_constituent'], 3), 'vmax', round(v['vmax'], 3))
    S.log('speed vs p0', out['speed_vs_p0'])
    S.log('flat', out['flat'])


def audit(procs):
    """review MUST-FIX 3 (after the run): refine every root with p0_cls in [0.3, 0.4) on 3 K of coin 46 for all phi;
    none may be tight."""
    jobs = [('audit', 46, K, Q.N_MAIN, phi) for K in Q.kpoints(Q.NK_MAIN, 1)[:3] for phi in PHIS]
    with mp.get_context('spawn').Pool(procs, maxtasksperchild=1) as pool:
        rs = pool.map(job, jobs, chunksize=1)
    aud = [x for r in rs for x in r['res']['refined'] if 0.3 <= x['p0_cls'] < 0.4]
    out = {'n_audited': len(aud), 'n_tight_among_skipped': sum(Q.good(x) and x['p0'] >= Q.P0_TIGHT for x in aud),
           'max_p0_among_skipped': max([x['p0'] for x in aud], default=None)}
    (OUT / 'audit.json').write_text(Q.jdump(out, indent=1))
    S.log('audit', out)


def tests_small():
    """review MUST-FIX 3 (before the run): at n = 3, phi = pi/6 and 3 pi/2, the classifier path (P0_CAND) finds the same
    tight set as refining every root."""
    _, C = Q.coin(46)
    win = json.loads((Q.OUT / 'windows.json').read_text())['46']
    for K in Q.kpoints(2, 7):
        for phi in (np.pi / 6, 3 * np.pi / 2):
            a = sorted(Q.tight(roots_K(C, K, 3, win, phi)['refined']), key=lambda x: x['E'])
            b = sorted(Q.tight(roots_K(C, K, 3, win, phi, refine_all=True)['refined']), key=lambda x: x['E'])
            d = max([abs(x['E'] - y['E']) for x, y in zip(a, b)], default=0.0) if len(a) == len(b) else None
            print(f'n=3 K={np.round(K, 2)} phi/pi={phi / np.pi:.3f}: tight classifier {len(a)} refine-all {len(b)} max|dE| {d}', flush=True)
            assert d is not None and d < 1e-9
    print('SMALL PASS')


def tests():
    """One K of coin 46 at n = 8 and phi = pi/2 against P1b2's full refinement (prefilter_check.json, same K):
    same tight set (count), energies within 1e-9, speeds within 1e-6; and the p0 classifier error."""
    pc = json.loads((Q.OUT / 'prefilter_check.json').read_text())['rows']
    ref = sorted([x for x in pc if abs(x['phi'] - np.pi / 2) < 1e-9 and Q.good(x) and x['p0'] >= Q.P0_TIGHT], key=lambda x: x['E'])
    allref = [x for x in pc if abs(x['phi'] - np.pi / 2) < 1e-9]
    _, C = Q.coin(46)
    win = json.loads((Q.OUT / 'windows.json').read_text())['46']
    K = Q.kpoints(Q.NK_MAIN, 1)[0]
    t0 = time.time()
    r = roots_K(C, K, Q.N_MAIN, win, np.pi / 2)
    new = sorted(Q.tight(r['refined']), key=lambda x: x['E'])
    dE = max(abs(a['E'] - b['E']) for a, b in zip(ref, new)) if len(ref) == len(new) else None
    dv = max(abs(a['speed'] - b['speed']) for a, b in zip(ref, new)) if len(ref) == len(new) else None
    print(f'tight: P1b2 {len(ref)}  P1b3 {len(new)}  max|dE| {dE}  max|dspeed| {dv}  roots {r["n_roots"]} '
          f'(P1b2 {len(allref)}) refined {len(r["refined"])} evals {r["n_evals"]} sec {time.time() - t0:.0f}')
    errs = [abs(x['p0_cls'] - x['p0']) for x in r['refined']]
    print(f'p0 classifier: max |p0_cls - p0| on refined roots {max(errs):.2e}; hist {r["p0_cls_hist"]}')
    assert dE is not None and dE < 1e-9 and dv < 1e-6 and max(errs) < 0.05
    print('ALL PASS')


if __name__ == '__main__':
    cmd = sys.argv[1]
    procs = int(sys.argv[2]) if len(sys.argv) > 2 else 12
    {'run': lambda: run(procs), 'analyze': analyze, 'tests': tests, 'tests_small': tests_small,
     'audit': lambda: audit(procs)}[cmd]()
