"""Controls for the 4-carrier proof: the no-rejoin lemma on all held states, and the solver on planted solutions."""
import random, clock4 as Q, clock_cycles as C, importlib.util, contextlib, io
with contextlib.redirect_stdout(io.StringIO()): import clock4_all_tau as A
n = 0
for t in C.triples():
    pos = [p[0] for p in t]
    a, b = next((a, b) for a in range(3) for b in range(a+1, 3) if pos[a] == pos[b])
    assert Q.meet(t[a], t[3-a-b]) == 0 and Q.meet(Q.held(t[a]), Q.held(t[3-a-b])) is None; n += 1
rng = random.Random(0); bad = 0
for _ in range(3000):
    u, w, d0 = (tuple(rng.randrange(-3, 4) for _ in range(3)) for _ in range(3)); m, k = rng.randrange(50), rng.randrange(50)
    nn = tuple(d0[i]+m*u[i]+k*w[i] for i in range(3)); r = A.solve(d0, u, w, nn)
    bad += not (r == 'infinite' or (m, k) in r)
print('held states', n, 'all: meet before hold, never after; solver misses', bad)
