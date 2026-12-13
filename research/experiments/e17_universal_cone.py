"""E17 (D6 round 5, PRIMARY; pre-registered in qca/PREREG_D6_step5.md): search the covariant coin family for
a single universal isotropic light cone (configs U0, U1, U1', U2), then certify solutions independently
with the step-4 code. SEPARATE LAW (Universe24-Q).

Residuals use the algebraic form of the registered identities (equivalent for all directions), written
basis-invariantly (eigenvalues), because a cluster's basis is only defined up to a unitary:
  Weyl / spin-1 cluster speed s with s^2 = tr(h_x^2)/2  (these cones are isotropic by symmetry)
  G3/2 doubled-Weyl target:  (h_i h_j + h_j h_i)/2 = c^2 delta_ij I   <=>  H1(k)^2 = c^2 |k|^2 I for all k
  zero target: h_i = 0.
c is parametrised as c = 0.05 + y^2 (excludes the trivial all-zero solution c -> 0).

Usage: python e17_universal_cone.py   -> runs/E17_universal_cone/result.json
"""
from _common import RUNS, provenance
import sys, time, json
import numpy as np
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[1]))
from qca.u24q import right_rep, coin_from_function, INV
from qca.dispersion import clusters, NPRIME
import e15_dispersion as E15

OUT = RUNS / 'E17_universal_cone'
GAP = 0.25
SPIN = ('E1/2', 'E5/2')
VEC = ('T1', 'T2')
CONFIGS = ('U0', 'U1', 'U1p', 'U2')


def log(*a):
    print(time.strftime('%H:%M:%S'), *a, flush=True)


def _basis():
    mats = []
    for s in range(48):
        R = right_rep(s).astype(complex)
        for M in (R + R.T, 1j * (R - R.T)):
            for P in mats:
                M = M - np.vdot(P, M).real * P
            n = np.sqrt(np.vdot(M, M).real)
            if n > 1e-8:
                mats.append(M / n)
    assert len(mats) == 48, len(mats)
    return np.array(mats)


BASIS = _basis()


def coin(x):
    H = np.tensordot(x, BASIS, axes=1)
    w, V = np.linalg.eigh((H + H.conj().T) / 2)
    return (V * np.exp(1j * w)) @ V.conj().T


def x_from_seed(seed):
    rng = np.random.default_rng(seed)
    c = rng.normal(size=48) + 1j * rng.normal(size=48)
    c = (c + np.conj(c[INV])) / 2
    H = coin_from_function(c)
    H = (H + H.conj().T) / 2
    return np.array([np.vdot(G, H).real for G in BASIS])


def hmats(B):
    return np.array([B.conj().T @ np.diag(NPRIME[:, i]) @ B for i in range(3)])


def cvec(M):
    M = np.asarray(M).ravel()
    return np.concatenate([M.real, M.imag])


def inv_zero(h):
    """basis-invariant zero-target residuals: eigenvalues of h_x, h_y, h_z and of (h_x+h_y)/sqrt2 etc."""
    out = []
    for M in (h[0], h[1], h[2], (h[0] + h[1]) / 2 ** .5, (h[1] + h[2]) / 2 ** .5, (h[0] + h[2]) / 2 ** .5):
        out.extend(np.linalg.eigvalsh(M))
    return out


def residuals(p, config, info=None):
    x, y = p[:48], p[48]
    c = 0.05 + y * y
    C = coin(x)
    cl = clusters(C)
    if len(cl) != 18 or any(len(k['irreps']) != 1 for k in cl):
        return None
    res = []
    om = np.array([k['omega'] for k in cl])
    for i in range(18):
        for j in range(i + 1, 18):
            g = abs(np.angle(np.exp(1j * (om[i] - om[j]))))
            res.append(max(0.0, GAP - g))
    by = {}
    for k in cl:
        by.setdefault(list(k['irreps'])[0], []).append(k)
    for ir in SPIN:
        for k in by[ir]:
            h = hmats(k['B'])
            s2 = np.trace(h[0] @ h[0]).real / 2
            res.append(s2 - c * c)
    for ir in VEC:
        hs = [hmats(k['B']) for k in by[ir]]
        sp = [np.trace(h[0] @ h[0]).real / 2 for h in hs]
        order = np.argsort(sp)
        for rank, idx in enumerate(order):
            zero = (config == 'U2') or (config in ('U1', 'U1p') and rank == 0)
            if zero:
                res.extend(inv_zero(hs[idx]))
            else:
                res.append(sp[idx] - c * c)
    hs = [hmats(k['B']) for k in by['G3/2']]
    nrm = [np.sum(np.abs(h) ** 2) for h in hs]
    order = np.argsort(nrm)
    for rank, idx in enumerate(order):
        h = hs[idx]
        zero = (config == 'U2') or (config == 'U1p' and rank < 2)
        if zero:
            res.extend(inv_zero(h))
        else:
            for a in range(3):
                for b in range(a, 3):
                    M = (h[a] @ h[b] + h[b] @ h[a]) / 2 - (c * c if a == b else 0) * np.eye(4)
                    res.extend(np.linalg.eigvalsh(M))
    if info is not None:
        info.update({'c': c, 'n_res': len(res)})
    return np.array(res)


