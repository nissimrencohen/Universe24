"""H-W2: finer rigorous all-K window certificate for the coins already certified in H-W (PREREG_LOCAL_composite_W2.md).

Same bound as p1w_search.cert_window (window >= pi - (W_a + W_b)/2, W_s = W_grid + 4 pi/n), but the grid is built in
index chunks so n = 384 fits in memory, and the chunks of one coin run in parallel. Engine code is not changed.
Usage: python p1w2_refine.py run|analyze|smoke [procs]
"""
import p1w_search as W          # first: sets 1 thread per process and the EcoQoS opt-out
import sys, json, time
import multiprocessing as mp
import numpy as np

P, S = W.P, W.S
OUT = W.OUT
BAR = W.WIN_BAR
CHUNK = 4096                    # k-points per task (review MUST-FIX 1: 65536 needs ~5 GB per process)
LIP_PAIRS = 2000                # sanity check of the 2-Lipschitz claim (descriptive)
STAGE = 1


def coin_list():
    """Fixed before the run: every distinct coin that got an n = 96 certificate in H-W (18 ss + 1 vv)."""
    cert = json.loads((OUT / 'certify.json').read_text())
    seen, out = set(), []
    for i, r in enumerate(cert):
        if r.get('win_cert') is None:
            continue
        key = (r['sig'], round(r['win_cert'], 9))
        if key in seen:
            continue
        seen.add(key)
        out.append({'idx': i, 'sig': r['sig'], 'h': r['h'], 'y': r['y'], 'win96': r['win_cert']})
    out.sort(key=lambda c: -c['win96'])
    return out


