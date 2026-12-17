import json, sys, numpy as np
sys.path.insert(0,'.')
import e17_universal_cone as E17, e32_n8_family as N8
from e33_n9_sumrule import matched
from qca.dispersion import U_of_k, clusters
O=N8.OUT
P=[np.array(json.loads((O/f).read_text())['p']) for f in ('n8_n36_0+_B_devc_14.json','n8_n36_0+_B_devc_back_14.json')]
Cs=[E17.coin(q[:48]) for q in P]
for C in Cs:
    print(sorted([(round(np.mod(k['omega'],2*np.pi),4),k['dim'],tuple(k['irreps'])) for k in clusters(C)]))
T=[[t['omega'] for t in matched(C)] for C in Cs]; phi=np.mean(np.array(T[1])-np.array(T[0])); print('phi',phi, np.array(T[1])-np.array(T[0]))
def tb(C,om,kv):
    w=-np.angle(np.linalg.eigvals(U_of_k(kv,C))); out=[]
    for o in om:
        d=np.angle(np.exp(1j*(w-o))); out+=sorted(d[np.argsort(np.abs(d))[:3]])
    return np.array(out)
for name,n in (('z',np.array([0,0,1.])),('x',np.array([1.,0,0])),('111',np.ones(3)/np.sqrt(3))):
    print(name,['%.2e'%np.abs(tb(Cs[0],T[0],kk*n)-tb(Cs[1],T[1],kk*n)).max() for kk in (0,0.02,0.05,0.1,0.2,0.5)])
