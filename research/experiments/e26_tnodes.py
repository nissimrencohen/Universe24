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


def S_by_type(C):
    """full S (=||B_c^+ N'_z B_c'||^2) entries, sorted within each irrep-pair type: invariant under cluster relabelling."""
    cl = clusters(C); lab = [list(k['irreps'])[0] for k in cl]; NZ = A.NZ; out = {}
    for i in range(len(cl)):
        for j in range(i + 1, len(cl)):
            key = '|'.join(sorted((lab[i], lab[j])))
            out.setdefault(key, []).append(float(np.linalg.norm(cl[i]['B'].conj().T @ (NZ[:, None] * cl[j]['B'])) ** 2))
    return {k: sorted(v) for k, v in out.items()}


def gap_rows(p):
    """active-gap equality residuals: adjacent sorted-omega differences that are within 1e-6 of 0.25 at p."""
    w0 = np.sort(np.mod([k['omega'] for k in clusters(E17.coin(p[:48]))], 2 * np.pi))
    g0 = np.diff(np.concatenate([w0, [w0[0] + 2 * np.pi]])); act = np.where(g0 < 0.25 + 1e-6)[0]
    def f(q):
        w = np.sort(np.mod([k['omega'] for k in clusters(E17.coin(q[:48]))], 2 * np.pi))
        return np.diff(np.concatenate([w, [w[0] + 2 * np.pi]]))[act]
    return f, act


def dims(p):
    ref1 = E17.roles(p, 'U1'); ref2 = E19.roles_full(p); out = {}
    for h in (1e-5, 1e-6):
        r1, T = E19.first_tangent(p, ref1, h)
        _, mask = E19.so_residuals(p, ref2, with_mask=True)
        J2 = E19.jac_c(lambda q: E19.so_residuals(q, ref2), p, h)[~mask] @ T
        fg, act = gap_rows(p); Jg = E19.jac_c(fg, p, h) @ T
        o = {'n_params': len(p), 'first_codim': r1, 'U1_tangent_dim': T.shape[1], 'n_active_gaps': int(len(act))}
        for name, J in (('tensor_only', J2), ('tensor_plus_active_gaps', np.vstack([J2, Jg]))):
            sv = np.linalg.svd(J, compute_uv=False)
            rk = {str(th): int(np.sum(sv > th * sv[0])) for th in (1e-5, 1e-6, 1e-7)}
            o[name] = {'rank': rk, 'kernel_dim': {k: T.shape[1] - v for k, v in rk.items()}, 'sv': sv.tolist()}
        out[str(h)] = o
    return out


def one(i):
    d = json.loads((E19.OUT / f'lm_tensor_{i}.json').read_text()); p = np.array(d['p'])
    r = {'c': d['c'], 'u1_residual': d['u1_residual'], 'second_max_tensor': d['second_max_tensor'], **invariants(p),
         'S_by_type': S_by_type(E17.coin(p[:48]))}
    t = time.time(); r['dims'] = dims(p); r['secs'] = time.time() - t
    (OUT / f'node_{i}.json').write_text(json.dumps(r, indent=1) + '\n')
    print(time.strftime('%H:%M:%S'), i, 'c %.5f mingap %.6f' % (d['c'], r['mingap']),
          {h: (v['U1_tangent_dim'], v['n_active_gaps'], v['tensor_only']['kernel_dim']['1e-06'], v['tensor_plus_active_gaps']['kernel_dim']['1e-06']) for h, v in r['dims'].items()}, flush=True)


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
    OUT.mkdir(parents=True, exist_ok=True)
    one(int(sys.argv[1]))
