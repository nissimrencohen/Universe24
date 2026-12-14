"""Test 3: actual two-particle spectrum w_a(k) + w_b(K-k), U_s phases (not squared), on random K."""
from common import *
import multiprocessing as mp, time

W192 = {46: 2.0343141882010074, 49: 2.048887005685921}
CENTRE = {46: -2.6452906613229525, 49: -2.651796327504427}


def job(t):
    idx, seed = t
    rng = np.random.default_rng(seed)
    C = my_coin(CERT[idx])
    K = rng.uniform(0, TWO_PI, 3)
    k1 = rng.uniform(0, TWO_PI, (4000, 3))
    # add a coarse regular grid too
    i = np.arange(16) * TWO_PI / 16
    k1 = np.concatenate([k1, np.stack(np.meshgrid(i, i, i, indexing='ij'), -1).reshape(-1, 3) + rng.uniform(0, TWO_PI / 16, 3)])
    out = []
    for a in range(0, len(k1), 4096):
        kk = k1[a:a + 4096]
        m1 = np.linalg.eigvals(sector(myU(kk, C), 's'))
        m2 = np.linalg.eigvals(sector(myU(K - kk, C), 's'))
        psi = np.angle(m1[:, :, None] * m2[:, None, :]).ravel()
        out.append(psi)
    allpsi = np.concatenate(out)
    x = np.mod(allpsi - CENTRE[idx] + np.pi / 2, np.pi) - np.pi / 2
    maxx = float(np.abs(x).max())
    psi = np.sort(np.mod(allpsi, TWO_PI))
    d = np.diff(np.concatenate([psi, [psi[0] + TWO_PI]]))
    o = np.argsort(-d)
    g1, g2 = d[o[0]], d[o[1]]
    # where are the two windows? centres
    c1 = psi[o[0]] + g1 / 2; c2 = psi[o[1]] + g2 / 2
    # check: windows predicted K-independent: centre of the gaps mod pi
    # also: points of single-particle phase squared arc
    th = np.angle(m1 ** 2).ravel()
    return {'K': K.tolist(), 'gap1': float(g1), 'gap2': float(g2), 'c1': float(np.mod(c1, np.pi)), 'c2': float(np.mod(c2, np.pi)),
            'bound': float(np.pi - W192[idx]), 'max_abs_x': maxx, 'half_Wcert': W192[idx] / 2}


if __name__ == '__main__':
    t0 = time.time()
    jobs = [(idx, 3000 + s) for idx in (46, 49) for s in range(28)]
    with mp.get_context('spawn').Pool(14) as pool:
        res = pool.map(job, jobs)
    summ = {}
    for j, (idx, s) in enumerate(jobs):
        summ.setdefault(idx, []).append(res[j])
    out = {}
    for idx, rs in summ.items():
        g2 = [r['gap2'] for r in rs]; g1 = [r['gap1'] for r in rs]
        out[idx] = {'n_K': len(rs), 'min_second_gap': min(g2), 'max_second_gap': max(g2), 'min_largest_gap': min(g1),
                    'certified_bound': rs[0]['bound'], 'violations': sum(g < rs[0]['bound'] for g in g2), 'max_abs_x': max(r['max_abs_x'] for r in rs), 'half_Wcert': rs[0]['half_Wcert'],
                    'window_centre_mod_pi_range': [min(min(r['c1'], r['c2']) for r in rs), max(max(r['c1'], r['c2']) for r in rs)]}
        print(idx, out[idx], flush=True)
    json.dump({'summary': out, 'rows': summ}, open('t3_result.json', 'w'), indent=1, default=float)
    print(f'{time.time()-t0:.0f}s')
