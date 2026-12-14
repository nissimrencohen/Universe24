"""Test 4: speeds of coins 0..4 at n = 16, three shifts; independent finite differences + repo estimator; cone by FD."""
from common import *
import p1_composite as P, p1w2_refine as R
import multiprocessing as mp, time

SHIFTS = [(0.37, 0.21, 0.13), (0.11, 0.53, 0.77), (0.61, 0.29, 0.43)]
H = 1e-6


def sorted_phases(k, C):
    return np.sort(np.mod(np.angle(np.linalg.eigvals(sector(myU(k, C), 's'))), TWO_PI), -1)


def matched_diff(p0, p1):
    best = np.full(p0.shape[0], np.inf); out = np.zeros_like(p0)
    for r in range(p0.shape[1]):
        d = np.roll(p1, r, -1) - p0
        d = np.mod(d + np.pi, TWO_PI) - np.pi
        m = np.abs(d).max(-1)
        upd = m < best
        best[upd] = m[upd]; out[upd] = d[upd]
    return out


def fd_vrms(C, n, shift):
    k = P.kgrid(n, shift)
    p0 = sorted_phases(k, C)
    v2 = np.zeros_like(p0)
    for i in range(3):
        e = np.zeros(3); e[i] = H
        v2 += (matched_diff(p0, sorted_phases(k + e, C)) / H) ** 2
    return float(np.sqrt(v2.mean())), float(np.sqrt(v2.max()))


def fd_cone(C, ndir=600, eps=1e-6):
    i = np.arange(ndir) + 0.5
    ph = np.arccos(1 - 2 * i / ndir); th = np.pi * (1 + 5 ** 0.5) * i
    D = np.stack([np.cos(th) * np.sin(ph), np.sin(th) * np.sin(ph), np.cos(ph)], 1)
    p0 = sorted_phases(np.zeros((1, 3)), C)
    p1 = sorted_phases(eps * D, C)
    d = matched_diff(np.repeat(p0, ndir, 0), p1) / eps
    return float(np.abs(d).max())


def job(t):
    kind, key = t
    if kind == 'coin':
        ci, idx = key
        e = CERT[idx]; C = my_coin(e)
        Crepo = __import__('p1_search').coin_sig(e['h'], np.array(e['y']), e['sig'])
        r = {'ci': ci, 'idx': idx, 'rec_vrms8': e['v_rms_s'], 'rec_cone': e['cone_s']}
        for j, sh in enumerate(SHIFTS):
            r[f'fd16_sh{j}'] = fd_vrms(C, 16, sh)[0]
            r[f'repo16_sh{j}'] = P.sector_speeds(Crepo, 's', n=16, shift=sh)[0]
        r['fd8_sh0'] = fd_vrms(C, 8, SHIFTS[0])[0]
        r['fd_cone'] = fd_cone(C)
        r['repo_cone'] = P.cone_slope(Crepo, 's')
        return r
    seed = key
    C = P.coin(P.x_from_seed(seed))
    r = {'seed': seed}
    for j, sh in enumerate(SHIFTS):
        r[f'repo16_sh{j}'] = P.sector_speeds(C, 's', n=16, shift=sh)[0]
    r['repo8_sh0'] = P.sector_speeds(C, 's', n=8)[0]
    return r


if __name__ == '__main__':
    t0 = time.time()
    coins = R.coin_list()[:5]
    jobs = [('coin', (ci, c['idx'])) for ci, c in enumerate(coins)] + [('cal', s) for s in range(4000, 4010)]
    with mp.get_context('spawn').Pool(14) as pool:
        res = pool.map(job, jobs)
    cr = [r for r in res if 'ci' in r]; cal = [r for r in res if 'seed' in r]
    med = {k: float(np.median([r[k] for r in cal])) for k in cal[0] if k != 'seed'}
    print('calibration median v_rms_s (repo estimator):', {k: round(v, 4) for k, v in med.items()}, flush=True)
    for r in cr:
        print({k: (round(v, 4) if isinstance(v, float) else v) for k, v in r.items()}, flush=True)
    json.dump({'coins': cr, 'cal_rows': cal, 'cal_median': med}, open('t4_result.json', 'w'), indent=1)
    print(f'{time.time()-t0:.0f}s')
