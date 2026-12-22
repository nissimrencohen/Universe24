"""Split T2_K and c2 of cone J by the partner cluster, to test the wall envelope relation (analytic, no optimisation).
usage (from research/experiments): python k2/wall_env.py <n8 file> <J>"""
import sys, json, numpy as np
sys.path.insert(0, '.'); sys.path.insert(0, '..')
import e17_universal_cone as E17, e46_n33_axial as A, e32_n8_family as N8
from qca.dispersion import U_of_k, NPRIME, H1, clusters
p = np.array(json.loads((N8.OUT / sys.argv[1]).read_text())['p']); J = int(sys.argv[2])
C = E17.coin(p[:48]); k = A.matched(C)[J]; d = A.AX[0]
U0 = U_of_k(np.zeros(3), C); Kd = NPRIME @ d; l0 = np.exp(-1j * k['omega'])
e, W = np.linalg.eigh(H1(k['B'], d)); b = (k['B'] @ W)[:, 2]; s = e[2]
lam, V = np.linalg.eig(U0); inc = np.abs(np.angle(lam / l0)) < 1e-6
Vo, _ = np.linalg.qr(V[:, ~inc]); lo, Wo = np.linalg.eig(Vo.conj().T @ U0 @ Vo); Vo, _ = np.linalg.qr(Vo @ Wo)
lo = np.array([Vo[:, j].conj() @ U0 @ Vo[:, j] for j in range(Vo.shape[1])])
th = np.angle(lo / l0); kap = 0.5 / np.tan(th / 2); u = Vo.conj().T @ (Kd * b)
cl = list(clusters(C)); names = []
for t in th:
    m = min(cl, key=lambda c: abs(np.angle(np.exp(1j * (c['omega'] - (k['omega'] - t))))))
    names.append((round(float(t), 5), list(m['irreps'])[0]))
groups = sorted(set(names), key=lambda x: abs(x[0]))
vec = {g: Vo @ (kap * u * np.array([n == g for n in names])) for g in groups}
T = {(g, h): float(np.real(vec[g].conj() @ (Kd * vec[h]) - s * (vec[g].conj() @ vec[h])) / s) for g in groups for h in groups}
rows = []
for g in groups:
    m = np.array([n == g for n in names]); w = float(np.sum(np.abs(u[m]) ** 2)); c2 = float(np.sum(kap[m] * np.abs(u[m]) ** 2))
    rows.append((g[1], g[0], w, c2, T[g, g], sum(2 * T[g, h] for h in groups if h != g)))
print('J', J, 'c', float(s), 'T2', sum(T.values()), 'c2sum', float(sum(r[3] for r in rows)))
for r in [r for r in rows if r[2] > 1e-12]:
    print('%-5s dist %+.5f w %.3e kap_w %+.4e Tdiag %+.5f cross_all %+.5f' % r)
