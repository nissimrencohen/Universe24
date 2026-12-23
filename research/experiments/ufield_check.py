"""Falsification test of C1, C2, C4 on the installed Engine (qca/PREREG_clocks.md, general claim)."""
import numpy as np
from universe24 import model as M
from universe24.core import Engine
TAB = M.TAB; h2 = TAB[M.EDGE_ROOT][M.EDGE_ROOT]; E = [TAB[g][M.TURN] for g in range(48)]
eng = Engine(M.coupling_tensor()); rng = np.random.default_rng(0)
def classes(bits): return bits | bits[[TAB[g][h2] for g in range(48)]], bits & bits[[TAB[g][h2] for g in range(48)]]
def free(u, L):
    out = np.zeros_like(u); xyz = np.array(np.unravel_index(np.arange(L**3), (L,)*3))
    for g in range(48):
        to = np.ravel_multi_index(tuple((xyz[k]+M.FRAMES[g][k]) % L for k in range(3)), (L,)*3)
        out[E[g], to] = u[g]
    return out
V = [tuple(int(sum(M.G.rotations[g][i])) for i in range(3)) for g in range(48)]
runs = steps = holds = 0
for L in (3, 4, 5, 7):
    for p in (0.1, 0.35, 0.5, 0.7, 0.9):
        bits = (rng.random((48, L**3)) < p).astype(int)
        s = M.prepare_occupation(L=L, occupation=bits)
        u0, _ = classes(s.b.astype(int)-1); pred = u0
        counts = lambda u: {v: int(u[[g for g in range(48) if V[g] == v]].sum()) for v in set(V)}
        c0 = counts(u0)
        for t in range(120):
            old = s.b.astype(int)-1
            s = eng.step(s); new = s.b.astype(int)-1; pred = free(pred, L); steps += 1
            u, _ = classes(new)
            assert (u == pred).all(), (L, p, t); assert counts(u) == c0
            for q in M.edge_quartets(L):
                if t % 40 == 0: holds += sum(old[g, n] for g, n in q) == 3
        runs += 1
# C4: filled background, w = doubled classes
for trial in range(20):
    L = 5; bits = np.zeros((48, L**3), int)
    reps = [g for g in range(48) if g < TAB[g][h2]]; bits[reps] = 1
    for _ in range(1+trial):
        bits[TAB[int(rng.choice(reps))][h2], rng.integers(L**3)] = 1
    s = M.prepare_occupation(L=L, occupation=bits)
    _, w = classes(s.b.astype(int)-1)
    for t in range(100):
        s = eng.step(s); w = w[[TAB[g][M.ONSITE] for g in range(48)]]
        assert (classes(s.b.astype(int)-1)[1] == w).all(), (trial, t)
a = next(g for g in range(48) if all(TAB[x][g] == TAB[x][M.G.inverses[M.ONSITE]] for x in range(48)))
e = next(g for g in range(48) if all(TAB[x][g] == x for x in range(48)))
k, g = 1, a
while g not in (e, h2): g = TAB[g][a]; k += 1
print('C1,C2 hold in', runs, 'runs,', steps, 'Engine steps; 3-quartets sampled', holds, '; C4 holds in 20 runs; class period of a resting point', k)
