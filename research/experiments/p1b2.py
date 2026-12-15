"""P1b v2 (PREREG_LOCAL_composite_P1b2.md): on-site interaction on the H-W2 coins. Are there tightly bound pairs
(contact weight p0 >= 0.5) that move as fast as their constituents? Pair velocity by Hellmann-Feynman on the exact
bound vector, no band tracking. Roots only inside the certified all-K window. Engine code is not changed.
Usage: python p1b2.py windows|run|analyze|tests [procs]
"""
import p1w_search as W          # first: 1 thread per process, EcoQoS opt-out
import p1w2_refine as R
import p1b_core as B
import sys, json, time
import multiprocessing as mp
import numpy as np
from scipy.optimize import brentq

P, S = W.P, W.S
OUT = S.RUNS / 'P1b2_composite'
TWO_PI = 2 * np.pi
COIN_IDX = [46, 21, 17]                     # distinct H-W2 coins (certify.json index), all ss; 24 = 21 (review MUST-FIX 2)
FLAT = 'flat46'                              # control: flat coin R_h with the h of coin 46, y = 0
NK_FLAT = 4
HGAP_MIN = 1e-8
PHIS = [np.pi / 2, np.pi]
N_MAIN, N_CONV = 8, 12
NK_MAIN, NK_CONV = 8, 2
NE = 64                                     # E scan points across the window
P0_TIGHT = 0.5
P0_REFINE = 0.3                             # roots whose bracket estimate of p0 is below this are counted, not refined
RES_OK = 1e-6


def jdump(o, **kw):
    """json.dumps that accepts numpy scalars (a prefilter run was lost to an int64 once)."""
    return json.dumps(o, default=lambda x: x.item() if hasattr(x, 'item') else str(x), **kw)
NWIN = 192


def coin(idx):
    if idx == FLAT:
        c = json.loads((W.OUT / 'certify.json').read_text())[46]
        c = dict(c, y=[0.0] * len(c['y']))
    else:
        c = json.loads((W.OUT / 'certify.json').read_text())[idx]
    return c, S.coin_sig(c['h'], np.array(c['y']), c['sig'])


def kpoints(nk, seed):
    return np.random.default_rng(seed).uniform(0, TWO_PI, (nk, 3))


# ---------- certified window location ----------
def windows(procs, idxs=None):
    OUT.mkdir(parents=True, exist_ok=True)
    idxs = idxs or (COIN_IDX + [FLAT])
    jobs = []
    for ci, idx in enumerate(idxs):
        c, _ = coin(idx)
        for a in range(0, NWIN ** 3, R.CHUNK):
            jobs.append((ci, 'ss', c['h'], c['y'], NWIN, a, min(a + R.CHUNK, NWIN ** 3), (0., 0., 0.)))
    acc = {}
    with mp.get_context('spawn').Pool(procs) as pool:
        for ci, n, sh, occ, u in pool.imap_unordered(R.occ_task, jobs, chunksize=4):
            acc[ci] = occ['s'] if ci not in acc else np.bitwise_or(acc[ci], occ['s'])
    out = {}
    for ci, bits in acc.items():
        o = np.unpackbits(bits)[:P.NBIN]
        b = np.flatnonzero(o)
        gaps = np.diff(np.concatenate([b, [b[0] + P.NBIN]])) - 1
        j = int(np.argmax(gaps))
        bw = TWO_PI / P.NBIN
        sl = 2 * np.pi / NWIN                                # Lipschitz slack per side (2 * pi/n)
        a0 = b[(j + 1) % len(b)] * bw - sl                  # occupied arc of U_s^2 phases runs from a0 forward to a1
        a1 = (b[j] + 1) * bw + sl
        # pair phases theta lie in [a0, a1] u [a0 + pi, a1 + pi]; window used: (a1, a0 + pi), width pi - W
        lo = float(np.mod(a1, TWO_PI))
        width = float(np.mod(a0 - a1, TWO_PI) - np.pi)
        out[str(idxs[ci])] = {'lo': lo, 'width': width}
    f = OUT / 'windows.json'
    old = json.loads(f.read_text()) if f.exists() else {}
    old.update(out)
    f.write_text(jdump(old, indent=1))
    S.log('windows', out)


