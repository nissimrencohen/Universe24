# Does the K=0 two-particle continuum {E_a(k)+E_b(-k)} cover the quasienergy circle for generic coins?
import sys, numpy as np
sys.path.insert(0, '.'); sys.path.insert(0, '..')
from qca.dispersion import U_of_k
from e17_universal_cone import coin, x_from_seed
n = 12
ks = 2*np.pi*np.arange(n)/n
for seed in (4000, 4001, 4002):
    C = coin(x_from_seed(seed))
    E = {}
    for i in range(n):
        for j in range(n):
            for l in range(n):
                k = np.array([ks[i], ks[j], ks[l]])
                E[(i,j,l)] = np.angle(np.linalg.eigvals(U_of_k(k, C)))
    pts = []
    for (i,j,l), e in E.items():
        em = E[((-i)%n, (-j)%n, (-l)%n)]
        pts.append(((e[:,None]+em[None,:] + np.pi) % (2*np.pi)) - np.pi)
    pts = np.sort(np.concatenate([p.ravel() for p in pts]))
    gaps = np.diff(np.concatenate([pts, [pts[0]+2*np.pi]]))
    single = np.sort(np.concatenate(list(E.values())))
    g1 = np.diff(np.concatenate([single, [single[0]+2*np.pi]]))
    print(f"seed {seed}: one-particle largest gap {g1.max():.4f} rad; two-particle K=0 largest gap {gaps.max():.2e} rad over {len(pts)} points")
