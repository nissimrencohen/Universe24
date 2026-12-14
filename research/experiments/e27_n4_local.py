"""N4 (PREREG_D6_step8 own ideas): is spinor second-order nulling locally obstructed on the tensor-null manifold?
f = ||r_s - J_s K (J_s K)^+ r_s|| / ||r_s|| at each of the 9 T-nodes. Usage: python e27_n4_local.py <id>"""
import json, sys, time
import numpy as np
import e19_second_order as E19
from e26b_continue import kernel
from e26_tnodes import OUT


def main(i, h=1e-6):
    p = np.array(json.loads((E19.OUT / f'lm_tensor_{i}.json').read_text())['p'])
    Kb, T = kernel(p, h)
    ref2 = E19.roles_full(p)
    r, mask = E19.so_residuals(p, ref2, with_mask=True)
    rs = r[mask]
    Js = E19.jac_c(lambda q: E19.so_residuals(q, ref2), p, h)[mask]
    A = Js @ Kb
    sv = np.linalg.svd(A, compute_uv=False); rk = int(np.sum(sv > 1e-6 * sv[0]))
    proj = A @ np.linalg.lstsq(A, rs, rcond=1e-8)[0]
    f = float(np.linalg.norm(rs - proj) / np.linalg.norm(rs))
    svT = np.linalg.svd(Js @ T, compute_uv=False)
    res = {'node': i, 'h': h, 'kernel_dim': Kb.shape[1], 'n_spinor_rows': int(mask.sum()), 'rank_JsK': rk,
           'sv_JsK': sv.tolist(), 'rank_Js_on_U1_tangent': int(np.sum(svT > 1e-6 * svT[0])), 'f': f,
           'norm_rs': float(np.linalg.norm(rs)), 'max_rs': float(np.abs(rs).max())}
    (OUT / f'n4_{i}_{h:g}.json').write_text(json.dumps(res, indent=1) + '\n')
    print(time.strftime('%H:%M:%S'), i, h, 'dimK', Kb.shape[1], 'rows', int(mask.sum()), 'rank JsK', rk,
          'rank Js|T', res['rank_Js_on_U1_tangent'], 'f %.3e' % f, '|rs| %.3e' % res['norm_rs'], flush=True)


if __name__ == '__main__':
    main(int(sys.argv[1]), float(sys.argv[2]) if len(sys.argv) > 2 else 1e-6)
