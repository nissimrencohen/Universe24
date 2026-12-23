"""Gap between successive holds and pair separation for a few light-clock starts."""
import itertools, clock4 as Q, clock_lc as L, clock_cycles as C
S = list(itertools.islice(L.starts(3000), 0, 200000, 1))
def trace(D1, D2, s, n):
    t = 0; out = []
    for h in range(n):
        D1, s, D2 = Q.held(D1), Q.held(s), Q.jump(D2, 1); t += 1
        while True:
            a, b = Q.meet(D1, s), Q.meet(D2, s); m = min(x for x in (a, b) if x is not None)
            if a != b: break
            D1, D2, s = Q.jump(D1, m+1), Q.jump(D2, m+1), Q.jump(s, m+1); t += m+1
        D1, D2, s = Q.jump(D1, m), Q.jump(D2, m), Q.jump(s, m); t += m
        which = 1 if m == a else 2
        if m != a: D1, D2 = D2, D1
        out.append((m+1, which, sum(abs(D1[0][i]-D2[0][i]) for i in range(3))))
    return out
for i in (0, 5, 1000, 7777):
    tau, D1, D2, s = S[i]; o = trace(D1, D2, s, 3000)
    print('tau', tau, 'first (gap,swap,sep)', o[:8], 'last', o[-4:])