# ---------- bound states, p0 and velocity at one K ----------
class Pair:
    def __init__(self, C, K, n):
        self.ks = B.KSector(C, 'ss', K, n)
        self.n, self.N = n, n ** 3
        Ns = np.array([P.sector_block(np.diag(P.NPRIME[:, i]).astype(complex), 's') for i in range(3)])
        self.Ns = Ns
        k = self.ks
        self.U1 = np.einsum('kia,ka,kja->kij', k.Z1, np.exp(-1j * k.w1), k.Z1.conj())
        self.U2 = np.einsum('kia,ka,kja->kij', k.Z2, np.exp(-1j * k.w2), k.Z2.conj())

    def eig(self, E):
        return np.linalg.eigvalsh(self.ks.H(E)[0])

    def psi(self, E, chi, phi):
        k = self.ks
        g = 1.0 / (np.exp(-1j * E) - np.exp(-1j * k.theta))
        amp = np.einsum('kia,ij,kjb->kab', k.Z1.conj(), chi, k.Z2.conj()) * g
        return np.einsum('kia,kab,kjb->kij', k.Z1, amp, k.Z2)            # (nk, 24, 24)

    def V(self, psi, phi):
        u = np.einsum('kij,kjl,kml->kim', self.U1, psi, self.U2)          # U1 psi U2^T
        return u + (np.exp(1j * phi) - 1) * u.mean(0, keepdims=True), u

    def analyse(self, E, phi):
        Hm = self.ks.H(E)[0]
        h, Vh = np.linalg.eigh(Hm)
        t = 1.0 / np.tan(phi / 2)
        j = int(np.argmin(np.abs(h - t)))
        hgap = float(np.min(np.abs(np.delete(h, j) - h[j])))
        psi = self.psi(E, Vh[:, j].reshape(24, 24), phi)
        nrm = float(np.sum(np.abs(psi) ** 2))
        lam = np.exp(-1j * E)
        Vp, Up = self.V(psi, phi)
        res = float(np.sqrt(np.sum(np.abs(Vp - lam * psi) ** 2) / nrm))
        p0 = float(np.sum(np.abs(psi.sum(0)) ** 2) / (self.N * nrm))
        # review MUST-FIX 1: v2 = dE/dK at fixed k1 (twist on particle 2), v1 = twist on particle 1; CM speed = (v1+v2)/2
        vv = np.empty((2, 3))
        for x in range(3):
            M = -1j * self.Ns[x]
            for p_, d in enumerate((np.einsum('li,kij->klj', M, Up), np.einsum('kij,lj->kil', Up, M))):
                d = d + (np.exp(1j * phi) - 1) * d.mean(0, keepdims=True)
                vv[p_, x] = float(np.real(1j * (np.sum(psi.conj() * d) / nrm) / lam))
        v = vv.mean(0)
        c0 = psi.sum(0)
        swap = float(np.real(np.sum(c0.conj() * c0.T)) / max(np.sum(np.abs(c0) ** 2), 1e-300))   # <chi|SWAP|chi> at contact
        return {'E': float(E), 'p0': p0, 'v': v.tolist(), 'v1': vv[0].tolist(), 'v2': vv[1].tolist(),
                'speed': float(np.linalg.norm(v)), 'dv12': float(np.linalg.norm(vv[0] - vv[1])), 'swap': swap,
                'res': res, 'hgap': hgap, 'h_err': float(abs(h[j] - t))}


def roots_at_K(C, K, n, win, phis=PHIS, refine_all=False):
    pr = Pair(C, K, n)
    lo, width = win['lo'], win['width']
    Es = lo + width * (0.5 - 0.5 * np.cos(np.pi * (np.arange(NE) + 0.5) / NE))     # Chebyshev-like nodes, denser at edges
    Hs = [pr.ks.H(E)[0] for E in Es]
    hs = np.array([np.linalg.eigvalsh(H) for H in Hs])                            # (NE, 576), sorted
    out = {}
    for phi in phis:
        t = 1.0 / np.tan(phi / 2)
        rows, n_br = [], 0
        for j in range(hs.shape[1]):
            m = np.flatnonzero((hs[:-1, j] < t) & (hs[1:, j] >= t))
            for i in m:
                n_br += 1
                Ea, Eb = Es[i], Es[i + 1]
                slope = (hs[i + 1, j] - hs[i, j]) / (Eb - Ea)
                p0_est = 1.0 / (2 * np.sin(phi / 2) ** 2 * slope)
                if p0_est < P0_REFINE and not refine_all:
                    continue
                Er = brentq(lambda E: pr.eig(E)[j] - t, Ea, Eb, xtol=1e-12, rtol=1e-12, maxiter=60)
                r = pr.analyse(Er, phi)
                r['j'] = j; r['p0_est'] = p0_est
                rows.append(r)
        out[f'{phi:.6f}'] = {'n_roots': n_br, 'refined': rows}
    return out


