import os, sys; os.environ['OMP_NUM_THREADS']='1'
sys.path[:0]=['C:/Research/U24-mi-late','C:/Research/U24-mi-late/research','C:/Research/U24-mi-late/research/experiments']
import numpy as np, scipy.linalg as sl
from qca.dispersion import U_of_k
from universe24.model import TAB, G
from e17_universal_cone import coin, x_from_seed
def Rh(h):
    R=np.zeros((48,48))
    for g in range(48): R[TAB[g][h],g]=1
    return R
# covariance check of R_h against left action L_a: |g> -> |a g>
def La(a):
    M=np.zeros((48,48))
    for g in range(48): M[TAB[a][g],g]=1
    return M
h=2
print('max |[L_a, R_h]| over a:', max(np.abs(La(a)@Rh(h)-Rh(h)@La(a)).max() for a in range(48)))
H=-1j*sl.logm(coin(x_from_seed(4001))); H=(H+H.conj().T)/2
n=8; ks=2*np.pi*np.arange(n)/n; Kq=(3,1,0)
def mg(p):
    p=np.sort(np.mod(p,2*np.pi)); return np.diff(np.concatenate([p,[p[0]+2*np.pi]])).max()
for eps in (0.05,0.1,0.2):
    w,V=np.linalg.eigh(H); C=Rh(h)@((V*np.exp(1j*eps*w))@V.conj().T)
    E={}; vmax=0
    for i in range(n):
        for j in range(n):
            for l in range(n):
                E[(i,j,l)]=np.angle(np.linalg.eigvals(U_of_k(np.array([ks[i],ks[j],ks[l]]),C)))
    two=mg(np.concatenate([(E[q][:,None]+E[((Kq[0]-q[0])%n,(Kq[1]-q[1])%n,(Kq[2]-q[2])%n)][None,:]).ravel() for q in E]))
    # crude max speed: finite difference of sorted quasienergies is unreliable; use Hellmann-Feynman at random k
    rng=np.random.default_rng(0); d=1e-5
    for _ in range(20):
        k=rng.uniform(-np.pi,np.pi,3)
        for ax in range(3):
            e1=np.sort(np.angle(np.linalg.eigvals(U_of_k(k,C)))); dk=np.zeros(3); dk[ax]=d
            e2=np.sort(np.angle(np.linalg.eigvals(U_of_k(k+dk,C))))
            dv=np.abs(e2-e1)/d; dv=dv[dv<5]; vmax=max(vmax,dv.max() if len(dv) else 0)
    print(f'eps={eps}: one-particle gap {mg(np.concatenate(list(E.values()))):.3f}  two-particle K=(3,1,0)/8 gap {two:.3f} rad  crude max |dE/dk| {vmax:.3f}')
