"""E23: R2 implementation note 4 (qca/PREREG_D6_step6.md) -- sector-split Gauss-Newton projection.

Tensor block fixed at an exact tensor solution (lm_tensor_*.json), spinor block deformed inside the spinor isotypic
generator subspace, solving U1 smooth residuals + spinor second-order residuals together (min-norm GN).
SEPARATE LAW (Universe24-Q).  Usage:
  python e23_spinor_gn.py check                 -> subspace / tensor-invariance mechanics on a generic coin
  python e23_spinor_gn.py run <sol> <j>         -> one start (j=0: own spinor block; j=1..5: perturbed)
"""
import json
import sys
import time

import numpy as np

import e17_universal_cone as E17
import e19_second_order as E19
from e19_second_order import LEFT, CEN, RUNS

OUT = RUNS / 'E23_spinor_gn'
PS = (np.eye(48) - LEFT[CEN]) / 2


def log(*a):
    print(time.strftime('%H:%M:%S'), *a, flush=True)


def spinor_subspace():
    """orthonormal basis S (48 x d) of x-directions whose generator sum_i x_i G_i is supported in the spinor block."""
    G = E17.BASIS
    gram = np.array([[np.vdot(a, b).real for b in G] for a in G])
    # x-space map: x -> spinor part P_s H(x) P_s, expressed back in x-coordinates
    proj = np.array([[np.vdot(gb, PS @ ga @ PS).real for ga in G] for gb in G])
    M = np.linalg.solve(gram, proj)          # x -> coefficients of P_s H P_s
    w, V = np.linalg.eigh((M + M.T) / 2) if np.allclose(gram, np.eye(48)) else np.linalg.eig(M)
    S = np.real(V[:, np.abs(w - 1) < 1e-8])
    S, _ = np.linalg.qr(S)
    return S, gram


def F(p, ref1, ref2):
    r1 = E17.smooth_residuals(p, ref1)
    r2 = E19.so_residuals(p, ref2, dirs=E19.SOLVE_DIRS, sectors=('spinor',))
    if r1 is None or r2 is None:
        return None
    return np.concatenate([r1, r2])


def gn(p0, S, ref1, ref2, maxit=200, h=1e-6):
    d = np.zeros(S.shape[1])
    P = lambda dd: np.concatenate([p0[:48] + S @ dd, p0[48:]])
    f = F(P(d), ref1, ref2); hist = [float(np.abs(f).max())]
    best_window = np.linalg.norm(f)
    for it in range(maxit):
        J = np.empty((len(f), len(d)))
        for a in range(len(d)):
            e = np.zeros_like(d); e[a] = h
            J[:, a] = (F(P(d + e), ref1, ref2) - F(P(d - e), ref1, ref2)) / (2 * h)
        step = -np.linalg.pinv(J, rcond=1e-8) @ f
        lam = 1.0
        while lam > 1e-4:
            fn = F(P(d + lam * step), ref1, ref2)
            if fn is not None and np.linalg.norm(fn) < np.linalg.norm(f):
                break
            lam /= 2
        else:
            break
        d = d + lam * step; f = fn; hist.append(float(np.abs(f).max()))
        if hist[-1] <= 1e-13:
            break
        if it % 20 == 19:
            if np.linalg.norm(f) > (1 - 1e-3) * best_window:
                break
            best_window = np.linalg.norm(f)
    return P(d), f, hist


def tensor_part(p, ref2):
    return E19.so_residuals(p, ref2, sectors=('tensor',))


def check():
    S, gram = spinor_subspace()
    log('gram orthonormal', np.allclose(gram, np.eye(48)), 'spinor subspace dim', S.shape[1])
    x = E17.x_from_seed(4000)
    C0 = E17.coin(x); C1 = E17.coin(x + S @ np.random.default_rng(1).normal(size=S.shape[1]) * 0.1)
    PT = np.eye(48) - PS
    log('tensor block unchanged', float(np.abs(PT @ (C1 - C0) @ PT).max()), 'spinor block changed',
        float(np.abs(PS @ (C1 - C0) @ PS).max()), 'cross blocks', float(np.abs(PT @ C1 @ PS).max()))


def run(sol, j):
    OUT.mkdir(parents=True, exist_ok=True)
    d = json.loads((E19.OUT / f'lm_tensor_{sol}.json').read_text())
    p0 = np.array(d['p'])
    S, _ = spinor_subspace()
    if j > 0:
        p0 = np.concatenate([p0[:48] + S @ (np.random.default_rng(8000 + 10 * sol + j).normal(size=S.shape[1]) * 0.05), p0[48:]])
    ref1 = E17.roles(p0, 'U1'); ref2 = E19.roles_full(p0)
    t_before = tensor_part(np.array(d['p']), E19.roles_full(np.array(d['p'])))
    p, f, hist = gn(p0, S, ref1, ref2)
    t_after = tensor_part(p, ref2)
    r26 = E19.so_residuals(p, ref2)
    res, mask = E19.so_residuals(p, ref2, with_mask=True)
    out = {'sol': sol, 'j': j, 'iterations': len(hist) - 1, 'hist': hist[::5] + hist[-1:], 'p': p.tolist(),
           'c': 0.05 + p[48] ** 2, 'F_max': float(np.abs(f).max()),
           'u1_residual': float(np.abs(E17.smooth_residuals(p, ref1)).max()),
           'second_max_spinor_26': float(np.abs(res[mask]).max()), 'second_max_tensor_26': float(np.abs(res[~mask]).max()),
           'tensor_before_max': float(np.abs(t_before).max()), 'tensor_after_max': float(np.abs(t_after).max())}
    cl = E19.clusters(E17.coin(p[:48])); om = np.array([k['omega'] for k in cl])
    out['min_gap'] = float(min(abs(np.angle(np.exp(1j * (om[a] - om[b])))) for a in range(18) for b in range(a + 1, 18)))
    log(sol, j, {k: v for k, v in out.items() if k not in ('p', 'hist')})
    (OUT / f'gn_{sol}_{j}.json').write_text(json.dumps(out, indent=1) + '\n')


if __name__ == '__main__':
    if sys.argv[1] == 'check':
        check()
    elif sys.argv[1] == 'run':
        run(int(sys.argv[2]), int(sys.argv[3]))
