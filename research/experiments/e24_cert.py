"""E24: independent bar-(b) certification for R2 (amendment 4a, qca/PREREG_D6_step6.md).

Riesz-projector Cauchy extraction: for each cone cluster (B0, w0) and direction khat, on t = r e^{i th}:
  Q(t) spectral projector of U(t) onto the cluster's eigenvalues, X(t) = (B0^+ Q B0)^{-1} B0^+ U Q B0,
  H_eff(t) = i log(e^{i w0} X(t)); Taylor matrices H1, H2 by FFT; band k^2 coefficients = eig(P H2 P) on the
  spectral subspaces P of H1.  Does NOT use the second-order formula (mmat) -- only U(k) itself.
SEPARATE LAW (Universe24-Q).  Usage: python e24_cert.py controls
"""
import json
import sys
import time

import numpy as np

import e17_universal_cone as E17
import e19_second_order as E19
from e22_weyl_iso import U_c
from e17_descriptives import DIRS26

OUT = E19.RUNS / 'E24_cert'


def log(*a):
    print(time.strftime('%H:%M:%S'), *a, flush=True)


def _logm(X):
    mu, V = np.linalg.eig(X)
    return V @ np.diag(np.log(mu)) @ np.linalg.inv(V)


def heff_taylor(C, B0, w0, khat, r, M=32, win=0.1, nmax=2):
    th = 2 * np.pi * np.arange(M) / M
    d = B0.shape[1]
    Hs = np.empty((M, d, d), complex)
    for j, t in enumerate(r * np.exp(1j * th)):
        U = U_c(t * khat, C)
        lam, V = np.linalg.eig(U)
        w = 1j * np.log(lam * np.exp(1j * w0))               # w - w0 (complex)
        sel = np.where(np.abs(w) < win)[0]
        if len(sel) != d:
            raise RuntimeError(f'cluster window holds {len(sel)} != {d} eigenvalues')
        Vi = np.linalg.inv(V)
        Q = V[:, sel] @ Vi[sel, :]
        A = B0.conj().T @ Q @ B0
        X = np.linalg.solve(A, B0.conj().T @ U @ Q @ B0)
        Hs[j] = 1j * _logm(np.exp(1j * w0) * X)
    co = np.fft.fft(Hs, axis=0) / M
    return [co[n] / r ** n for n in range(nmax + 1)]


def band_a(C, B0, w0, khat, r, tol_s=1e-6):
    """list of (s, a) for every band of the cluster: s = first-order slope, a = k^2 coefficient."""
    H0, H1, H2 = heff_taylor(C, B0, w0, khat, r)
    s, V = np.linalg.eig(H1)
    Vi = np.linalg.inv(V)
    out = []
    done = np.zeros(len(s), bool)
    for i in range(len(s)):
        if done[i]:
            continue
        grp = np.where(np.abs(s - s[i]) < tol_s)[0]; done[grp] = True
        blk = Vi[grp, :] @ H2 @ V[:, grp]
        for a in np.linalg.eigvals(blk):
            out.append((float(np.real(s[i])), complex(a)))
    return sorted(out, key=lambda x: (x[0], x[1].real)), float(np.abs(H0).max())


def certify(p, dirs=DIRS26, radii=(0.01, 0.02), kinds=('weyl', 'vec', 'g')):
    """returns per-band max |a| over cone bands, radius agreement, and descriptives for flat bands."""
    C = E17.coin(p[:48]); roles = E19.roles_full(p)
    amax, rdiff, flat, imag = 0.0, 0.0, 0.0, 0.0
    for B0, w0, kind in roles:
        if kind not in kinds:
            continue
        for kh in dirs:
            res = [band_a(C, B0, w0, kh, r)[0] for r in radii]
            for (s1, a1), (s2, a2) in zip(*res):
                rdiff = max(rdiff, abs(a1 - a2)); imag = max(imag, abs(a1.imag))
                if abs(s1) > 1e-6:
                    amax = max(amax, abs(a1))
                else:
                    flat = max(flat, abs(a1))
    return {'cone_a_max': amax, 'radius_diff': rdiff, 'flat_a_max_descr': flat, 'imag_max': imag}


def formula_bands(roles, i, khat):
    """the E19 formula's band values for cluster i (control only)."""
    B, w, kind = roles[i]
    sp = E19.is_spinor(B)
    others = [(B2, w2) for j, (B2, w2, _) in enumerate(roles) if j != i and E19.is_spinor(B2) == sp]
    Mm = E19.mmat(B, w, others, khat); h = E19.h_of(B, khat)
    e, V = np.linalg.eigh(h)
    out = []
    i = 0
    while i < len(e):
        grp = [j for j in range(len(e)) if abs(e[j] - e[i]) < 1e-6]
        blk = V[:, grp].conj().T @ Mm @ V[:, grp]
        out += [(float(e[i]), complex(a)) for a in np.linalg.eigvalsh(blk)]
        i = grp[-1] + 1
    return sorted(out, key=lambda x: (x[0], x[1].real))


def controls():
    OUT.mkdir(parents=True, exist_ok=True)
    st = json.loads((E19.OUT / 'starts.json').read_text())['starts']
    pts = [('C1_start0', np.array(st[0]['p'])), ('C2_lm_tensor_0', np.array(json.loads((E19.OUT / 'lm_tensor_0.json').read_text())['p']))]
    rep = {}
    for name, p in pts:
        C = E17.coin(p[:48]); roles = E19.roles_full(p)
        worst, maxa, maxa_t, rd = 0.0, 0.0, 0.0, 0.0
        for i, R in enumerate(roles):
            B0, w0, kind = R
            if kind not in ('weyl', 'vec', 'g'):
                continue
            for kh in E19.SOLVE_DIRS:
                c1, _ = band_a(C, B0, w0, kh, 0.01); c2, _ = band_a(C, B0, w0, kh, 0.02)
                f = formula_bands(roles, i, kh)
                for (sa, aa), (sb, ab), (sf, af) in zip(c1, c2, f):
                    assert abs(sa - sf) < 1e-8, (sa, sf)
                    if abs(sf) > 1e-6:
                        worst = max(worst, abs(aa - af)); rd = max(rd, abs(aa - ab)); maxa = max(maxa, abs(af))
                        if not E19.is_spinor(B0):
                            maxa_t = max(maxa_t, abs(aa))
        rep[name] = {'max_|cauchy-formula|_cone': worst, 'radius_diff': rd, 'max_|a|_formula_cone': maxa, 'max_|a|_cauchy_tensor_cone': maxa_t}
        log(name, rep[name])
    (OUT / 'controls.json').write_text(json.dumps(rep, indent=1) + '\n')


if __name__ == '__main__':
    if sys.argv[1] == 'controls':
        controls()
