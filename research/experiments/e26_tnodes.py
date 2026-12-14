"""T-nodes (qca/PREREG_D6_step8.md, descriptive): invariants and local solution-set dimension of R2's 9 exact
tensor-nulling U1 points. Usage: python e26_tnodes.py [rank] -> runs/E26_tnodes/result.json"""
import json, sys, time
import numpy as np
import e17_universal_cone as E17
import e19_second_order as E19
import a1_loggas as A
from qca.dispersion import clusters
from _common import RUNS

OUT = RUNS / 'E26_tnodes'
IDS = (0, 4, 6, 8, 10, 12, 14, 16, 18)


def invariants(p):
    C = E17.coin(p[:48]); cl = clusters(C)
    w = np.sort(np.mod([k['omega'] for k in cl], 2 * np.pi)); g = np.diff(np.concatenate([w, [w[0] + 2 * np.pi]]))
    Ss, ws, _ = A.sector(C, True); St, wt, _ = A.sector(C, False)
    return {'gaps_cyclic': g.tolist(), 'gaps_sorted': np.sort(g).tolist(), 'mingap': float(g.min()),
            'S_spinor_eig': np.sort(np.linalg.eigvalsh(Ss)).tolist(), 'S_tensor_eig': np.sort(np.linalg.eigvalsh(St)).tolist(),
            'dims': sorted(k['B'].shape[1] for k in cl)}


def main(do_rank):
    OUT.mkdir(parents=True, exist_ok=True); res = {}
    for i in IDS:
        d = json.loads((E19.OUT / f'lm_tensor_{i}.json').read_text()); p = np.array(d['p'])
        r = {'c': d['c'], 'u1_residual': d['u1_residual'], 'second_max_tensor': d['second_max_tensor'], **invariants(p)}
        if do_rank:
            t = time.time(); tr = E19.tangent_rank(p); r['tangent_rank'] = tr; r['rank_secs'] = time.time() - t
        res[f'lm_tensor_{i}'] = r
        print(time.strftime('%H:%M:%S'), i, 'c %.6f mingap %.4f' % (d['c'], r['mingap']),
              {k: (v['tangent_dim'], v['tensor']['rank']) for k, v in r.get('tangent_rank', {}).items() if k in ('1e-05', '1e-06')}, flush=True)
    names = list(res); V = np.array([np.concatenate([res[n]['gaps_sorted'], res[n]['S_spinor_eig'], res[n]['S_tensor_eig'], [res[n]['c']]]) for n in names])
    D = np.linalg.norm(V[:, None] - V[None], axis=2)
    out = {'points': res, 'names': names, 'invariant_dist': D.tolist()}
    (OUT / 'result.json').write_text(json.dumps(out, indent=1) + '\n')
    print('max pairwise invariant distance %.3e, min off-diag %.3e' % (D.max(), (D + np.eye(len(D)) * 9).min()))


if __name__ == '__main__':
    main('rank' in sys.argv[1:])
