"""N16 (PREREG_D6_step8): Pareto front between third-order c3/c and tensor second order t2, with U1 kept exact.
Minimise ||r~||^2 + lam ||t2/c||^2 in the U1 tangent; LM step; retraction onto U1 (+gap hinge) via e19 lm_combined(sectors=()).
Run (repo venv): python e37_n16_pareto.py <lam> -> runs/E26_tnodes/n16_<lam>.json"""
import json, os, sys, time
import numpy as np
import e17_universal_cone as E17
import e19_second_order as E19
import e32_n8_family as N8
from e29_n6_tensor3 import c3_res, OUT


def log(*a):
    print(time.strftime('%H:%M:%S'), *a, flush=True)


def retract_u1(q):
    q2, r, n1, it, _ = E19.lm_combined(q.copy(), sectors=(), maxit=200)
    return q2, float(np.abs(r).max()) if len(r) else 0.0


def run(lam, maxit=30, p=None):
    t0 = time.time(); p = np.array(json.loads((OUT / 'n8_14.json').read_text())['p']) if p is None else p
    ref2 = E19.roles_full(p)

    def parts(q):
        r3 = c3_res(q) if OBJ3 == 'c3' else bvec(q); r2 = E19.so_residuals(q, ref2, with_mask=True)
        if r3 is None or r2 is None:
            return None
        r2, mask = r2; c = N8.cval(q)
        return (r3 / c if OBJ3 == 'c3' else r3), r2[~mask] / c                                  # N63: b is already a ratio

    def R(q):
        pr = parts(q)
        if pr is None:
            return None
        r3 = pr[0] if PN == 2 else np.sign(pr[0]) * np.abs(pr[0]) ** (PN / 2)   # N46: l_p surrogate, sum|r|^p as least squares
        return np.concatenate([r3, np.sqrt(lam) * pr[1]])
    q0, u0 = retract_u1(p); r = R(p); mu = 1e-3; hist = []; status = 'maxit'
    out = {'lam': lam, 'sanity_retract_move': float(np.linalg.norm(q0 - p)), 'sanity_U1': u0}
    for it in range(maxit):
        _, T = E19.first_tangent(p, E17.roles(p, 'U1'))
        cols = []
        for j in range(T.shape[1]):
            a, b = R(p + 1e-4 * T[:, j]), R(p - 1e-4 * T[:, j])
            if a is None or b is None:
                status = 'clusters in FD'; break
            cols.append((a - b) / 2e-4)
        if status != 'maxit':
            break
        J = np.array(cols).T; g = J.T @ r; A = J.T @ J; acc = False
        for _ in range(16):
            Uj, sj, Vtj = np.linalg.svd(J, full_matrices=False); kp = sj > 1e-6 * sj[0]
            z = -Vtj[kp].T @ ((sj[kp] / (sj[kp] ** 2 + mu * sj[0] ** 2)) * (Uj[:, kp].T @ r))
            q, u1 = retract_u1(p + T @ z); rn = R(q) if u1 <= 1e-10 else None
            ok = rn is not None and N8.gaps(q) is not None and N8.gaps(q).min() >= GFL - 1e-10 and N8.cval(q) >= CFL
            if ok:
                sl = N8.slopes(q); ok = len(sl) == 6 and min(sl[-4:]) >= N8.cval(q) / 2 and sl[-5] < 0.03
            if ok and rn @ rn < r @ r:
                p, r, acc = q, rn, True; mu = max(mu / 3, 1e-9); break
            mu *= 4
        pr = parts(p)
        sst = float(np.linalg.norm(J.T @ r) / (np.linalg.norm(J) * np.linalg.norm(r)))
        hist.append({'it': it, 'accepted': acc, 'obj': float(r @ r), 's': sst, 'max_c3_over_c': float(np.abs(pr[0]).max()),
                     'max_t2': float(np.abs(pr[1]).max() * N8.cval(p)), 'c': N8.cval(p), 'mu': mu})
        log('N16', lam, hist[-1])
        if not acc:
            status = 'no decrease'; break
    pr = parts(p)
    out.update({'status': status, 'final': {'max_c3_over_c': float(np.abs(pr[0]).max()), 'norm_rt': float(np.linalg.norm(pr[0])),
                'max_t2': float(np.abs(pr[1]).max() * N8.cval(p)), 'c': N8.cval(p), 'min_gap': float(N8.gaps(p).min()),
                'cone_slopes': N8.slopes(p)},
                'hist': hist, 'p': p.tolist(), 'secs': time.time() - t0})
    sl = N8.slopes(p); out['final']['max_c3_over_slope'] = float(np.abs(c3_res(p)).max() / min(sl[-4:]))   # N39 amendment 2
    out['final']['slope_vs_c_diff'] = float(abs(out['final']['max_c3_over_slope'] - out['final']['max_c3_over_c']))
    (OUT / f'n16_{lam:g}{os.environ.get("N16_TAG", "")}.json').write_text(json.dumps(out, indent=1, default=lambda o: o.item() if hasattr(o, 'item') else str(o)) + '\n')  # N39: tag
    log('N16 DONE', lam, status, out['final'])
    return p


PN = float(os.environ.get('N16_P', '2'))                                                           # N46; default unchanged
OBJ3 = os.environ.get('N16_OBJ', 'c3'); assert OBJ3 in ('c3', 'b'), OBJ3                         # N63: 'b' = cubic anisotropies b_j


def bvec(q):
    """N63: (b_0..b_3) of the 4 matched T clusters (c3/s = a + b*S4, exact; e48.ab). None if clusters do not match."""
    import e48_n36_37 as M
    C = E17.coin(q[:48]); tc = M.matched(C)
    return None if tc is None else np.array([M.ab(C, t)[1] for t in tc])


GFL, CFL = float(os.environ.get('N16_GAP', '0.25')), float(os.environ.get('N16_CMIN', '0.10'))   # N41: floors; defaults unchanged
E17.GAP = GFL                                                                                      # retraction hinge uses the same floor


if __name__ == '__main__':
    if sys.argv[1] == 'chain':
        p = None
        for lam in (1e3, 1e2, 10, 1, 0.1, 1e-2, 1e-3):
            p = run(lam, p=p)
    elif sys.argv[1] == 'resume':                      # container restart: continue the chain from a finished lambda's endpoint
        p = np.array(json.loads((OUT / f'n16_{sys.argv[2]}.json').read_text())['p'])
        for lam in [float(x) for x in sys.argv[3].split(',')]:
            p = run(lam, p=p, maxit=int(os.environ.get('N16_MAXIT', '30')))
    else:
        run(float(sys.argv[1]), maxit=int(os.environ.get('N16_MAXIT', '30')))                      # N63: maxit env; default unchanged
