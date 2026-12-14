"""E19 R2 (D6 round 6, pre-registered qca/PREREG_D6_step6.md Addendum A2 + R2 implementation note 1):
can every O(k^2) coefficient of the 32 cone bands of the U1 set be nulled exactly?

k^2 coefficient of band b of cluster c (implementation note 1, checked against finite differences):
  a_b(khat) = <b| M_c(khat) |b>,  M_c = sum_{c' != c} 1/2 cot((w_c - w_c')/2) P_c K P_c' K P_c,  K = khat.N'
(G3/2 doubled-Weyl pairs: eigenvalues of P_+- M_c P_+-).
SEPARATE LAW (Universe24-Q).
Usage: python e19_second_order.py controls | rank | solve <start-index...> | certify
Outputs: runs/E19_second_order/*.json
"""
from _common import RUNS, provenance
import sys, os, json, time
import numpy as np
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[1]))
from qca.u24q import random_covariant_coin
from qca.dispersion import clusters, NPRIME, U_of_k, PT
import e15_dispersion as E15
import e17_universal_cone as E17
from e17_descriptives import DIRS26, kappa1

OUT = RUNS / 'E19_second_order'
SOLVE_DIRS = [np.array(v, float) / np.linalg.norm(v) for v in
              ([1, 0, 0], [0, 1, 0], [0, 0, 1], [1, 1, 0], [1, 1, 1], [1, 2, 3], [3, -1, 2])]


def log(*a):
    print(time.strftime('%H:%M:%S'), *a, flush=True)


def mmat(Bc, wc, others, khat):
    """M_c(khat) in the basis Bc; others = list of (B', w')."""
    K = NPRIME @ khat
    X = (Bc.conj() * K[:, None]).T                                       # Bc^+ K   (d x 48)
    M = np.zeros((Bc.shape[1], Bc.shape[1]), complex)
    for B2, w2 in others:
        Y = X @ B2                                                      # Bc^+ K B'
        M += 0.5 / np.tan((wc - w2) / 2) * (Y @ Y.conj().T)
    return M


def h_of(B, khat):
    return B.conj().T @ ((NPRIME @ khat)[:, None] * B)


def cone_coeffs(cl_roles, dirs):
    """cl_roles: list of (B, w, kind) for all 18 clusters (kind in weyl/vec/vec0/g/g0/quad).
    Returns dict kind -> list of k^2 coefficients (cone bands), plus flat/quad descriptives."""
    out = {'cone': [], 'flat': [], 'quad': [], 'gpair_offdiag': []}
    for i, (B, w, kind) in enumerate(cl_roles):
        others = [(B2, w2) for j, (B2, w2, _) in enumerate(cl_roles) if j != i]
        for kh in dirs:
            M = mmat(B, w, others, kh)
            if kind == 'quad':
                out['quad'].extend(np.linalg.eigvalsh(M).tolist()); continue
            h = h_of(B, kh)
            e, V = np.linalg.eigh(h)
            if kind in ('vec0', 'g0'):
                out['flat'].extend(np.linalg.eigvalsh(M).tolist()); continue
            if kind == 'g':
                for sel in (slice(0, 2), slice(2, 4)):
                    P = V[:, sel]
                    Mp = P.conj().T @ M @ P
                    out['cone'].extend(np.linalg.eigvalsh(Mp).tolist())
                    out['gpair_offdiag'].append(float(abs(Mp[0, 1])))
                continue
            for j in range(len(e)):
                a = float(np.real(V[:, j].conj() @ M @ V[:, j]))
                (out['flat'] if abs(e[j]) < 1e-6 else out['cone']).append(a)
    return out


def roles_full(p):
    """(B, w, kind) for all 18 clusters at p with U1 roles (E17.roles) + quadratic A1/A2/E clusters."""
    C = E17.coin(p[:48]); cl = clusters(C)
    ref = E17.roles(p, 'U1')
    out = []
    for k in cl:
        kind = 'quad'
        for B0, kd in ref:
            if B0.shape == k['B'].shape and np.linalg.norm(B0.conj().T @ k['B']) > 0.99 * np.sqrt(B0.shape[1]):
                kind = kd
        out.append((k['B'], k['omega'], kind))
    return out


