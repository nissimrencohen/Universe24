"""Q8-1 after review: no carrier subset may evolve alone even ignoring the g / zg label. Control: 4-slot quartet gates."""
import itertools, collections
import q8 as Q, gates as G, clock_cycles as C
M, TAB, mul, F = Q.M, Q.TAB, Q.mul, Q.F
z = mul(Q.h, Q.h)
def proj(st): return collections.Counter((x, min(c, mul(c, z))) for x, c in st)
def independent(start, step, period):
    """True if no proper subset, evolved alone, stays inside the whole modulo the pair label (resting orbits, 24 periods)."""
    st = list(start); hist = [proj(st)]
    for t in range(1, period): st = step(st); hist.append(proj(st))
    for k in range(1, len(start)):
        for A in itertools.combinations(start, k):
            a = list(A)
            for t in range(1, 24*period+1):
                a = step(a)
                if not proj(a) <= hist[t % period]: break
            else: return False
    return True
def recur(start, step, cap=3000):
    s0, m0 = C.norm(start); st = list(start)
    for t in range(1, cap+1):
        st = step(st); s, m = C.norm(st)
        if s == s0: return t, m != m0
        if t % 50 == 0 and max(sum(abs(a-b) for a, b in zip(x, st[0][0])) for x, c in st) > 60: return None
def count(cases):
    n = collections.Counter(); qs = set()
    for start, step, q in cases:
        r = recur(start, step)
        if r and independent(start, step, r[0]): n['moving' if r[1] else 'resting'] += 1; qs.add(q)
    return dict(n), len(qs), M.ONSITE in qs
r0 = Q.rep[0]
def q8_cases():
    for sw in Q.gates:
        for q in range(48):
            for W in sorted(sw, key=sorted):
                start = [((0, 0, 0) if k in Q.N0 else F[r0], mul(r0, k)) for k in W]
                yield start, (lambda s, sw=sw, q=q: Q.step(s, sw, q)[0]), q
outs = [[[TAB[TAB[c][G.POW[s]]][M.G.inverses[q]] for s in range(4)] for c in range(48)] for q in range(48)]
def qstep(s, gate, q):
    G.OUT = outs[q]; return G.step(s, gate, set(s))[0]
def quartet_cases():
    slots = [((0, 0, 0) if j % 2 == 0 else F[0], TAB[0][G.POW[j]]) for j in range(4)]
    for gate in G.GATES:
        for q in range(48):
            for W in itertools.combinations(slots, 3):
                yield list(W), (lambda s, gate=gate, q=q: qstep(s, gate, q)), q
print('4-slot quartet gates, 3 carriers (orbits, turns q, installed q):', count(quartet_cases()))
print('8-slot swap gates,   3 carriers (orbits, turns q, installed q):', count(q8_cases()))
