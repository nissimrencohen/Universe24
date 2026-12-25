"""MIN_LAW_CHANGE.md: algebraic degree (over the integers, as a multilinear polynomial of the old bits) of candidate gates."""
import itertools, collections
import gates as G, support_check as S
def degree(n, f):
    """max degree over the n output slots of the Moebius transform of f: tuple of bits -> tuple of bits."""
    table = [f(tuple((m >> i) & 1 for i in range(n))) for m in range(1 << n)]
    best = 0
    for o in range(n):
        c = [row[o] for row in table]
        for i in range(n):
            for m in range(1 << n):
                if m >> i & 1: c[m] -= c[m ^ (1 << i)]
        best = max([best]+[bin(m).count('1') for m in range(1 << n) if c[m]])
    return best
def quartet(gate):
    adj, opp, tri = gate
    def f(w):
        k = sum(w); s = 1 if k in (0, 1, 4) else tri if k == 3 else opp if w[0] == w[2] else adj
        return tuple(w[(j-s) % 4] for j in range(4))
    return f
by = collections.defaultdict(list)
for g in G.GATES: by[degree(4, quartet(g))].append(g)
for d in sorted(by): print('quartet degree', d, ':', len(by[d]), 'gates', by[d] if len(by[d]) < 9 else '')
print('quartet gates with the opposite pair held (break free pair flight), degrees:', sorted({d for d, v in by.items() for g in v if g[1] == 0}))
print('  degree<=3 with opp held:', [g for d, v in by.items() if d <= 3 for g in v if g[1] == 0])
Q = S.Q; pos = {x: i for i, x in enumerate(Q)}
# 8-slot single orbit swaps: support_check's free crossing composed with the swap, outputs indexed by slot
import q8
deg8 = collections.Counter()
for sw in q8.gates:
    def f(w, sw=sw):
        W = frozenset(Q[i] for i in range(8) if w[i]); V = S.free(sw.get(W, W))
        return tuple(int(x in V) for x in Q)
    deg8[degree(8, f)] += 1
print('8-slot swap gates, degree counts:', dict(deg8))