from qca.dispersion import LEFT
CEN = [q for q in range(1, 48) if all(np.allclose(LEFT[q] @ LEFT[r], LEFT[r] @ LEFT[q]) for r in range(48))
       and np.allclose(LEFT[q] @ LEFT[q], np.eye(48))][0]                  # central element of 2O (review 2)


def is_spinor(B):
    return bool(np.real(np.trace(B.conj().T @ LEFT[CEN] @ B)) < 0)


def so_residuals(p, ref, dirs=DIRS26, sectors=('spinor', 'tensor'), cl=None, with_mask=False):
    """smooth second-order residuals in reference-aligned bases (same gauge alignment as E17.smooth_residuals)."""
    if cl is None:
        cl = clusters(E17.coin(p[:48]))
    if len(cl) != 18:
        return None
    aligned = []
    used = set()
    for B0, w0, kind in ref:
        cand = [(i, k) for i, k in enumerate(cl) if k['dim'] == B0.shape[1] and i not in used]
        i, k = max(cand, key=lambda t: np.linalg.norm(B0.conj().T @ t[1]['B']))
        used.add(i)
        u, _, vh = np.linalg.svd(k['B'].conj().T @ B0)
        aligned.append((k['B'] @ (u @ vh), k['omega'], kind, is_spinor(B0)))
    res, mask = [], []
    for i, (B, w, kind, sp) in enumerate(aligned):
        if kind not in ('weyl', 'vec', 'g') or ('spinor' if sp else 'tensor') not in sectors:
            continue
        others = [(B2, w2) for j, (B2, w2, _, sp2) in enumerate(aligned) if j != i and sp2 == sp]   # sectors decouple
        n0 = len(res)
        for kh in dirs:
            M = mmat(B, w, others, kh)
            h = h_of(B, kh)
            if kind == 'weyl':
                res.append(np.trace(M).real / 2)
            elif kind == 'vec':
                e, V = np.linalg.eigh(h)
                for j in (0, 2):
                    res.append(np.real(V[:, j].conj() @ M @ V[:, j]))
            else:
                c = np.sqrt(np.abs(np.trace(h @ h).real / 4))
                for sgn in (1, -1):
                    P = (np.eye(4) + sgn * h / c) / 2                  # exact spectral projector when h^2 = c^2
                    res.extend(E17.cvec(P @ M @ P))
        mask.extend([sp] * (len(res) - n0))
    res = np.array(res)
    return (res, np.array(mask, bool)) if with_mask else res


def combined(p, ref1, ref2, sectors=('spinor', 'tensor'), dirs=DIRS26):
    r1 = E17.smooth_residuals(p, ref1)
    r2 = so_residuals(p, ref2, dirs=dirs, sectors=sectors)
    if r1 is None or r2 is None:
        return None
    return np.concatenate([r1, r2])


