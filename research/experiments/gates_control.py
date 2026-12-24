"""Controls: rotation covariance of step; escape verdicts against long tick simulation."""
import random, gates as G, clock_cycles as C
M = C.M; TAB = M.TAB; rng = random.Random(1)
def rot(k, x): return tuple(sum(M.G.rotations[k][i][j]*x[j] for j in range(3)) for i in range(3))
box = [((a, b, c), g) for a in range(-1, 2) for b in range(-1, 2) for c in range(-1, 2) for g in range(48)]
bad = n = 0
for _ in range(1500):
    S = rng.choice(list(G.pairs()))[:2]; S = list(set(S+[rng.choice(box)])); gate = rng.choice(G.GATES); k = rng.randrange(48)
    R = [(rot(k, x), TAB[k][c]) for x, c in S]
    assert sorted(G.step(R, gate, set(R))[0]) == sorted((rot(k, x), TAB[k][c]) for x, c in G.step(S, gate, set(S))[0])
    if G.run(S, gate, 300)[0] == 'escape':
        T = S; acted = []
        for t in range(400): T, a = G.step(T, gate, set(T)); acted.append(a)
        # after escape no new kind of interaction: a resting pair alone may keep acting, at a fixed node
        moving = [a for a in acted[200:]]
        rest_pair = gate[1] == 0 and len({x for x, c in T}) < len(T)
        bad += any(moving) and not rest_pair; n += 1
print('covariance ok; escapes checked', n, 'contradicted', bad)
