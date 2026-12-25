"""Reviewer's claim: with s = r T^-t, the number of doubly occupied pairs in each of the 6 classes s V4 is conserved."""
import numpy as np
from universe24 import model as M
TAB = M.TAB; inv = M.G.inverses; h = M.EDGE_ROOT; z = TAB[h][h]; T = TAB[h][inv[M.ONSITE]]
sq = {TAB[g][g] for g in range(48)}
V = [g for g in range(48) if TAB[g][g] == z]                                  # order-4 elements; V4 = Q8 / z
Q8s = []
for a in V:
    for b in V:
        H = {0}; H = {next(e for e in range(48) if all(TAB[e][x] == x for x in range(48)))}; st = list(H)
        while st:
            x = st.pop()
            for y in (a, b):
                w = TAB[x][y]
                if w not in H: H.add(w); st.append(w)
        if len(H) == 8 and all(TAB[TAB[g][k]][inv[g]] in H for g in range(48) for k in H): Q8s.append(frozenset(H))
assert len(set(Q8s)) == 1; Q8 = Q8s[0]
reps = [g for g in range(48) if g < TAB[g][z]]; rng = np.random.default_rng(1); bad = 0; steps = 0
for L in (3, 4, 5):
    for p in (0.1, 0.4, 0.6, 0.9):
        v = (rng.random((48, L**3)) < p).astype(int)+1; first = None; Tm = next(e for e in range(48) if all(TAB[e][x] == x for x in range(48)))
        for t in range(60):
            x = v-1; counts = {}
            for r in reps:
                s = TAB[r][inv[Tm]]; key = min(TAB[s][k] for k in Q8)
                counts[key] = counts.get(key, 0)+int((x[r] & x[TAB[r][z]]).sum())
            if first is None: first = counts
            bad += counts != first; steps += 1
            v = M.sector_map(v, L); Tm = TAB[Tm][T]
print('classes', len(first), 'states checked', steps, 'violations', bad)