def lm_combined(p, sectors=('spinor', 'tensor'), dirs=DIRS26, maxit=400, tol=1e-12, logf=None, stall=30):
    ref1 = E17.roles(p, 'U1')
    ref2 = roles_full(p)
    f = lambda q: combined(q, ref1, ref2, sectors, dirs)
    r = f(p)
    n1 = len(E17.smooth_residuals(p, ref1))
    lam = 1e-3
    hist, best = [], [np.sum(r ** 2)]
    for it in range(maxit):
        J = np.empty((len(r), len(p)))
        for a in range(len(p)):
            dp = np.zeros_like(p); dp[a] = 1e-6
            rp, rm = f(p + dp), f(p - dp)
            if rp is None or rm is None:
                return p, r, n1, it, hist
            J[:, a] = (rp - rm) / 2e-6
        g, A = J.T @ r, J.T @ J
        improved = False
        for _ in range(14):
            d = np.linalg.lstsq(A + lam * np.diag(np.diag(A) + 1e-14), -g, rcond=None)[0]
            rn = f(p + d)
            if rn is not None and np.sum(rn ** 2) < np.sum(r ** 2):
                p, r, lam, improved = p + d, rn, max(lam / 3, 1e-14), True
                break
            lam *= 10
        best.append(np.sum(r ** 2))
        if it % 10 == 0:
            hist.append((it, float(np.abs(r[:n1]).max()), float(np.abs(r[n1:]).max(initial=0.0)), float(np.sqrt(best[-1]))))
            if logf:
                logf(it, 'first', f'{hist[-1][1]:.2e}', 'second', f'{hist[-1][2]:.2e}', 'norm', f'{hist[-1][3]:.3e}',
                     'c', round(0.05 + p[48] ** 2, 5))
        if not improved or np.abs(r).max() < tol:
            break
        if len(best) > stall and best[-1] > (1 - 1e-6) * best[-1 - stall]:
            break                                                       # stagnation
    return p, r, n1, it, hist


def jac_c(f, p, h=1e-6):
    r0 = f(p)
    J = np.empty((len(r0), len(p)))
    for a in range(len(p)):
        dp = np.zeros_like(p); dp[a] = h
        J[:, a] = (f(p + dp) - f(p - dp)) / (2 * h)
    return J


def first_tangent(p, ref1, h=1e-6):
    J1 = jac_c(lambda q: E17.smooth_residuals(q, ref1)[E17.NGAP:], p, h)
    u, s, vh = np.linalg.svd(J1)
    r1 = int(np.sum(s > 1e-6 * s[0]))
    return r1, vh[r1:].T


def tangent_rank(p):
    """per-sector rank of the second-order Jacobian on the tangent of the U1 set (note 2, step 2), with sensitivity."""
    ref1 = E17.roles(p, 'U1'); ref2 = roles_full(p)
    out = {}
    for h in (1e-5, 1e-6):
        r1, T = first_tangent(p, ref1, h)
        _, mask = so_residuals(p, ref2, with_mask=True)
        J2 = jac_c(lambda q: so_residuals(q, ref2), p, h)
        o = {'codim_first': r1, 'tangent_dim': T.shape[1]}
        for name, m in (('spinor', mask), ('tensor', ~mask)):
            sv = np.linalg.svd(J2[m] @ T, compute_uv=False)
            o[name] = {'rank': {str(th): int(np.sum(sv > th * sv[0])) for th in (1e-5, 1e-6, 1e-7)}, 'sv': sv[:20].tolist()}
        out[str(h)] = o
    # note 3: LM uses the 7 SOLVE_DIRS; check they give the same per-sector rank as DIRS26
    r1, T = first_tangent(p, ref1)
    _, mask7 = so_residuals(p, ref2, dirs=SOLVE_DIRS, with_mask=True)
    J7 = jac_c(lambda q: so_residuals(q, ref2, dirs=SOLVE_DIRS), p)
    for name, m in (('spinor', mask7), ('tensor', ~mask7)):
        sv = np.linalg.svd(J7[m] @ T, compute_uv=False)
        out['solve_dirs_rank_' + name] = int(np.sum(sv > 1e-6 * sv[0]))
    return out


def respace(p):
    """same cluster bases, quasi-energies re-spaced to 2 pi j/18 in sorted order (F47; note 2 step 1)."""
    C = E17.coin(p[:48]); cl = clusters(C)
    order = np.argsort([k['omega'] for k in cl])
    U0 = sum(np.exp(-1j * 2 * np.pi * j / 18) * cl[i]['B'] @ cl[i]['B'].conj().T for j, i in enumerate(order))
    C2 = np.linalg.inv(PT) @ U0
    w, V = np.linalg.eig(C2)
    H = V @ np.diag(np.angle(w)) @ np.linalg.inv(V); H = (H + H.conj().T) / 2
    x = np.array([np.vdot(G, H).real for G in E17.BASIS])
    assert np.abs(E17.coin(x) - C2).max() < 1e-9, np.abs(E17.coin(x) - C2).max()
    return np.concatenate([x, p[48:]])


