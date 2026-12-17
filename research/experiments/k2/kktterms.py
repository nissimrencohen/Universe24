"""KKT attribution: derivative of each dev term along min-norm direction raising each binding gap (others + c pinned)."""
import os, sys, json, numpy as np
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from dec import *
NAMES = ['dev', 'T0', 'T1', 'T2', 'diagT2', 'crossT2', 'diagJ3', 'rest', 'q_T2', 'w_T2', 'kap_T2', 'q_J3', 'w_J3', 'c2']
def terms(p):
    C = E17.coin(p[:48]); R = percluster(C); r = {x['l']: x for x in R['rows']}
    t2, j3 = r['T2'], r['T2[J3]']
    rest = R['T2'] - t2['diag'] - 2*t2['cross_half'] - j3['diag']
    return np.array([R['dev'], R['T0'], R['T1'], R['T2'], t2['diag'], 2*t2['cross_half'], j3['diag'], rest, t2['c2part'], t2['w'], t2['kap'], j3['c2part'], j3['w'], R['c2']])
f, GAP = sys.argv[1], float(sys.argv[2])
p = np.array(json.loads((N8.OUT/f).read_text())['p'])
K = N8.kernel_nogap(p)
TJ = N8.jac_dirs(terms, p, K, 1e-4)                      # (nterms, kdim)
gc = K[48, :]*2*p[48]
GI = N8.jac_dirs(N8.gaps, p, np.eye(len(p)), 1e-6) @ K
g0 = N8.gaps(p); act = np.where(g0 < GAP + 1e-4)[0]
A = np.vstack([gc[None, :], GI[act]])
Ap = np.linalg.pinv(A)
t0 = terms(p)
print(f, 'active', list(act), 'vals', dict(zip(NAMES, np.round(t0, 5))))
for i, a in enumerate(act):
    z = Ap[:, i+1]                                       # unit raise of gap a, others & c fixed
    d = TJ @ z
    print('  raise gap', a, ' '.join('%s %+.4f' % (n, x) for n, x in zip(NAMES, d)))
# also: total raise of all 4 (=Sum lam) 
z = Ap[:, 1:].sum(1); d = TJ @ z
print('  ALL', ' '.join('%s %+.4f' % (n, x) for n, x in zip(NAMES, d)))
np.save(f'../runs/k2_kkt_{GAP}.npy', np.vstack([t0, d]))