def lm(p, config, maxit=400, tol=1e-12):
    r = residuals(p, config)
    if r is None:
        return p, np.inf, 0
    lam = 1e-3
    for it in range(maxit):
        J = np.empty((len(r), len(p)))
        bad = False
        for a in range(len(p)):
            dp = np.zeros_like(p); dp[a] = 1e-7
            ra = residuals(p + dp, config)
            if ra is None or len(ra) != len(r):
                bad = True; break
            J[:, a] = (ra - r) / 1e-7
        if bad:
            return p, float(np.abs(r).max()), it
        g = J.T @ r
        A = J.T @ J
        improved = False
        for _ in range(12):
            try:
                d = np.linalg.solve(A + lam * np.diag(np.diag(A) + 1e-12), -g)
            except np.linalg.LinAlgError:
                lam *= 10; continue
            rn = residuals(p + d, config)
            if rn is not None and len(rn) == len(r) and np.sum(rn ** 2) < np.sum(r ** 2):
                p, r, lam, improved = p + d, rn, max(lam / 3, 1e-12), True
                break
            lam *= 10
        if not improved or np.abs(r).max() < tol:
            break
    return p, float(np.abs(r).max()), it


def roles(p, config):
    """role of each k=0 cluster at p, as residuals() assigns them: (B0, kind) with kind in weyl/vec/vec0/g/g0."""
    cl = clusters(coin(p[:48]))
    by = {}
    for k in cl:
        by.setdefault(list(k['irreps'])[0], []).append(k)
    out = [(k['B'], 'weyl') for ir in SPIN for k in by[ir]]
    for ir in VEC:
        hs = [hmats(k['B']) for k in by[ir]]
        order = np.argsort([np.trace(h[0] @ h[0]).real / 2 for h in hs])
        for rank, idx in enumerate(order):
            zero = (config == 'U2') or (config in ('U1', 'U1p') and rank == 0)
            out.append((by[ir][idx]['B'], 'vec0' if zero else 'vec'))
    hs = [hmats(k['B']) for k in by['G3/2']]
    order = np.argsort([np.sum(np.abs(h) ** 2) for h in hs])
    for rank, idx in enumerate(order):
        zero = (config == 'U2') or (config == 'U1p' and rank < 2)
        out.append((by['G3/2'][idx]['B'], 'g0' if zero else 'g'))
    return out


def smooth_residuals(p, ref):
    """same targets as residuals(), as raw entries in a basis gauge-aligned to the reference (polar/Procrustes),
    hence differentiable at degenerate solutions (implementation note 4). Used only to polish; certification is separate."""
    c = 0.05 + p[48] ** 2
    cl = clusters(coin(p[:48]))
    if len(cl) != 18:
        return None
    om = np.array([k['omega'] for k in cl])
    res = [max(0.0, GAP - abs(np.angle(np.exp(1j * (om[i] - om[j]))))) for i in range(18) for j in range(i + 1, 18)]
    for B0, kind in ref:
        cand = [k['B'] for k in cl if k['dim'] == B0.shape[1]]
        B = max(cand, key=lambda Bj: np.linalg.norm(B0.conj().T @ Bj))
        u, _, vh = np.linalg.svd(B.conj().T @ B0)
        h = hmats(B @ (u @ vh))
        if kind in ('weyl', 'vec'):
            res.append(np.trace(h[0] @ h[0]).real / 2 - c * c)
        elif kind in ('vec0', 'g0'):
            res.extend(cvec(h))
        else:
            for a in range(3):
                for b in range(a, 3):
                    res.extend(cvec((h[a] @ h[b] + h[b] @ h[a]) / 2 - (c * c if a == b else 0) * np.eye(4)))
    return np.array(res)


