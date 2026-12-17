"""Pinned-gradient KKT test (N89 amendment 1): usage e54_kkt_pinned.py <n8 json in OUT> <J> <GAP>. Projected |grad dev| on null([active gap rows; c row]) of the c-pinned kernel, with multipliers."""
import os, sys, json, numpy as np
sys.path.insert(0, '/home/user/Universe24/research/experiments'); sys.path.insert(0, '/home/user/Universe24/research')
os.environ.update(N36_OBJ='devc')
import e48_n36_37 as M, e32_n8_family as N8, e17_universal_cone as E17
f, J, GAP = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
E17.GAP, N8.CMIN = GAP, 0.06
p = np.array(json.loads((N8.OUT / f).read_text())['p']); M.J = J
dev = lambda q: M.dev_j(q, track=False)
K = N8.kernel_nogap(p)
gd = N8.jac_dirs(lambda q: np.array([dev(q)]), p, K, 1e-4)[0]
gc = K[48, :] * 2 * p[48]
GI = N8.jac_dirs(N8.gaps, p, np.eye(len(p)), 1e-6) @ K
g0 = N8.gaps(p); out = {'dev': dev(p), 'kernel_dim': K.shape[1], 'min_gap': float(g0.min())}
for thr in (2e-4, 1e-4):
    act = g0 < GAP + thr; A = np.vstack([gc[None, :], GI[act]])
    P = np.eye(K.shape[1]) - np.linalg.pinv(A) @ A
    lam, *_ = np.linalg.lstsq(A.T, gd, rcond=None)      # gd = A^T lam  (+ residual)
    out[f'thr{thr}'] = {'n_active': int(act.sum()), 'proj_grad': float(np.linalg.norm(P @ gd)), 'free_grad': float(np.linalg.norm(gd)),
                        'gap_multipliers': [float(x) for x in lam[1:]]}
print(json.dumps(out))
