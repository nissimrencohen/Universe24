import os, sys, json, numpy as np
sys.path.insert(0, '/home/user/Universe24/research/experiments/k2')
from dec import *
J = 2; NEAR = 'T2[J3]'
def terms(p):
    R = percluster(E17.coin(p[:48]), J=J); n = {x['l']: x for x in R['rows']}[NEAR]
    return np.array([R['dev'], R['T1'], R['T2'], n['diag'], 2*n['cross_half'], R['T2']-n['diag']-2*n['cross_half']])
f, GAP = sys.argv[1], float(sys.argv[2])
E17.GAP, N8.CMIN = GAP, 0.06
p = np.array(json.loads((N8.OUT/f).read_text())['p']); K = N8.kernel_nogap(p)
TJ = N8.jac_dirs(terms, p, K, 1e-4); gc = K[48, :]*2*p[48]
GI = N8.jac_dirs(N8.gaps, p, np.eye(len(p)), 1e-6) @ K; g0 = N8.gaps(p)
act = np.where(g0 < GAP + 2e-4)[0]; A = np.vstack([gc[None, :], GI[act]])
GI_SEL = tuple(int(x) for x in os.environ["GRP"].split(",")); grp = [i for i in range(len(act)) if act[i] in GI_SEL]; assert len(grp) == 3, grp
e = np.zeros(A.shape[0]); e[[i+1 for i in grp]] = 1
z0 = np.linalg.pinv(A) @ e; d0 = TJ @ z0
assert abs(d0[0] - 3*float(os.environ['LAM'])) < 1e-3, ('min-norm dev != 3*lam', d0[0])
print(f, 'dimK', K.shape[1], 'nact', len(act), 'minnorm', np.round(d0,4), 'Nnet %.4f' % (d0[3]+d0[4]))
# null space basis of A
u,s,vh = np.linalg.svd(A); r = int(np.sum(s>1e-10*s[0])); Nb = vh[r:].T
Pn = TJ @ Nb  # term gradients projected on null space
print(' null dim', Nb.shape[1], '|P_null grad|:', ' '.join('%.3f'%x for x in np.linalg.norm(Pn,axis=1)), ' N_net: %.4f' % np.linalg.norm(Pn[3]+Pn[4]))
print(' |z0| %.3f' % np.linalg.norm(z0))
rng = np.random.default_rng(1)
for c in (9, 100):
    out = []
    for trial in range(400):
        w = np.exp(rng.uniform(-np.log(np.sqrt(c)), np.log(np.sqrt(c)), K.shape[1]))
        Q, _ = np.linalg.qr(rng.normal(size=(K.shape[1], K.shape[1]))); Mi = Q @ np.diag(1/w) @ Q.T
        z = Mi @ A.T @ np.linalg.solve(A @ Mi @ A.T, e); out.append(TJ @ z)
    out = np.array(out); N = out[:,3]+out[:,4]
    print(' cond<=%d: dev %.4f..%.4f T1 %.3f..%.3f diag %.3f..%.3f cross %.3f..%.3f rest %.3f..%.3f | Nnet min %.4f p5 %.4f med %.4f p95 %.4f max %.4f sd %.4f' % (c,
      out[:,0].min(), out[:,0].max(), out[:,1].min(), out[:,1].max(), out[:,3].min(), out[:,3].max(), out[:,4].min(), out[:,4].max(), out[:,5].min(), out[:,5].max(),
      N.min(), *np.percentile(N,[5,50,95]), N.max(), N.std()))
np.save(os.path.join("/home/user/Universe24/research/runs/E26_tnodes/gauge", 'g_%s.npy' % f[:-5]), dict(TJ=TJ, A=A, act=act, K=K, p=p), allow_pickle=True)
