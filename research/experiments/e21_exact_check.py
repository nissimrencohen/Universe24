"""E21 exact check (R1; written by review 3, kept verbatim apart from this docstring): over Q(sqrt2), with exact fractions,
for E1/2 and for G3/2 (Sigma = sigma x 1 built from the E character), twirl(Sigma_z P N'_z P)^2 == P/9 exactly, i.e. the
multiplicity coupling of the (doubled-)Weyl operator has spectrum exactly +-1/3. SEPARATE LAW (Universe24-Q)."""
# exact Q(sqrt2) check: twirl(S_z X_z)^2 == P_G/9 and S_z^2 == lam P_G, for G3/2 (Sigma from E1/2 x E) and E1/2
from fractions import Fraction as F
import numpy as np
from universe24.model import G, TAB
from qca.dispersion import NPRIME, irreps
from qca.u24q import characters
n=48
Q=[[ (F(int(a)),F(int(b))) for a,b in qrow] for qrow in np.array(G.quaternions)]  # each comp (a,b): (a+b r2)/2
Q=[[ (a/2,b/2) for a,b in row] for row in Q]
chars=characters(); nm=[x[0] for x in irreps()]
ch={nm[i]:[(F(a),F(b)) for a,b in chars[i][1]] for i in range(8)}
def mul(x,y): return (x[0]*y[0]+2*x[1]*y[1], x[0]*y[1]+x[1]*y[0])
def add(x,y): return (x[0]+y[0],x[1]+y[1])
Z=(F(0),F(0))
# group-algebra elements as functions f: g -> Q(r2); L_f = sum f(g) L_g. Work in group algebra (convolution) to stay exact & cheap
def conv(f,h):  # (sum f(a)L_a)(sum h(b)L_b) = sum f(a)h(b) L_{ab}
    out=[Z]*n
    for a in range(n):
        if f[a]==Z: continue
        for b in range(n):
            if h[b]==Z: continue
            out[TAB[a][b]]=add(out[TAB[a][b]],mul(f[a],h[b]))
    return out
def mat(f):  # 48x48 matrix over Q(r2) of sum f(g) L_g ; L_g|x> = |g x>
    M=[[Z]*n for _ in range(n)]
    for g in range(n):
        for x in range(n): M[TAB[g][x]][x]=add(M[TAB[g][x]][x],f[g])
    return M
def mm(A,B):
    return [[ (sum((A[i][k][0]*B[k][j][0]+2*A[i][k][1]*B[k][j][1]) for k in range(n) if A[i][k]!=Z and B[k][j]!=Z),
               sum((A[i][k][0]*B[k][j][1]+A[i][k][1]*B[k][j][0]) for k in range(n) if A[i][k]!=Z and B[k][j]!=Z)) for j in range(n)] for i in range(n)]
def scal(s,A): return [[mul(s,x) for x in r] for r in A]
def run(name, d, use_E):
    P=[mul((F(d,48),F(0)),ch[name][g]) for g in range(n)]
    k=[ (mul(Q[g][3],ch['E'][g]) if use_E else Q[g][3]) for g in range(n)]
    K=conv(k,P)                      # K P (S_z = i K, real K)
    KK=conv(K,K)                     # K^2 = -lam P  -> check proportional
    # find lam: KK = mu*P
    g0=[g for g in range(n) if P[g]!=Z][0]
    # mu = KK[g0]/P[g0] in Q(r2)
    a,b=P[g0]; c,dd=KK[g0]; den=a*a-2*b*b; mu=((c*a-2*dd*b)/den,(dd*a-c*b)/den)
    ok1=all(KK[g]==mul(mu,P[g]) for g in range(n))
    Pm=mat(P); Km=mat(K)
    Nz=[[ (F(int(NPRIME[i,2])),F(0)) if i==j else Z for j in range(n)] for i in range(n)]
    X=mm(mm(Pm,Nz),Pm); SX=mm(Km,X)   # K X ;  S_z X = i K X / sqrt(-mu)
    # twirl: (1/48) sum_q L_q M L_q^T : entry [qx][qy] accumulates M[x][y]
    T=[[Z]*n for _ in range(n)]
    for q in range(n):
        for x in range(n):
            for y in range(n):
                if SX[x][y]!=Z: T[TAB[q][x]][TAB[q][y]]=add(T[TAB[q][x]][TAB[q][y]],SX[x][y])
    T=scal((F(1,48),F(0)),T)
    TT=mm(T,T)   # (i T/sqrt(-mu))^2 = -TT/(-mu) = TT/mu ; want = P/9  <=> TT == mu*P/9
    target=scal(mul(mu,(F(1,9),F(0))),Pm)
    print(name,'K^2 = mu P exactly:',ok1,' mu =',mu,'  twirl^2 == P/9 exactly:', TT==target)
run('E1/2',2,False)
run('G3/2',4,True)
