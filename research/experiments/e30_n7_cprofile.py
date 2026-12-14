"""N7 (PREREG_D6_step8, secondary/descriptive): fixed-c profile Phi*(c) of the N5b objective.
Same Prob / residuals / gaps / FD as N5b (e28c_gnsqp_b); c is frozen (d[48] = 0) and set by one projection of p[48].
Warm-started continuation from c = 0.10 up (0.15, 0.20, 0.25, 0.30) and down (0.06).
An infeasible start (after the c projection) is restored by accepting steps that raise the min gap.
Stationarity s at each endpoint: NNLS KKT with active adjacent gaps, gradient restricted to the free 48 coordinates.
Run (scratch env with scipy): python e30_n7_cprofile.py <tensor6|tensor0> -> runs/E23_spinor_gn/n7_<name>.json"""
import json, sys, time
import numpy as np
from scipy.optimize import minimize
import e28c_gnsqp_b as N5B
from e27_kkt import nnls

OUT = N5B.OUT
log = N5B.log
CS_UP, CS_DOWN = (0.10, 0.15, 0.20, 0.25, 0.30), (0.06,)


def qp_fixed(R, J, g, G, delta, shift, eps):
    A = J.T @ J; b = J.T @ R; n = J.shape[1]
    cons = [{'type': 'ineq', 'fun': lambda d: g + G @ d - 0.25 - eps + shift, 'jac': lambda d: G}]
    bnd = [(-delta, delta)] * n; bnd[48] = (0.0, 0.0)
    r = minimize(lambda d: 0.5 * d @ A @ d + b @ d, np.zeros(n), jac=lambda d: A @ d + b, constraints=cons,
                 bounds=bnd, method='SLSQP', options={'maxiter': 500, 'ftol': 1e-30})
    d = r.x; d[48] = 0.0
    viol = max(0.0, float(-(cons[0]['fun'](d)).min()), float(np.abs(d).max() - delta))
    return d, 0.5 * d @ A @ d + b @ d, r.status in (0, 8) and viol <= 1e-10


def qp_restore(g, G, delta):
    """Infeasible start: maximise the linearised min gap t within the box (LP via SLSQP on (d, t))."""
    n = G.shape[1]
    cons = [{'type': 'ineq', 'fun': lambda x: g + G @ x[:n] - x[n]}]
    bnd = [(-delta, delta)] * n + [(None, None)]; bnd[48] = (0.0, 0.0)
    r = minimize(lambda x: -x[n], np.concatenate([np.zeros(n), [g.min()]]), constraints=cons, bounds=bnd, method='SLSQP',
                 options={'maxiter': 500})
    d = r.x[:n]; d[48] = 0.0
    return d


