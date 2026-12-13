# Reviewer check: is the two-particle continuum gapless inside each z-parity sector, at K=0 and K=(pi,pi,pi)?
import os, sys, time
os.environ.setdefault('OMP_NUM_THREADS', '1')
import numpy as np
sys.path.insert(0, 'C:/Research/U24-mi-late'); sys.path.insert(0, 'C:/Research/U24-mi-late/research'); sys.path.insert(0, 'C:/Research/U24-mi-late/research/experiments')
from qca.dispersion import U_of_k, LEFT
from universe24.model import G
from e17_universal_cone import coin, x_from_seed
t0 = time.time()
Lz = LEFT[G.central]
C = coin(x_from_seed(4000))
k = np.array([0.3, -1.1, 0.7]); U = U_of_k(k, C)
print('||[Lz,U(k)]|| =', np.abs(Lz @ U - U @ Lz).max())
Pv, Ps = (np.eye(48) + Lz) / 2, (np.eye(48) - Lz) / 2
n = 10
ks = 2 * np.pi * np.arange(n) / n
E = {}
for i in range(n):
    for j in range(n):
        for l in range(n):
            U = U_of_k(np.array([ks[i], ks[j], ks[l]]), C)
            w, V = np.linalg.eig(U)
            par = np.real(np.einsum('gb,gh,hb->b', V.conj(), Lz, V)) / np.real(np.einsum('gb,gb->b', V.conj(), V))
            e = np.angle(w)
            E[(i, j, l)] = (e[par > 0], e[par < 0])
def maxgap(p):
    p = np.sort(np.mod(p, 2 * np.pi)); return np.diff(np.concatenate([p, [p[0] + 2 * np.pi]])).max()
for s, nm in ((0, 'vector'), (1, 'spinor')):
    print(nm, 'bands per k:', len(E[(1, 2, 3)][s]), ' one-particle max gap', round(maxgap(np.concatenate([v[s] for v in E.values()])), 4))
for Kn, Kidx in (('K=0', (0, 0, 0)), ('K=pi', (n // 2,) * 3)):
    for a, b, nm in ((0, 0, 'vv'), (0, 1, 'vs'), (1, 1, 'ss')):
        pts = []
        for (i, j, l), e in E.items():
            em = E[((Kidx[0] - i) % n, (Kidx[1] - j) % n, (Kidx[2] - l) % n)]
            pts.append((e[a][:, None] + em[b][None, :]).ravel())
        pts = np.concatenate(pts)
        print(Kn, nm, 'points', pts.size, 'max gap %.2e' % maxgap(pts))
print('time %.1f s' % (time.time() - t0))
