"""N5 endpoint evaluation (repo venv): bar checks with refs roles_full(p_end), KKT measures (adjacent gaps + c floor),
20 random feasible probes. Usage: python e28b_endpoint.py -> runs/E23_spinor_gn/n5_endpoints.json"""
import glob, json
import numpy as np
import e17_universal_cone as E17
import e19_second_order as E19
import e23_spinor_gn as E23
from e27_kkt import nnls
from e28_common import adj_gaps, fd

OUT = E23.OUT


def evaluate(f):
    d = json.loads(open(f).read()); p = np.array(d['p'])
    ref1 = E17.roles(p, 'U1'); ref2 = E19.roles_full(p)
    R = lambda q: np.concatenate([E17.smooth_residuals(q, ref1)[E17.NGAP:], E19.so_residuals(q, ref2, dirs=E19.SOLVE_DIRS)])
    r = R(p); r26, mask = E19.so_residuals(p, ref2, with_mask=True)
    u1 = float(np.abs(E17.residuals(p, 'U1')).max()) if hasattr(E17, 'residuals') else None
    c = 0.05 + p[48] ** 2; g = adj_gaps(p)
    J = fd(R, p); grad = J.T @ r
    act = np.where(g < 0.25 + 1e-4)[0]
    G = fd(adj_gaps, p)[act]
    rows = [G] + ([(np.eye(49)[48] * 2 * p[48])[None, :]] if c < 0.051 + 1e-6 else [])
    A = np.vstack(rows).T if len(np.vstack(rows)) else np.zeros((49, 0))
    mu = nnls(A, grad) if A.shape[1] else np.zeros(0)
    rr = grad - A @ mu if A.shape[1] else grad
    s = float(np.linalg.norm(rr) / max(np.linalg.norm(grad), 1e-300))
    s_abs = float(np.linalg.norm(rr) / max(np.linalg.norm(J) * np.linalg.norm(r), 1e-300))
    floor_active = bool(c < 0.051 + 1e-6 and len(mu) and mu[-1] > 0)
    rng = np.random.default_rng(0); phi = 0.5 * r @ r; probes = []
    while len(probes) < 20:
        v = rng.normal(size=49)
        if len(act):                                   # project onto the linearised feasible cone {G d >= 0}
            lam = nnls(G.T, -v); v = v + G.T @ lam
        if np.linalg.norm(v) < 1e-12:
            continue
        v /= np.linalg.norm(v)
        q = p + 1e-4 * v; rq = R(q); gq = adj_gaps(q)
        if rq is None or gq is None:
            continue
        probes.append({'dPhi': float(0.5 * rq @ rq - phi), 'feasible': bool(gq.min() >= 0.25 - 1e-9)})
    fe = [x['dPhi'] for x in probes if x['feasible']]
    return {'file': f.split('/')[-1], 'status': d['status'], 'iters': d['iters'], 'Phi': float(phi), 'max_R_solve': float(np.abs(r).max()),
            'spinor26': float(np.abs(r26[mask]).max()), 'tensor26': float(np.abs(r26[~mask]).max()), 'u1_residual': u1,
            'min_gap': float(g.min()), 'n_active': int(len(act)), 'c': float(c), 'floor_limited': floor_active,
            's': s, 's_abs': s_abs, 'n_feasible_probes': len(fe), 'min_probe_dPhi': min(fe) if fe else None,
            'spinor26_over_c2': float(np.abs(r26[mask]).max() / c ** 2)}


def main(prefix='n5'):
    res = [evaluate(f) for f in sorted(glob.glob(str(OUT / f'{prefix}_*_st*.json')))]
    (OUT / f'{prefix}_endpoints.json').write_text(json.dumps(res, indent=1) + '\n')
    for x in res:
        print(x['file'], x['status'], 'Phi %.2e maxR %.1e sp26 %.1e t26 %.1e gap %.4f c %.4f floor %s s %.3f sabs %.1e probes<0: %s' % (
            x['Phi'], x['max_R_solve'], x['spinor26'], x['tensor26'], x['min_gap'], x['c'], x['floor_limited'], x['s'], x['s_abs'],
            x['min_probe_dPhi'] is not None and x['min_probe_dPhi'] < 0))


if __name__ == '__main__':
    import sys
    main(sys.argv[1] if len(sys.argv) > 1 else 'n5')
