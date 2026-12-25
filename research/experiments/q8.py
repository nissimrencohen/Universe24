"""Q8-1 (qca/PREREG_q8.md): every interacting 3-carrier orbit of the 96 orbit-swap gates on the 8-slot block."""
import itertools, collections
import support_check as S, clock_cycles as C
M, TAB, F, mul, Q8, N0, h = S.M, S.TAB, S.F, S.mul, S.Q8, set(S.N0), S.h
INV = M.G.inverses; L = S.L
rep = {c: min(mul(c, x) for x in Q8) for c in range(48)}
def block(x, c):
    r = rep[c]; k = mul(INV[r], c)
    return (x if k in N0 else C.add(x, F[c]), r), k           # (base node, coset), slot
def step(state, swap, q):
    words = collections.defaultdict(set)
    for x, c in state: b, k = block(x, c); words[b].add(k)
    out = []; fired = False
    for (base, r), W in words.items():
        W = frozenset(W)
        if W in swap: W = swap[W]; fired = True
        for k in W:
            c = mul(r, k); x = base if k in N0 else C.add(base, F[r])
            out.append((C.add(x, F[c]), mul(mul(c, h), INV[q])))
    return out, fired
def orbit(start, swap, q, cap=3000):
    s0, m0 = C.norm(start); st = list(start); hist = [frozenset(st)]; fired = 0
    for t in range(1, cap+1):
        st, f = step(st, swap, q); fired += f; hist.append(frozenset(st))
        s, m = C.norm(st)
        if s == s0: return t, tuple(i-j for i, j in zip(m, m0)), fired, hist
        if t % 50 == 0 and max(sum(abs(a-b) for a, b in zip(x, st[0][0])) for x, c in st) > 60: return None
    return None
def two_way(start, swap, q, hist):
    """no proper part evolves, alone, as a part of the whole (stricter than a split; rejects one-way composites)."""
    for k in (1, 2):
        for A in itertools.combinations(start, k):
            a = list(A)
            for t in range(1, len(hist)):
                a = step(a, swap, q)[0]
                if not set(a) <= hist[t]: break
            else: return False
    return True
w = [frozenset(c) for c in itertools.combinations(sorted(Q8), 3)]
def orbits(occ):
    seen = []
    for W in w:
        if sorted(S.occ(W).values()) == occ and not any(W in o for o in seen): seen.append([L(k, W) for k in sorted(Q8)])
    return seen
A, B = orbits([0, 0, 1, 2]), orbits([0, 1, 1, 1])
assert (len(A), len(B)) == (3, 4)
gates = []
for oa in A:
    for ob in B:
        for b in ob:
            sw = {L(k, oa[0]): L(k, b) for k in Q8}; sw.update({v: u for u, v in list(sw.items())}); gates.append(sw)
assert len(gates) == 96
if __name__ == '__main__':
    tally = collections.Counter(); movers = []; rest = collections.Counter()
    for gi, sw in enumerate(gates):
        for q in range(48):
            for W in sorted(sw, key=sorted):
                r0 = rep[0]; start = [((0, 0, 0) if k in N0 else F[r0], mul(r0, k)) for k in W]
                r = orbit(start, sw, q)
                if r is None: tally['escape or open'] += 1; continue
                t, drift, fired, hist = r
                if not two_way(start, sw, q, hist): tally['splits'] += 1; continue
                if any(drift): tally['two-way moving'] += 1; movers.append((gi, q, t, drift, start))
                else: tally['two-way resting'] += 1; rest[t] += 1
    print(dict(tally)); print('resting periods', dict(sorted(rest.items())))
    print('movers at installed q', sum(m[1] == M.ONSITE for m in movers), 'all q', len(movers))
    seen = set()
    for gi, q, t, d, st in movers:
        key = (q == M.ONSITE, t, tuple(sorted(map(abs, d))))
        if key not in seen: seen.add(key); print(' mover gate', gi, 'q', q, 'period', t, 'drift', d, 'start', st)
