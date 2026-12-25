"""Exact branch and bound: every leaf closed by an integer-arithmetic dual bound < 1."""
import sys,time,json,collections
sys.path.insert(0,'research/experiments/mom3_exact'); from cert import *
S=1<<30
def prep(J,deg=3,comps=(0,1,2,3)):
    A,g,const,L,l0=build(J,deg,comps)
    _,R,piv=qr(A.T.astype(float),mode='economic',pivoting=True)
    d=np.abs(np.diag(R)); B=A[piv[:int((d>1e-8*d[0]).sum())]]
    n=len(J); cmax=np.array([2**(len(c)-1) for k in range(2,deg+1) for c in itertools.combinations(range(n),k)])
    return B,g,L,l0,cmax
def node(P,lo,hi):
    B,g,L,l0,cmax=P
    res=linprog(-g.astype(float),A_ub=sparse.csr_matrix(np.vstack([L,-L])),b_ub=np.concatenate([hi-l0,l0-lo]),
        A_eq=sparse.csr_matrix(B),b_eq=np.zeros(len(B)),bounds=list(zip(-cmax,cmax)),method='highs')
    N=len(l0)
    if res.status==2:            # infeasible: certify with a phase-1 LP
        n=len(g); I=sparse.identity(N)
        r2=linprog(np.r_[np.zeros(n),np.ones(N)],A_ub=sparse.bmat([[sparse.csr_matrix(L),-I],[sparse.csr_matrix(-L),-I]]),
            b_ub=np.concatenate([hi-l0,l0-lo]),A_eq=sparse.hstack([sparse.csr_matrix(B),sparse.csr_matrix((len(B),N))]),
            b_eq=np.zeros(len(B)),bounds=list(zip(-cmax,cmax))+[(0,None)]*N,method='highs')
        s=r2.ineqlin.marginals; s=-(s[:N]-s[N:]); mu=-r2.eqlin.marginals
        for sg in (1,-1):        # Farkas: 0 = mu B c + s(y-l0) + r c must be impossible
            si=np.rint(sg*s*S).astype(np.int64); mi=np.rint(sg*mu*S).astype(np.int64)
            r=-(B.T@mi)-L.T@si
            ub=int(np.abs(r*cmax).sum())+int(np.maximum(si*(lo-l0),si*(hi-l0)).sum())
            if ub<0: return 'pruned',None
        return 'fail',None
    assert res.status==0,res.message
    y=l0+L@res.x
    if -res.fun<1-1e-6:
        s=-(res.ineqlin.marginals[:N]-res.ineqlin.marginals[N:]); mu=-res.eqlin.marginals
        si=np.rint(s*S).astype(np.int64); mi=np.rint(mu*S).astype(np.int64)
        r=g*S-B.T@mi-L.T@si
        ub=int(np.abs(r*cmax).sum())+int(np.maximum(si*(lo-l0),si*(hi-l0)).sum())
        if ub<S: return 'pruned',None
        return 'fail',None
    return 'branch',(y,-res.fun)
def bb(i,maxnodes=20000,J=None,deg=3,comps=(0,1,2,3),cap=1e9):
    P=prep(SETS[i] if J is None else J,deg,comps); N=len(P[3]); t=time.time()
    stack=[(np.zeros(N,np.int64),np.ones(N,np.int64))]; nn=0
    while stack:
        lo,hi=stack.pop(); nn+=1
        if nn>maxnodes or time.time()-t>cap: return 'cap',nn
        k,v=node(P,lo,hi)
        if k=='fail': return 'fail',nn
        if k=='branch':
            y,val=v; frac=np.minimum(y,1-y); frac[lo==hi]=-1
            j=int(np.argmax(frac))
            if frac[j]<1e-6: return ('exchange' if val>0.5 else 'stuck'),nn
            for b in (0,1):
                l=lo.copy(); h=hi.copy(); l[j]=h[j]=b; stack.append((l,h))
    return 'proved',nn
if __name__=='__main__':
    for i in map(int,sys.argv[1:]):
        t=time.time(); print(i,bb(i),time.time()-t,flush=True)