def retry_mem(f, *a, tries=6):
    """memory headroom is small (other programs hold ~20 GB of the 40 GB commit): wait and retry on MemoryError."""
    import gc
    for i in range(tries):
        try:
            return f(*a)
        except MemoryError:
            gc.collect()
            S.log('MemoryError, retry', i + 1)
            time.sleep(60 * (i + 1))
    return f(*a)


def job(t):
    return retry_mem(_job, t)


def _job(t):
    kind, idx, K, n = t
    c, C = coin(idx)
    win = json.loads((OUT / 'windows.json').read_text())[str(idx)]
    t0 = time.time()
    r = roots_at_K(C, K, n, win)
    return {'kind': kind, 'idx': idx, 'K': list(map(float, K)), 'n': n, 'res': r, 'sec': time.time() - t0}


def run(procs):
    jobs = []
    for K in kpoints(NK_CONV, 1):
        jobs.append(('conv', COIN_IDX[0], K, N_CONV))              # longest jobs first
    for idx in COIN_IDX:
        for K in kpoints(NK_MAIN, 1):
            jobs.append(('main', idx, K, N_MAIN))
    for K in kpoints(NK_FLAT, 1):
        jobs.append(('flat', FLAT, K, N_MAIN))
    S.log('P1b2 jobs', len(jobs))
    res = []
    with mp.get_context('spawn').Pool(procs, maxtasksperchild=1) as pool:
        for r in pool.imap_unordered(job, jobs, chunksize=1):
            res.append(r)
            S.log('done', r['kind'], r['idx'], r['n'], round(r['sec']),
                  {k: (v['n_roots'], len(v['refined'])) for k, v in r['res'].items()})
            (OUT / 'p1b2_runs.json').write_text(jdump(res))
    S.log('P1b2 saved', len(res))


def constituent_speed(idx):
    _, C = coin(idx)
    return P.sector_speeds(C, 's', n=16)            # registered shifted grid (review SHOULD-FIX 7)


def good(x):
    return x['res'] <= RES_OK and x['hgap'] >= HGAP_MIN


def tight(rows):
    return [x for x in rows if good(x) and x['p0'] >= P0_TIGHT]


def rms(v):
    return float(np.sqrt(np.mean(np.square(v)))) if len(v) else 0.0


def summary(runs, key):
    perK, allt, allp0, n_bad, dv = [], [], [], 0, []
    for r in runs:
        rows = r['res'][key]['refined']
        n_bad += sum(not good(x) for x in rows)
        allp0 += [x['p0'] for x in rows if good(x)]
        tt = tight(rows)
        allt += tt
        dv += [x['dv12'] for x in tt]
        perK.append({'K': r['K'], 'n_roots': r['res'][key]['n_roots'], 'n_tight': len(tt),
                     'tight_vrms': rms([x['speed'] for x in tt]),
                     'swap_tight': [round(x['swap'], 3) for x in tt][:20]})
    return {'perK': perK, 'n_tight': len(allt), 'mean_perK_vrms': float(np.mean([k['tight_vrms'] for k in perK])) if perK else 0.0,
            'pooled_vrms': rms([x['speed'] for x in allt]), 'vmax': max([x['speed'] for x in allt], default=0.0),
            'p0_hist': np.histogram(allp0, bins=[0, .1, .2, .3, .4, .5, .6, .7, .8, .9, 1.0])[0].tolist(),
            'n_excluded': n_bad, 'dv12_median_tight': float(np.median(dv)) if dv else None}


