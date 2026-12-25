"""Every H1 orbit type, run on the installed Engine: full torus minus the holes. usage: holes_engine.py [L]"""
import sys, itertools, collections, numpy as np
import holes as H, gates as G, clock_cycles as C
from universe24 import model as M
from universe24.core import Engine
L = int(sys.argv[1]) if len(sys.argv) > 1 else 7
eng = Engine(M.coupling_tensor())
def ix(x): return np.ravel_multi_index(tuple(v % L for v in x), (L,)*3)
def run(S, ticks):
    bits = np.ones((48, L**3), int)
    for x, c in S: bits[c, ix(x)] = 0
    s = M.prepare_occupation(L=L, occupation=bits)
    for t in range(ticks):
        s = eng.step(s); S, _ = H.step(S)
        got = {(int(g), int(n)) for g, n in zip(*np.nonzero(s.b.astype(int) == 1))}
        assert got == {(c, int(ix(x))) for x, c in S}, t
    return S
near = [(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1), (-1, 0, 0), (0, -1, 0), (0, 0, -1)]
types = {}
for d, a, b in itertools.product(near, range(48), range(48)):
    S = [((0, 0, 0), a), (d, b)]
    if S[0] == S[1]: continue
    t, drift, act, sep, _ = H.orbit(S)
    types.setdefault((t, sum(map(abs, drift)), act), []).append(S)
for k, v in sorted(types.items()):
    for S in v[::max(1, len(v)//8)][:8]: run(S, 4*k[0])
    print('type (period, |drift|, interacting ticks)', k, 'states', len(v), 'Engine agrees')
