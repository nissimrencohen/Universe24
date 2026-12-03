"""E16 analysis: pre-registered 4B criteria (qca/PREREG_D6_step4.md). Reads runs/E16_info_geometry/*.json,
writes runs/E16_info_geometry/analysis.json and prints a table."""
from _common import RUNS
import json, itertools
import numpy as np

D = RUNS / 'E16_info_geometry'
P_MIN, RHO_MAX, P_VAL = 0.8, -0.5, 0.01


def graph_dist(L):
    coords = [np.array(np.unravel_index(n, (L,) * 3)) for n in range(L ** 3)]
    N = len(coords)
    d = np.zeros((N, N), int)
    for i, j in itertools.combinations(range(N), 2):
        d[i, j] = d[j, i] = int(sum(min((a - b) % L, (b - a) % L) for a, b in zip(coords[i], coords[j])))
    return d


def ranks(x):
    order = np.argsort(x, kind='mergesort')
    r = np.empty(len(x))
    xs = x[order]
    i = 0
    while i < len(x):
        j = i
        while j + 1 < len(x) and xs[j + 1] == xs[i]:
            j += 1
        r[order[i:j + 1]] = (i + j) / 2 + 1
        i = j + 1
    return r


def spearman(a, b):
    ra, rb = ranks(np.asarray(a, float)), ranks(np.asarray(b, float))
    ra -= ra.mean(); rb -= rb.mean()
    den = np.sqrt((ra ** 2).sum() * (rb ** 2).sum())
    return float((ra * rb).sum() / den) if den > 0 else 0.0


def precision(I, d, tie_tol=1e-15):
    iu = np.triu_indices(len(I), 1)
    v, edge = I[iu], d[iu] == 1
    m = int(edge.sum())
    order = np.argsort(-v, kind='mergesort')
    cut = v[order[m - 1]]
    above = v > cut + tie_tol
    tied = np.abs(v - cut) <= tie_tol
    slots = m - int(above.sum())
    hits = edge[above].sum() + (slots / tied.sum()) * edge[tied].sum()
    return float(hits / m), int(tied.sum())


def mds_check(I, d):
    Ip = np.maximum(I, 1e-15)
    Dm = -np.log2(Ip / Ip.max())
    np.fill_diagonal(Dm, 0)
    n = len(Dm)
    J = np.eye(n) - 1 / n
    Bm = -0.5 * J @ (Dm ** 2) @ J
    w, V = np.linalg.eigh(Bm)
    idx = np.argsort(w)[::-1][:3]
    X = V[:, idx] * np.sqrt(np.maximum(w[idx], 0))
    emb = np.linalg.norm(X[:, None] - X[None], axis=-1)
    iu = np.triu_indices(n, 1)
    return spearman(emb[iu], d[iu])


def score(I, d, perm_rng=None, nperm=10000):
    I = np.asarray(I)
    iu = np.triu_indices(len(I), 1)
    P, ties = precision(I, d)
    rho = spearman(I[iu], d[iu])
    out = {'P': P, 'ties_at_cut': ties, 'rho': rho,
           'shell_mean': {int(k): float(I[iu][d[iu] == k].mean()) for k in np.unique(d[iu])},
           'Imax': float(I[iu].max()), 'mds_rank_corr': mds_check(I, d)}
    if perm_rng is not None:
        cnt = 0
        for _ in range(nperm):
            p = perm_rng.permutation(len(I))
            dp = d[np.ix_(p, p)]
            if spearman(I[iu], dp[iu]) <= rho:
                cnt += 1
        out['p_perm'] = (cnt + 1) / (nperm + 1)
    out['readout'] = bool(P >= P_MIN and rho <= RHO_MAX and out.get('p_perm', 1) < P_VAL)
    return out


def main():
    res = {}
    d3 = graph_dist(3)
    e08 = json.loads((RUNS / 'E08_qca_measure' / 'E.json').read_text())
    for cid, key in (('E_law', 'law'), ('E_shadow', 'shadow')):
        f = D / f'{cid}.json'
        if not f.exists():
            continue
        x = json.loads(f.read_text())
        rep = max(abs(a - b) for t in range(9) for a, b in zip(x['per_t'][str(t)]['S1'], e08[key]['S1'][t]))
        rows = {}
        for t in range(9):
            I = np.array(x['per_t'][str(t)]['I'])
            rows[t] = score(I, d3, np.random.default_rng(4242)) if t else score(I, d3)
        res[cid] = {'reproduction_S1_maxdiff': rep, 'reproduced': rep <= 1e-9, 'per_t': rows,
                    'window': [t for t in range(1, 9) if rows[t]['readout']]}
    if (D / 'E_haar.json').exists():
        x = json.loads((D / 'E_haar.json').read_text())
        res['E_haar'] = {s: score(np.array(v['I']), d3, np.random.default_rng(4242)) for s, v in x['per_seed'].items()}
    if 'E_law' in res and res['E_law']['reproduced']:
        w = res['E_law']['window']
        res['H4B_geom'] = bool(w)
        res['H4B_late'] = bool(res['E_law']['per_t'][8]['readout'])
    # exploratory
    if (D / 'L2.json').exists():
        x = json.loads((D / 'L2.json').read_text())
        d2 = graph_dist(2)
        res['L2_exploratory'] = {k: {t: {kk: v for kk, v in score(np.array(r['I']), d2, np.random.default_rng(4242), 2000).items()
                                         if kk in ('P', 'rho', 'p_perm', 'readout', 'Imax')}
                                     for t, r in x[k]['per_t'].items()}
                                 for k in x if k[0] in 'ABCD' and '_' in k}
    if (D / 'A3.json').exists():
        x = json.loads((D / 'A3.json').read_text())
        res['A3_exploratory'] = {t: score(np.array(r['I']), d3, np.random.default_rng(4242)) for t, r in x['per_t'].items()}
    (D / 'analysis.json').write_text(json.dumps(res, indent=1) + '\n')
    for cid in ('E_law', 'E_shadow'):
        if cid in res:
            print(cid, 'reproduced', res[cid]['reproduced'], res[cid]['reproduction_S1_maxdiff'], 'window', res[cid]['window'])
            for t, r in res[cid]['per_t'].items():
                print(f"  t={t} P={r['P']:.3f} rho={r['rho']:.3f} p={r.get('p_perm', float('nan')):.4f} "
                      f"Imax={r['Imax']:.2e} shells={ {k: f'{v:.2e}' for k, v in r['shell_mean'].items()} } mds={r['mds_rank_corr']:.2f} ok={r['readout']}")
    if 'E_haar' in res:
        for s, r in res['E_haar'].items():
            print('haar', s, f"P={r['P']:.3f} rho={r['rho']:.3f} p={r['p_perm']:.3f} Imax={r['Imax']:.2e} ok={r['readout']}")
    for k in ('H4B_geom', 'H4B_late'):
        if k in res:
            print(k, res[k])
    if 'A3_exploratory' in res:
        for t, r in res['A3_exploratory'].items():
            print('A3', t, f"P={r['P']:.3f} rho={r['rho']:.3f} p={r['p_perm']:.4f} Imax={r['Imax']:.2e} ok={r['readout']}")


if __name__ == '__main__':
    main()