def u1_starts():
    rc = json.loads((E17.OUT / 'recert.json').read_text())['U1']
    part = json.loads((E17.OUT / 'U1.partial.json').read_text())['U1']['restarts']
    return [(r, E17.polish(E17.rewrap(np.array(part[r]['p'])), 'U1')[0]) for r in rc['distinct_recertified']]


def make_starts():
    """note 2 step 1: the 2 recertified U1 coins re-spaced, + 18 random-walk points (seeds 6100-6117)."""
    base = []
    for r, p in u1_starts():
        q, _ = E17.polish(respace(p), 'U1')
        base.append((f'U1_{r}_respaced', q))
    pts = list(base)
    for j, sd in enumerate(range(6100, 6118)):
        name0, p0 = base[j % len(base)]
        r1, T = first_tangent(p0, E17.roles(p0, 'U1'))
        v = T @ np.random.default_rng(sd).normal(size=T.shape[1])
        q, _ = E17.polish(p0 + 0.2 * v / np.linalg.norm(v), 'U1', maxit=60)
        pts.append((f'walk_{sd}_from_{name0}', q))
    out = []
    for name, q in pts:
        rr = E17.residuals(q, 'U1')
        ok = rr is not None and float(np.abs(rr).max()) <= 1e-10
        cl = clusters(E17.coin(q[:48])); om = np.array([k['omega'] for k in cl])
        mg = min(abs(np.angle(np.exp(1j * (a - b)))) for i, a in enumerate(om) for b in om[i + 1:])
        out.append({'name': name, 'p': q.tolist(), 'u1_residual': float(np.abs(rr).max()) if rr is not None else None,
                    'on_U1': bool(ok), 'c': 0.05 + q[48] ** 2, 'min_gap': mg})
        log('start', name, 'U1 res', out[-1]['u1_residual'], 'c', round(out[-1]['c'], 5), 'min gap', round(mg, 4))
    return out


def fd_coeffs(C, cl_roles, dirs, t=1e-2):
    """finite-difference k^2 coefficients of the cone bands: central differences along analytic branches, Richardson."""
    out = []
    for B, w, kind in cl_roles:
        if kind not in ('weyl', 'vec', 'g'):
            continue
        for kh in dirs:
            e = np.linalg.eigvalsh(h_of(B, kh))
            slopes = sorted(set(np.round(e[np.abs(e) > 1e-6], 9)))
            def branch(tt):
                ww = -np.angle(np.linalg.eigvals(U_of_k(tt * kh, C)))
                return np.angle(np.exp(1j * (ww - w)))
            vals = {}
            for tt in (t, 2 * t):
                vp, vm = branch(tt), branch(-tt)
                for s in slopes:
                    n = int(np.sum(np.abs(e - s) < 1e-6))
                    gp = np.sort(vp[np.argsort(np.abs(vp - s * tt))[:n]] - s * tt)
                    gm = np.sort(vm[np.argsort(np.abs(vm + s * tt))[:n]] + s * tt)
                    vals.setdefault(s, []).append((gp + gm) / (2 * tt ** 2))
            for s, (a1, a2) in vals.items():
                out.extend(((4 * a1 - a2) / 3).tolist())
    return np.array(out)


