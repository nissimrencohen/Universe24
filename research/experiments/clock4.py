"""Exact event-driven test for 4-carrier cycles: pair D + singles c, d (qca/PREREG_clocks.md). usage: clock4.py taumax"""
import sys, time, collections
import clock_cycles as C
F, E, H, coset, add = C.F, C.EVEN, C.HELD, C.coset, C.add
h2 = C.M.TAB[C.M.EDGE_ROOT][C.M.EDGE_ROOT]
assert all(C.M.TAB[t[g]][h2] == t[C.M.TAB[g][h2]] for t in (E, H) for g in range(48))
def free3(p):   # states at offsets 0..5 and displacement per 6 ticks (the channel returns after 6)
    x, g = p; out = []
    for _ in range(6): out.append((x, g)); x, g = add(x, F[g]), E[g]
    assert g == p[1]
    return out, tuple(x[i]-p[0][i] for i in range(3))
def meet(D, m):
    """smallest s >= 0 with D and single m in one quartet under free motion, else None."""
    a, va = free3(D); b, vb = free3(m); best = None
    for r in range(6):
        (x, g), (y, f) = a[r], b[r]
        if coset(g) != coset(f): continue
        u = tuple(vb[i]-va[i] for i in range(3))
        for n in ((0, 0, 0), F[g]):            # y - x must equal n after k periods
            if C.key((x, g)) != C.key((add(x, n), f)): continue
            d = tuple(n[i]-(y[i]-x[i]) for i in range(3))
            if u == (0, 0, 0): k = 0 if d == (0, 0, 0) else None
            else:
                i = next(i for i in range(3) if u[i]); k = d[i]//u[i] if d[i] % u[i] == 0 else None
                if k is not None and (k < 0 or any(k*u[j] != d[j] for j in range(3))): k = None
            if k is not None and (best is None or 6*k+r < best): best = 6*k+r
    return best
def jump(p, s):
    a, v = free3(p); x, g = a[s % 6]
    return (tuple(x[i]+v[i]*(s//6) for i in range(3)), g)
def held(p): return (p[0], H[p[1]])
def rel(S):
    D, c, d = S; z = D[0]
    s = lambda p: (tuple(p[0][i]-z[i] for i in range(3)), p[1])
    g = min(D[1], C.M.TAB[D[1]][h2])
    return ((0, 0, 0), g), tuple(sorted((s(c), s(d))))
def follow(D, c, d, limit=200):
    """state at a hold instant: D with d, c elsewhere."""
    seen = {rel((D, c, d))}; holds = 0
    while holds < limit:
        D, d = held(D), held(d); c = jump(c, 1); holds += 1
        s1, s2 = meet(D, c), meet(D, d)
        if s1 is None and s2 is None: return 'escape', holds
        if s1 is not None and s1 == s2:          # 4 in one quartet: all move, not a hold
            D, c, d = jump(D, s1+1), jump(c, s1+1), jump(d, s1+1); holds -= 1; continue
        if s1 is None or (s2 is not None and s2 < s1): s, hit = s2, 'd'
        else: s, hit = s1, 'c'
        D, c, d = jump(D, s), jump(c, s), jump(d, s)
        if hit == 'c': c, d = d, c
        k = rel((D, c, d))
        if k in seen: return 'cycle', holds
        seen.add(k)
    return 'open', holds
def starts(tau_max):
    for t in C.triples():
        pos = [p[0] for p in t]
        a, b = next((a, b) for a in range(3) for b in range(a+1, 3) if pos[a] == pos[b])
        D0, c0 = t[a], t[3-a-b]
        D, c = held(D0), held(c0)
        for tau in range(1, tau_max+1):
            x, g = jump(D, tau-1); y = jump(c, tau-1)
            for slot in (C.NEXT[g], C.NEXT[C.M.TAB[g][C.M.EDGE_POWERS[2]]]):
                d = (add(x, F[g]), slot); partner = (x, C.M.TAB[g][h2])
                if C.key(y) == C.key((x, g)): continue          # would be 4, not a hold
                yield tau, (x, g), y, d
if __name__ == '__main__':
    T = int(sys.argv[1]); tally = collections.Counter(); hist = collections.Counter(); last = {}; t0 = time.time()
    for tau, D, c, d in starts(T):
        r, h = follow(D, c, d); tally[r] += 1; hist[h] += 1; last[h] = max(last.get(h, 0), tau)
        if r == 'cycle': print('CYCLE', tau, D, c, d, h); break
    print('taumax', T, dict(tally), 'holds histogram', dict(sorted(hist.items())), 'largest tau per count', dict(sorted(last.items())), f'{time.time()-t0:.0f}s')
