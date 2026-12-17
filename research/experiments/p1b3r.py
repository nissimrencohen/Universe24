"""P1b3 amendment A1 (futility cut, see PREREG_LOCAL_composite_P1b3.md, "Amendment A1"): finish only the phi cells
that interim data (47 of 143 jobs, coin 46) left within reach of bar 2; drop phi in {4,5,6,7,8} pi/6 (interim mean
per-K rms <= 0.06, i.e. <= 30 % of the bar 0.199, and 3-5 h per job). Flat control is kept in full (cheap).
Same job function, same output file (resume), so finished jobs are reused. The dropped cells stay incomplete and are
reported as "stopped for futility", never as PASS.
Usage: python p1b3r.py run|audit|analyze [procs]
"""
import p1b3 as R                  # imports p1b2 first (1 thread per process, EcoQoS opt-out)
import sys, json, os
import multiprocessing as mp
import numpy as np

Q, S = R.Q, R.S
OUT = R.OUT
KEEP = [np.pi * k / 6 for k in (1, 2, 3, 9, 10, 11)]


def key(kind, idx, K, phi):
    return (kind, str(idx), tuple(np.round(K, 9)), round(phi, 9))


def run(procs):
    jobs = []
    for idx, nk in R.COINS.items():
        for K in Q.kpoints(Q.NK_MAIN, 1)[:nk]:
            for phi in KEEP:
                jobs.append(('main', idx, K, Q.N_MAIN, phi))
    for K in Q.kpoints(Q.NK_MAIN, 1)[:R.FLAT_K]:
        for phi in R.PHIS:
            jobs.append(('flat', Q.FLAT, K, Q.N_MAIN, phi))
    f = OUT / 'p1b3_runs.json'
    res = json.loads(f.read_text()) if f.exists() else []
    done = {key(r['kind'], r['idx'], r['K'], r['phi']) for r in res}
    jobs = [j for j in jobs if key(j[0], j[1], j[2], j[4]) not in done]
    S.log('P1b3-A1 jobs left', len(jobs), 'already done', len(done))
    with mp.get_context('spawn').Pool(procs, maxtasksperchild=1) as pool:
        for r in pool.imap_unordered(R.job, jobs, chunksize=1):
            res.append(r)
            S.log('done', r['kind'], r['idx'], round(r['phi'], 4), round(r['sec']), r['res']['n_roots'],
                  len(r['res']['refined']))
            tmp = f.with_suffix('.tmp'); tmp.write_text(Q.jdump(res)); os.replace(tmp, f)
    S.log('P1b3-A1 saved', len(res))


def audit(procs):
    """the reviewed audit (3 K of coin 46, all roots with p0_cls in [0.3, 0.4) refined), on the kept phi only"""
    jobs = [('audit', 46, K, Q.N_MAIN, phi) for K in Q.kpoints(Q.NK_MAIN, 1)[:3] for phi in KEEP]
    with mp.get_context('spawn').Pool(procs, maxtasksperchild=1) as pool:
        rs = pool.map(R.job, jobs, chunksize=1)
    aud = [x for r in rs for x in r['res']['refined'] if 0.3 <= x['p0_cls'] < 0.4]
    out = {'phi_over_pi': [p / np.pi for p in KEEP], 'n_jobs': len(rs), 'n_audited': len(aud),
           'n_tight_among_skipped': sum(Q.good(x) and x['p0'] >= Q.P0_TIGHT for x in aud),
           'max_p0_among_skipped': max([x['p0'] for x in aud], default=None)}
    (OUT / 'audit.json').write_text(Q.jdump(out, indent=1))
    S.log('audit', out)


if __name__ == '__main__':
    cmd = sys.argv[1]
    procs = int(sys.argv[2]) if len(sys.argv) > 2 else 12
    {'run': run, 'audit': audit, 'analyze': lambda p: R.analyze()}[cmd](procs)
