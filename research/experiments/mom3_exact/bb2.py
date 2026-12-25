"""Lazy-row version of bb.py on the 762 symmetry representatives. Leaves closed by exact integer dual bounds."""
import sys,time,json,collections
sys.path.insert(0,'research/experiments/mom3_exact'); from cert import *; from sym import reps
from bb import prep, S
def node(P,lo,hi,act_):
    B,g,L,l0,cmax=P; N=len(l0); n=len(g)
    bnds=list(zip(-cmax,cmax)); lof=lo-l0; hif=hi-l0
    for phase in (2,1):
        while True:
            v=np.flatnonzero(act_); Lv=L[v]; k=len(v)
            if phase==2:
                res=linprog(-g.astype(float),A_ub=sparse.csr_matrix(np.vstack([Lv,-Lv])),b_ub=np.r_[hif[v],-lof[v]],
                    A_eq=sparse.csr_matrix(B),b_eq=np.zeros(len(B)),bounds=bnds,method='highs')
            else:
                I=sparse.identity(k); Ls=sparse.csr_matrix(Lv)
                res=linprog(np.r_[np.zeros(n),np.ones(k)],A_ub=sparse.bmat([[Ls,-I],[-Ls,-I]]),b_ub=np.r_[hif[v],-lof[v]],
                    A_eq=sparse.hstack([sparse.csr_matrix(B),sparse.csr_matrix((len(B),k))]),b_eq=np.zeros(len(B)),
                    bounds=bnds+[(0,None)]*k,method='highs')
            if res.status==2: break
            assert res.status==0,res.message
            y=L@res.x[:n]                      # y - l0
            if phase==1 and res.fun>1e-7: break
            bad=np.flatnonzero(((y>hif+1e-7)|(y<lof-1e-7))&~act_)
            if not len(bad): break
            act_[bad[:150]]=True
        if res.status!=2: break
    m=res.ineqlin.marginals
    s=np.zeros(N); s[v]=-(m[:k]-m[k:]); mu=-res.eqlin.marginals
    si=np.rint(s*S).astype(np.int64); mi=np.rint(mu*S).astype(np.int64)
    gg=g if phase==2 else 0*g
    r=gg*S-B.T@mi-L.T@si
    ub=int(np.abs(r*cmax).sum())+int(np.maximum(si*lof,si*hif).sum())
    if phase==1 and res.fun>1e-7:
        return ('pruned',None) if ub<0 else ('fail',None)
    assert phase==2
    if -res.fun<1-1e-6: return ('pruned',None) if ub<S else ('fail',None)
    return 'branch',(y+l0,-res.fun)
def bb(J,deg=3,comps=(0,1,2,3),maxnodes=5000):
    P=prep(J,deg,comps); N=len(P[3]); stack=[(np.zeros(N,np.int64),np.ones(N,np.int64))]; nn=0
    act0=np.array([bin(v).count('1')<=2 for v in range(N)])
    while stack:
        lo,hi=stack.pop(); nn+=1
        if nn>maxnodes: return 'cap',nn
        k,v=node(P,lo,hi,act0)
        if k=='fail': return 'fail',nn
        if k=='branch':
            y,val=v; frac=np.minimum(y,1-y); frac[lo==hi]=-1
            j=int(np.argmax(frac))
            if frac[j]<1e-6: return ('exchange',val) if val>0.5 else ('stuck',nn)
            for b in (0,1):
                l=lo.copy(); h=hi.copy(); l[j]=h[j]=b; stack.append((l,h))
    return 'proved',nn
def one(i):
    t=time.time(); k,nn=bb(SETS[i]); return i,k,float(nn),time.time()-t
if __name__=='__main__':
    budget=float(sys.argv[1])
    G_,R=reps(); done={}
    try:
        for l in open('research/runs/mom3/bb.jsonl'): x=json.loads(l); done[x[0]]=x[1]
    except FileNotFoundError: pass
    todo=[i for i in R if i not in done]; t=time.time()
    with Pool(4) as pool, open('research/runs/mom3/bb.jsonl','a') as f:
        for i,k,nn,s in pool.imap_unordered(one,todo):
            f.write(json.dumps([i,k,nn,round(s,1)])+'\n'); f.flush(); done[i]=k
            if time.time()-t>budget: break
    print(len(R),len(done),collections.Counter(done.values()),'s=%.0f'%(time.time()-t))
