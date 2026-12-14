"""N5b (interior margin eps=1e-4 + one second-order correction; otherwise identical to) N5 primary (PREREG_D6_step8, amended): Gauss-Newton SQP with trust region for second-order nulling on U1 with all
gaps >= 0.25 (18 adjacent circular gaps) and c >= 0.051. QP subproblem by scipy SLSQP (scratch env).
Run: PYTHONPATH=<repo>:<repo>/research:. python e28_gnsqp.py <name> <stall|start> -> runs/E23_spinor_gn/n5_<name>_<mode>.json"""
import json, sys, time
import numpy as np
from scipy.optimize import minimize
import e17_universal_cone as E17
import e19_second_order as E19
import e23_spinor_gn as E23
from qca.dispersion import clusters

OUT = E23.OUT


def log(*a):
    print(time.strftime('%H:%M:%S'), *a, flush=True)


class Prob:
    def __init__(self, p0):
        self.set_refs(p0)

    def set_refs(self, p):
        self.ref1 = E17.roles(p, 'U1'); self.ref2 = E19.roles_full(p)
        self.kinds = (sorted(k for _, k in self.ref1), sorted(k for _, _, k in self.ref2))

    def R(self, p):
        r1 = E17.smooth_residuals(p, self.ref1); r2 = E19.so_residuals(p, self.ref2, dirs=E19.SOLVE_DIRS)
        return None if r1 is None or r2 is None else np.concatenate([r1[E17.NGAP:], r2])

    @staticmethod
    def adj_gaps(p):
        cl = clusters(E17.coin(p[:48]))
        if len(cl) != 18:
            return None
        w = np.sort(np.mod([k['omega'] for k in cl], 2 * np.pi))
        return np.diff(np.concatenate([w, [w[0] + 2 * np.pi]]))

    def margin(self, p):
        cl = clusters(E17.coin(p[:48])); m = 1.0
        for B0, _, _ in self.ref2:
            ov = sorted((np.linalg.norm(B0.conj().T @ k['B']) for k in cl if k['dim'] == B0.shape[1]), reverse=True)
            if len(ov) > 1:
                m = min(m, (ov[0] - ov[1]) / np.sqrt(B0.shape[1]))
        return float(m)


def fd(f, p, h=1e-6):
    cols = []
    for a in range(len(p)):
        e = np.zeros_like(p); e[a] = h
        fp, fm = f(p + e), f(p - e)
        if fp is None or fm is None:
            return None
        cols.append((fp - fm) / (2 * h))
    return np.array(cols).T


EPS = 1e-4


def qp(R, J, g, G, p, delta, shift=None, eps=EPS):
    shift = np.zeros_like(g) if shift is None else shift
    A = J.T @ J; b = J.T @ R; n = len(p)
    cons = [{'type': 'ineq', 'fun': lambda d: g + G @ d - 0.25 - eps + shift, 'jac': lambda d: G},
            {'type': 'ineq', 'fun': lambda d: np.array([0.05 + p[48] ** 2 + 2 * p[48] * d[48] - 0.051]),
             'jac': lambda d: (np.eye(n)[48] * 2 * p[48])[None, :]}]
    r = minimize(lambda d: 0.5 * d @ A @ d + b @ d, np.zeros(n), jac=lambda d: A @ d + b, constraints=cons,
                 bounds=[(-delta, delta)] * n, method='SLSQP', options={'maxiter': 500, 'ftol': 1e-30})
    d = r.x
    viol = max(0.0, float(-(cons[0]['fun'](d)).min()), float(-cons[1]['fun'](d)[0]), float(np.abs(d).max() - delta))
    ok = r.status in (0, 8) and viol <= 1e-10          # status 8 with a feasible d is ftol-unattainable, not failure
    return d, 0.5 * d @ A @ d + b @ d, ok


