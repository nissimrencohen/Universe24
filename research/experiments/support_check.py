"""Own-code check of the PC's one-way theorem, and the covariant block supports (qca/NOTE_support.md)."""
import itertools
import gates as G
M = G.M; TAB = G.TAB; F = G.F; mul = lambda a, b: TAB[a][b]
e = next(a for a in range(48) if all(mul(a, b) == b for b in range(48)))
h = M.EDGE_ROOT; z = mul(h, h)
assert [a for a in range(48) if a != e and mul(a, a) == e] == [z] and all(mul(z, a) == mul(a, z) for a in range(48))

# (1) one-way theorem: one quartet, slots j=0..3 (end j%2), gate = shift by s chosen per word type, then free crossing
words = list(itertools.product((0, 1), repeat=4))
def shift(w, s): return tuple(w[(j-s) % 4] for j in range(4))
def kind(w):
    n = sum(w)
    return 'free' if n in (0, 1, 4) else 'tri' if n == 3 else 'opp' if w[0] == w[2] else 'adj'
def pairs(w): return (w[0]+w[2], w[1]+w[3])                        # occupancy of the two central pairs
var = {'u': lambda n: n > 0, 'd': lambda n: n == 2, 's': lambda n: n == 1}
A_of = lambda opp, tri: 'u' if opp == 1 else 'd' if tri % 2 == 0 else 's'
B_of = {'u': 'd', 'd': 's', 's': 'd'}
for adj, opp, tri in G.GATES:
    img = {w: shift(w, {'free': 1, 'adj': adj, 'opp': opp, 'tri': tri}[kind(w)]) for w in words}
    assert sorted(img.values()) == words and all(img[shift(w, 1)] == shift(img[w], 1) for w in words)
    A = var[A_of(opp, tri)]; B = var[B_of[A_of(opp, tri)]]; vec = lambda f, w: tuple(map(f, pairs(w)))
    out = {}
    for w in words: out.setdefault(vec(A, w), set()).add(vec(A, img[w]))
    assert all(len(v) == 1 for v in out.values()), ('A not autonomous', adj, opp, tri)
    for a in out:                                                   # for fixed A one fixed permutation moves B
        ws = [w for w in words if vec(A, w) == a]
        assert any(all(vec(B, img[w]) == tuple(vec(B, w)[i] for i in p) for w in ws) for p in ((0, 1), (1, 0))), (adj, opp, tri, a)
print('one-way theorem: 32 gates x 16 words, A autonomous and B permuted: confirmed')

# (2) covariant disjoint blocks on one edge: cosets g H, H a subgroup of the edge stabilizer that exchanges the ends
def gen(S):
    H = {e}; st = [e]
    while st:
        a = st.pop()
        for b in S:
            c = mul(a, b)
            if c not in H: H.add(c); st.append(c)
    return frozenset(H)
ax = {a: tuple(abs(v) for v in F[a]) for a in range(48)}
N = [k for k in range(48) if ax[mul(e, k)] == ax[e]]              # right action keeps the edge direction up to sign
N0 = [k for k in N if F[k] == F[e]]
assert gen(N) == frozenset(N) and gen(N0) == frozenset(N0) and h in N and h not in N0
subs = {gen([a, b]) for a in N for b in N}
flip = sorted((len(H), sum(mul(x, x) == z for x in H)) for H in subs if any(x not in N0 for x in H))
print('edge stabilizer order', len(N), 'end-preserving', len(N0), '; end-exchanging subgroups (order, #elements of order 4):', flip)

# (3) the 8-slot block: a Q8 containing h. One equivariant orbit swap (double+single <-> three singles) breaks u, d and s
Q8 = next(H for H in sorted(subs, key=sorted) if len(H) == 8 and h in H)        # order 8 exchanging the ends: a Q8
Q = sorted(Q8); pid = {}
for x in Q: pid[x] = min(x, mul(x, z))
P = sorted(set(pid.values()))
def occ(W): return {p: sum(pid[x] == p for x in W) for p in P}
L = lambda k, W: frozenset(mul(k, x) for x in W)                   # covariance: left action
free = lambda W: frozenset(mul(x, h) for x in W)                   # lone carrier: g -> g h
w3 = [frozenset(c) for c in itertools.combinations(Q, 3)]
a = next(W for W in w3 if sorted(occ(W).values()) == [0, 0, 1, 2]); b = next(W for W in w3 if sorted(occ(W).values()) == [0, 1, 1, 1])
swap = {L(k, a): L(k, b) for k in Q}; swap.update({v: k for k, v in swap.items()})
allw = [frozenset(c) for n in range(9) for c in itertools.combinations(Q, n)]
gate = {W: free(swap.get(W, W)) for W in allw}
assert len(set(gate.values())) == 256 and all(len(gate[W]) == len(W) for W in allw)
assert all(gate[L(k, W)] == L(k, gate[W]) for W in allw for k in Q) and all(gate[frozenset([x])] == free([x]) for x in Q)
for name, f in var.items():
    v = lambda W: tuple(f(occ(W)[p]) for p in P); out = {}
    for W in allw: out.setdefault(v(W), set()).add(v(gate[W]))
    assert any(len(s) > 1 for s in out.values()), name
print('8-slot Q8 block: a single orbit swap at weight 3 leaves none of u, d, s autonomous; words changed', len(swap))
