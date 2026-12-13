"""P1 v2 search, naive baseline and certification (PREREG_LOCAL_composite.md v2).

  python p1_search.py search [procs]   arm A (optimizer, 3 sector pairs x 4 flat starts x 4 directions) + arm B (lines)
  python p1_search.py certify [procs]  certified K=0 gap (n=96) and n=8 speeds for every candidate
  python p1_search.py analyze          registered verdict -> runs/P1_composite/analysis.json
  python p1_search.py smoke            tiny run of every stage (seconds to minutes)
Outputs in ignored runs/P1_composite/.
"""
import os
os.environ['OMP_NUM_THREADS'] = '1'
os.environ['OPENBLAS_NUM_THREADS'] = '1'
os.environ['MKL_NUM_THREADS'] = '1'
import sys, json, time
import multiprocessing as mp
import numpy as np
from _common import RUNS
import p1_composite as P

OUT = RUNS / 'P1_composite'
SIGMAS = ('ss', 'vv', 'vs')
GAP_BAR, CONE_BAR, GAP_TARGET = 0.05, 0.25, 0.20
MAX_EVALS, LAM, STEP0 = 3000, 8, 0.05
LINE_EPS = np.round(np.arange(0.05, 1.0001, 0.05), 2)


def log(*a):
    print(time.strftime('%H:%M:%S'), *a, flush=True)


def bars():
    med = json.loads((OUT / 'calibration.json').read_text())['median']
    return {'v': med['v_rms_v'], 's': med['v_rms_s']}


def proj(sig):
    sects = set(sig)
    return sum(P.SECT[s] @ P.SECT[s].conj().T for s in sects)


def coin_sig(h, y, sig):
    """C = R_h exp(i P H P), H = sum y_s B_s, P = projector on the sectors of sig (the other sector stays R_h)."""
    Pj = proj(sig)
    H = np.tensordot(y, P.BASIS, axes=1)
    H = Pj @ ((H + H.conj().T) / 2) @ Pj
    w, V = np.linalg.eigh(H)
    return P.Rh(h) @ ((V * np.exp(1j * w)) @ V.conj().T)


def measure_fast(C, sig, vbar, rng):
    shift = rng.uniform(0, 1, 3)
    g = P.antipodal_surrogate(C, sig, n=8, shift=shift)
    terms, info = [min(g / GAP_TARGET, 1.5)], {'gap_sur': g}
    for s in set(sig):
        vr = P.sector_speeds(C, s, n=6)[0]
        cs = P.cone_slope(C, s)
        terms += [min(vr / vbar[s], 1.5), min(cs / CONE_BAR, 1.5)]
        info[f'v_rms_{s}'], info[f'cone_{s}'] = vr, cs
    return float(min(terms)), info


def run_restart(job):
    sig, h, d, max_evals = job
    vbar = bars()
    rng = np.random.default_rng(5000 + 100 * SIGMAS.index(sig) + 10 * P.FLAT_STARTS.index(h) + d)
    y = rng.normal(size=48); y *= STEP0 / np.linalg.norm(y)
    f, info = measure_fast(coin_sig(h, y, sig), sig, vbar, rng)
    step, n_eval, hist, keep = STEP0, 1, [], []
    while n_eval + LAM <= max_evals:
        best = None
        for _ in range(LAM):
            z = rng.normal(size=48)
            yc = y + step * z / np.linalg.norm(z)          # step = length of the move in y
            fc, ic = measure_fast(coin_sig(h, yc, sig), sig, vbar, rng)
            n_eval += 1
            if best is None or fc > best[0]:
                best = (fc, yc, ic)
        if best[0] >= f:
            f, y, info = best; step *= 1.5
        else:
            step *= 1.5 ** (-0.25)
        step = float(np.clip(step, 1e-3, 1.0))
        hist.append([n_eval, f, step])
        if f >= 1.0:
            keep.append({'y': y.tolist(), 'F': f, **info})
    log('restart', sig, h, d, f'F={f:.3f}', {k: round(v, 3) for k, v in info.items()})
    return {'arm': 'A', 'sig': sig, 'h': h, 'dir': d, 'F': f, 'y': y.tolist(), 'info': info, 'hist': hist, 'keep': keep[-20:]}


def run_line(job):
    sig, h, seed = job
    vbar = bars()
    rng = np.random.default_rng(7000 + seed)
    Hs = P.x_from_seed(seed)
    rows = []
    for e in LINE_EPS:
        f, info = measure_fast(coin_sig(h, e * Hs, sig), sig, vbar, rng)   # R_h exp(i eps H_seed), sector-projected
        rows.append({'eps': float(e), 'F': f, **info})
    return {'arm': 'B', 'sig': sig, 'h': h, 'seed': seed, 'rows': rows}


