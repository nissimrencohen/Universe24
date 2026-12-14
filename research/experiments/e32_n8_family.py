"""N8 (PREREG_D6_step8, amended): family-constrained c3 descent. Projected Gauss-Newton along the kernel K of
[tensor second order; active gaps] within the U1 tangent, then retraction onto the family (e19 lm_combined, tensor).
Run (repo venv): python e32_n8_family.py <node> -> runs/E26_tnodes/n8_<node>.json"""
import json, sys, time
import numpy as np
import e17_universal_cone as E17
import e19_second_order as E19
from e26b_continue import kernel
from e29_n6_tensor3 import c3_res, H1, OUT
from qca.dispersion import clusters


def slopes(p):
    C = E17.coin(p[:48]); z = np.array([0, 0, 1.0]); out = []
    for k in clusters(C):
        if not E19.is_spinor(k['B']) and k['dim'] == 3 and list(k['irreps'])[0] in ('T1', 'T2'):
            out.append(float(np.abs(np.linalg.eigvalsh(H1(k['B'], z))).max()))
    return sorted(out)


def state(p):
    r3 = c3_res(p); c = 0.05 + p[48] ** 2
    cl = clusters(E17.coin(p[:48])); w = np.sort(np.mod([k['omega'] for k in cl], 2 * np.pi))
    dw = np.diff(np.concatenate([w, [w[0] + 2 * np.pi]]))
    return r3, c, float(dw.min()), int(np.sum(dw < 0.25 + 1e-4)), len(cl)


def j3k(p, K, t=1e-4):
    cols = []
    for j in range(K.shape[1]):
        a, b = c3_res(p + t * K[:, j]), c3_res(p - t * K[:, j])
        if a is None or b is None:
            return None
        cols.append((a - b) / (2 * t))
    return np.array(cols).T


def retract(q):
    q2, r, n1, it, _ = E19.lm_combined(q.copy(), sectors=('tensor',), maxit=200)
    return q2, float(np.abs(r[:n1]).max()), float(np.abs(r[n1:]).max()), it


def run(i, maxit=60, delta=0.02):
    t0 = time.time()
    p = np.array(json.loads((E19.OUT / f'lm_tensor_{i}.json').read_text())['p'])
    # sanity: retract-only at z = 0 must return p
    q0, u0, t20, _ = retract(p)
    r3, c, mdw, nact, ncl = state(p)
    out = {'node': i, 'sanity_retract_move': float(np.linalg.norm(q0 - p)), 'sanity_U1': u0, 'sanity_tensor2': t20,
           'start': {'max_c3': float(np.abs(r3).max()), 'c': c, 'c3_over_c': float(np.abs(r3).max() / c)}, 'hist': []}
    print(time.strftime('%H:%M:%S'), 'N8 start', i, out['start'], 'sanity move %.1e U1 %.1e t2 %.1e' % (out['sanity_retract_move'], u0, t20), flush=True)
    status = 'maxit'
    for it in range(maxit):
        K, _ = kernel(p); J = j3k(p, K)
        if J is None:
            status = 'cone count changed in FD'; break
        z = -np.linalg.lstsq(J, r3, rcond=None)[0]
        s3 = float(np.linalg.norm(J.T @ r3) / (np.linalg.norm(J) * np.linalg.norm(r3)))
        acc = False
        while delta >= 1e-6:
            zz = z * min(1.0, delta / max(np.linalg.norm(z), 1e-300)); q = p + K @ zz
            q, u1, t2, rit = retract(q)
            st = state(q); r3n = st[0]
            ok = (r3n is not None and u1 <= 1e-10 and t2 <= 1e-10 and st[2] >= 0.25 - 1e-9 and st[4] == 18
                  and min(slopes(q)[-4:]) >= (0.05 + q[48] ** 2) / 2 and np.abs(r3n).max() < np.abs(r3).max())
            if ok:
                ret_dist = float(np.linalg.norm(q - (p + K @ zz)))
                p, r3 = q, r3n; acc = True; delta = min(2 * delta, 0.2); break
            delta /= 4
        c = 0.05 + p[48] ** 2
        row = {'it': it, 'accepted': acc, 'max_c3': float(np.abs(r3).max()), 'c': float(c), 'c3_over_c': float(np.abs(r3).max() / c),
               's3': s3, 'kernel_dim': int(K.shape[1]), 'delta': delta, 'retract_dist': ret_dist if acc else None}
        out['hist'].append(row)
        print(time.strftime('%H:%M:%S'), 'N8', i, row, flush=True)
        if not acc:
            status = 'trust region collapsed'; break
        if np.abs(r3).max() <= 1e-8:
            status = 'converged'; break
    r3, c, mdw, nact, ncl = state(p)
    out.update({'status': status, 'final': {'max_c3': float(np.abs(r3).max()), 'c': c, 'c3_over_c': float(np.abs(r3).max() / c),
                'T_slopes': slopes(p), 'min_dw': mdw, 'n_active_gaps': nact, 'n_clusters': ncl}, 'p': p.tolist(), 'secs': time.time() - t0})
    (OUT / f'n8_{i}.json').write_text(json.dumps(out, indent=1) + '\n')
    print(time.strftime('%H:%M:%S'), 'N8 DONE', i, status, out['final'], flush=True)


if __name__ == '__main__':
    run(int(sys.argv[1]))
