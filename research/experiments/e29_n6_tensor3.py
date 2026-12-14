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
    ks = [k for k in ks if np.abs(np.linalg.eigvalsh(H1(k['B'], np.array([0, 0, 1.0])))).max() > 1e-3]   # cone (vec) clusters only
    return sorted(ks, key=lambda k: k['omega'])


def c3_res(p, info=False, r=0.02, M=16, dirs=DIRS3):
    C = E17.coin(p[:48]); out, meta = [], []
    for k in tclusters(C):
        for d in dirs:
            e = np.linalg.eigvalsh(H1(k['B'], d))
            for s in (e[0], e[2]):                      # cone bands (+-c); e[1] ~ 0 is the flat band
                co = band_coeffs(C, k['omega'], s, d, r=r, M=M)
                out.append(co[3].real); meta.append((list(k['irreps'])[0], round(float(s), 6), d.tolist(), float(abs(co[3].imag))))
    return (np.array(out), meta) if info else np.array(out)


def rank(i, t=1e-5):
    p = np.array(json.loads((E19.OUT / f'lm_tensor_{i}.json').read_text())['p'])
    t0 = time.time(); r, meta = c3_res(p, True); te = time.time() - t0
    Kb, _ = kernel(p)
    D = np.array([(c3_res(p + t * Kb[:, j]) - c3_res(p - t * Kb[:, j])) / (2 * t) for j in range(Kb.shape[1])]).T
    sv = np.linalg.svd(D, compute_uv=False); rk = int(np.sum(sv > 1e-6 * sv[0]))
    proj = D @ np.linalg.lstsq(D, r, rcond=1e-8)[0]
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
