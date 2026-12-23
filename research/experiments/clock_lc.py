"""Light clock: pairs D1, D2 and single s, event driven (qca/PREREG_clocks.md). usage: clock_lc.py taumax"""
import sys, time, collections, clock4 as Q, clock_cycles as C
add, F = C.add, C.F
def rel(D1, D2, s):
    z = min(D1[0], D2[0])
    f = lambda p: (tuple(p[0][i]-z[i] for i in range(3)), p[1])
    pair = lambda D: f((D[0], min(D[1], C.M.TAB[D[1]][Q.h2])))
    return tuple(sorted((pair(D1), pair(D2)))), f(s)
def follow(D1, D2, s, limit=200):
    """state at a hold instant: s with D1, D2 elsewhere."""
    seen = {rel(D1, D2, s)}; holds = 0; skips = 0
    while holds < limit and skips < 2000:
        D1, s, D2 = Q.held(D1), Q.held(s), Q.jump(D2, 1); holds += 1
        while True:
            a, b = Q.meet(D1, s), Q.meet(D2, s)
            if a is None and b is None: return 'escape', holds
            both = a == b
            t = min(x for x in (a, b) if x is not None)
            if not both: break
            D1, D2, s = Q.jump(D1, t+1), Q.jump(D2, t+1), Q.jump(s, t+1); skips += 1    # 5 in a quartet: free
            if skips >= 2000: return 'open', holds
        D1, D2, s = Q.jump(D1, t), Q.jump(D2, t), Q.jump(s, t)
        if t != a: D1, D2 = D2, D1
        k = rel(D1, D2, s)
        if k in seen: return 'cycle', holds
        seen.add(k)
    return 'open', holds
def starts(T):
    for t in C.triples():
        pos = [p[0] for p in t]
        a, b = next((a, b) for a in range(3) for b in range(a+1, 3) if pos[a] == pos[b])
        D, s = Q.held(t[a]), Q.held(t[3-a-b])
        for tau in range(1, T+1):
            x, g = Q.jump(s, tau-1); y = Q.jump(D, tau-1)
            if C.key(y) == C.key((x, g)): continue
            seen = set()
            for p in (0, 2):                        # D2 takes two slots at the far node of s's quartet
                n = C.NEXT[C.M.TAB[g][C.M.EDGE_POWERS[p]]]; n = min(n, C.M.TAB[n][Q.h2])
                if n not in seen: seen.add(n); yield tau, y, (add(x, F[g]), n), (x, g)
if __name__ == '__main__':
    T = int(sys.argv[1]); tally = collections.Counter(); hist = collections.Counter(); last = {}; t0 = time.time()
    for tau, D1, D2, s in starts(T):
        r, h = follow(D2, D1, s); tally[r] += 1; hist[h] += 1; last[h] = max(last.get(h, 0), tau)
        if r == 'cycle': print('CYCLE', tau, D1, D2, s, h); break
        if time.time()-t0 > 360: print('TIME CAP at tau', tau); break
    print('taumax', T, dict(tally), 'holds', dict(sorted(hist.items())), 'largest tau', dict(sorted(last.items())), f'{time.time()-t0:.0f}s')
