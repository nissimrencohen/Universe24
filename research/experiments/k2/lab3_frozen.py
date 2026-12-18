"""read-only copy of e54 + labels, lam_c, sigma_min."""
import os, sys, json, numpy as np
sys.path.insert(0, '/home/user/Universe24/research/experiments'); sys.path.insert(0, '/home/user/Universe24/research')
os.environ.update(N36_OBJ='devc')
import e48_n36_37 as M, e32_n8_family as N8, e17_universal_cone as E17
from qca.dispersion import clusters
f, J, GAP = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
E17.GAP, N8.CMIN = GAP, 0.06
p = np.array(json.loads((N8.OUT / f).read_text())['p']); M.J = J
C = E17.coin(p[:48]); cl = sorted(clusters(C), key=lambda k: np.mod(k['omega'], 2*np.pi)); tc = M.matched(C)
labs = []
for k in cl:
    l = list(k['irreps'])[0]
    for j, t in enumerate(tc):
        if abs(np.angle(np.exp(1j*(t['omega']-k['omega'])))) < 1e-9 and list(t['irreps'])[0] == l: l += f'[J{j}]'
    labs.append(l)
n = len(cl); glab = [f'{labs[i]}|{labs[(i+1)%n]}' for i in range(n)]
dev = lambda q: M.dev_j(q, track=False)
K = N8.kernel_nogap(p)
gd = N8.jac_dirs(lambda q: np.array([dev(q)]), p, K, 1e-4)[0]
gc = K[48, :] * 2 * p[48]
GI = N8.jac_dirs(N8.gaps, p, np.eye(len(p)), 1e-6) @ K
g0 = N8.gaps(p)
print(json.dumps({'file': f, 'dev': dev(p), 'c': float(N8.cval(p)), 'kdim': K.shape[1], 'omegaJ': [float(t['omega']) for t in tc]}))
print('gaps:', [(i, glab[i], round(float(g0[i]), 7)) for i in np.argsort(g0)])
for thr in (2e-4, 1.5e-4, 1e-4):
    act = g0 < GAP + thr; A = np.vstack([gc[None, :], GI[act]])
    P = np.eye(K.shape[1]) - np.linalg.pinv(A) @ A
    lam, *_ = np.linalg.lstsq(A.T, gd, rcond=None)
    s = np.linalg.svd(A, compute_uv=False)
    print(thr, 'n', int(act.sum()), 'pg', float(np.linalg.norm(P @ gd)), 'lam_c', float(lam[0]), 'sum', float(lam[1:].sum()), 'smin', float(s[-1]), 'rank', int((s > 1e-8*s[0]).sum()))
    print('  ', [(int(i), glab[i], float(x)) for i, x in zip(np.where(act)[0], lam[1:])])