def kchunk(n, a, b, shift):
    j = np.arange(a, b)
    i3 = np.stack([j // (n * n), (j // n) % n, j % n], -1).astype(float)
    return P.TWO_PI * (i3 + np.asarray(shift)) / n


def occ_task(t):
    ci, sig, h, y, n, a, b, shift = t
    C = S.coin_sig(h, np.array(y), sig)
    k = kchunk(n, a, b, shift)
    U = P.U_of_k(k, C)
    occ, unit = {}, 0.0
    for s in set(sig):
        Us = P.sector_block(U, s)
        unit = max(unit, float(np.abs(Us @ np.conj(np.swapaxes(Us, -1, -2)) - np.eye(Us.shape[-1])).max()))
        lam = np.linalg.eigvals(Us @ Us)
        o = np.zeros(P.NBIN, bool)
        o[np.unique((np.mod(-np.angle(lam), P.TWO_PI) * (P.NBIN / P.TWO_PI)).astype(np.int64) % P.NBIN)] = True
        occ[s] = np.packbits(o)
    return ci, n, tuple(shift), occ, unit


def window_from(occ_bits, sig, n):
    Wd = {}
    for s, bits in occ_bits.items():
        b = np.flatnonzero(np.unpackbits(bits)[:P.NBIN])
        empty = ((np.diff(np.concatenate([b, [b[0] + P.NBIN]])) - 1).max() - 1) * P.TWO_PI / P.NBIN  # SHOULD-FIX 5: -1 bin
        Wd[s] = min(P.TWO_PI, P.TWO_PI - empty + 4 * np.pi / n)
    return float(np.pi - (Wd[sig[0]] + Wd[sig[1]]) / 2), {s: float(w) for s, w in Wd.items()}


def lip_check(c, seed=7):
    """Descriptive: max over random nearby pairs of (arc distance of sorted U_s^2 phases) / |dk|_inf. Claim: <= 2."""
    rng = np.random.default_rng(seed)
    C = S.coin_sig(c['h'], np.array(c['y']), c['sig'])
    k = rng.uniform(0, P.TWO_PI, (LIP_PAIRS, 3))
    dk = rng.uniform(-1, 1, (LIP_PAIRS, 3)) * 1e-3
    worst = 0.0
    for s in set(c['sig']):
        A = P.sector_block(P.U_of_k(k, C), s); B = P.sector_block(P.U_of_k(k + dk, C), s)
        pa = np.sort(np.mod(np.angle(np.linalg.eigvals(A @ A)), P.TWO_PI), -1)
        pb = np.sort(np.mod(np.angle(np.linalg.eigvals(B @ B)), P.TWO_PI), -1)
        best = np.full(len(k), np.inf)                         # SHOULD-FIX 4: wrap-aware, best cyclic matching
        for r in range(pa.shape[-1]):
            d = np.abs(pa - np.roll(pb, r, -1)); d = np.minimum(d, P.TWO_PI - d)
            best = np.minimum(best, d.max(-1))
        worst = max(worst, float((best / np.abs(dk).max(-1)).max()))
    return worst


def plan(coins, smoke):
    """Stage 1: n = 192 for all coins, plus n = 192 shifted by half a step for the top 5.
    Stage 2 (only if stage 1 is NOT FOUND; review SHOULD-FIX 6): n = 384 for the top 5."""
    jobs = []
    for ci, c in enumerate(coins):
        if STAGE == 1:
            grids = [(192, (0., 0., 0.))] + ([(192, (0.5, 0.5, 0.5))] if ci < 5 else [])
        else:
            grids = [(384, (0., 0., 0.))] if ci < 5 else []
        if smoke:
            grids = [(24, (0., 0., 0.))]
        for n, sh in grids:
            for a in range(0, n ** 3, CHUNK):
                jobs.append((ci, c['sig'], c['h'], c['y'], n, a, min(a + CHUNK, n ** 3), sh))
    return jobs


def run(procs, smoke=False):
    coins = coin_list()
    if smoke:
        coins = coins[:1]
    jobs = plan(coins, smoke)
    S.log('H-W2 jobs', len(jobs), 'coins', len(coins))
    acc, unit = {}, 0.0
    with mp.get_context('spawn').Pool(procs) as pool:
        for i, (ci, n, sh, occ, u) in enumerate(pool.imap_unordered(occ_task, jobs, chunksize=1)):
            key = (ci, n, sh)
            d = acc.setdefault(key, {})
            for s, bits in occ.items():
                d[s] = bits if s not in d else np.bitwise_or(d[s], bits)
            unit = max(unit, u)
            if i % 500 == 0:
                S.log('done', i, '/', len(jobs))
    res = []
    for (ci, n, sh), occ in sorted(acc.items()):
        c = coins[ci]
        win, Wd = window_from(occ, c['sig'], n)
        res.append({'coin': ci, 'idx': c['idx'], 'sig': c['sig'], 'n': n, 'shift': list(sh), 'win_cert': win,
                    'W_cert': Wd, 'win96': c['win96']})
    lip = [lip_check(c) for c in coins[:5]] + [lip_check(c) for c in coins[5:] if c['sig'] != 'ss']  # + vv coin
    out = {'results': res, 'max_unitarity_defect': unit, 'lipschitz_ratio_top5': lip}
    (OUT / ('w2_smoke.json' if smoke else f'w2_refine_s{STAGE}.json')).write_text(json.dumps(out, indent=1))
    S.log('H-W2 saved', len(res))


def analyze(smoke=False):
    files = [OUT / 'w2_smoke.json'] if smoke else [f for f in (OUT / 'w2_refine_s1.json', OUT / 'w2_refine_s2.json') if f.exists()]
    ds = [json.loads(f.read_text()) for f in files]
    results = [r for d in ds for r in d['results']]
    best = {}
    for r in results:
        best[r['coin']] = max(best.get(r['coin'], -9), r['win_cert'])
    top = max(results, key=lambda r: r['win_cert'])
    # review SHOULD-FIX 3: raw arcs (W - 4pi/n) must not shrink on nested grids, and no raw arc may exceed any certified W
    cert96 = json.loads((OUT / 'certify.json').read_text())
    viol = []
    for ci in sorted(best):
        rows = [r for r in results if r['coin'] == ci]
        idx = rows[0]['idx']
        grids = [(96, [0, 0, 0], cert96[idx]['W_cert'])] + [(r['n'], r['shift'], r['W_cert']) for r in rows]
        raw = [(n, sh, {s: w - 4 * np.pi / n for s, w in Wd.items()}) for n, sh, Wd in grids]
        for n1, sh1, r1 in raw:
            for n2, sh2, Wd2 in grids:
                for s in r1:
                    if r1[s] > Wd2[s] + 1e-9:
                        viol.append(['raw>cert', ci, n1, sh1, n2, sh2, s])
            for n2, sh2, r2 in raw:
                if sh1 == sh2 == [0, 0, 0] and n2 > n1 and n2 % n1 == 0:
                    for s in r1:
                        if r2[s] < r1[s] - 2 * P.TWO_PI / P.NBIN:   # allow the one-bin change of SHOULD-FIX 5
                            viol.append(['nest', ci, n1, n2, s])
    verdict = 'PASS (pending break-it review)' if top['win_cert'] >= BAR else 'NOT FOUND (not a no-go)'
    out = {'bar': BAR, 'best': top, 'best_per_coin': best, 'n_coins_at_bar': sum(v >= BAR for v in best.values()),
           'max_unitarity_defect': max(d['max_unitarity_defect'] for d in ds),
           'lipschitz_ratio': [d['lipschitz_ratio_top5'] for d in ds], 'consistency_violations': viol,
           'stages': [f.name for f in files], 'H_W2': verdict}
    (OUT / ('w2_analysis_smoke.json' if smoke else 'w2_analysis.json')).write_text(json.dumps(out, indent=1))
    S.log('H-W2', verdict, round(top['win_cert'], 4), 'n', top['n'], 'coin', top['coin'], 'violations', len(viol))


if __name__ == '__main__':
    cmd = sys.argv[1]
    procs = int(sys.argv[2]) if len(sys.argv) > 2 else 16
    if cmd == 'run':
        STAGE = int(sys.argv[3]) if len(sys.argv) > 3 else 1
        run(procs)
    elif cmd == 'analyze':
        analyze()
    elif cmd == 'smoke':
        run(procs, smoke=True); analyze(smoke=True)
