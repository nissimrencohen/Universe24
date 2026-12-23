"""Light-clock follower vs tick-by-tick simulation (positions of all 5 carriers)."""
import itertools, random, clock4 as Q, clock_lc as L, clock_cycles as C
rng = random.Random(0); S = list(itertools.islice(L.starts(20), 0, None)); n = 0; most = 0
for tau, D1, D2, s in rng.sample(S, 1500):
    pair = lambda D: [D, (D[0], C.M.TAB[D[1]][Q.h2])]
    state = pair(D2)+pair(D1)+[s]; holds = 0
    for t in range(2000):
        state, h = C.step(state); holds += h//3
    r, H = L.follow(D2, D1, s)
    assert r == 'escape' and holds == H or r != 'escape' and holds >= 1, (tau, r, H, holds); n += 1; most = max(most, holds)
print('checked', n, 'max holds seen', most)
