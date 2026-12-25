import sys,itertools; sys.path.insert(0,'research/experiments/mom3_exact'); from cert import *
# automorphisms of the regular action: sigma(a.0)=phi(a).0, momentum mapped by a linear M
A=[tuple(a) for a in act]; idx={a:n for n,a in enumerate(A)}
mul=[[idx[tuple(A[x][A[y][i]] for i in range(16))] for y in range(16)] for x in range(16)]
e=idx[tuple(range(16))]
def closure(gens,img):
    m={e:e}; q=[e]
    for x in q:
        for g,h in zip(gens,img):
            y=mul[x][g]; v=mul[m[x]][h]
            if y not in m: m[y]=v; q.append(y)
            elif m[y]!=v: return None
    return m
gens=[]
span={e}
for g in range(16):
    if g not in span:
        gens.append(g); span=set(closure(gens,gens))
Pm=np.array(mom,float)
def syms():
    out=[]
    for img in itertools.product(range(16),repeat=len(gens)):
        m=closure(gens,img)
        if m is None or len(set(m.values()))!=16: continue
        if any(m[mul[x][y]]!=mul[m[x]][m[y]] for x in range(16) for y in range(16)): continue
        s=[0]*16
        for a in range(16): s[SL[a]]=SL[m[a]]
        M=np.linalg.lstsq(Pm,Pm[s],rcond=None)[0]
        if np.allclose(Pm@M,Pm[s]) and abs(np.linalg.det(M))>1e-6: out.append(s)
    return out
def reps():
    G_=syms(); seen=set(); R=[]
    for i,J in enumerate(SETS):
        if J in seen: continue
        R.append(i); seen|={tuple(sorted(s[j] for j in J)) for s in G_}
    return G_,R
if __name__=='__main__':
    G_,R=reps(); print(len(gens),len(G_),len(R))
