"""H-W (PREREG_LOCAL_composite_W.md): P1 search with the gap objective raised to pi/3 (target 1.05).
Reuses p1_search unchanged; only the gap target, the seeds (+50000) and the output folder differ.

  python p1w_search.py search [procs] | certify [procs] | analyze | smoke
Outputs in ignored runs/P1W_composite/.
"""
import os
os.environ['OMP_NUM_THREADS'] = '1'
os.environ['OPENBLAS_NUM_THREADS'] = '1'
os.environ['MKL_NUM_THREADS'] = '1'
import sys, json
import multiprocessing as mp


def _high_qos():
    """Windows 11 puts background processes in EcoQoS, so they run only on the E-cores of a hybrid CPU.
    Opt this process out (per-process flag, no system setting). No-op elsewhere."""
    if sys.platform != 'win32':
        return
    import ctypes
    from ctypes import wintypes

    class PPTS(ctypes.Structure):
        _fields_ = [('Version', wintypes.ULONG), ('ControlMask', wintypes.ULONG), ('StateMask', wintypes.ULONG)]
    k32 = ctypes.WinDLL('kernel32')
    k32.SetProcessInformation.argtypes = [wintypes.HANDLE, ctypes.c_int, ctypes.c_void_p, wintypes.DWORD]
    st = PPTS(1, 0x1, 0x0)
    k32.SetProcessInformation(wintypes.HANDLE(-1), 4, ctypes.byref(st), ctypes.sizeof(st))


_high_qos()
import numpy as np
import p1_search as S
import p1_composite as P

S.GAP_TARGET = 1.05                     # registered: window pi/3; F >= 1 means every bar met
CAL = S.OUT / 'calibration.json'        # P1 calibration medians (speed bars), read-only
OUT = S.RUNS / 'P1W_composite'
WIN_BAR = np.pi / 3
SEED_OFF = 50000


def bars():
    med = json.loads(CAL.read_text())['median']
    return {'v': med['v_rms_v'], 's': med['v_rms_s']}


S.bars = bars


def run_restart(job):
    sig, h, d, max_evals = job
    vbar = bars()
    rng = np.random.default_rng(SEED_OFF + 5000 + 100 * S.SIGMAS.index(sig) + 10 * P.FLAT_STARTS.index(h) + d)
    y = rng.normal(size=48); y *= S.STEP0 / np.linalg.norm(y)
    f, info = S.measure_fast(S.coin_sig(h, y, sig), sig, vbar, rng)
    step, n_eval, hist, keep = S.STEP0, 1, [], []
    while n_eval + S.LAM <= max_evals:
        best = None
        for _ in range(S.LAM):
            z = rng.normal(size=48)
            yc = y + step * z / np.linalg.norm(z)
            fc, ic = S.measure_fast(S.coin_sig(h, yc, sig), sig, vbar, rng)
            n_eval += 1
            if best is None or fc > best[0]:
                best = (fc, yc, ic)
        if best[0] >= f:
            f, y, info = best; step *= 1.5
        else:
            step *= 1.5 ** (-0.25)
        step = float(np.clip(step, 1e-3, 1.0))
        hist.append([n_eval, f, step])
        if all(info[f'v_rms_{s}'] >= vbar[s] and info[f'cone_{s}'] >= S.CONE_BAR for s in set(sig)):
            keep.append({'y': y.tolist(), 'F': f, **info})   # speed bars met (fast measure); gap is what varies
    keep = sorted(keep, key=lambda k: -k['gap_sur'])[:3]    # at most 3 per restart, widest surrogate gap first
    S.log('restart', sig, h, d, f'F={f:.3f}', {k: round(v, 3) for k, v in info.items()})
    return {'arm': 'A', 'sig': sig, 'h': h, 'dir': d, 'F': f, 'y': y.tolist(), 'info': info, 'hist': hist, 'keep': keep}


def run_line(job):
    sig, h, seed = job
    vbar = bars()
    rng = np.random.default_rng(SEED_OFF + 7000 + seed)
    Hs = P.x_from_seed(SEED_OFF + seed)
    rows = []
    for e in S.LINE_EPS:
        f, info = S.measure_fast(S.coin_sig(h, e * Hs, sig), sig, vbar, rng)
        rows.append({'eps': float(e), 'F': f, **info})
    return {'arm': 'B', 'sig': sig, 'h': h, 'seed': seed, 'rows': rows}


