"""Verify delay2's matter with the cloud's gates.step (probe + matter carriers), for all gates with opp=0, tri in {0,2}.
usage: delay_check.py DIR_WITH_CLOUD_GATES"""
import sys
import p1w_search                                    # noqa: opts out of EcoQoS
sys.path.insert(0, sys.argv[1])
import gates as G
from delay import M, F, add, free, MV
from delay2 import dfs, qpow, T, Z
ok = bad = 0; per = {}; label = 0
for c0 in range(48):
    (d, word), matter = dfs(c0, 14)[0][0]
    s, P = free(c0)
    def X(t):
        n, m = divmod(t, 6); c, x = s[m]; return c, add(x, (n*P[0], n*P[1], n*P[2]))
    for gate in [(a, 0, t) for a in range(4) for t in (0, 2)]:
        t0 = -24; c, x = X(t0)
        S = [(x, c)]
        for node, k in matter:                       # class at time t is k q^-t
            kk = qpow(k, -t0); S += [(node, kk), (node, T[kk][Z])]
        good = len(set(S)) == len(S)
        for t in range(t0, 60):
            S, _ = G.step(S, gate, set(S)); good &= len(set(S)) == len(S)
        x1, c1 = S[0]
        want_c, want_x = X(60-d)
        label += good and x1 == want_x and c1 == T[want_c][Z]
        good &= (c1, x1) == (want_c, want_x) and {p[0] for p in S[1:]} == {m[0] for m in matter}
        good &= all({c2 for n2, c2 in S[1:] if n2 == node} == {qpow(k, -60), T[qpow(k, -60)][Z]} for node, k in matter)
        ok += good; bad += not good; per[gate] = per.get(gate, 0) + good
empty = G.step([((0, 0, 0), 0)], (0, 0, 0), {((0, 0, 0), 0)})[0]
print(f'gates.step check: {ok} pass, {bad} fail (48 channels x 8 gates); empty-matter control {empty[0] == (add((0,0,0), F[0]), MV[0])}')
print('pass per gate (adj,opp,tri):', per)
print('of the failures: same position and direction with only the central label flipped:', label)