def polish(p, config, maxit=30):
    """Gauss-Newton/LM on smooth_residuals with central differences; returns p and the registered (eigenvalue) residual."""
    ref = roles(p, config)
    r = smooth_residuals(p, ref)
    lam = 1e-6
    for it in range(maxit):
        J = np.empty((len(r), len(p)))
        for a in range(len(p)):
            dp = np.zeros_like(p); dp[a] = 1e-6
            rp, rm = smooth_residuals(p + dp, ref), smooth_residuals(p - dp, ref)
            if rp is None or rm is None:
                return p, it
            J[:, a] = (rp - rm) / 2e-6
        g, A = J.T @ r, J.T @ J
        improved = False
        for _ in range(12):
            d = np.linalg.lstsq(A + lam * np.diag(np.diag(A) + 1e-14), -g, rcond=None)[0]
            rn = smooth_residuals(p + d, ref)
            if rn is not None and np.sum(rn ** 2) < np.sum(r ** 2):
                p, r, lam, improved = p + d, rn, max(lam / 10, 1e-14), True
                break
            lam *= 10
        if not improved or np.abs(r).max() < 1e-14:
            break
    return p, it


def jac_rank(p, config):
    r = residuals(p, config)
    J = np.empty((len(r), len(p)))
    for a in range(len(p)):
        dp = np.zeros_like(p); dp[a] = 1e-6
        J[:, a] = (residuals(p + dp, config) - residuals(p - dp, config)) / 2e-6
    s = np.linalg.svd(J, compute_uv=False)
    return int(np.sum(s > 1e-6 * s[0])), [float(v) for v in s[:20]]


def certify(C, c, config):
    cl = E15.analyse_coin(C)
    lin = [k for k in cl if k['linear']]
    zero_ok = all(k['max_slope'] <= 1e-8 for k in cl if not k['linear'])
    maxA = max(k['A'] for k in lin)
    # all nonzero band speeds over 4013 directions within 1e-8 of c
    worst = 0.0
    for k in clusters(C):
        e = np.linalg.eigvalsh(E15.H1(k['B'], E15.DIRS))
        nz = np.abs(e[np.abs(e) > 1e-6])
        if nz.size:
            worst = max(worst, float(np.abs(nz / c - 1).max()))
    n_massless = sum(k['dim'] for k in lin)   # number of linear cluster *states*; species count reported separately
    species = {ir: sum(1 for k in lin if list(k['irreps']) == [ir]) for ir in ('E1/2', 'E5/2', 'T1', 'T2', 'G3/2')}
    designated_zero_slopes = [k['max_slope'] for k in cl if k['linear'] is False and list(k['irreps'])[0] in ('T1', 'T2', 'G3/2')]
    val = E15.validate({'tuned': C})['tuned']
    ok = (maxA <= 1 + 1e-8) and (worst <= 1e-8) and zero_ok and all(v <= (1e-6 if k == 'V5_first_order' else 1e-12)
                                                                     for k, v in val.items())
    return {'certified': bool(ok), 'max_A': maxA, 'speed_rel_dev_max': worst, 'species': species,
            'designated_zero_max_slope': max(designated_zero_slopes) if designated_zero_slopes else None,
            'validation': val, 'n_linear_clusters': len(lin), 'summary': E15.coin_summary(cl)}