def cert_window(C, sig, n=96, chunk=4096):
    """review MUST-FIX 4: rigorous all-K window. Phases of U_s(k)^2 are 2-Lipschitz in the inf-norm, and every k lies
    within pi/n (inf-norm) of a grid point, so the true arc W_s <= W_grid + 4 pi/n (bins are conservative too).
    The continuum at every K lies in (A+A) u (A+A+pi), so the window >= pi - (W_a + W_b)/2 for all K."""
    k = P.kgrid(n)
    W = {}
    for s in set(sig):
        occ = np.zeros(P.NBIN, bool)
        for a in range(0, len(k), chunk):
            U = P.sector_block(P.U_of_k(k[a:a + chunk], C), s)
            lam = np.linalg.eigvals(U @ U)
            occ[np.unique((np.mod(-np.angle(lam), P.TWO_PI) * (P.NBIN / P.TWO_PI)).astype(np.int64) % P.NBIN)] = True
        b = np.flatnonzero(occ)
        empty = (np.diff(np.concatenate([b, [b[0] + P.NBIN]])) - 1).max() * P.TWO_PI / P.NBIN
        W[s] = min(P.TWO_PI, P.TWO_PI - empty + 4 * np.pi / n)
    win = np.pi - (W[sig[0]] + W[sig[1]]) / 2
    return float(win), {s: float(w) for s, w in W.items()}


def certify_one(c):
    r = S.certify_one(c)
    if r.get('G96') is not None:
        C = S.coin_sig(c['h'], np.array(c['y']), c['sig'])
        r['win_cert'], Wd = cert_window(C, c['sig'], n=c.get('n', 96))
        r['W_cert'] = Wd
        r['ratio_win_to_half_W'] = r['win_cert'] / (max(Wd.values()) / 2)   # composite window / constituent cap
    return r


def search(procs, smoke=False):
    OUT.mkdir(parents=True, exist_ok=True)
    me = 40 if smoke else S.MAX_EVALS
    jobsA = [(s, h, d, me) for s in S.SIGMAS for h in P.FLAT_STARTS for d in range(4)]
    jobsB = [(s, h, seed) for s in S.SIGMAS for h in P.FLAT_STARTS for seed in range(4000, 4010)]
    if smoke:
        jobsA, jobsB = jobsA[:2], jobsB[:1]
    with mp.get_context('spawn').Pool(procs) as pool:
        resA = pool.map(run_restart, jobsA, chunksize=1)
        resB = pool.map(run_line, jobsB, chunksize=1)
    (OUT / ('search_smoke.json' if smoke else 'search.json')).write_text(json.dumps({'A': resA, 'B': resB}))
    S.log('search saved', len(resA), len(resB))


def candidates(res):
    out = []
    for r in res['A']:
        for k in r['keep']:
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
    S.log('certified', len(out))


def analyze(smoke=False):
    vbar = bars()
    cert = json.loads((OUT / ('certify_smoke.json' if smoke else 'certify.json')).read_text())
    ok = [c for c in cert if c.get('G96') is not None]          # speed bars met
    per, best_all = {}, -1.0
    for sig in S.SIGMAS:
        cs = [c for c in ok if c['sig'] == sig]
        best = max((c['win_cert'] for c in cs), default=-1.0)
        wide = [c for c in cs if c['win_cert'] >= WIN_BAR]                 # rigorous all-K window (MUST-FIX 4)
        vr = [min(c[f'v_rms_{s}'] / vbar[s] for s in set(sig)) for c in cs]
        bins = {}
        for c, x in zip(cs, vr):
            b = f'{np.floor(x * 4) / 4:.2f}'
            bins[b] = max(bins.get(b, -9.0), c['ratio_win_to_half_W'])
        per[sig] = {'n_speed_ok': len(cs), 'best_win_cert': best, 'best_cert_gap_K0': max((c['cert_gap'] for c in cs), default=-1.0),
                    'n_wide': len(wide), 'frontier_vrel_bin_to_best_ratio': dict(sorted(bins.items()))}
        best_all = max(best_all, best)
    if not ok:
        verdict = 'NO DATA (no coin met the speed bars)'
    else:
        verdict = 'PASS' if any(v['n_wide'] for v in per.values()) else 'NOT FOUND by this search (not a no-go)'

    out = {'bars': {'window': WIN_BAR, 'v_rms': vbar, 'cone': S.CONE_BAR}, 'per_sigma': per,
           'H_W': verdict}
    (OUT / ('analysis_smoke.json' if smoke else 'analysis.json')).write_text(json.dumps(out, indent=1))
    S.log('H-W', verdict, {s: round(v['best_win_cert'], 3) for s, v in per.items()})


if __name__ == '__main__':
    cmd = sys.argv[1]
    procs = int(sys.argv[2]) if len(sys.argv) > 2 else 12
    if cmd == 'search':
        search(procs)
    elif cmd == 'certify':
        certify(procs)
    elif cmd == 'analyze':
        analyze()
    elif cmd == 'smoke':
        search(2, smoke=True); certify(2, smoke=True); analyze(smoke=True)