def solve(p, P, maxit=100, nfinal=30):
    R = P.R(p); phi = 0.5 * R @ R; delta = 0.1; causes = {}; status = 'maxit'; restored = 0
    for final, nmax in ((False, maxit), (True, nfinal)):
        status = 'maxit'
        for it in range(nmax):
            if P.margin(p) < 0.3:
                P2 = N5B.Prob(p)
                if P2.kinds != P.kinds:
                    return p, P, R, phi, 'matching lost', causes, restored
                P = P2; R = P.R(p); phi = 0.5 * R @ R
            g = P.adj_gaps(p); G = N5B.fd(P.adj_gaps, p)
            if g is None or G is None:
                return p, P, R, phi, 'cluster count changed in FD', causes, restored
            if g.min() < 0.25 - 1e-9:                                   # restoration step (gap only)
                d = qp_restore(g, G, delta); gn = P.adj_gaps(p + d); Rn = P.R(p + d)
                if gn is not None and Rn is not None and gn.min() > g.min():
                    p = p + d; R, phi = Rn, 0.5 * Rn @ Rn; restored += 1; delta = min(2 * delta, 1.0)
                else:
                    delta /= 4
                if delta < 1e-10:
                    return p, P, R, phi, 'restoration failed', causes, restored
                continue
            J = N5B.fd(P.R, p)
            if J is None:
                return p, P, R, phi, 'cluster count changed in FD', causes, restored
            while True:
                eps = 0.0 if final else min(N5B.EPS, 0.1 * delta * np.abs(G).sum(1).min())
                d, qv, ok = qp_fixed(R, J, g, G, delta, np.zeros_like(g), eps)
                if not ok and eps > 0:
                    d, qv, ok = qp_fixed(R, J, g, G, delta, np.zeros_like(g), 0.0)
                cause = 'qp' if not ok else None
                if ok:
                    pn = p + d; Rn = P.R(pn); gn = P.adj_gaps(pn)
                    if Rn is not None and gn is not None and 0.5 * Rn @ Rn < phi and gn.min() < 0.25 - 1e-9:
                        d2, qv2, ok2 = qp_fixed(R, J, g, G, delta, gn - g - G @ d, eps)        # SOC, as N5b
                        if ok2:
                            pn2 = p + d2; Rn2 = P.R(pn2); gn2 = P.adj_gaps(pn2)
                            if Rn2 is not None and gn2 is not None:
                                d, qv, pn, Rn, gn = d2, qv2, pn2, Rn2, gn2
                    if Rn is None or gn is None:
                        cause = 'clusters'
                    elif not 0.5 * Rn @ Rn < phi:
                        cause = 'phi'
                    elif gn.min() < 0.25 - 1e-9:
                        cause = 'gap'
                    if cause is None:
                        rho = (phi - 0.5 * Rn @ Rn) / -qv if qv < 0 else 0.0
                        delta = min(2 * delta, 1.0) if rho > 0.75 else (delta / 4 if rho < 0.25 else delta)
                        p, R, phi = pn, Rn, 0.5 * Rn @ Rn
                        break
                causes[cause] = causes.get(cause, 0) + 1; delta /= 4
                if delta < 1e-10:
                    break
            if delta < 1e-10:
                status = 'trust region collapsed'; break
            if np.abs(R).max() <= 1e-11:
                return p, P, R, phi, 'converged', causes, restored
        if final:
            break
        delta = max(delta, 1e-4)
    return p, P, R, phi, status, causes, restored


def stationarity(p, P, R):
    J = N5B.fd(P.R, p)[:, :48]; grad = J.T @ R; g = P.adj_gaps(p)
    act = np.where(g < 0.25 + 1e-4)[0]
    if len(act):
        A = N5B.fd(P.adj_gaps, p)[act][:, :48].T; mu = nnls(A, grad); rr = grad - A @ mu
    else:
        rr = grad
    return float(np.linalg.norm(rr) / max(np.linalg.norm(grad), 1e-300)), int(len(act))


def run(name):
    p0 = np.array(json.loads((OUT / f'n5b_{name}_start.json').read_text())['p'])
    out = {'name': name, 'c_start': float(0.05 + p0[48] ** 2), 'profile': []}
    for branch in (CS_UP, CS_DOWN):
        p = p0.copy()
        for c in branch:
            t = time.time(); p = p.copy(); p[48] = np.sqrt(c - 0.05) * np.sign(p[48] or 1.0)
            P = N5B.Prob(p)
            gs = P.adj_gaps(p); g_start = None if gs is None else float(gs.min())
            p, P, R, phi, status, causes, restored = solve(p, P)
            g = P.adj_gaps(p); s, nact = stationarity(p, P, R)
            row = {'c': c, 'start_min_gap': g_start, 'status': status, 'Phi': float(phi), 'max_R': float(np.abs(R).max()),
                   'min_gap': None if g is None else float(g.min()), 'feasible': bool(g is not None and g.min() >= 0.25 - 1e-9),
                   's': s, 'n_active': nact, 'Phi_over_c2': float(phi / c ** 2), 'Phi_over_c4': float(phi / c ** 4),
                   'restoration_steps': restored, 'causes': causes, 'secs': time.time() - t, 'p': p.tolist()}
            out['profile'].append(row)
            log('N7', name, {k: v for k, v in row.items() if k not in ('p', 'causes')})
            (OUT / f'n7_{name}.json').write_text(json.dumps(out, indent=1) + '\n')
    log('N7 DONE', name)


if __name__ == '__main__':
    run(sys.argv[1])
