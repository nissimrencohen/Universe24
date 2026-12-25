"""Independent exact dual certificates for the mom3 claim (no momentum_gate / mom3 imports)."""
import sys, itertools, collections, time, json
from fractions import Fraction
from multiprocessing import Pool
import numpy as np
from scipy.optimize import linprog
from scipy.linalg import qr
from scipy import sparse
from universe24.algebra.group_2o import group
G=group(); T2=G.multiplication
def rot(k,v): return tuple(sum(G.rotations[k][i][j]*v[j] for j in range(3)) for i in range(3))
EX=(1,0,0); MEX=(-1,0,0)
slots=[(0,g) for g in range(48) if rot(g,EX)==EX]+[(1,g) for g in range(48) if rot(g,EX)==MEX]
stab=[k for k in range(48) if rot(k,EX) in (EX,MEX)]
ix={s:i for i,s in enumerate(slots)}
act=[[ix[(s if rot(k,EX)==EX else 1-s, T2[k][g])] for s,g in slots] for k in stab]
assert len(slots)==16==len(stab) and sorted(a[0] for a in act)==list(range(16))
mom=[rot(g,(1,1,1)) for s,g in slots]
assert all(mom[act[n][i]]==rot(k,mom[i]) for n,k in enumerate(stab) for i in range(16))
classes=collections.defaultdict(list)
for i,(s,g) in enumerate(slots): classes[(s,mom[i])].append(i)
assert len(classes)==8 and len(set(mom))==8
SL=[act[a][0] for a in range(16)]

def build(J,deg=3,comps=(0,1,2,3)):
    """unknowns c_T, 2<=|T|<=deg; f(local v)=v0+L[v]c. returns A(Ac=0), obj g, const, L, l0"""
    n=len(J); N=1<<n
    T=[sum(1<<p for p in c) for k in range(2,deg+1) for c in itertools.combinations(range(n),k)]
    T=np.array(T); V=np.arange(N)
    L=((T[None,:]&V[:,None])==T[None,:]).astype(np.int64); l0=V&1
    words=[c for k in range(2,deg+1) for c in itertools.combinations(range(16),k)]
    X=np.zeros((len(words),16),np.int64)
    for r,c in enumerate(words): X[r,list(c)]=1
    pulls=np.stack([(X[:,[act[a][J[p]] for p in range(n)]]<<np.arange(n)).sum(1) for a in range(16)],1)  # words x 16
    W=np.array([[1,*mom[SL[a]]] for a in range(16)])
    rows=[]
    for r in comps:
        w=W[:,r]
        M=np.einsum('a,wat->wt',w,L[pulls],optimize=True)
        want=X@np.array([([1,*mom[i]])[r] for i in range(16)])
        rows.append(np.column_stack([M, want-(l0[pulls]@w)]))
    Ab=np.unique(np.vstack(rows),axis=0)
    A,b=Ab[:,:-1],Ab[:,-1]
    assert not b.any()                 # identity (c=0) conserves
    cnt=np.zeros(N,np.int64)
    for key,outs in classes.items():
        empty=X[:,outs].sum(1)==0
        for i in outs:
            a=SL.index(i)
            np.add.at(cnt,pulls[empty,a],1)
    return A, cnt@L, int(cnt@l0), L, l0

def certify(J,deg=3,comps=(0,1,2,3)):
    A,g,const,L,l0=build(J,deg,comps)
    assert const==0
    _,R,piv=qr(A.T.astype(float),mode='economic',pivoting=True)
    d=np.abs(np.diag(R)); rank=int((d>1e-8*d[0]).sum()); B=A[piv[:rank]]
    C=(L*np.where(l0==1,1,-1)[:,None]).T          # n x N : g = B^T mu + C u, u>=0
    keep=np.abs(C).sum(0)>0; C=C[:,keep]
    Aeq=sparse.csr_matrix(np.hstack([B.T,C]))
    cost=np.concatenate([np.zeros(rank),np.ones(C.shape[1])])
    res=linprog(cost,A_eq=Aeq,b_eq=g,bounds=[(None,None)]*rank+[(0,None)]*C.shape[1],method='highs-ds')
    if res.status!=0: return ('nocert',res.status)
    M=np.hstack([B.T,C])
    sup=[j for j,v in enumerate(res.x) if abs(v)>1e-9]
    z=[Fraction(float(res.x[j])).limit_denominator(5000) for j in sup]
    def ok(z):
        if any(j>=rank and v<0 for j,v in zip(sup,z)): return False
        den=1
        for v in z: den=den*v.denominator//np.gcd(den,v.denominator) if True else den
        den=int(den)
        acc=[0]*len(g)
        for j,v in zip(sup,z):
            k=v.numerator*(den//v.denominator)
            for i in np.nonzero(M[:,j])[0]: acc[i]+=k*int(M[i,j])
        return all(acc[i]==den*int(g[i]) for i in range(len(g)))
    if ok(z): return ('cert',max((v.denominator for v in z),default=1))
    return ('round_fail',0)

def primal(J,deg=3,comps=(0,1,2,3)):
    A,g,const,L,l0=build(J,deg,comps)
    res=linprog(-g.astype(float),A_ub=sparse.csr_matrix(np.vstack([L,-L])),b_ub=np.concatenate([1-l0,l0]),
        A_eq=sparse.csr_matrix(A),b_eq=np.zeros(len(A)),bounds=(None,None),method='highs')
    return res.status, None if res.x is None else const-res.fun

SETS=[(0,)+r for r in itertools.combinations(range(1,16),9)]
def one(i): return i,certify(SETS[i])
if __name__=='__main__':
    lo,hi=int(sys.argv[1]),int(sys.argv[2]); t=time.time(); c=collections.Counter(); mx=1
    with Pool(4) as pool, open('research/runs/mom3/cert.jsonl','a') as f:
        for i,(k,d) in pool.imap_unordered(one,range(lo,hi),chunksize=4):
            c[k]+=1; f.write(json.dumps([i,k,int(d)])+'\n')
            if k=='cert': mx=max(mx,d)
            if time.time()-t>1000: print('cap'); break
    print(dict(c),'max denominator',mx,'s=%.0f'%(time.time()-t))
