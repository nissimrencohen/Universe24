"""All tau at once: after holds (D,c) then (D,d), can D ever meet c again? Linear in (m, k), tau = r + 6m."""
import itertools, collections, clock4 as Q, clock_cycles as C
add, F = C.add, C.F
def sub(a, b): return tuple(a[i]-b[i] for i in range(3))
def solve(d0, u, w, n):
    """integer m,k >= 0 with d0 + m u + k w = n : 'none' | 'finite' (list) | 'infinite'."""
    e = sub(n, d0)
    for i, j in itertools.combinations(range(3), 2):
        det = u[i]*w[j]-u[j]*w[i]
        if det:
            mn, kn = e[i]*w[j]-e[j]*w[i], u[i]*e[j]-u[j]*e[i]
            if mn % det or kn % det: return []
            m, k = mn//det, kn//det
            return [(m, k)] if m >= 0 and k >= 0 and all(m*u[t]+k*w[t] == e[t] for t in range(3)) else []
    # u, w parallel (or zero): brute force decides only existence in a window
    sols = [(m, k) for m in range(200) for k in range(200) if all(m*u[t]+k*w[t] == e[t] for t in range(3))]
    return 'infinite' if len(sols) > 1 else sols
tally = collections.Counter(); classes = 0
for t in C.triples():
    pos = [p[0] for p in t]
    a, b = next((a, b) for a in range(3) for b in range(a+1, 3) if pos[a] == pos[b])
    D, c = Q.held(t[a]), Q.held(t[3-a-b])
    for r in range(1, 7):
        for which in (0, 2):
            def state(m):
                tau = r+6*m; x, g = Q.jump(D, tau-1); y = Q.jump(c, tau-1)
                d = (add(x, F[g]), C.NEXT[g if which == 0 else C.M.TAB[g][C.M.EDGE_POWERS[2]]])
                return Q.held((x, g)), Q.held(d), Q.jump(y, 1)
            S0, S1, S2 = state(0), state(1), state(2); classes += 1
            for p, q, s in zip(S0, S1, S2):
                assert p[1] == q[1] == s[1] and sub(q[0], p[0]) == sub(s[0], q[0])
            (D0, _, c0), (D1, _, c1) = S0, S1
            aD, vD = Q.free3(D0); ac, vc = Q.free3(c0)
            u = sub(sub(c1[0], c0[0]), sub(D1[0], D0[0])); w = sub(vc, vD)
            for s in range(6):
                (x, g), (y, f) = aD[s], ac[s]
                if C.coset(g) != C.coset(f): continue
                for n in ((0, 0, 0), F[g]):
                    if C.key((x, g)) != C.key((add(x, n), f)): continue
                    res = solve(sub(y, x), u, w, n)
                    tally['infinite' if res == 'infinite' else 'solutions' if res else 'none'] += 1
                    if res and res != 'infinite': tally['max_m'] = max(tally['max_m'], max(m for m, k in res))
print('classes', classes, dict(tally))