def analyze():
    res = json.loads((OUT / 'p1b2_runs.json').read_text())
    out = {'per': {}, 'control_flat': {}}
    passed = False
    for idx in COIN_IDX:
        vr, vm = constituent_speed(idx)
        for ph in PHIS:
            key = f'{ph:.6f}'
            main = [r for r in res if r['kind'] == 'main' and r['idx'] == idx]
            sm = summary(main, key)
            ok1 = len(main) == NK_MAIN and min(k['n_tight'] for k in sm['perK']) >= 1
            ok2 = ok1 and sm['mean_perK_vrms'] >= vr / np.sqrt(2)
            conv = None
            if idx == COIN_IDX[0]:
                cc = []
                for r in [r for r in res if r['kind'] == 'conv']:
                    m = next(x for x in main if np.allclose(x['K'], r['K']))
                    a, b = summary([m], key)['perK'][0], summary([r], key)['perK'][0]
                    cc.append({'K': r['K'], 'n8': (a['n_tight'], a['tight_vrms']), 'n12': (b['n_tight'], b['tight_vrms']),
                               'p0_hist_n12': summary([r], key)['p0_hist']})
                ok = bool(cc) and all(abs(c_['n8'][0] - c_['n12'][0]) <= max(2, 0.2 * c_['n12'][0]) and c_['n12'][1] > 0
                                      and abs(c_['n8'][1] - c_['n12'][1]) <= 0.15 * c_['n12'][1] for c_ in cc)
                conv = {'cases': cc, 'ok': ok}
            ok3 = conv['ok'] if conv else None
            p = bool(ok1 and ok2 and ok3) if ok3 is not None else None
            out['per'][f'{idx}_{key}'] = dict(sm, constituent_vrms16=vr, constituent_vmax16=vm,
                                               free_pair_cm_vrms=vr / np.sqrt(2), ratio_to_constituent=sm['mean_perK_vrms'] / vr,
                                               bar1_tight_all_sampled_K=ok1, bar2_as_fast_as_free_pair=ok2,
                                               bar3_converged=ok3, pass_=p, convergence=conv)
            passed |= bool(p)
    for ph in PHIS:
        key = f'{ph:.6f}'
        out['control_flat'][key] = summary([r for r in res if r['kind'] == 'flat'], key)
    out['H_P1b2'] = 'PASS (pending break-it review)' if passed else 'FAIL'
    (OUT / 'analysis.json').write_text(jdump(out, indent=1))
    S.log('H-P1b2', out['H_P1b2'])
    for k, v in out['per'].items():
        S.log(k, {kk: v[kk] for kk in ('n_tight', 'mean_perK_vrms', 'free_pair_cm_vrms', 'ratio_to_constituent',
                                       'bar1_tight_all_sampled_K', 'bar2_as_fast_as_free_pair', 'bar3_converged')})


# ---------- tests ----------
def fd_root(C, K, n, shift, j, t, E0, dE=0.05):
    pr = Pair.__new__(Pair)
    pr.ks = B.KSector(C, 'ss', K, n, shift)
    f = lambda E: np.linalg.eigvalsh(pr.ks.H(E)[0])[j] - t
    return brentq(f, E0 - dE, E0 + dE, xtol=1e-13, rtol=1e-13)


def tests():
    """n = 2 brute force (roots), and finite differences of the Green-function root on the same sorted index for
    v2 (twist k2 via K) and v1 (twist k1 via the grid shift, K moved with it) (review MUST-FIX 3)."""
    import p1b_tests as T
    _, C = coin(COIN_IDX[0])
    win = json.loads((OUT / 'windows.json').read_text())[str(COIN_IDX[0])]
    lo, hi = win['lo'], win['lo'] + win['width']
    rng = np.random.default_rng(5)
    worst_v = 0.0
    for K in rng.uniform(0, TWO_PI, (2, 3)):
        for phi in PHIS:
            Eb, unit = T.brute(C, 'ss', K, 2, phi)
            inside = np.sort(Eb[T.in_arc(Eb, lo, hi)])
            r = roots_at_K(C, K, 2, win, [phi], refine_all=True)[f'{phi:.6f}']
            g = np.sort([x['E'] for x in r['refined']])
            d = np.abs(np.mod(inside - g + np.pi, TWO_PI) - np.pi).max() if len(g) == len(inside) and len(g) else None
            print(f'roots K={np.round(K, 3)} phi={phi:.3f} green={len(g)} brute={len(inside)} maxdiff={d} '
                  f'max_res={max(x["res"] for x in r["refined"]):.1e}', flush=True)
            assert d is not None and d < 1e-8
            # velocities at n = 3: at n = 2 every root is exactly 2-fold degenerate (k = -k on the grid), so a finite
            # difference on one sorted branch cannot test v1 there; at n = 3 and n = 8 no H gap is below 1e-8.
            t = 1.0 / np.tan(phi / 2)
            r3 = roots_at_K(C, K, 3, win, [phi], refine_all=True)[f'{phi:.6f}']['refined']
            rows = [x for x in sorted(r3, key=lambda x: -x['p0']) if x['hgap'] > 1e-6][:4] + \
                   [x for x in r3 if x['hgap'] > 1e-6][:2]
            dk = 1e-5
            for x in rows:
                for ax in range(3):
                    e = np.zeros(3); e[ax] = dk
                    v2 = (fd_root(C, K + e, 3, (0, 0, 0), x['j'], t, x['E']) - fd_root(C, K - e, 3, (0, 0, 0), x['j'], t, x['E'])) / (2 * dk)
                    sh = e * 3 / TWO_PI                      # grid shift of k1 by dk (n = 3)
                    v1 = (fd_root(C, K + e, 3, sh, x['j'], t, x['E']) - fd_root(C, K - e, 3, -sh, x['j'], t, x['E'])) / (2 * dk)
                    err = max(abs(v2 - x['v2'][ax]), abs(v1 - x['v1'][ax]))
                    worst_v = max(worst_v, err)
                    if err > 1e-5:
                        print('   VELOCITY MISMATCH', x['E'], ax, v1, x['v1'][ax], v2, x['v2'][ax], x['hgap'])
            print(f'   n = 3 velocity FD check on {len(rows)} roots (p0 up to {max(x["p0"] for x in rows):.3f}): '
                  f'worst |HF - FD| = {worst_v:.1e}', flush=True)
    assert worst_v < 1e-5
    print('ALL PASS (n = 2)')


