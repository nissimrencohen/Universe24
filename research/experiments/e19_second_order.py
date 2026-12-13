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
from qca.dispersion import clusters, NPRIME, U_of_k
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


def so_residuals(p, ref, dirs=SOLVE_DIRS):
    """smooth second-order residuals in reference-aligned bases (same gauge alignment as E17.smooth_residuals)."""
    C = E17.coin(p[:48]); cl = clusters(C)
    if len(cl) != 18:
        return None
    aligned = []
    used = set()
    for B0, w0, kind in ref:
        cand = [(i, k) for i, k in enumerate(cl) if k['dim'] == B0.shape[1] and i not in used]
        i, k = max(cand, key=lambda t: np.linalg.norm(B0.conj().T @ t[1]['B']))
        used.add(i)
        u, _, vh = np.linalg.svd(k['B'].conj().T @ B0)
        aligned.append((k['B'] @ (u @ vh), k['omega'], kind))
    res = []
    for i, (B, w, kind) in enumerate(aligned):
        if kind not in ('weyl', 'vec', 'g'):
            continue
        others = [(B2, w2) for j, (B2, w2, _) in enumerate(aligned) if j != i]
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
    return np.array(res)


def combined(p, ref1, ref2):
    r1 = E17.smooth_residuals(p, ref1)
    r2 = so_residuals(p, ref2)
    if r1 is None or r2 is None:
        return None
    return np.concatenate([r1, r2])


def lm_combined(p, maxit=400, tol=1e-12, logf=None):
    ref1 = E17.roles(p, 'U1')
    ref2 = roles_full(p)
    r = combined(p, ref1, ref2)
    lam = 1e-3
    hist = []
    for it in range(maxit):
        J = np.empty((len(r), len(p)))
        for a in range(len(p)):
            dp = np.zeros_like(p); dp[a] = 1e-6
            rp, rm = combined(p + dp, ref1, ref2), combined(p - dp, ref1, ref2)
            if rp is None or rm is None:
                return p, float(np.abs(r).max()), it, hist
            J[:, a] = (rp - rm) / 2e-6
        g, A = J.T @ r, J.T @ J
        improved = False
        for _ in range(14):
            d = np.linalg.lstsq(A + lam * np.diag(np.diag(A) + 1e-14), -g, rcond=None)[0]
            rn = combined(p + d, ref1, ref2)
            if rn is not None and np.sum(rn ** 2) < np.sum(r ** 2):
                p, r, lam, improved = p + d, rn, max(lam / 3, 1e-14), True
                break
            lam *= 10
        if it % 10 == 0:
            n1 = len(E17.smooth_residuals(p, ref1))
            hist.append((it, float(np.abs(r[:n1]).max()), float(np.abs(r[n1:]).max())))
            if logf:
                logf(it, 'first', f'{hist[-1][1]:.2e}', 'second', f'{hist[-1][2]:.2e}', 'c', round(0.05 + p[48] ** 2, 5))
        if not improved or np.abs(r).max() < tol:
            break
    return p, float(np.abs(r).max()), it, hist


def tangent_rank(p):
    """rank of the second-order Jacobian restricted to the tangent space of the U1 set at p."""
    ref1 = E17.roles(p, 'U1'); ref2 = roles_full(p)
    def jac(f):
        r0 = f(p)
        J = np.empty((len(r0), len(p)))
        for a in range(len(p)):
            dp = np.zeros_like(p); dp[a] = 1e-6
            J[:, a] = (f(p + dp) - f(p - dp)) / 2e-6
        return J
    J1 = jac(lambda q: E17.smooth_residuals(q, ref1)[E17.NGAP:])
    J2 = jac(lambda q: so_residuals(q, ref2))
    u, s, vh = np.linalg.svd(J1)
    r1 = int(np.sum(s > 1e-6 * s[0]))
    T = vh[r1:].T                                                       # tangent basis (49 - r1)
    s2 = np.linalg.svd(J2 @ T, compute_uv=False)
    r2 = int(np.sum(s2 > 1e-6 * s2[0]))
    return {'codim_first': r1, 'tangent_dim': T.shape[1], 'rank_second_on_tangent': r2,
            'sv_second': s2.tolist(), 'n_second_rows': J2.shape[0]}


def u1_starts():
    rc = json.loads((E17.OUT / 'recert.json').read_text())['U1']
    part = json.loads((E17.OUT / 'U1.partial.json').read_text())['U1']['restarts']
    return [(r, E17.polish(E17.rewrap(np.array(part[r]['p'])), 'U1')[0]) for r in rc['distinct_recertified']]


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
    if what == 'controls':
        res = {}
        for r, p in u1_starts():
            co = cone_coeffs(roles_full(p), DIRS26)
            res[f'U1_{r}'] = {k: (float(np.abs(v).max()) if v else None) for k, v in co.items()}
            log('U1', r, res[f'U1_{r}'])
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
        for r, p in u1_starts():
            res[r] = tangent_rank(p)
            log('rank', r, {k: v for k, v in res[r].items() if k != 'sv_second'}, np.round(res[r]['sv_second'][:30], 6).tolist())
        (OUT / 'rank.json').write_text(json.dumps({'provenance': provenance(), **res}, indent=1, default=E15._js) + '\n')


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2:])
