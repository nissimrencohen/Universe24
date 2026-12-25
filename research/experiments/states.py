"""S1 (qca/PREREG_states.md): installed law on general integer states, sparse exact stepper. usage: states.py [check]"""
import itertools, sys, collections
import numpy as np
import gates as G, clock_cycles as C
from universe24 import model as M
TAB, F_, add = G.TAB, G.F, C.add
P = M.EDGE_POWERS; Q = M.ONSITE; QI = M.G.inverses[Q]
sub = lambda a, b: (a[0]-b[0], a[1]-b[1], a[2]-b[2])
def slots(x, c):                                    # the quartet of (x, c), slot 0 = (x, c)
    y = add(x, F_[c]); return ((x, c), (y, TAB[c][P[1]]), (x, TAB[c][P[2]]), (y, TAB[c][P[3]]))
def edge(state, inv):
    out = {}; seen = set(); fired = False
    for x, c in state:
        if (x, c) in seen: continue
        q = slots(x, c); seen.update(q); w = [state.get(s, 0) for s in q]
        for j in range(4):
            if not inv: base, z = w[j-1], w[(j+1) % 4]*w[(j+2) % 4]*(w[j]-w[j-1])
            else: base, z = w[(j+1) % 4], w[(j+2) % 4]*w[(j+3) % 4]*(w[j]-w[(j+1) % 4])
            fired |= z != 0
            if base+z: out[q[j]] = base+z
    return out, fired
def fwd(s):
    o, f = edge(s, False); return {(x, TAB[c][QI]): v for (x, c), v in o.items()}, f
def bwd(s):
    return edge({(x, TAB[c][Q]): v for (x, c), v in s.items()}, True)
def step(cur, prev):
    a, f1 = fwd(cur); b, f2 = bwd(cur)
    for k, v in b.items(): a[k] = a.get(k, 0)+v
    for k, v in prev.items(): a[k] = a.get(k, 0)-v
    return {k: v for k, v in a.items() if v}, cur, f1 or f2
def norm(cur, prev):
    pts = [x for x, c in itertools.chain(cur, prev)]; m = min(pts)
    return (frozenset((sub(x, m), c, v) for (x, c), v in cur.items()),
            frozenset((sub(x, m), c, v) for (x, c), v in prev.items())), m
def orbit(cur, prev, cap=400):
    s0, m0 = norm(cur, prev); fired = False
    for t in range(1, cap+1):
        cur, prev, f = step(cur, prev); fired |= f
        if not cur and not prev: return ('vanished',)
        if len(cur) > 60 or any(abs(v) > 50 for v in cur.values()): return ('grows',)
        s, m = norm(cur, prev)
        if s == s0: return ('cycle' if fired else 'free cycle', t, sub(m, m0))
        if t % 20 == 0:
            z = next(iter(cur or prev))[0]
            if max(sum(map(abs, sub(x, z))) for x, c in itertools.chain(cur, prev)) > 40: return ('spreads',)
    return ('open',)
def check():
    from universe24.core import Engine, State
    eng = Engine(M.coupling_tensor()); rng = np.random.default_rng(0); L = 5
    pos = [tuple(int(v) for v in np.unravel_index(n, (L,)*3)) for n in range(L**3)]
    for trial in range(30):
        x = rng.integers(-2, 3, (48, L**3)) * (rng.random((48, L**3)) < 0.3); w = rng.integers(-2, 3, (48, L**3))
        r = rng.integers(0, 6, (48, L**3))
        s = eng.step(State(L, w+1, x+1, r)); assert (s.r == r).all()
        # torus version of step()
        cur = {(p, c): int(x[c, n]) for c in range(48) for n, p in enumerate(pos) if x[c, n]}
        mod = lambda y: tuple(v % L for v in y)
        def tor(state, inv):
            out = {}; seen = set()
            for p, c in state:
                if (p, c) in seen: continue
                q = [(mod(y), d) for y, d in slots(p, c)]; seen.update(q); v = [state.get(k, 0) for k in q]
                for j in range(4):
                    o = v[j-1]+v[(j+1)%4]*v[(j+2)%4]*(v[j]-v[j-1]) if not inv else v[(j+1)%4]+v[(j+2)%4]*v[(j+3)%4]*(v[j]-v[(j+1)%4])
                    out[q[j]] = o
            return out
        a = {(p, TAB[c][QI]): v for (p, c), v in tor(cur, False).items()}
        b = tor({(p, TAB[c][Q]): v for (p, c), v in cur.items()}, True)
        got = np.array([[a.get((p, c), 0)+b.get((p, c), 0)-w[c, n] for n, p in enumerate(pos)] for c in range(48)])
        assert (got == s.b.astype(int)-1).all(), trial
    print('torus stepper = Engine on 30 random integer states; carries unchanged')
def starts():
    q = slots((0, 0, 0), 0)
    for w in itertools.product((-1, 0, 1), repeat=4):
        if sum(map(bool, w)) < 3: continue
        cur = {s: v for s, v in zip(q, w) if v}
        free = set()
        for s in cur:                                      # lone-carrier images, one step back and forward
            free |= set(bwd({s: 1})[0]) | set(fwd({s: 1})[0])
        free = sorted(free)
        yield cur, free
if __name__ == '__main__':
    if len(sys.argv) > 1: check(); sys.exit()
    tally = collections.Counter(); hits = []
    ctl = collections.Counter()
    for cur, free in starts():
        if all(v > 0 for v in cur.values()):               # control: prepared Boolean states
            ctl[orbit(cur, bwd(cur)[0])[0]] += 1
        first = next(iter(cur.values()))
        if first < 0: continue                             # x -> -x is a symmetry (all terms odd)
        for vals in itertools.product((-1, 0, 1), repeat=len(free)):
            prev = {s: v for s, v in zip(free, vals) if v}
            r = orbit(cur, prev); tally[r[0]] += 1
            if r[0] == 'cycle': hits.append((r, cur, prev))
    print('control (prepared Boolean)', dict(ctl)); print('starts', sum(tally.values()), dict(tally))
    mov = [h for h in hits if any(h[0][2])]
    print('interacting cycles', len(hits), 'moving', len(mov), 'periods', dict(collections.Counter(h[0][1] for h in hits)))
    for h in (mov[:3] or hits[:3]): print(h)