def main(configs):
    OUT.mkdir(parents=True, exist_ok=True)
    part = OUT / ('result.partial.json' if len(configs) == 4 else f'{configs[0]}.partial.json')
    out = json.loads(part.read_text()) if part.exists() else {}

    def save():
        part.write_text(json.dumps(out, default=E15._js))
    t0 = time.time()
    for config in configs:
        rec = out.get(config, {'restarts': {}})
        for r in range(20):
            if str(r) in rec['restarts'] and 'lm_residual' in rec['restarts'][str(r)]:
                continue
            if str(r) in rec['restarts']:                 # finished before the polish stage existed
                old = rec['restarts'][str(r)]
                p, res, it = np.array(old['p']) if 'p' in old else None, old['max_residual'], old['iterations']
            else:
                p0 = np.concatenate([x_from_seed(5000 + r), [0.4]])
                p, res, it = lm(p0, config, tol=1e-7)
            entry = {'max_residual': res, 'iterations': it, 'lm_residual': res}
            if np.isfinite(res) and 1e-10 < res < 1e-4:
                p, pit = polish(p, config)
                rr = residuals(p, config)
                if rr is not None:
                    res = float(np.abs(rr).max())
                entry.update({'max_residual': res, 'polish_iterations': pit})
            if np.isfinite(res):
                entry['c'] = 0.05 + p[48] ** 2
                entry['p'] = p.tolist()
            rec['restarts'][str(r)] = entry
            out[config] = rec
            save()
            log(config, r, 'res', res, 'it', it, 'c', entry.get('c'))
        # certify converged solutions
        if 'certified' not in rec:
            sols = []
            for r, e in rec['restarts'].items():
                if e['max_residual'] <= 1e-10:
                    p = np.array(e['p'])
                    C = coin(p[:48])
                    cert = certify(C, 0.05 + p[48] ** 2, config)
                    rank, sv = jac_rank(p, config)
                    cert.update({'restart': int(r), 'c': 0.05 + p[48] ** 2, 'jac_rank': rank, 'n_params': 49,
                                 'solution_dim': 49 - rank, 'jac_sv': sv})
                    sols.append((C, cert))
                    log(config, 'certify', r, cert['certified'], 'maxA', cert['max_A'], 'dev', cert['speed_rel_dev_max'], 'rank', rank)
            distinct = []
            for C, cert in sols:
                if cert['certified'] and all(np.abs(C - D).max() > 1e-3 for D, _ in distinct):
                    distinct.append((C, cert))
            rec['certified'] = [cert for _, cert in sols]
            rec['n_distinct_certified'] = len(distinct)
            rec['pass'] = len(distinct) >= 3 if config != 'U0' else None
            rec['best_residual'] = min(e['max_residual'] for e in rec['restarts'].values())
            out[config] = rec
            save()
            log(config, 'distinct certified', len(distinct), 'best residual', rec['best_residual'])
    if len(configs) < 4:
        log('config done', configs); return
    out['H5_nogo_pass'] = bool(out['U0']['best_residual'] > 1e-3)
    passing = [c for c in ('U1', 'U1p', 'U2') if out[c]['pass']]
    out['H5_U_pass'] = bool(passing)
    out['richest_passing'] = passing[0] if passing else None
    out['seconds'] = out.get('seconds', 0) + time.time() - t0
    (OUT / 'result.json').write_text(json.dumps({'provenance': provenance(), **out}, indent=1, default=E15._js) + '\n')
    log('saved; H5-nogo', out['H5_nogo_pass'], 'H5-U', out['H5_U_pass'], passing)


PATTERN = {'U1': {'E1/2': 2, 'E5/2': 2, 'T1': 2, 'T2': 2, 'G3/2': 4},
           'U1p': {'E1/2': 2, 'E5/2': 2, 'T1': 2, 'T2': 2, 'G3/2': 2},
           'U2': {'E1/2': 2, 'E5/2': 2, 'T1': 0, 'T2': 0, 'G3/2': 0}}


NGAP = 18 * 17 // 2


def smooth_codim(p, config):
    """rank of the equality rows of the smooth residual Jacobian (gap inequality rows excluded; note 5)."""
    ref = roles(p, config)
    r = smooth_residuals(p, ref)
    J = np.empty((len(r), len(p)))
    for a in range(len(p)):
        dp = np.zeros_like(p); dp[a] = 1e-6
        J[:, a] = (smooth_residuals(p + dp, ref) - smooth_residuals(p - dp, ref)) / 2e-6
    sv = np.linalg.svd(J[NGAP:], compute_uv=False)
    return int(np.sum(sv > 1e-6 * sv[0])), [float(v) for v in sv[:16]]


def rewrap(p):
    """same unitary, generator eigenvalues wrapped into (-pi, pi]; stays in the covariant commutant (note 5)."""
    H = np.tensordot(p[:48], BASIS, axes=1); H = (H + H.conj().T) / 2
    w, V = np.linalg.eigh(H)
    H2 = (V * np.angle(np.exp(1j * w))) @ V.conj().T
    x2 = np.array([np.vdot(G, H2).real for G in BASIS])
    return np.concatenate([x2, p[48:]])


