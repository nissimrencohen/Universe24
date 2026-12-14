"""N11 (PREREG_D6_step8, as amended): can a single cone c3/c component reach zero on the tensor-null family?
Modes (repo venv):
  select                         -> runs/E26_tnodes/n11_select.json
  run <comp> <node> <A|B>        -> runs/E26_tnodes/n11_<comp>_<node>_<A|B>.json
comp = 3*cluster + dir (cluster matched as in N9; dir 0,1,2 = z,110,111); node in {8,10,12,16,18,n8end}.
Floors: A = (gap 0.25, CMIN 0.10), B = (gap 0.15, CMIN 0.06)."""
import json, sys, time
import numpy as np
import e17_universal_cone as E17
import e19_second_order as E19
import e32_n8_family as N8
from e33_n9_sumrule import matched, cplus, DIRS
from e27_kkt import nnls

OUT = N8.OUT
FLOORS = {'A': (0.25, 0.10), 'B': (0.15, 0.06)}
NODES = ('8', '10', '12', '16', '18', 'n8end')


def log(*a):
    print(time.strftime('%H:%M:%S'), *a, flush=True)


def load(node):
    f = (OUT / 'n8_14.json') if node == 'n8end' else (E19.OUT / f'lm_tensor_{node}.json')
    return np.array(json.loads(f.read_text())['p'])


