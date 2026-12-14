"""Test 2: search for k with a U_s(k)^2 phase outside the certified arc (local optimisation, many starts)."""
from common import *
import multiprocessing as mp, time
from scipy.optimize import minimize

CENTRE = {46: -2.6452906613229525, 49: -2.651796327504427}
W192 = {46: 2.0343141882010074, 49: 2.048887005685921}       # recorded n = 192 W_cert


def rel(k, C, c):
    Us = sector(myU(np.atleast_2d(k), C), 's')
    lam = np.linalg.eigvals(Us @ Us)
    return np.angle(lam * np.exp(-1j * c))           # (m, 24)


def job(t):
    idx, seed, nstart = t
    rng = np.random.default_rng(seed)
    C = my_coin(CERT[idx]); c = CENTRE[idx]
    # screen 4096 random k, take the best starts for each edge
    k0 = rng.uniform(0, TWO_PI, (4096, 3))
    d = rel(k0, C, c)
    out = {}
    for sgn, name in ((1, 'hi'), (-1, 'lo')):
        f0 = (sgn * d).max(1)
        starts = k0[np.argsort(-f0)[:nstart]]
        best = -np.inf; bestk = None
        for s in starts:
            fun = lambda k: -float((sgn * rel(k, C, c)).max())
            r = minimize(fun, s, method='Nelder-Mead', options={'xatol': 1e-10, 'fatol': 1e-13, 'maxiter': 4000})
            r2 = minimize(fun, r.x, method='Powell', options={'xtol': 1e-10, 'ftol': 1e-13})
            v = -min(r.fun, r2.fun)
            if v > best:
                best, bestk = v, (r.x if r.fun <= r2.fun else r2.x)
        out[name] = (best * sgn, np.mod(bestk, TWO_PI).tolist())
    return idx, out


if __name__ == '__main__':
    t0 = time.time()
    jobs = [(idx, 1000 + s, 12) for idx in (46, 49) for s in range(14)]
    with mp.get_context('spawn').Pool(14) as pool:
        res = pool.map(job, jobs)
    summary = {}
    for idx in (46, 49):
        his = [o['hi'] for i, o in res if i == idx]; los = [o['lo'] for i, o in res if i == idx]
        hi = max(his, key=lambda x: x[0]); lo = min(los, key=lambda x: x[0])
        summary[idx] = {'sup_rel': hi[0], 'k_sup': hi[1], 'inf_rel': lo[0], 'k_inf': lo[1], 'true_arc_found': hi[0] - lo[0],
                        'W192_cert': W192[idx], 'margin_vs_cert': W192[idx] - (hi[0] - lo[0]),
                        'n_starts': 14 * 12 * 2}
        print(idx, summary[idx], flush=True)
    json.dump(summary, open('t2_result.json', 'w'), indent=1)
    print(f'{time.time()-t0:.0f}s')
