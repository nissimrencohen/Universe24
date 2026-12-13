"""A1 (qca/PREREG_D6_step7.md): isotropic spinor k^2 nulling <=> log-gas chamber maximiser; gap feasibility G*.
Usage: python a1_loggas.py -> runs/A1_loggas/result.json"""
import itertools, json, time
import numpy as np
import e17_universal_cone as E17
import e19_second_order as E19
from qca.dispersion import clusters, NPRIME

OUT = E19.RUNS / 'A1_loggas'
NZ = NPRIME[:, 2]


def log(*a):
    print(time.strftime('%H:%M:%S'), *a, flush=True)


def sector(C, spinor=True):
    cl = [k for k in clusters(C) if E19.is_spinor(k['B']) == spinor]
    B = [k['B'] for k in cl]; w = np.array([k['omega'] for k in cl])
    S = np.array([[np.linalg.norm(b1.conj().T @ (NZ[:, None] * b2)) ** 2 if i != j else 0.0
                   for j, b2 in enumerate(B)] for i, b1 in enumerate(B)])
    return S, w, B


def grad_hess(w, S):
    d = w[:, None] - w[None, :]
    with np.errstate(divide='ignore', invalid='ignore'):
        ct = np.where(S > 0, 0.5 / np.tan(d / 2), 0.0)
        cs = np.where(S > 0, -0.25 / np.sin(d / 2) ** 2, 0.0)
    g = (S * ct).sum(1)
    H = S * (-cs); np.fill_diagonal(H, (S * cs).sum(1))
    return g, H


def energy(w, S):
    d = w[:, None] - w[None, :]
    with np.errstate(divide='ignore'):
        L = np.log(np.abs(np.sin(d / 2)) + 0.0)
    iu = np.triu_indices(len(w), 1)
    return float((S[iu] * L[iu]).sum())


def maximise(order, S):
    n = len(order); w = np.empty(n)
    w[list(order)] = 2 * np.pi * np.arange(n) / n
    for it in range(200):
        g, H = grad_hess(w, S)
        g1, H1 = g[1:], H[1:, 1:]                    # fix w[0] (global shift)
        step = np.zeros(n); step[1:] = -np.linalg.solve(H1, g1)
        lam, e0 = 1.0, energy(w, S)
        pos = np.argsort(np.argsort(np.mod(w - w[0], 2 * np.pi)))
        while lam > 1e-12:
            wn = w + lam * step
            posn = np.argsort(np.argsort(np.mod(wn - wn[0], 2 * np.pi)))
            if (posn == pos).all() and energy(wn, S) >= e0 - 1e-14:
                break
            lam /= 2
        w = wn
        if np.abs(g1).max() < 1e-13:
            break
    g, _ = grad_hess(w, S)
    s = np.sort(np.mod(w, 2 * np.pi)); gaps = np.diff(np.concatenate([s, [s[0] + 2 * np.pi]]))
    return w, float(gaps.min()), float(np.abs(g[1:]).max())


def gstar(S):
    best = (-1, None, None)
    for perm in itertools.permutations(range(1, len(S))):
        w, mg, gr = maximise((0,) + perm, S)
        if mg > best[0]:
            best = (mg, gr, (0,) + perm)
    return best


def points():
    import json as J
    pts = [(s['name'], np.array(s['p'])) for s in J.loads((E19.OUT / 'starts.json').read_text())['starts']]
    for f in sorted(E19.OUT.glob('lm_tensor_*.json')):
        d = J.loads(f.read_text())
        if d['u1_residual'] <= 1e-10 and d['second_max_tensor'] <= 1e-10:
            pts.append((f.stem, np.array(d['p'])))
    import e21_closed_form as E21
    cp = E21.copies(); mats = {ir: E21.mult_single(cp[ir]['W'])[0] for ir in ('E1/2', 'E5/2', 'T1', 'T2')}
    A, B, _ = E21.mult_g(cp['G3/2']['W']); mats['G3/2'] = (A, B)
    for cfg in ('U1', 'U1p'):
        for c in (0.06, 0.1, 0.15, 0.2, 0.25, 0.3, 1 / 3 - 1e-9):
            pts.append((f'cf_{cfg}_{c:.3f}', E21.p_of(E21.build_coin(c, cfg, cp, mats), c)[0]))
    return pts


def control():
    """spinor control (amended): S.cot gradient vs independent mmat trace; equilibrium min gap in the point's own
    chamber at lm_tensor_0 (reviewer quotes ~0.093 from F52); zero pattern and row sums of S."""
    p = np.array(json.loads((E19.OUT / 'lm_tensor_0.json').read_text())['p'])
    C = E17.coin(p[:48]); S, w, B = sector(C, True)
    g, _ = grad_hess(w, S)
    tr = [np.trace(E19.mmat(B[i], w[i], [(B[j], w[j]) for j in range(len(B)) if j != i], np.array([0, 0, 1.0]))).real
          for i in range(len(B))]
    order = tuple(np.argsort(np.mod(w - w[0], 2 * np.pi)))
    _, mg, gr = maximise(order, S)
    return {'max|grad - trM|': float(np.abs(g - np.array(tr)).max()), 'max|trM|': float(np.abs(tr).max()),
            'own_chamber_eq_mingap': mg, 'own_chamber_grad': gr, 'S_rowsums': S.sum(1).tolist(),
            'S': S.tolist(), 'omega': w.tolist()}


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    ctl = control(); log('control', ctl)
    res = []; Ss = []
    for name, p in points():
        S, w, _ = sector(E17.coin(p[:48]), True)
        Ss.append(np.sort(S[np.triu_indices(8, 1)]))
        mg, gr, order = gstar(S)
        res.append({'point': name, 'Gstar': mg, 'grad_at_best': gr, 'order': order, 'rowsums': S.sum(1).tolist(), 'nzero': int((S < 1e-12).sum() // 2 - 0), 'S_conn': bool(np.all(np.linalg.eigvalsh(np.diag(S.sum(1)) - S)[1] > 1e-9))})
        log(name, 'G* %.6f grad %.1e' % (mg, gr))
    Ss = np.array(Ss); spread = float((Ss.max(0) - Ss.min(0)).max() / Ss.max())
    log('S spread (rel)', spread, 'max G*', max(r['Gstar'] for r in res))
    (OUT / 'result.json').write_text(json.dumps({'control': ctl, 'S_rel_spread': spread, 'points': res}, indent=1) + '\n')


if __name__ == '__main__':
    main()
