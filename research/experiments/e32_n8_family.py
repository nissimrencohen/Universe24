"""N8 (PREREG_D6_step8, as amended after review): family-constrained descent of r~ = c3/c.
Kernel K of [tensor second order] within the U1 tangent; J~ = d r~/dK by FD, truncated at the gap rank; trust-region LM
step with active-set gap equalities; retraction onto the family by e19 lm_combined(tensor); accept on ||r~||_2.
Run (repo venv): python e32_n8_family.py <node> -> runs/E26_tnodes/n8_<node>.json"""
import json, sys, time
import numpy as np
import e17_universal_cone as E17
import e19_second_order as E19
from e29_n6_tensor3 import c3_res, H1, OUT
from qca.dispersion import clusters

CMIN, GTOL = 0.10, 1e-10


def log(*a):
    print(time.strftime('%H:%M:%S'), *a, flush=True)


def cval(p):
    return 0.05 + p[48] ** 2


def rt(p):
    r = c3_res(p)
    return None if r is None else r / cval(p)


def gaps(p):
    cl = clusters(E17.coin(p[:48]))
    if len(cl) != 18:
        return None
    w = np.sort(np.mod([k['omega'] for k in cl], 2 * np.pi))
    return np.diff(np.concatenate([w, [w[0] + 2 * np.pi]]))


def slopes(p):
    z = np.array([0, 0, 1.0])
    return sorted(float(np.abs(np.linalg.eigvalsh(H1(k['B'], z))).max()) for k in clusters(E17.coin(p[:48]))
                  if not E19.is_spinor(k['B']) and k['dim'] == 3 and list(k['irreps'])[0] in ('T1', 'T2'))


def kernel_nogap(p, h=1e-6):
    ref1 = E17.roles(p, 'U1'); ref2 = E19.roles_full(p)
    _, T = E19.first_tangent(p, ref1, h)
    _, mask = E19.so_residuals(p, ref2, with_mask=True)
    J2 = E19.jac_c(lambda q: E19.so_residuals(q, ref2), p, h)[~mask] @ T
    u, s, vh = np.linalg.svd(J2); r = int(np.sum(s > 1e-6 * s[0]))
    return T @ vh[r:].T


def jac_dirs(f, p, K, t):
    cols = []
    for j in range(K.shape[1]):
        a, b = f(p + t * K[:, j]), f(p - t * K[:, j])
        if a is None or b is None:
            return None
        cols.append((a - b) / (2 * t))
    return np.array(cols).T


def gap_rank_trunc(J):
    U, s, Vt = np.linalg.svd(J, full_matrices=False)
    rk = int(np.argmax(np.log(s[:-1] / np.maximum(s[1:], 1e-300))) + 1)
    return U[:, :rk] @ np.diag(s[:rk]) @ Vt[:rk], rk, U[:, rk:], s


def tr_step(J, r, delta, E=None):
    """min ||J z + r|| s.t. ||z|| <= delta, E z = 0 (rows of E: pinned gaps)."""
    m = J.shape[1]
    N = np.eye(m)
    if E is not None and len(E):
        _, se, vh = np.linalg.svd(E); re = int(np.sum(se > 1e-10 * max(se[0], 1e-300))); N = vh[re:].T
    U, s, Vt = np.linalg.svd(J @ N, full_matrices=False); keep = s > 1e-8 * s[0]
    U, s, Vt = U[:, keep], s[keep], Vt[keep]; b = U.T @ r
    z_of = lambda lam: N @ (Vt.T @ (-(s / (s ** 2 + lam)) * b))
    z = z_of(0.0)
    if np.linalg.norm(z) > delta:
        lo, hi = 0.0, 1.0
        while np.linalg.norm(z_of(hi)) > delta:
            hi *= 10
        for _ in range(60):
            mid = 0.5 * (lo + hi)
            lo, hi = (mid, hi) if np.linalg.norm(z_of(mid)) > delta else (lo, mid)
        z = z_of(hi)
    return z, 0.5 * r @ r - 0.5 * np.sum((r + J @ z) ** 2)


def retract(q):
    q2, r, n1, it, _ = E19.lm_combined(q.copy(), sectors=('tensor',), maxit=200)
    return q2, float(np.abs(r[:n1]).max()), float(np.abs(r[n1:]).max(initial=0.0))