def main(what, args):
    OUT.mkdir(parents=True, exist_ok=True)
    sf = OUT / 'starts.json'
    if what == 'starts':
        sf.write_text(json.dumps({'provenance': provenance(), 'starts': make_starts()}, indent=1, default=E15._js) + '\n')
        return
    starts = json.loads(sf.read_text())['starts'] if sf.exists() else []
    if what == 'controls':
        res = {}
        for st in starts[:2]:
            p = np.array(st['p']); R = roles_full(p)
            co = cone_coeffs(R, DIRS26)
            r2, mask = so_residuals(p, R, with_mask=True)
            tr = {}
            for name, sp in (('spinor', True), ('tensor', False)):
                tr[name] = float(sum(np.trace(mmat(B, w, [(B2, w2) for j, (B2, w2, _) in enumerate(R) if j != i and is_spinor(B2) == sp], kh)).real
                                     for i, (B, w, _) in enumerate(R) if is_spinor(B) == sp for kh in DIRS26[:3]))
            res[st['name']] = {**{k: (float(np.abs(v).max()) if v else None) for k, v in co.items()},
                               'max_res_spinor': float(np.abs(r2[mask]).max()), 'max_res_tensor': float(np.abs(r2[~mask]).max()),
                               'trace_identity': tr, 'c': st['c']}
            C = E17.coin(p[:48])
            fd = fd_coeffs(C, R, DIRS26[:6], t=2e-3)
            an = np.sort(cone_coeffs(R, DIRS26[:6])['cone'])
            res[st['name']]['fd_vs_formula_sorted'] = float(np.abs(np.sort(fd) - an).max()) if len(fd) == len(an) else None
            log('control', st['name'], res[st['name']])
        for sd in range(4000, 4010):
            C = random_covariant_coin(sd); cl = clusters(C)
            a = []
            for i, k in enumerate(cl):
                others = [(k2['B'], k2['omega']) for j, k2 in enumerate(cl) if j != i]
                for kh in DIRS26[:7]:
                    a.extend(np.linalg.eigvalsh(mmat(k['B'], k['omega'], others, kh)).tolist())
            res[f'generic_{sd}'] = {'max_abs_M_eig': float(np.abs(a).max()), 'median_abs': float(np.median(np.abs(a)))}
            log('generic', sd, res[f'generic_{sd}'])
        (OUT / 'controls.json').write_text(json.dumps({'provenance': provenance(), **res}, indent=1, default=E15._js) + '\n')
    elif what == 'rank':
        res = {}
        for st in starts:
            res[st['name']] = tangent_rank(np.array(st['p']))
            o = res[st['name']]['1e-06']
            log('rank', st['name'], 'codim', o['codim_first'], 'tangent', o['tangent_dim'],
                'spinor', o['spinor']['rank'], 'tensor', o['tensor']['rank'],
                'h=1e-5 spinor', res[st['name']]['1e-05']['spinor']['rank'],
                'SOLVE_DIRS', res[st['name']]['solve_dirs_rank_spinor'], res[st['name']]['solve_dirs_rank_tensor'])
        (OUT / 'rank.json').write_text(json.dumps({'provenance': provenance(), **res}, indent=1, default=E15._js) + '\n')
    elif what == 'lm':
        variant, idx = args[0], [int(i) for i in args[1:]]
        sectors = {'both': ('spinor', 'tensor'), 'spinor': ('spinor',), 'tensor': ('tensor',)}[variant]
        for i in idx:
            f = OUT / f'lm_{variant}_{i}.json'
            if f.exists():
                continue
            st = starts[i]
            p, r, n1, it, hist = lm_combined(np.array(st['p']), sectors, dirs=SOLVE_DIRS,
                                             logf=lambda *a: log(variant, i, *a))
            R = roles_full(p)
            r2, mask = so_residuals(p, R, with_mask=True)                     # evaluated on DIRS26, both sectors
            rr = E17.residuals(p, 'U1')
            cl = clusters(E17.coin(p[:48])); om = np.array([k['omega'] for k in cl])
            gaps = sorted(abs(np.angle(np.exp(1j * (a - b)))) for j, a in enumerate(om) for b in om[j + 1:])
            c = 0.05 + p[48] ** 2
            co = cone_coeffs(R, DIRS26)
            out = {'start': st['name'], 'variant': variant, 'iterations': it, 'hist': hist, 'p': p.tolist(), 'c': c,
                   'c_at_floor': bool(c < 0.05 + 1e-6), 'u1_residual': float(np.abs(rr).max()) if rr is not None else None,
                   'second_max_spinor': float(np.abs(r2[mask]).max()), 'second_max_tensor': float(np.abs(r2[~mask]).max()),
                   'second_norm_spinor': float(np.linalg.norm(r2[mask])), 'second_norm_tensor': float(np.linalg.norm(r2[~mask])),
                   'max_abs_a_cone_over_c': float(np.abs(co['cone']).max() / c), 'max_abs_a_flat': float(np.abs(co['flat']).max()),
                   'min_gap': float(gaps[0]), 'gaps_below_0.2501': int(sum(g < 0.2501 for g in gaps))}
            f.write_text(json.dumps({'provenance': provenance(), **out}, default=E15._js) + '\n')
            log('done', variant, i, {k: v for k, v in out.items() if k not in ('p', 'hist')})


