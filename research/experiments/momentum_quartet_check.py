"""Every quartet word pair: momentum is conserved iff the endpoint counts swap, as in free transport."""
import itertools, numpy as np
from universe24 import model as M
from momentum_gate import rot, TAB
P = lambda g: np.array(rot(g, (1, 1, 1)))
h_inv = next(g for g in range(48) if TAB[M.EDGE_ROOT][g] == TAB[0][0]) if TAB[0][0] == 0 else M.G.inverses[M.EDGE_ROOT]
bad = 0; total = 0
for g in range(48):
    ch = [TAB[g][p] for p in M.EDGE_POWERS]
    for w, v in itertools.product(itertools.product((0, 1), repeat=4), repeat=2):
        if sum(w) != sum(v): continue
        Pin = sum(w[j]*P(ch[j]) for j in range(4))
        Pout = sum(v[j]*P(TAB[ch[j]][M.ONSITE if False else M.G.inverses[M.ONSITE]]) for j in range(4))
        swap = (v[1]+v[3] == w[0]+w[2]) and (v[0]+v[2] == w[1]+w[3])
        total += 1; bad += bool((Pin == Pout).all()) != swap
print('roots', 48, 'word pairs', total, 'violations', bad)
