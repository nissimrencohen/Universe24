"""KKT attribution for cluster J (env JJ) with near cluster label NEAR: dSigma-lambda split into terms."""
import os, sys, json, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dec import *
J = int(os.environ['JJ']); NEAR = os.environ['NEAR']
NAMES = ['dev', 'T1', 'T2', 'diagN', 'crossN', 'restT2', 'q_N', 'w_N', 'kap_N']
def terms(p):
    R = percluster(E17.coin(p[:48]), J=J); n = {x['l']: x for x in R['rows']}[NEAR]
    return np.array([R['dev'], R['T1'], R['T2'], n['diag'], 2*n['cross_half'], R['T2']-n['diag']-2*n['cross_half'], n['c2part'], n['w'], n['kap']])
f, GAP = sys.argv[1], float(sys.argv[2])
E17.GAP, N8.CMIN = GAP, 0.06
p = np.array(json.loads((N8.OUT/f).read_text())['p']); K = N8.kernel_nogap(p)
TJ = N8.jac_dirs(terms, p, K, 1e-4); gc = K[48, :]*2*p[48]
GI = N8.jac_dirs(N8.gaps, p, np.eye(len(p)), 1e-6) @ K; g0 = N8.gaps(p)
act = np.where(g0 < GAP + 2e-4)[0]; A = np.vstack([gc[None, :], GI[act]])
gd = TJ[0]; lam, *_ = np.linalg.lstsq(A.T, gd, rcond=None)
pos = [i for i in range(len(act)) if lam[i+1] > 1e-6]
z = np.linalg.pinv(A)[:, [i+1 for i in pos]].sum(1)       # raise all lambda>0 gaps together
d = TJ @ z; t0 = terms(p)
Ap = np.linalg.pinv(A); grp = {}
for i in pos: grp.setdefault(round(float(lam[i+1]), 3), []).append(i)
for key, ii in sorted(grp.items()):
    dz = TJ @ Ap[:, [i+1 for i in ii]].sum(1)
    print('  group lam/gap %.4f gaps %s :' % (key, [int(act[i]) for i in ii]), ' '.join('%s %+.4f' % x for x in zip(NAMES, dz)))
print(f, 'J', J, 'NEAR', NEAR, 'lam', np.round(lam[1:], 4), 'Sum', round(float(lam[1:].sum()), 4))
print('  vals ', ' '.join('%s %+.5f' % x for x in zip(NAMES, t0)))
print('  dALL ', ' '.join('%s %+.4f' % x for x in zip(NAMES, d)))
