"""N4-KKT (PREREG_D6_step8 amendment): are R2's guarded stall points KKT points of
Phi = 1/2||[U1 first order; second order both sectors (SOLVE_DIRS)]||^2 s.t. active gaps >= 0.25?
NNLS mu* = argmin_{mu>=0} ||grad Phi - G mu|| (Lawson-Hanson, numpy; cross-checked with scipy offline),
s = ||grad Phi - G mu*|| / ||grad Phi||; d = -(grad Phi - G mu*) line search.
Usage: python e27_kkt.py <name>  (e.g. base1, cf0.1, tensor0) -> runs/E23_spinor_gn/kkt_<name>.json"""
import json, sys, time
import numpy as np
import e17_universal_cone as E17
import e19_second_order as E19
import e23_spinor_gn as E23

OUT = E23.OUT


def nnls(A, b, maxit=500):
    m, n = A.shape; x = np.zeros(n); P = np.zeros(n, bool)
    w = A.T @ (b - A @ x)
    for _ in range(maxit):
        if P.all() or w[~P].max() <= 1e-12 * max(1, np.abs(w).max()):
            break
        j = np.argmax(np.where(P, -np.inf, w)); P[j] = True
        while True:
            z = np.zeros(n); z[P] = np.linalg.lstsq(A[:, P], b, rcond=None)[0]
            if (z[P] > 0).all():
                x = z; break
            Q = P & (z <= 0); al = np.min(x[Q] / (x[Q] - z[Q])); x = x + al * (z - x)
            P = P & (x > 1e-15); x[~P] = 0
        w = A.T @ (b - A @ x)
    return x


def main(name, h=1e-6):
    d = json.loads((OUT / f'joint_{name}_guarded.json').read_text()); p = np.array(d['p'])
    p0 = E23.joint_start(name); ref1 = E17.roles(p0, 'U1'); ref2 = E19.roles_full(p0)
    R = lambda q: np.concatenate([E17.smooth_residuals(q, ref1)[E17.NGAP:], E19.so_residuals(q, ref2, dirs=E19.SOLVE_DIRS)])
    Phi = lambda q: 0.5 * float(R(q) @ R(q))
    g0 = E23.gaps(E23.omegas_aligned(p, ref2))
    res = {'name': name, 'Phi': Phi(p), 'min_gap': min(g0.values())}
    r0 = R(p); J = E19.jac_c(R, p, h); grad = J.T @ r0
    for tol in (1e-4, 1e-3):
        act = sorted(ab for ab, v in g0.items() if v < 0.25 + tol)
        G = E19.jac_c(lambda q: np.array([E23.gaps(E23.omegas_aligned(q, ref2))[ab] for ab in act]), p, h).T
        mu = nnls(G, grad); rr = grad - G @ mu
        mu_ls = np.linalg.lstsq(G, grad, rcond=None)[0]
        s = float(np.linalg.norm(rr) / np.linalg.norm(grad))
        o = {'n_active': len(act), 's': s, 'mu': mu.tolist(), 's_unsigned_ls': float(np.linalg.norm(grad - G @ mu_ls) / np.linalg.norm(grad)),
             'n_mu_pos': int((mu > 0).sum())}
        if tol == 1e-4:
            dvec = -rr / np.linalg.norm(rr); ls = []
            for a in (1e-4, 3e-4, 1e-3, 3e-3, 1e-2):
                q = p + a * dvec; om = E23.omegas_aligned(q, ref2)
                ls.append({'alpha': a, 'dPhi': Phi(q) - res['Phi'], 'min_gap': float(min(E23.gaps(om).values())) if om is not None else None})
            o['line_search'] = ls; o['dir_deriv'] = float(grad @ dvec)
            np.savez(OUT / f'kkt_{name}.npz', G=G, grad=grad)
        res[f'tol_{tol:g}'] = o
    (OUT / f'kkt_{name}.json').write_text(json.dumps(res, indent=1) + '\n')
    o = res['tol_0.0001']
    feas = [x for x in o['line_search'] if x['min_gap'] is not None and x['min_gap'] >= 0.25 and x['dPhi'] < 0]
    print(time.strftime('%H:%M:%S'), name, 'Phi %.3e act %d s %.3e (1e-3: %.3e) s_ls %.3e mu>0 %d' % (res['Phi'], o['n_active'], o['s'], res['tol_0.001']['s'], o['s_unsigned_ls'], o['n_mu_pos']),
          'feasible descent steps', [(x['alpha'], '%.1e' % x['dPhi'], round(x['min_gap'], 6)) for x in feas], flush=True)


if __name__ == '__main__':
    main(sys.argv[1])
