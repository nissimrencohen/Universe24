import os, sys; os.environ.setdefault('OMP_NUM_THREADS','1')
sys.path.insert(0,'C:/Research/U24-mi-late'); sys.path.insert(0,'C:/Research/U24-mi-late/research'); sys.path.insert(0,'C:/Research/U24-mi-late/research/experiments')
import numpy as np
from qca.dispersion import U_of_k, NVEC, LEFT
from universe24.model import G
from e17_universal_cone import coin, x_from_seed
print('distinct |n_g| components:', np.unique(np.round(np.abs(NVEC),6)))
C = coin(x_from_seed(4000)); k = np.array([0.3,-1.1,0.7])
print('max|U(k+pi(1,1,1)) + U(k)| =', np.abs(U_of_k(k+np.pi,C)+U_of_k(k,C)).max())
# generic K, per sector, n=10
Lz = LEFT[G.central]; n=10; ks=2*np.pi*np.arange(n)/n; Kv=np.array([2*np.pi*3/n, 2*np.pi*1/n, 0.0])
def spec(kk):
    w,V=np.linalg.eig(U_of_k(kk,C)); par=np.real(np.einsum('gb,gh,hb->b',V.conj(),Lz,V)); e=np.angle(w); return e[par>0], e[par<0]
def maxgap(p):
    p=np.sort(np.mod(p,2*np.pi)); return np.diff(np.concatenate([p,[p[0]+2*np.pi]])).max()
A={}; B={}
for i in range(n):
  for j in range(n):
    for l in range(n):
      kk=np.array([ks[i],ks[j],ks[l]]); A[(i,j,l)]=spec(kk); B[(i,j,l)]=spec(Kv-kk)
for a,b,nm in ((0,0,'vv'),(0,1,'vs'),(1,1,'ss')):
    pts=np.concatenate([(A[q][a][:,None]+B[q][b][None,:]).ravel() for q in A])
    print('K=(3,1,0)*2pi/10', nm, 'max gap %.2e'%maxgap(pts))
