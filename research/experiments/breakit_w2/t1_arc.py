"""Test 1: independent arc of spec(U_s(k)^2), exact (sorted phases, no bins)."""
from common import *
import multiprocessing as mp, time, sys

COINS = {0: 46, 4: 49}
CHUNK = 4096


def phases_chunk(t):
    idx, n, a, b, shift = t
    C = my_coin(CERT[idx])
    k = grid_chunk(n, a, b, shift)
    Us = sector(myU(k, C), 's')
    U2 = Us @ Us
    lam = np.linalg.eigvals(U2)
    th = np.mod(np.angle(lam), TWO_PI)        # phase of eigenvalue (sign convention irrelevant for arc width)
    return idx, n, a, th


def exact_gap(th):
    s = np.sort(th.ravel())
    d = np.diff(np.concatenate([s, [s[0] + TWO_PI]]))
    i = int(d.argmax())
    return float(d[i]), float(s[i]), float(s[(i + 1) % len(s)])   # gap, lower end of gap, upper end


def minmax_chunk(t):
    idx, n, a, b, shift, c = t
    C = my_coin(CERT[idx])
    k = grid_chunk(n, a, b, shift)
    Us = sector(myU(k, C), 's')
    lam = np.linalg.eigvals(Us @ Us)
    d = np.angle(lam * np.exp(-1j * c))          # relative to arc centre, in (-pi, pi]
    return idx, n, float(d.max()), float(d.min()), float(np.abs(d).max())


if __name__ == '__main__':
    t0 = time.time()
    res = {}
    with mp.get_context('spawn').Pool(14) as pool:
        for idx in COINS.values():
            n = 96
            jobs = [(idx, n, a, min(a + CHUNK, n ** 3), (0, 0, 0)) for a in range(0, n ** 3, CHUNK)]
            parts = sorted(pool.map(phases_chunk, jobs), key=lambda r: r[2])
            th = np.concatenate([p[3] for p in parts])
            gap, lo, hi = exact_gap(th)
            W_raw = TWO_PI - gap
            centre = np.angle(np.exp(1j * (hi + W_raw / 2)))   # arc runs from hi (end of gap) to lo + 2pi
            res[idx] = {'n': 96, 'W_raw_exact': W_raw, 'W_cert_mine': W_raw + 4 * np.pi / 96,
                        'W_cert_recorded': CERT[idx]['W_cert']['s'], 'win_mine': np.pi - (W_raw + 4 * np.pi / 96),
                        'win_recorded': CERT[idx]['win_cert'], 'centre': centre}
            print(idx, res[idx], f'{time.time()-t0:.0f}s', flush=True)
        # coin 0 at n = 192 (min/max about the n = 96 centre), both registered grids
        idx = 46
        for sh in ((0, 0, 0), (0.5, 0.5, 0.5)):
            n = 192
            c = res[idx]['centre']
            jobs = [(idx, n, a, min(a + CHUNK, n ** 3), sh, c) for a in range(0, n ** 3, CHUNK)]
            out = pool.map(minmax_chunk, jobs)
            mx = max(o[2] for o in out); mn = min(o[3] for o in out); am = max(o[4] for o in out)
            W_raw = mx - mn
            res[f'46_n192_{sh}'] = {'W_raw_exact': W_raw, 'W_cert_mine': W_raw + 4 * np.pi / 192,
                                    'win_mine': np.pi - W_raw - 4 * np.pi / 192, 'max_abs_rel': am, 'hi': mx, 'lo': mn}
            print(sh, res[f'46_n192_{sh}'], f'{time.time()-t0:.0f}s', flush=True)
    json.dump(res, open('t1_result.json', 'w'), indent=1, default=float)
