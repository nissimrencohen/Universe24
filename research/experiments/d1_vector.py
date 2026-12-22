"""D1 follow-up: what is the conserved T1 (vector) account at kappa=0, lambda=+1?"""
import numpy as np
from d1_census import *

cols, own = columns(False)
n, basis, _ = nullspace(cols, own, (0, 0, 0), 1)
lin = np.array([[b.get(g, 0) for g in range(48)] for b in basis], float)       # one-carrier values
R = np.array(G.rotations, float)
# equivariant vectors V(g) = R_g a with every component in the span of one-carrier values
P = np.eye(48) - np.linalg.pinv(lin) @ lin
M = np.vstack([P @ R[:, i, :] for i in range(3)])
u, s, vt = np.linalg.svd(M)
sol = vt[s < 1e-9]
print('rank of one-carrier values', np.linalg.matrix_rank(lin), 'vector solutions a:', np.round(sol, 4).tolist())
a = sol[0] / np.abs(sol[0]).max()
V = R @ a
print('a', a.round(4).tolist(), 'distinct V(g):', sorted(set(map(tuple, V.round(4).tolist()))))
vel = np.array([sum(np.array(N[TAB[g][p]]) for p in range(1)) for g in range(48)])
disp = R @ np.ones(3)                                   # displacement over 3 free updates (PHYSICS.md)
print('parallel to R_g(1,1,1)?', bool(np.allclose(np.cross(V, disp), 0)),
      'labels per (V, disp):', len(set(zip(map(tuple, V.round(4)), map(tuple, disp)))))

# explicit form: M = sum_x sum_{pairs {g, zg}} R_g(1,1,1) OR(z_g, z_zg)   (checked with sector_map, not from the solver)
z = G.central
pairs = [(g, TAB[z][g]) for g in range(48) if g < TAB[z][g]]
assert len(pairs) == 24 and all(np.allclose(R[a], R[b]) for a, b in pairs)
M_of = lambda x: sum(disp[a] * (x[a] | x[b]).sum() for a, b in pairs)
P_of = lambda x: sum(disp[g] * x[g].sum() for g in range(48))
step = lambda x: np.asarray(sector_map(x + 1, L), int) - 1
rng = np.random.default_rng(7)
badM = badP = 0
for L in (3, 4, 5):
    for _ in range(100):
        x = (rng.random((48, L**3)) < rng.random()).astype(int)
        for t in range(5):
            y = step(x); badM += not np.allclose(M_of(y), M_of(x)); badP += not np.allclose(P_of(y), P_of(x)); x = y
print('1500 updates: M violations', badM, ' P violations', badP)
counts = lambda x: tuple(sum((x[a] | x[b]).sum() for a, b in pairs if tuple(disp[a]) == d) for d in sorted(set(map(tuple, disp))))
x = (rng.random((48, 64)) < .5).astype(int); L = 4
print('OR count per diagonal before/after', counts(x), counts(step(x)))