def search(procs, smoke=False):
    OUT.mkdir(parents=True, exist_ok=True)
    me = 40 if smoke else MAX_EVALS
    jobsA = [(s, h, d, me) for s in SIGMAS for h in P.FLAT_STARTS for d in range(4)]
    jobsB = [(s, h, seed) for s in SIGMAS for h in P.FLAT_STARTS for seed in range(4000, 4010)]
    if smoke:
        jobsA, jobsB = jobsA[:2], jobsB[:1]
    with mp.get_context('spawn').Pool(procs) as pool:
        resA = pool.map(run_restart, jobsA, chunksize=1)
        resB = pool.map(run_line, jobsB, chunksize=1)
    (OUT / ('search_smoke.json' if smoke else 'search.json')).write_text(json.dumps({'A': resA, 'B': resB}))
    log('search saved', len(resA), len(resB))


def certify_one(c):
    """speeds at n=8 first; the expensive certified gap (n=96) only if every speed bar is met (else it cannot pass)."""
    vbar = bars()
    C = coin_sig(c['h'], np.array(c['y']), c['sig'])
    r, speed_ok = {}, True
    for s in set(c['sig']):
        r[f'v_rms_{s}'], r[f'v_max_{s}'] = P.sector_speeds(C, s, n=8)
        r[f'cone_{s}'] = P.cone_slope(C, s)
        speed_ok &= r[f'v_rms_{s}'] >= vbar[s] and r[f'cone_{s}'] >= CONE_BAR
    if speed_ok:
        r['G96'], r['cert_gap'] = P.certified_gap_K0(C, c['sig'], n=c.get('n', 96))
    else:
        r['G96'], r['cert_gap'], r['skipped'] = None, -1.0, 'speed bar not met'
    return {**c, **r}


def candidates(res):
    out = []
    for r in res['A']:
        kp = r['keep']
        for k in ([kp[0], kp[len(kp) // 2], kp[-1]] if len(kp) >= 3 else kp):   # at most 3 per restart
            out.append({'sig': r['sig'], 'h': r['h'], 'dir': r['dir'], 'y': k['y'], 'F': k['F']})
        out.append({'sig': r['sig'], 'h': r['h'], 'dir': r['dir'], 'y': r['y'], 'F': r['F'], 'final': True})
    return out


def certify(procs, smoke=False):
    res = json.loads((OUT / ('search_smoke.json' if smoke else 'search.json')).read_text())
    cands = candidates(res)
    if smoke:
        cands = [dict(c, n=24) for c in cands[:2]]
    with mp.get_context('spawn').Pool(procs) as pool:
        out = pool.map(certify_one, cands, chunksize=1)
    (OUT / ('certify_smoke.json' if smoke else 'certify.json')).write_text(json.dumps(out))
    log('certified', len(out))


def passes(c, vbar):
    ok = c['cert_gap'] >= GAP_BAR
    for s in set(c['sig']):
        ok &= c[f'v_rms_{s}'] >= vbar[s] and c[f'cone_{s}'] >= CONE_BAR
    return bool(ok)


def analyze(smoke=False):
    vbar = bars()
    cert = json.loads((OUT / ('certify_smoke.json' if smoke else 'certify.json')).read_text())
    verdict = {'bars': {'gap': GAP_BAR, 'cone': CONE_BAR, 'v_rms': vbar}, 'per_sigma': {}}
    for sig in SIGMAS:
        good = [c for c in cert if c['sig'] == sig and passes(c, vbar)]
        chosen = []
        for c in sorted(good, key=lambda c: -c['cert_gap']):
            Cc = coin_sig(c['h'], np.array(c['y']), sig)
            if all(P.phase_distance(Cc, coin_sig(o['h'], np.array(o['y']), sig), set(sig)) >= 0.1 for o in chosen):
                chosen.append(c)
        verdict['per_sigma'][sig] = {'n_pass_candidates': len(good), 'n_distinct': len(chosen),
                                     'distinct': [{k: c[k] for k in c if k != 'y'} for c in chosen]}
    verdict['H_P1'] = 'PASS' if any(v['n_distinct'] >= 3 for v in verdict['per_sigma'].values()) else 'FAIL'
    (OUT / ('analysis_smoke.json' if smoke else 'analysis.json')).write_text(json.dumps(verdict, indent=1))
    log('H-P1', verdict['H_P1'], {s: v['n_distinct'] for s, v in verdict['per_sigma'].items()})


if __name__ == '__main__':
    cmd = sys.argv[1]
    procs = int(sys.argv[2]) if len(sys.argv) > 2 else 16
    if cmd == 'search':
        search(procs)
    elif cmd == 'certify':
        certify(procs)
    elif cmd == 'analyze':
        analyze()
    elif cmd == 'smoke':
        search(2, smoke=True); certify(2, smoke=True); analyze(smoke=True)
