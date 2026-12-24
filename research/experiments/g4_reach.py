"""Exact check: one carrier, any gate shift s in 0..3 chosen freely every tick (covers every rule of this form and any
number of other carriers). Is the set of reachable positions finite? usage: g4_reach.py"""
import gates as G
M = G.M
def reach(q, g0, cap=40):
    out = [[G.TAB[G.TAB[c][G.POW[s]]][M.G.inverses[q]] for s in range(4)] for c in range(48)]
    seen = {((0, 0, 0), g0)}; st = list(seen)
    while st:
        x, c = st.pop()
        for s in range(4):
            y = G.add(x, G.F[c]) if s % 2 else x
            if sum(map(abs, y)) > cap: return None
            k = (y, out[c][s])
            if k not in seen: seen.add(k); st.append(k)
    return max(sum(map(abs, x)) for x, c in seen), len(seen)
def lone_rest(q):
    c, v = 0, [0, 0, 0]
    while True:
        v = [a+b for a, b in zip(v, G.F[c])]; c = G.TAB[G.TAB[c][G.POW[1]]][M.G.inverses[q]]
        if c == 0: return v == [0, 0, 0]
fin, inf = [], []
for q in range(48):
    r = [reach(q, g) for g in range(48)]
    if all(r): fin.append(q); print('q', q, 'confined: radius', max(a for a, b in r), 'states', max(b for a, b in r))
    else: inf.append(q); assert not any(r), 'mixed'
R = [q for q in range(48) if lone_rest(q)]
print('confined q', fin, '\nlone-rest q', R, '\nconfined == lone-rest', fin == R)
