import os, sys, time; os.environ.setdefault('OMP_NUM_THREADS','1')
sys.path.insert(0,'C:/Research/U24-mi-late'); sys.path.insert(0,'C:/Research/U24-mi-late/research'); sys.path.insert(0,'C:/Research/U24-mi-late/research/experiments')
import numpy as np
from qca.dispersion import U_of_k
from universe24.model import TAB
from e17_universal_cone import coin, x_from_seed
t0=time.time()
def Rh(h):
    R = np.zeros((48, 48))
    for g in range(48): R[TAB[g][h], g] = 1
    return R
flat = []
rng = np.random.default_rng(2); K = rng.uniform(-np.pi, np.pi, size=(5, 3))
for h in range(48):
    A = [np.linalg.matrix_power(U_of_k(k, Rh(h)), 2) for k in K]
    if max(np.abs(a - A[0]).max() for a in A) < 1e-9: flat.append(h)
print('flat-band group-element coins (U(k)^2 k-independent):', len(flat), flat)
h = flat[0]
e0 = np.angle(np.linalg.eigvals(U_of_k(np.zeros(3), Rh(h))))
print('distinct flat quasienergies (h=%d):' % h, np.unique(np.round(np.mod(e0, 2*np.pi), 6)))
n = 8; ks = 2*np.pi*np.arange(n)/n
def maxgap(p):
    p = np.sort(np.mod(p, 2*np.pi)); return np.diff(np.concatenate([p, [p[0]+2*np.pi]])).max()
Hgen = -1j*__import__('scipy.linalg', fromlist=['logm']).logm(coin(x_from_seed(4000)))
Hgen = (Hgen + Hgen.conj().T)/2
for eps in (0.0, 0.05, 0.2, 0.5):
    w, V = np.linalg.eigh(Hgen); C = Rh(h) @ ((V*np.exp(1j*eps*w)) @ V.conj().T)
    E = {}
    for i in range(n):
        for j in range(n):
            for l in range(n):
                E[(i,j,l)] = np.angle(np.linalg.eigvals(U_of_k(np.array([ks[i],ks[j],ks[l]]), C)))
    one = maxgap(np.concatenate(list(E.values())))
    two = maxgap(np.concatenate([(E[q][:,None] + E[((-q[0])%n,(-q[1])%n,(-q[2])%n)][None,:]).ravel() for q in E]))
    print('eps=%.2f  one-particle max gap %.3f rad   two-particle K=0 max gap %.3f rad' % (eps, one, two))
print('time %.1f s' % (time.time()-t0))
