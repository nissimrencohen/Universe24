"""H1 (qca/PREREG_holes.md): every 2-hole orbit of the installed law in the filled state. usage: holes.py"""
import collections, itertools, gates as G, clock_cycles as C
F, add, OUT, TAB, POW = G.F, G.add, G.OUT, G.TAB, G.POW
def step(S):
    """holes only: alone in its quartet -> held (s=0), else moves (s=1)."""
    occ = set(S); out = []; acted = 0
    for x, c in S:
        y = add(x, F[c])
        s = int(any((y if k % 2 else x, TAB[c][POW[k]]) in occ for k in (1, 2, 3)))
        acted += s; out.append((y if s else x, OUT[c][s]))
    return out, acted
def orbit(S0, tmax=100000):
    s0, m0 = C.norm(S0); S = list(S0); act = 0; sep = 0
    for t in range(1, tmax+1):
        S, a = step(S); act += bool(a)
        sep = max(sep, max(sum(abs(i-j) for i, j in zip(p[0], q[0])) for p, q in itertools.combinations(S, 2)))
        s, m = C.norm(S)
        if s == s0: return t, tuple(i-j for i, j in zip(m, m0)), act, sep, S
    return None
if __name__ == '__main__':
    near = [(0, 0, 0)] + [tuple(s*(i == k) for i in range(3)) for k in range(3) for s in (1, -1)]
    starts = {}
    for d in near:
        for a, b in itertools.product(range(48), repeat=2):
            S = [((0, 0, 0), a), (d, b)]
            if S[0] != S[1]: starts.setdefault(C.norm(S)[0], S)
    seen = set(); tally = collections.Counter(); worst = 0
    for key, S in starts.items():
        if key in seen: continue
        r = orbit(S); assert r, S
        t, drift, act, sep, _ = r; worst = max(worst, sep)
        T = S
        for _ in range(t): seen.add(C.norm(T)[0]); T = step(T)[0]
        dbl = S[0][0] == S[1][0] and S[1][1] == TAB[S[0][1]][G.H2]
        tally[(t, sum(map(abs, drift)), act, dbl)] += 1
    print('states', len(starts), 'covered', len(seen & set(starts)), 'max distance ever', worst)
    print('orbits (period, |drift|_1, interacting ticks, double hole): count')
    for k, v in sorted(tally.items()): print(k, v, ' speed %.3f' % (k[1]/k[0]))
