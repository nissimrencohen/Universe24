"""N5 (PREREG_D6_step8): SLSQP on Phi = 1/2||R||^2 (U1 first order + both sectors' second order, SOLVE_DIRS)
s.t. all pairwise gaps >= 0.25 and c >= 0.051, from R2's guarded stall points. Needs scipy (scratch env), run with
PYTHONPATH=<repo>:<repo>/research:. Usage: python e28_slsqp.py <name> -> runs/E23_spinor_gn/n5_<name>.json"""
import json, sys, time
import numpy as np
from scipy.optimize import minimize
import e17_universal_cone as E17
import e19_second_order as E19
import e23_spinor_gn as E23

OUT = E23.OUT


def fd(f, p, h=1e-6):
    cols = []
    for a in range(len(p)):
        e = np.zeros_like(p); e[a] = h; cols.append((f(p + e) - f(p - e)) / (2 * h))
    return np.array(cols).T


def main(name, maxit=300):
    d = json.loads((OUT / f'joint_{name}_guarded.json').read_text()); p = np.array(d['p'])
    p0 = E23.joint_start(name); ref1 = E17.roles(p0, 'U1'); ref2 = E19.roles_full(p0)
    R = lambda q: np.concatenate([E17.smooth_residuals(q, ref1)[E17.NGAP:], E19.so_residuals(q, ref2, dirs=E19.SOLVE_DIRS)])
    PAIRS = [(a, b) for a in range(18) for b in range(a + 1, 18)]
    def gvec(q):
        om = E23.omegas_aligned(q, ref2)
        return np.array([abs(np.angle(np.exp(1j * (om[a] - om[b])))) for a, b in PAIRS]) - 0.25
    cache = {}
    def RJ(q):
        k = q.tobytes()
        if k not in cache:
            cache.clear(); r = R(q); cache[k] = (r, fd(R, q))
        return cache[k]
    fun = lambda q: 0.5 * float(R(q) @ R(q))
    jac = lambda q: RJ(q)[1].T @ RJ(q)[0]
    cons = [{'type': 'ineq', 'fun': gvec, 'jac': lambda q: fd(gvec, q)},
            {'type': 'ineq', 'fun': lambda q: np.array([0.05 + q[48] ** 2 - 0.051]), 'jac': lambda q: np.eye(49)[48:49] * 2 * q[48]}]
    t = time.time(); hist = []
    cb = lambda q: hist.append(fun(q))
    r = minimize(fun, p, jac=jac, constraints=cons, method='SLSQP', callback=cb,
                 options={'maxiter': maxit, 'ftol': 1e-20})
    q = r.x; rq = R(q); res2, mask = E19.so_residuals(q, ref2, with_mask=True)
    out = {'name': name, 'status': int(r.status), 'message': r.message, 'nit': int(r.nit), 'Phi0': fun(p), 'Phi': fun(q),
           'max_R_solve': float(np.abs(rq).max()), 'u1_residual': float(np.abs(E17.smooth_residuals(q, ref1)).max()),
           'spinor26': float(np.abs(res2[mask]).max()), 'tensor26': float(np.abs(res2[~mask]).max()),
           'min_gap': float(gvec(q).min() + 0.25), 'n_active': int((gvec(q) < 1e-4).sum()), 'c': float(0.05 + q[48] ** 2),
           'hist': hist[::10] + hist[-1:], 'p': q.tolist(), 'secs': time.time() - t}
    (OUT / f'n5_{name}.json').write_text(json.dumps(out, indent=1) + '\n')
    print(time.strftime('%H:%M:%S'), name, {k: v for k, v in out.items() if k not in ('p', 'hist')}, flush=True)


if __name__ == '__main__':
    main(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 300)
