"""Deg-3: strict binding test for gates printed by deg3.cpp (8-slot). usage: deg3_bind.py OUTFILE..."""
import sys, itertools, collections
import q8 as Q, gates as G, clock_cycles as C
M, TAB, mul, F = Q.M, Q.TAB, Q.mul, Q.F
els = sorted(Q.Q8); N = 8; z = mul(Q.h, Q.h); add = C.add
def full(low):
    """values on every word from those on weights 2, 3 (degree <= 3)."""
    S = {0: 0}; S.update({1 << i: 1 << i for i in range(N)}); S.update(low)
    for w in range(256):
        k = bin(w).count('1')
        if k < 4: continue
        v = [0]*N; coef = {3: 1, 2: -(k-3), 1: (k-2)*(k-3)//2}; t = w
        while t:
            j = bin(t).count('1')
            if j <= 3:
                for i in range(N): v[i] += coef[j]*(S[t] >> i & 1)
            t = (t-1) & w
        assert all(a in (0, 1) for a in v); S[w] = sum(a << i for i, a in enumerate(v))
    assert len(set(S.values())) == 256
    return S
word = lambda w: frozenset(els[i] for i in range(N) if w >> i & 1)
def proj(st): return collections.Counter((x, min(c, mul(c, z))) for x, c in st)
def shift(p, d, n): return collections.Counter({(add(x, tuple(n*v for v in d)), c): m for (x, c), m in p.items()})
def analyse(sw, q, start, cap=1500):
    s0, m0 = C.norm(start); st = list(start); hist = [proj(st)]
    for t in range(1, cap+1):
        st = Q.step(st, sw, q)[0]; hist.append(proj(st)); s, m = C.norm(st)
        if s == s0: break
        if t % 50 == 0 and max(sum(abs(a-b) for a, b in zip(x, st[0][0])) for x, c in st) > 60: return None
    else: return None
    d = tuple(a-b for a, b in zip(m, m0)); T = t
    for k in range(1, len(start)):
        for A in itertools.combinations(start, k):
            a = list(A)
            for t in range(1, 8*T+1):
                a = Q.step(a, sw, q)[0]
                if not proj(a) <= shift(hist[t % T], d, t // T): break
            else: return 'split'
    return ('moving' if any(d) else 'resting'), T, d
r0 = Q.rep[0]
def place(k): return ((0, 0, 0) if k in Q.N0 else F[r0], mul(r0, k))
box = [((a, b, c), g) for a in (-1, 0, 1) for b in (-1, 0, 1) for c in (-1, 0, 1) for g in range(48) if abs(a)+abs(b)+abs(c) <= 1]
def starts(sw):
    three = [[place(k) for k in W] for W in sw if len(W) == 3]
    two = [[place(k) for k in W] for W in sw if len(W) == 2]
    extra = {C.norm(p+[e])[0]: p+[e] for p in two for e in box if e not in p}
    return three, list(extra.values())
if __name__ == '__main__':
    import os
    QS = [M.ONSITE] if not os.environ.get('ALLQ') else range(48); EXTRA = int(os.environ.get('EXTRA', '100000'))
    gates = []
    for f in sys.argv[1:]:
        for l in open(f):
            if l.startswith('GATE'): gates.append({int(a): int(b) for a, b in (x.split(':') for x in l.split()[1:])})
    uniq = list({tuple(sorted(g.items())): g for g in gates}.values())
    tally = collections.Counter(); hits = []
    for gi, low in enumerate(uniq):
        S = full(low); sw = {word(w): word(v) for w, v in S.items() if w != v}
        if not sw: tally['identity (free)'] += 1; continue
        three, extra = starts(sw)
        tally['nontrivial'] += 1; tally['with 2-body action' if any(len(W) == 2 for W in sw) else 'no 2-body action'] += 1
        done = False
        for q in QS:
            for start in three+extra[:EXTRA]:
                r = analyse(sw, q, start)
                if r and r != 'split': hits.append((gi, len(sw), r, q, start)); tally['BIND '+r[0]] += 1; done = r[0] == 'moving'; break
            if done: break
    print('gates', len(uniq), dict(tally)); print('hits', hits[:3])
