"""Positive control with momentum kept: one end's 8 bits, all degrees. A head-on exchange must be found."""
import itertools, numpy as np, mf_milp as s
m, J = s.m, s.J
V = tuple(i for i, l in enumerate(m.labels) if l[0] == 0)
monos = [c for d in range(9) for c in itertools.combinations(V, d)]
rows = {}
C_entries = []
for a in range(16):
    c = m.PERM[a][0]; weight = [1, *m.P[c]]
    for j, mono in enumerate(monos):
        t = tuple(sorted(int(m.PERM[a][i]) for i in mono))
        for r in range(4):
            C_entries.append((rows.setdefault((r, t), len(rows)), j, weight[r]))
C = np.zeros((len(rows), len(monos)))
for i, j, v in C_entries:
    C[i, j] += v
u, sv, vt = np.linalg.svd(C, full_matrices=False)
B = vt[sv < 1e-9 * sv[0]].T
pts = np.array([[(w >> i) & 1 for i in range(8)] for w in range(256)])
E = np.stack([pts[:, [V.index(v) for v in c]].prod(1) if c else np.ones(256) for c in monos], 1) @ B
Q = np.linalg.svd(E, full_matrices=False)[0][:, :np.linalg.matrix_rank(E)]
w0 = pts[:, 0].astype(float)
empty = (pts[:, 0] == 0) & (pts[:, V.index(s.Zb[0])] == 0)
N = 256
from scipy.optimize import milp, LinearConstraint, Bounds
d = Q.shape[1]
res = milp(np.r_[np.zeros(d), -empty.astype(float)], constraints=LinearConstraint(np.hstack([Q, -np.eye(N)]), -w0, -w0),
           bounds=Bounds(np.r_[np.full(d, -np.inf), np.zeros(N)], np.r_[np.full(d, np.inf), np.ones(N)]),
           integrality=np.r_[np.zeros(d), np.ones(N)], options={'time_limit': 100})
print(f'control momentum kept, 8 bits, any degree: dim={d} status={res.status} fills={None if res.x is None else round(-res.fun)}')