def recertify(configs=('U1', 'U1p', 'U2')):
    """Addendum B2: stricter re-certification of every restart with registered residual <= 1e-10."""
    from e17_descriptives import kappa1
    out_f = OUT / __import__('os').environ.get('RECERT_OUT', 'recert.json')
    out = json.loads(out_f.read_text()) if out_f.exists() else {}
    for config in configs:
        f = OUT / f'{config}.partial.json'
        if not f.exists():
            continue
        rec = json.loads(f.read_text())[config]
        o = out.setdefault(config, {'solutions': {}})
        for r, e in sorted(rec['restarts'].items(), key=lambda t: int(t[0])):
            if (r in o['solutions'] and 'raw' in o['solutions'][r]) or not (e['max_residual'] <= 1e-10):
                continue
            p_raw = np.array(e['p'])
            raw_cert = certify(coin(p_raw[:48]), 0.05 + p_raw[48] ** 2, config)
            p = rewrap(p_raw)
            dC = float(np.abs(coin(p[:48]) - coin(p_raw[:48])).max())
            p, pit = polish(p, config)
            rr = residuals(p, config)
            res2 = float(np.abs(rr).max()) if rr is not None else np.inf
            C = coin(p[:48]); c = 0.05 + p[48] ** 2
            cert = certify(C, c, config)
            cl = clusters(C)
            lin = [k for k in cl if np.abs(np.linalg.eigvalsh(E15.H1(k['B'], np.eye(3)))).max() >= 1e-6]
            pattern_ok = cert['species'] == PATTERN[config]
            zero_ok = True
            for k in lin:
                e3 = np.abs(np.linalg.eigvalsh(E15.H1(k['B'], E15.DIRS)))
                nz = (e3 < 1e-6).sum(1)
                want = 1 if list(k['irreps'])[0] in VEC else 0
                zero_ok &= bool(np.all(nz == want))
            om = np.sort(np.mod([k['omega'] for k in cl], 2 * np.pi))
            gaps = np.sort(np.diff(np.concatenate([om, [om[0] + 2 * np.pi]])))
            rank, sv = smooth_codim(p, config)
            k1, prof = kappa1(C)
            om0 = np.array([k['omega'] for k in cl])
            gp = [abs(np.angle(np.exp(1j * (om0[i] - om0[j])))) for i in range(18) for j in range(i + 1, 18)]
            o['solutions'][r] = {'raw': {'residual': e['max_residual'], 'certified': raw_cert['certified'], 'validation': raw_cert['validation'],
                                         'norm_x': float(np.linalg.norm(p_raw[:48]))},
                                 'rewrap_coin_change': dC, 'norm_x': float(np.linalg.norm(p[:48])), 'polish_iterations': pit,
                                 'gaps_within_1e-6_of_0.25': int(sum(g < GAP + 1e-6 for g in gp)),
                                 'gaps_within_1e-3_of_0.25': int(sum(g < GAP + 1e-3 for g in gp)),
                                 'c': c, 'residual': res2, 'certify_original': cert['certified'],
                                 'max_A': cert['max_A'], 'speed_rel_dev_max': cert['speed_rel_dev_max'],
                                 'species': cert['species'], 'pattern_ok': bool(pattern_ok), 'zero_bands_ok': bool(zero_ok),
                                 'recertified': bool(res2 <= 1e-10 and cert['certified'] and pattern_ok and zero_ok),
                                 'codim_smooth': rank, 'codim_sv': sv, 'kappa1': k1, 'kappa_profile': prof,
                                 'gaps': gaps.tolist(), 'validation': cert['validation']}
            log('recert', config, r, 'recertified', o['solutions'][r]['recertified'], 'c', round(c, 5), 'codim', rank, 'kappa1', k1)
            out_f.write_text(json.dumps(out, default=E15._js))
        sols = [(r, v) for r, v in o['solutions'].items() if v['recertified']]
        distinct = []
        for r, v in sols:
            inv = np.array([v['c']] + v['gaps'])
            if all(np.abs(inv - d).max() > 1e-3 for _, d in distinct):
                distinct.append((r, inv))
        o['distinct_recertified'] = [r for r, _ in distinct]
        o['n_restarts_seen'] = len(rec['restarts'])
        o['max_kappa1'] = max([v['kappa1'] or 0 for _, v in sols], default=None)
        out_f.write_text(json.dumps(out, default=E15._js))
        log(config, 'distinct recertified', len(distinct), 'of', len(sols), 'max kappa1', o['max_kappa1'])


def merge():
    out = {}
    for c in CONFIGS:
        out.update(json.loads((OUT / f'{c}.partial.json').read_text()))
    (OUT / 'result.partial.json').write_text(json.dumps(out, default=E15._js))
    main(list(CONFIGS))


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'merge':
        merge()
    elif len(sys.argv) > 1 and sys.argv[1] == 'recertify':
        recertify(tuple(sys.argv[2:]) or ('U1', 'U1p', 'U2'))
    else:
        main(sys.argv[1:] or list(CONFIGS))