def run(name, mode, maxit=300):
    p = np.array(json.loads((OUT / f'joint_{name}_guarded.json').read_text())['p']) if mode == 'stall' else E23.joint_start(name)
    pb = E23.joint_start(name); P = Prob(pb)
    R = P.R(p); phi = 0.5 * R @ R; out = {'name': name, 'mode': mode, 'Phi0': float(phi)}
    if mode == 'stall':
        k = json.loads((OUT / f'kkt_{name}.json').read_text())['Phi']; out['control_Phi_vs_kkt'] = float(abs(phi - k))
        log(name, 'control |Phi0 - kkt| %.2e' % out['control_Phi_vs_kkt'])
    if P.adj_gaps(p).min() < 0.25 - 1e-9:
        out['start_infeasible_min_gap'] = float(P.adj_gaps(p).min())
    delta, hist, rebases, status, socs = 0.1, [float(phi)], 0, 'maxit', 0
    causes, last, final, nfinal = {}, (None, None), False, 0
    t = time.time()
    statuses = {}
    for final, nmax in ((False, maxit), (True, 50)):
        status = 'maxit'
        if final:
            delta = max(delta, 1e-4)
        for it in range(nmax):
            mg = P.margin(p)
            if mg < 0.3:
                old = P.kinds; P2 = Prob(p)
                if P2.kinds != old:
                    status = 'matching lost'; break
                P = P2; rebases += 1; R = P.R(p); phi = 0.5 * R @ R
            J = fd(P.R, p); g = P.adj_gaps(p); G = fd(P.adj_gaps, p)
            if J is None or G is None:
                status = 'cluster count changed in FD'; break
            while True:
                eps = min(EPS, 0.1 * delta * np.abs(G).sum(1).min()) if final is False else 0.0
                d, qv, ok = qp(R, J, g, G, p, delta, eps=eps)
                if not ok and eps > 0:
                    d, qv, ok = qp(R, J, g, G, p, delta, eps=0.0)
                if not ok:
                    cause = 'qp'; delta /= 4
                else:
                    pn = p + d; Rn = P.R(pn); gn = P.adj_gaps(pn); cause = None
                    if Rn is not None and gn is not None and 0.5 * Rn @ Rn < phi and gn.min() < 0.25 - 1e-9:
                        d2, qv2, ok2 = qp(R, J, g, G, p, delta, shift=(gn - g - G @ d), eps=eps)   # SOC: g+Gd'+e >= 0.25+eps, G at p
                        socs += 1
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
                        pred = -qv; act = phi - 0.5 * Rn @ Rn; rho = act / pred if pred > 0 else 0.0
                        last = (rho, np.abs(d).max() / delta)
                        if rho > 0.75:
                            delta = min(2 * delta, 1.0)
                        elif rho < 0.25:
                            delta /= 4
                        p, R, phi = pn, Rn, 0.5 * Rn @ Rn
                        break
                    delta /= 4
                causes[cause] = causes.get(cause, 0) + 1
                if delta < 1e-10:
                    break
            hist.append(float(phi))
            if it % 10 == 0:
                log(name, mode, 'final' if final else 'main', 'it', it, 'Phi %.3e max|R| %.2e delta %.1e mingap %.6f c %.4f margin %.2f rho %s causes %s' % (phi, np.abs(R).max(), delta, P.adj_gaps(p).min(), 0.05 + p[48] ** 2, mg, last, causes))
            if delta < 1e-10:
                status = 'trust region collapsed'; break
            if np.abs(R).max() <= 1e-11:
                status = 'converged'; break
        statuses['final' if final else 'main'] = status
        if status in ('converged', 'matching lost', 'cluster count changed in FD'):
            break
    out.update({'status': statuses, 'iters': len(hist) - 1, 'rebases': rebases, 'socs': socs, 'Phi': float(phi), 'max_R': float(np.abs(R).max()),
                'min_gap': float(P.adj_gaps(p).min()), 'c': float(0.05 + p[48] ** 2), 'hist': hist[::10] + hist[-1:], 'causes': causes, 'last_rho_dratio': last,
                'p': p.tolist(), 'secs': time.time() - t})
    (OUT / f'n5b_{name}_{mode}.json').write_text(json.dumps(out, indent=1) + '\n')
    log('DONE', 'N5b', name, mode, {k: v for k, v in out.items() if k not in ('p', 'hist')})


if __name__ == '__main__':
    run(sys.argv[1], sys.argv[2])
