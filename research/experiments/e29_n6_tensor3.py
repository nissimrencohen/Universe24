"""N6 (PREREG_D6_step8): third-order nulling of the tensor cone bands on the tensor-null family.
Step 1: rank of the 36 c3 residuals' directional derivatives along the kernel K at each T-node.
Usage: python e29_n6_tensor3.py rank <node_id>"""
import json, sys, time
import numpy as np
import e17_universal_cone as E17
import e19_second_order as E19
from e22_weyl_iso import band_coeffs
from e26b_continue import kernel
from qca.dispersion import clusters, H1
from e26_tnodes import OUT

DIRS3 = [np.array(d, float) / np.linalg.norm(d) for d in ([0, 0, 1], [1, 1, 0], [1, 1, 1])]


def tclusters(C):
    ks = [k for k in clusters(C) if not E19.is_spinor(k['B']) and k['dim'] == 3 and list(k['irreps'])[0] in ('T1', 'T2')]
    ks = [k for k in ks if np.abs(np.linalg.eigvalsh(H1(k['B'], np.array([0, 0, 1.0])))).max() > 0.03]   # cone (vec) clusters only (slope = c >= 0.05; vec0 slopes ~ U1 residual)
    return sorted(ks, key=lambda k: k['omega'])


def c3_res(p, info=False, r=0.02, M=16, dirs=DIRS3):
    C = E17.coin(p[:48]); out, meta = [], []
    tc = tclusters(C)
    if len(tc) != 4:
        return None
    for k in tc:
        for d in dirs:
            e = np.linalg.eigvalsh(H1(k['B'], d))
            for s in (e[0], e[2]):                      # cone bands (+-c); e[1] ~ 0 is the flat band
                co = band_coeffs(C, k['omega'], s, d, r=r, M=M)
                out.append(co[3].real); meta.append((list(k['irreps'])[0], round(float(s), 6), d.tolist(), float(abs(co[3].imag))))
    return (np.array(out), meta) if info else np.array(out)


def rank(i, t=1e-4):
    p = np.array(json.loads((E19.OUT / f'lm_tensor_{i}.json').read_text())['p'])
    t0 = time.time(); r, meta = c3_res(p, True); te = time.time() - t0
    Kb, _ = kernel(p)
    D = np.array([(c3_res(p + t * Kb[:, j]) - c3_res(p - t * Kb[:, j])) / (2 * t) for j in range(Kb.shape[1])]).T
    U, sv, _ = np.linalg.svd(D, full_matrices=False)
    rk = int(np.argmax(np.log(sv[:-1] / np.maximum(sv[1:], 1e-300))) + 1)          # largest singular-value gap (amended)
    proj = U[:, :rk] @ (U[:, :rk].T @ r)
    f = float(np.linalg.norm(r - proj) / np.linalg.norm(r))
    # helicity structure: pairs (+s,-s) per cluster/dir -> even part should vanish
    rr = r.reshape(-1, 2); even = float(np.abs(rr.sum(1) / 2).max()); odd = float(np.abs((rr[:, 1] - rr[:, 0]) / 2).max())
    res = {'node': i, 'n_T_cone': len(r) // 6, 'n_res': len(r), 'kernel_dim': Kb.shape[1], 'rank_J3K': rk, 'sv': sv.tolist(),
           'f_outside_range': f, 'max_c3': float(np.abs(r).max()), 'max_even': even, 'max_odd': odd,
           'max_imag': max(m[3] for m in meta), 'eval_secs': te, 'meta': meta}
    (OUT / f'n6_rank_{i}.json').write_text(json.dumps(res, indent=1) + '\n')
    print(time.strftime('%H:%M:%S'), i, {k: v for k, v in res.items() if k not in ('sv', 'meta')}, 'sv tail', np.round(sv[-6:], 8).tolist(), flush=True)


if __name__ == '__main__':
    if sys.argv[1] == 'rank':
        rank(int(sys.argv[2]))


def lm_step2(i, maxit=80, h=1e-4):
    """N6 step 2: LM on [smooth_residuals (gap penalty + U1); tensor second order DIRS26; 24 Re c3] from node i."""
    p = np.array(json.loads((E19.OUT / f'lm_tensor_{i}.json').read_text())['p'])
    ref1 = E17.roles(p, 'U1'); ref2 = E19.roles_full(p)

    def f(q):
        r1 = E17.smooth_residuals(q, ref1)
        r2 = E19.so_residuals(q, ref2, with_mask=True)
        if r1 is None or r2 is None:
            return None
        r2, mask = r2; r3 = c3_res(q)
        if r3 is None:
            return None
        return np.concatenate([r1, r2[~mask], r3])
    n1 = len(E17.smooth_residuals(p, ref1)); r = f(p); n2 = n1 + int((~E19.so_residuals(p, ref2, with_mask=True)[1]).sum())
    lam, hist, t0 = 1e-3, [], time.time()
    blk = lambda r: (float(np.abs(r[:n1]).max()), float(np.abs(r[n1:n2]).max()), float(np.abs(r[n2:]).max()))
    for it in range(maxit):
        J = np.empty((len(r), len(p)))
        for a in range(len(p)):
            e = np.zeros_like(p); e[a] = h
            rp, rm = f(p + e), f(p - e)
            if rp is None or rm is None:
                return finish(i, p, r, blk, hist, 'cluster count changed', t0)
            J[:, a] = (rp - rm) / (2 * h)
        g, A = J.T @ r, J.T @ J; ok = False
        for _ in range(14):
            d = np.linalg.lstsq(A + lam * np.diag(np.diag(A) + 1e-14), -g, rcond=None)[0]
            rn = f(p + d)
            if rn is not None and rn @ rn < r @ r:
                p, r, lam, ok = p + d, rn, max(lam / 3, 1e-14), True; break
            lam *= 10
        hist.append(blk(r))
        print(time.strftime('%H:%M:%S'), 'N6 node', i, 'it', it, 'U1/gap %.2e tensor2 %.2e c3 %.2e c %.4f' % (*hist[-1], 0.05 + p[48] ** 2), flush=True)
        if not ok:
            return finish(i, p, r, blk, hist, 'no decrease', t0)
        if max(hist[-1]) < 1e-11:
            return finish(i, p, r, blk, hist, 'converged', t0)
    return finish(i, p, r, blk, hist, 'maxit', t0)


def finish(i, p, r, blk, hist, status, t0):
    res = {'node': i, 'status': status, 'iters': len(hist), 'final_blocks_U1gap_tensor2_c3': blk(r), 'c': float(0.05 + p[48] ** 2),
           'hist': hist, 'p': p.tolist(), 'secs': time.time() - t0}
    (OUT / f'n6_lm_{i}.json').write_text(json.dumps(res, indent=1) + '\n')
    print(time.strftime('%H:%M:%S'), 'N6 DONE', i, status, blk(r), flush=True)


if __name__ == '__main__' and sys.argv[1] == 'lm':
    lm_step2(int(sys.argv[2]))
