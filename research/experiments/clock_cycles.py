"""Material cycles of the installed law with few carriers (qca/PREREG_clocks.md). usage: clock_cycles.py check|3|4|5|6"""
import itertools, random, sys, time, numpy as np
from universe24 import model as M
TAB = M.TAB; F = M.FRAMES; inv = M.G.inverses
EVEN = [TAB[g][M.TURN] for g in range(48)]                    # free: g -> gT
HELD = [TAB[g][inv[M.ONSITE]] for g in range(48)]             # held: g -> g q^-1
NEXT = [TAB[g][M.EDGE_ROOT] for g in range(48)]
assert all(TAB[NEXT[g]][inv[M.ONSITE]] == EVEN[g] for g in range(48))
def coset(g): return min(TAB[g][p] for p in M.EDGE_POWERS)
def add(x, d): return (x[0]+d[0], x[1]+d[1], x[2]+d[2])
def key(c):
    x, g = c; y = add(x, F[g])
    return (min(x, y), max(x, y), coset(g))
def step(S, L=None):
    ks = [key(c) for c in S]; n = {}
    for k in ks: n[k] = n.get(k, 0) + 1
    out = []; holds = 0
    for (x, g), k in zip(S, ks):
        if n[k] == 3: out.append((x, HELD[g])); holds += 1
        else: out.append((add(x, F[g]), EVEN[g]))
    return out, holds
def norm(S):
    m = min(x for x, _ in S)
    return tuple(sorted(((x[0]-m[0], x[1]-m[1], x[2]-m[2]), g) for x, g in S)), m
def run(S, quiet=30, tmax=600):
    """('cycle', period, holds, drift) | ('escape',) | ('open',). Returns to the initial state (reversible law)."""
    s0, m0 = norm(S); idle = 0; H = 0
    for t in range(1, tmax+1):
        S, h = step(S); H += h; idle = 0 if h else idle+1
        s, m = norm(S)
        if s == s0: return ('cycle', t, H, tuple(a-b for a, b in zip(m, m0))) if H else ('free',)
        if idle >= quiet: return ('escape',)
    return ('open',)
def triples():
    for g in range(48):
        ch = [TAB[g][p] for p in M.EDGE_POWERS]
        sl = [((0, 0, 0) if j % 2 == 0 else F[g], ch[j]) for j in range(4)]
        for t in itertools.combinations(sl, 3): yield list(t)
def check():
    L = 9; rng = random.Random(1)
    for trial in range(200):
        S = set()
        while len(S) < 3: S.add(rng.choice(list(triples())[:8])[0])
        S = list(rng.choice(list(triples()))) + [(tuple(rng.randrange(-1, 2) for _ in range(3)), rng.randrange(48)) for _ in range(3)]
        S = list(set(((tuple(v % L for v in x)), g) for x, g in S))
        bits = np.zeros((48, L**3), int)
        for x, g in S: bits[g, np.ravel_multi_index(x, (L, L, L))] = 1
        out = M.sector_map(bits+1, L) - 1
        ks = [tuple(sorted((x, tuple((a+b) % L for a, b in zip(x, F[g])))))+(coset(g),) for x, g in S]
        exp = np.zeros_like(bits)
        for (x, g), k in zip(S, ks):
            y, h = (x, HELD[g]) if ks.count(k) == 3 else (tuple((a+b) % L for a, b in zip(x, F[g])), EVEN[g])
            exp[h, np.ravel_multi_index(y, (L, L, L))] = 1
        assert (exp == out).all(), trial
    print('check ok: 200 states match model.sector_map')
if __name__ == '__main__':
    if sys.argv[1] == 'check': check(); sys.exit()
    N = int(sys.argv[1]); tally = {}; found = []; t0 = time.time(); rng = random.Random(N)
    T = list(triples())
    box = [((a, b, c), g) for a in range(-1, 3) for b in range(-1, 3) for c in range(-1, 3) for g in range(48)]
    if N == 3: starts = T
    elif N == 4: starts = (t+[e] for t in T for e in box if e not in t)
    else: starts = (rng.choice(T)+rng.sample(box, N-3) for _ in range(10**9))
    for S in starts:
        if len(set(S)) != len(S): continue
        r = run(S, 30 if N == 3 else 60); tally[r[0]] = tally.get(r[0], 0)+1
        if r[0] == 'cycle' and len(found) < 20: found.append((r[1:], S))
        if time.time()-t0 > 600: print('TIME CAP'); break
    print('N', N, tally, f'{time.time()-t0:.0f}s')
    for f in found[:5]: print(f)