def trial(p, K, J, r, g, G, delta):
    """active-set TR step; returns z, predicted decrease, pinned set."""
    act = set()
    for _ in range(5):
        E = G[sorted(act)] @ K if act else None
        z, pred = tr_step(J, r, delta, E)
        lin = g + G @ (K @ z); new = {a for a in np.where(lin < E17.GAP + 1e-4)[0] if a not in act and lin[a] < g[a]}
        if not new:
            break
        act |= new
    return z, pred, sorted(int(a) for a in act)


def tcl(p):
    return [k for k in clusters(E17.coin(p[:48])) if not E19.is_spinor(k['B']) and k['dim'] == 3 and list(k['irreps'])[0] in ('T1', 'T2')]


def walls(p):
    cl = sorted(clusters(E17.coin(p[:48])), key=lambda k: np.mod(k['omega'], 2 * np.pi)); n = len(cl)
    w = [np.mod(k['omega'], 2 * np.pi) for k in cl]
    return [[j, (j + 1) % n] for j in range(n) if np.mod(w[(j + 1) % n] - w[j], 2 * np.pi) < E17.GAP + 1e-4]


def accept_ok(q, u1, t2):
    g = gaps(q); r = rt(q); sl = slopes(q)
    why = ('clusters' if r is None or g is None else 'U1/tensor' if u1 > 1e-10 or t2 > 1e-10 else 'gap' if g.min() < E17.GAP - GTOL
           else 'c<CMIN' if cval(q) < CMIN else 'cone' if not (len(sl) == 6 and min(sl[-4:]) >= cval(q) / 2 and sl[-5] < 0.03) else None)
    accept_ok.why = why
    return why is None, r, g


