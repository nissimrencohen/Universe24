"""Event-driven follower vs tick-by-tick simulation."""
import itertools, random, clock4 as Q, clock_cycles as C
rng = random.Random(0); S = list(Q.starts(30)); n = 0
for tau, D, c, d in rng.sample(S, 1500):
    full = lambda D, c, d: [D, (D[0], C.M.TAB[D[1]][Q.h2]), c, d]
    s = full(D, c, d); holds = 0
    for t in range(3000):
        s, h = C.step(s); holds += bool(h)
    r, H = Q.follow(D, c, d)
    assert r == 'escape' and holds == H, (tau, D, c, d, r, H, holds); n += 1
print('follower matches tick simulation on', n, 'starts')