def cscan(c_val, start, wfirst=1e3, maxit=300, logf=None):
    """POST HOC, DESCRIPTIVE (results log): minimise the spinor second-order residual on the U1 set at FIXED c.
    First-order U1 residuals are weighted by wfirst so the minimiser stays on U1; c is not a parameter."""
    p = np.array(start['p']); y = np.sqrt(c_val - 0.05)
    ref1 = E17.roles(p, 'U1'); ref2 = roles_full(p)
    def f(x):
        q = np.concatenate([x, [y]])
        r1 = E17.smooth_residuals(q, ref1); r2 = so_residuals(q, ref2, dirs=SOLVE_DIRS, sectors=('spinor',))
        return None if r1 is None or r2 is None else np.concatenate([wfirst * r1, r2])
    x = p[:48].copy(); r = f(x); lam = 1e-3; best = [np.sum(r ** 2)]
    for it in range(maxit):
        J = np.empty((len(r), 48))
        for a in range(48):
            dx = np.zeros(48); dx[a] = 1e-6
            J[:, a] = (f(x + dx) - f(x - dx)) / 2e-6
        g, A = J.T @ r, J.T @ J
        ok = False
        for _ in range(14):
            d = np.linalg.lstsq(A + lam * np.diag(np.diag(A) + 1e-14), -g, rcond=None)[0]
            rn = f(x + d)
            if rn is not None and np.sum(rn ** 2) < np.sum(r ** 2):
                x, r, lam, ok = x + d, rn, max(lam / 3, 1e-14), True; break
            lam *= 10
        best.append(np.sum(r ** 2))
        if logf and it % 20 == 0:
            n1 = len(E17.smooth_residuals(np.concatenate([x, [y]]), ref1))
            logf(it, 'first', f'{np.abs(r[:n1]).max() / wfirst:.2e}', 'spinor2', f'{np.abs(r[n1:]).max():.2e}')
        if not ok or (len(best) > 30 and best[-1] > (1 - 1e-6) * best[-31]):
            break
    q = np.concatenate([x, [y]])
    n1 = len(E17.smooth_residuals(q, ref1))
    r2 = so_residuals(q, roles_full(q), sectors=('spinor',))
    rr = E17.residuals(q, 'U1')
    return {'c': c_val, 'start': start['name'], 'iterations': it, 'first_max': float(np.abs(r[:n1]).max() / wfirst),
            'u1_residual': float(np.abs(rr).max()) if rr is not None else None,
            'spinor_second_max_dirs26': float(np.abs(r2).max()), 'spinor_second_norm_dirs26': float(np.linalg.norm(r2)), 'p': q.tolist()}


def main_cscan(args):
    starts = json.loads((OUT / 'starts.json').read_text())['starts']
    for c_val in map(float, args[1:]):
        for i in range(int(args[0])):
            f = OUT / f'cscan_{c_val}_{i}.json'
            if f.exists():
                continue
            o = cscan(c_val, starts[i], logf=lambda *a: log('cscan', c_val, i, *a))
            f.write_text(json.dumps({'provenance': provenance(), **o}, default=E15._js) + '\n')
            log('cscan done', c_val, i, {k: v for k, v in o.items() if k != 'p'})


if __name__ == '__main__':
    main_cscan(sys.argv[2:]) if sys.argv[1] == 'cscan' else main(sys.argv[1], sys.argv[2:])
