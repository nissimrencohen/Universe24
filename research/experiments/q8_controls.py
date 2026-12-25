"""Q8-1 controls: inverse step, covariance, no swap = no binding; then disturb the bound orbits."""
import random, itertools, q8 as Q, clock_cycles as C
M, mul, Q8, F = Q.M, Q.mul, Q.Q8, Q.F
rng = random.Random(0); INV = Q.INV; H = INV[Q.h]
def inverse(state, swap, q):
    words = {}
    for x, c in state:                                     # undo turn and crossing, then undo the swap
        k = mul(mul(c, q), H); y = C.add(x, F[k]) if False else (x[0]-F[k][0], x[1]-F[k][1], x[2]-F[k][2])
        b, s = Q.block(y, k); words.setdefault(b, set()).add(s)
    out = []
    for (base, r), W in words.items():
        W = frozenset(W); W = swap.get(W, W)
        for k in W: out.append((base if k in Q.N0 else C.add(base, F[r]), mul(r, k)))
    return out
for trial in range(400):
    sw = rng.choice(Q.gates); q = rng.randrange(48); g = rng.randrange(48)
    st = list({(tuple(rng.randrange(2) for _ in range(3)), rng.randrange(48)) for _ in range(40)})
    nxt, _ = Q.step(st, sw, q)
    assert len(set(nxt)) == len(st) and set(inverse(nxt, sw, q)) == set(st)
    rot = lambda S: [(tuple(int(sum(M.G.rotations[g][i][j]*x[j] for j in range(3))) for i in range(3)), mul(g, c)) for x, c in S]
    assert set(Q.step(rot(st), {Q.L(1*0+k, W) if False else W: V for k in [0] for W, V in sw.items()}, q)[0]) == set(rot(nxt)), trial
print('inverse step and left covariance: 400 random states of 40 carriers agree')
r0 = Q.rep[0]
def startof(W): return [((0, 0, 0) if k in Q.N0 else F[r0], mul(r0, k)) for k in W]
assert all(Q.orbit(startof(W), {}, q) is None or Q.orbit(startof(W), {}, q)[2] == 0 for q in (M.ONSITE, 0) for W in Q.w[:20])
tot = stay = orb = 0; near = [(0, 0, 0), (1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]
while orb < 150:
    sw = rng.choice(Q.gates); q = rng.randrange(48); st = startof(rng.choice(sorted(sw, key=sorted)))
    if Q.orbit(st, sw, q) is None: continue
    orb += 1
    for _ in range(40):                                    # change one carrier's channel, or shift it by one node
        i = rng.randrange(3); x, c = st[i]
        p = (x, rng.randrange(48)) if rng.random() < 0.5 else (C.add(x, rng.choice(near[1:])), c)
        new = st[:i]+[p]+st[i+1:]
        if len(set(new)) < 3 or new[i] == st[i]: continue
        r = Q.orbit(new, sw, q); tot += 1
        stay += bool(r) and Q.two_way(new, sw, q, r[3])
print(f'disturbed bound orbits: {stay}/{tot} still two-way bound ({100*stay/tot:.1f}%), {orb} orbits')