_PAIR = {}


def prefilter_task(t):
    return retry_mem(_prefilter_task, t)


def _prefilter_task(t):
    idx, K, n, win, phi, j, Ea, Eb, p0_est = t
    key = (idx, tuple(np.round(K, 12)), n)
    if key not in _PAIR:                                  # one Pair per worker (all tasks share K)
        _PAIR.clear()
        _PAIR[key] = Pair(coin(idx)[1], K, n)
    pr = _PAIR[key]
    tt = 1.0 / np.tan(phi / 2)
    Er = brentq(lambda E: pr.eig(E)[j] - tt, Ea, Eb, xtol=1e-12, rtol=1e-12, maxiter=60)
    r = pr.analyse(Er, phi)
    return dict(r, p0_est=p0_est, phi=phi)


def prefilter_check(procs):
    """review MUST-FIX 4: one K at n = 8, every root refined; is p0_est >= P0_REFINE for every tight root?"""
    idx = COIN_IDX[0]
    _, C = coin(idx)
    win = json.loads((OUT / 'windows.json').read_text())[str(idx)]
    K = kpoints(NK_MAIN, 1)[0]
    pr = Pair(C, K, N_MAIN)
    Es = win['lo'] + win['width'] * (0.5 - 0.5 * np.cos(np.pi * (np.arange(NE) + 0.5) / NE))
    hs = np.array([np.linalg.eigvalsh(pr.ks.H(E)[0]) for E in Es])
    jobs = []
    for phi in PHIS:
        t = 1.0 / np.tan(phi / 2)
        for j in range(hs.shape[1]):
            for i in np.flatnonzero((hs[:-1, j] < t) & (hs[1:, j] >= t)):
                slope = (hs[i + 1, j] - hs[i, j]) / (Es[i + 1] - Es[i])
                jobs.append((idx, K, N_MAIN, win, phi, j, Es[i], Es[i + 1], 1.0 / (2 * np.sin(phi / 2) ** 2 * slope)))
    S.log('prefilter roots', len(jobs))
    with mp.get_context('spawn').Pool(procs, maxtasksperchild=40) as pool:
        rows = pool.map(prefilter_task, jobs, chunksize=4)
    tt = [x for x in rows if good(x) and x['p0'] >= P0_TIGHT]
    out = {'n_roots': len(rows), 'n_tight': len(tt), 'min_p0_est_of_tight': min([x['p0_est'] for x in tt], default=None),
           'max_abs_p0_est_err': max(abs(x['p0_est'] - x['p0']) for x in rows),
           'n_tight_lost_by_prefilter': sum(x['p0_est'] < P0_REFINE for x in tt),
           'p0_hist': np.histogram([x['p0'] for x in rows if good(x)], bins=[0, .1, .2, .3, .4, .5, .6, .7, .8, .9, 1.0])[0].tolist(),
           'max_res': max(x['res'] for x in rows), 'min_hgap': min(x['hgap'] for x in rows),
           'dv12_median': float(np.median([x['dv12'] for x in rows]))}
    (OUT / 'prefilter_check.json').write_text(jdump({'summary': out, 'rows': rows}))
    S.log('prefilter check', out)


if __name__ == '__main__':
    cmd = sys.argv[1]
    procs = int(sys.argv[2]) if len(sys.argv) > 2 else 16
    {'windows': lambda: windows(procs), 'windows_more': lambda: windows(procs, [17, FLAT]),
     'run': lambda: run(procs), 'analyze': analyze, 'tests': tests,
     'prefilter': lambda: prefilter_check(procs)}[cmd]()