def ycomp(p, j, r=0.02, M=16):
    C = E17.coin(p[:48]); tc = matched(C)
    if tc is None:
        return None
    k = tc[j // 3]; d = DIRS[j % 3]
    if r == 0.02:
        return cplus(C, k, d) / N8.cval(p)
    from e22_weyl_iso import band_coeffs
    from e29_n6_tensor3 import H1
    e = np.linalg.eigvalsh(H1(k['B'], d))
    return band_coeffs(C, k['omega'], e[2], d, r=r, M=M)[3].real / N8.cval(p)


def yall(p):
    return np.array([ycomp(p, j) for j in range(12)])


def constraint_rows(p, K, extra=()):
    """active rows in kernel coords (constraints row @ z >= 0): gaps within 1e-4 of the floor (+extra), c at CMIN."""
    g = N8.gaps(p); G = N8.jac_dirs(N8.gaps, p, np.eye(49), 1e-6)
    act = sorted(set(np.where(g < E17.GAP + 1e-4)[0].tolist()) | set(extra))
    rows = [G[a] @ K for a in act]; names = [f'gap{a}' for a in act]
    if N8.cval(p) < N8.CMIN + 1e-4:
        rows.append((np.eye(49)[48] * 2 * p[48]) @ K); names.append('c')
    return (np.array(rows) if rows else np.zeros((0, K.shape[1]))), names, g, G


def proj_free(E, m):
    if len(E) == 0:
        return np.eye(m)
    return np.eye(m) - np.linalg.pinv(E) @ E


def grad(p, K, j, t=1e-4):
    return np.array([(ycomp(p + t * K[:, i], j) - ycomp(p - t * K[:, i], j)) / (2 * t) for i in range(K.shape[1])])


def select():
    E17.GAP, N8.CMIN = FLOORS['A']
    res = {}
    for node in NODES:
        p = load(node); K = N8.kernel_nogap(p); E, names, _, _ = constraint_rows(p, K); P = proj_free(E, K.shape[1])
        y0 = yall(p); t = 1e-4
        Yp = np.array([yall(p + t * K[:, i]) for i in range(K.shape[1])]); Ym = np.array([yall(p - t * K[:, i]) for i in range(K.shape[1])])
        J = ((Yp - Ym) / (2 * t)).T                                 # 12 x m
        gf = np.linalg.norm(J @ P, axis=1)
        res[node] = {'y': y0.tolist(), 'free_grad': gf.tolist(), 'dist': (np.abs(y0) / gf).tolist(), 'active': names, 'c': N8.cval(p)}
        log('N11 select', node, 'dist', np.round(np.abs(y0) / gf, 3).tolist())
    dist = np.array([res[n]['dist'] for n in NODES])                 # nodes x 12
    comps = np.argsort(dist.min(0))[:3]
    plan = [{'comp': int(j), 'nodes': [NODES[i] for i in np.argsort(dist[:, j])[:2]], 'min_dist': float(dist[:, j].min())} for j in comps]
    res['plan'] = plan
    (OUT / 'n11_select.json').write_text(json.dumps(res, indent=1) + '\n')
    log('N11 PLAN', plan)


def run(j, node, fl, maxit=60):
    E17.GAP, N8.CMIN = FLOORS[fl]; t0 = time.time()
    p = load(node); y = ycomp(p, j); hist = []; delta = 0.02; status = 'maxit'; bis = None
    K = N8.kernel_nogap(p); E, names, _, _ = constraint_rows(p, K); g = grad(p, K, j)
    g0free = float(np.linalg.norm(proj_free(E, K.shape[1]) @ g)); y0 = y
    log('N11 start', j, node, fl, 'y %.5f c %.4f free|g| %.3e active %s' % (y, N8.cval(p), g0free, names))
    for it in range(maxit):
        if it:
            K = N8.kernel_nogap(p); g = grad(p, K, j)
        extra, acc, rej = set(), False, {}
        while delta >= 1e-7:
            for _ in range(5):                                       # active set on linearised gaps / c
                E, names, gv, G = constraint_rows(p, K, extra); P = proj_free(E, K.shape[1]); gf = P @ g
                z = -y * gf / max(gf @ gf, 1e-300); nz = np.linalg.norm(z)
                if nz > delta:
                    z *= delta / nz
                lin = gv + G @ (K @ z); new = {a for a in np.where(lin < E17.GAP + 1e-4)[0] if a not in extra and lin[a] < gv[a]}
                if not new:
                    break
                extra |= new
            pred = 0.5 * y ** 2 - 0.5 * (y + g @ z) ** 2
            q, u1, t2 = N8.retract(p + K @ z); ok, _, _ = N8.accept_ok(q, u1, t2)
            yn = ycomp(q, j) if ok else None
            cause = None if ok and yn is not None else ('acc:' + str(N8.accept_ok.why) if not ok else 'clusters')
            if cause is None and np.sign(yn) != np.sign(y):              # sign change: bisect along retracted segment
                lo, hi = 0.0, 1.0
                for _ in range(30):
                    mid = 0.5 * (lo + hi); qm, u1m, t2m = N8.retract(p + mid * (K @ z)); ym = ycomp(qm, j)
                    if ym is None or abs(ym) <= 1e-3:
                        break
                    lo, hi = (mid, hi) if np.sign(ym) == np.sign(y) else (lo, mid)
                okm = N8.accept_ok(qm, u1m, t2m)[0]
                bis = {'y': None if ym is None else float(ym), 'accepted_point': bool(okm), 's': mid}
                if ym is not None and abs(ym) <= 1e-3 and okm:
                    p, y = qm, ym; status = 'H11 rejected (sign change)'; acc = True; break
                cause = 'sign change unresolved'
            if cause is None and abs(yn) >= abs(y):
                cause = 'no decrease'
            if cause is None:
                rho = (0.5 * y ** 2 - 0.5 * yn ** 2) / pred if pred > 0 else 0.0
                p, y, acc = q, yn, True
                delta = min(2 * delta, 0.2) if rho > 0.75 else (delta / 4 if rho < 0.25 else delta)
                break
            rej[cause] = rej.get(cause, 0) + 1; delta /= 4
        hist.append({'it': it, 'accepted': acc, 'y': float(y), 'c': N8.cval(p), 'delta': delta, 'active': names, 'rejects': rej})
        log('N11', j, node, fl, hist[-1])
        if status.startswith('H11 rejected'):
            break
        if not acc:
            status = 'trust region collapsed'; break
        if abs(y) <= 1e-3:
            status = 'H11 rejected'; break
    # KKT at the endpoint
    K = N8.kernel_nogap(p); g = grad(p, K, j); E, names, gv, _ = constraint_rows(p, K)
    gfree = float(np.linalg.norm(proj_free(E, K.shape[1]) @ g))
    if len(E):
        mu = nnls(E.T, y * g); kres = float(np.linalg.norm(y * g - E.T @ mu) / max(np.linalg.norm(y * g), 1e-300))
    else:
        mu, kres = np.zeros(0), 1.0
    y01 = ycomp(p, j, r=0.01, M=32)
    out = {'comp': j, 'node': node, 'floors': FLOORS[fl], 'status': status, 'y0': float(y0), 'y': float(y), 'c': N8.cval(p),
           'free_grad_ratio': gfree / max(g0free, 1e-300), 'kkt_residual': kres, 'mu': dict(zip(names, np.asarray(mu).tolist())),
           'on_floor': {'gap': bool(gv.min() < E17.GAP + 1e-4), 'c': bool(N8.cval(p) < N8.CMIN + 1e-4)},
           'extraction_r01_minus_r02': float(abs(y01 - y)) if y01 is not None else None, 'bisection': bis,
           'hist': hist, 'p': p.tolist(), 'secs': time.time() - t0}
    (OUT / f'n11_{j}_{node}_{fl}.json').write_text(json.dumps(out, indent=1, default=lambda o: o.item() if hasattr(o, 'item') else str(o)) + '\n')
    log('N11 DONE', j, node, fl, status, 'y %.5f -> %.5f c %.4f freegrad %.2e kkt %.2e floor %s' % (y0, y, N8.cval(p), out['free_grad_ratio'], kres, out['on_floor']))


if __name__ == '__main__':
    if sys.argv[1] == 'select':
        select()
    else:
        run(int(sys.argv[2]), sys.argv[3], sys.argv[4])
