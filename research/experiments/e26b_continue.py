"""T-nodes continuation check (PREREG_D6_step8 amendment): from lm_tensor_0, step t along kernel directions of
[tensor second-order; active gaps] within the U1 tangent, re-solve (e19 LM, tensor), report off-tangent distance.
Usage: python e26b_continue.py <dir_index> <t> -> runs/E26_tnodes/cont_<d>_<t>.json"""
import json, sys, time
import numpy as np
import e17_universal_cone as E17
import e19_second_order as E19
from e26_tnodes import gap_rows, OUT


def kernel(p, h=1e-6):
    ref1 = E17.roles(p, 'U1'); ref2 = E19.roles_full(p)
    r1, T = E19.first_tangent(p, ref1, h)
    _, mask = E19.so_residuals(p, ref2, with_mask=True)
    J2 = E19.jac_c(lambda q: E19.so_residuals(q, ref2), p, h)[~mask]
    fg, _ = gap_rows(p); Jg = E19.jac_c(fg, p, h)
    J = np.vstack([J2, Jg]) @ T
    u, s, vh = np.linalg.svd(J); r = int(np.sum(s > 1e-6 * s[0]))
    return T @ vh[r:].T, T                                  # orthonormal kernel basis in p-space (T orthonormal)


def main(di, t):
    p0 = np.array(json.loads((E19.OUT / 'lm_tensor_0.json').read_text())['p'])
    Kb, T = kernel(p0)
    v = Kb @ np.random.default_rng(100 + di).normal(size=Kb.shape[1]); v /= np.linalg.norm(v)
    q0 = p0 + t * v
    q, r, n1, it, _ = E19.lm_combined(q0.copy(), sectors=('tensor',), maxit=200)
    d = q - p0; off = d - Kb @ (Kb.T @ d)
    res = {'dir': di, 't': t, 'iters': it, 'res_first': float(np.abs(r[:n1]).max()), 'res_tensor': float(np.abs(r[n1:]).max()),
           'move_from_step': float(np.linalg.norm(q - q0)), 'off_kernel': float(np.linalg.norm(off)), 'kernel_dim': Kb.shape[1],
           'c': float(0.05 + q[48] ** 2)}
    (OUT / f'cont_{di}_{t:g}.json').write_text(json.dumps(res, indent=1) + '\n')
    print(time.strftime('%H:%M:%S'), json.dumps(res), flush=True)


if __name__ == '__main__':
    main(int(sys.argv[1]), float(sys.argv[2]))