def run(i, maxit=60, start=None, tag=''):
    t0 = time.time(); out = {'node': i, 'hist': [], 'preflight': {}, 'start_file': start}
    p = np.array(json.loads(((OUT / start) if start else (E19.OUT / f'lm_tensor_{i}.json')).read_text())['p'])
    # preflight (a), (b), (d)
    q0, u0, t20 = retract(p); pf = out['preflight']
    pf['a_move'] = float(np.linalg.norm(q0 - p)); pf['a_dc'] = float(abs(cval(q0) - cval(p))); pf['a_ok'] = pf['a_move'] <= 1e-10
    K = kernel_nogap(p); r = rt(p)
    Ja, Jb = jac_dirs(rt, p, K, 1e-4), jac_dirs(rt, p, K, 3e-5)
    _, rka, _, sa = gap_rank_trunc(Ja); _, rkb, _, _ = gap_rank_trunc(Jb)
    Ua = np.linalg.svd(Ja)[0][:, :rka]; Ub = np.linalg.svd(Jb)[0][:, :rkb]
    ang = float(np.arccos(np.clip(np.linalg.svd(Ua.T @ Ub)[1].min(), -1, 1))) if rka == rkb else None
    pf.update({'b_rank_1e-4': rka, 'b_rank_3e-5': rkb, 'b_max_angle': ang, 'b_ok': rka == rkb and ang is not None and ang <= 1e-2,
               'd_rank': rka, 'kernel_dim': int(K.shape[1]), 'start_slopes': slopes(p)})
    log('N8 preflight', i, pf)
    if not pf['a_ok']:
        out['status'] = 'preflight (a) failed'; (OUT / f'n8{tag}_{i}.json').write_text(json.dumps(out, indent=1, default=lambda o: o.item() if hasattr(o, 'item') else str(o)) + '\n'); return
    U0perp = None; delta = 1e-3; status = 'maxit'; path = 0.0; first = True
    r0 = r.copy()
    out['start'] = {'norm_rt': float(np.linalg.norm(r)), 'max_c3': float(np.abs(r).max() * cval(p)), 'c': cval(p)}
    for it in range(maxit):
        K = kernel_nogap(p); J = jac_dirs(rt, p, K, 1e-4)
        if J is None:
            status = 'cone count changed in FD (bug per preflight e)'; break
        Jt, rk, Uperp, sv = gap_rank_trunc(J)
        if U0perp is None:
            U0perp = Uperp
        g = gaps(p); G = jac_dirs(gaps, p, np.eye(49), 1e-6)
        s3 = float(np.linalg.norm(J.T @ r) / (np.linalg.norm(J) * np.linalg.norm(r)))
        acc, rej = False, {}
        while delta >= 1e-7:
            z, pred, act = trial(p, K, Jt, r, g, G, delta); q = p + K @ z
            qr, u1, t2 = retract(q); dret = float(np.linalg.norm(qr - q))
            mis = float(np.linalg.norm(K.T @ (qr - p) - z) / max(np.linalg.norm(z), 1e-300))
            ok, rn, gn = accept_ok(qr, u1, t2)
            cause = None
            if dret > 0.5 * np.linalg.norm(K @ z) or mis > 0.3:
                cause = 'retraction'
            elif not ok:
                cause = 'acc:' + accept_ok.why
            elif not np.linalg.norm(rn) < np.linalg.norm(r):
                cause = 'no decrease'
            if cause is None:
                rho = (0.5 * r @ r - 0.5 * rn @ rn) / pred if pred > 0 else 0.0
                if first:
                    pf['c_rho_first'] = float(rho); pf['c_ok'] = 0.8 <= rho <= 1.2; first = False
                path += float(np.linalg.norm(qr - p)); p, r = qr, rn; acc = True
                delta = min(2 * delta, 0.2) if rho > 0.75 else (delta / 4 if rho < 0.25 else delta)
                break
            rej[cause] = rej.get(cause, 0) + 1; delta /= 4
        row = {'it': it, 'accepted': acc, 'norm_rt': float(np.linalg.norm(r)), 'max_c3': float(np.abs(r).max() * cval(p)),
               'max_c3_over_c': float(np.abs(r).max()), 'c': cval(p), 'rank': rk, 's3': s3, 'kernel_dim': int(K.shape[1]),
               'n_pinned': len(act) if acc else None, 'delta': delta, 'd_ret': dret if acc else None, 'mismatch': mis if acc else None,
               'rejects': rej, 'path': path, 'T_omega': [float(k['omega']) for k in tcl(p)]}
        out['hist'].append(row); log('N8', i, row)
        if not acc:
            status = 'trust region collapsed'; break
        if np.abs(r).max() * cval(p) <= 1e-8 and np.abs(r).max() <= 1e-7:
            status = 'bar met'; break
    # structural test (amendment 4)
    K = kernel_nogap(p); J = jac_dirs(rt, p, K, 1e-4); _, rkE, UperpE, _ = gap_rank_trunc(J)
    rng = np.random.default_rng(i); probes = []
    for t in (1e-3, 1e-2):
        for _ in range(10):
            v = K @ rng.normal(size=K.shape[1]); v /= np.linalg.norm(v)
            qr, u1, t2 = retract(p + t * v); rq = rt(qr)
            if rq is None:
                continue
            dr = rq - r
            probes.append({'t': t, 'U1': u1, 't2': t2, 'perp': float(np.linalg.norm(UperpE.T @ dr)), 'full': float(np.linalg.norm(dr))})
    ranks = [h['rank'] for h in out['hist']] + [rkE]
    perp_start = float(np.linalg.norm(U0perp.T @ r0))
    perp_end = float(np.linalg.norm(U0perp.T @ r))
    p2 = [x for x in probes if x['t'] == 1e-2]
    struct = (max(ranks) <= 6 and perp_end >= 0.5 * perp_start and len(p2) > 0
              and max(x['perp'] / max(x['full'], 1e-300) for x in p2) <= 1e-3)
    out.update({'status': status, 'structural_obstruction': bool(struct), 'ranks': ranks, 'perp_start': perp_start, 'perp_end': perp_end,
                'probes': probes, 'final': {'norm_rt': float(np.linalg.norm(r)), 'max_c3': float(np.abs(r).max() * cval(p)),
                'max_c3_over_c': float(np.abs(r).max()), 'c': cval(p), 'T_slopes': slopes(p), 'min_gap': float(gaps(p).min()),
                'n_gaps_at_wall': int(np.sum(gaps(p) < E17.GAP + 1e-4)), 'walls': walls(p), 'GAP': E17.GAP}, 'p': p.tolist(), 'secs': time.time() - t0})
    (OUT / f'n8{tag}_{i}.json').write_text(json.dumps(out, indent=1, default=lambda o: o.item() if hasattr(o, 'item') else str(o)) + '\n')
    log('N8 DONE', i, status, 'structural', struct, out['final'], 'perp %.2e -> %.2e' % (perp_start, perp_end))


if __name__ == '__main__':
    a = sys.argv[1:]
    run(int(a[0]), int(a[1]) if len(a) > 1 else 60, a[2] if len(a) > 2 else None, a[3] if len(a) > 3 else '')
