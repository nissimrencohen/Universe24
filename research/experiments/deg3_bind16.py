"""Deg-3c: strict binding test for 16-slot gates from deg3_sat16 logs. usage: SHARD NSHARDS LOG..."""
import sys, time, itertools, collections
import deg3_bind as B, support_check as S, clock_cycles as C
M, mul, F, INV = S.M, S.mul, S.F, S.M.G.inverses
els = sorted(S.N); N0 = set(S.N0); h = S.h
rep = {c: min(mul(c, x) for x in els) for c in range(48)}
def step(state, swap, q):
    words = collections.defaultdict(set)
    for x, c in state:
        r = rep[c]; k = mul(INV[r], c); words[(x if k in N0 else C.add(x, F[c]), r)].add(k)
    out = []
    for (base, r), W in words.items():
        W = frozenset(W); W = swap.get(W, W)
        for k in W:
            c = mul(r, k); x = base if k in N0 else C.add(base, F[r])
            out.append((C.add(x, F[c]), mul(mul(c, h), INV[q])))
    return out, False
B.Q.step = step
assert len(set(rep.values())) == 3
r0 = rep[0]
def place(k): return ((0, 0, 0) if k in N0 else F[r0], mul(r0, k))
box = [((a, b, c), g) for a in (-1, 0, 1) for b in (-1, 0, 1) for c in (-1, 0, 1) for g in range(48) if abs(a)+abs(b)+abs(c) <= 1]
def starts(sw):
    for W in sw:
        if len(W) == 3: yield [place(k) for k in W]
    seen = set()
    for W in sw:
        if len(W) != 2: continue
        for e in box:
            p = [place(k) for k in W]
            if e in p: continue
            key = C.norm(p+[e])[0]
            if key not in seen: seen.add(key); yield p+[e]
if __name__ == '__main__':
    shard, n = int(sys.argv[1]), int(sys.argv[2]); gates = []
    for f in sys.argv[3:]:
        for l in open(f):
            if l.startswith('GATE'): gates.append({int(a): int(b) for a, b in (x.split(':') for x in l.split()[4:])})
    word = lambda w: frozenset(els[i] for i in range(16) if w >> i & 1)
    sws = [{word(a): word(b) for a, b in g.items()} for g in gates]
    t0 = time.time(); done = 0; hits = 0
    for q in [M.ONSITE]+[q for q in range(48) if q != M.ONSITE]:
        for gi, sw in enumerate(sws):
            for i, st in enumerate(starts(sw)):
                if i % n != shard: continue
                if time.time()-t0 > 900: print('END timeout: starts', done, 'hits', hits, 'at q', q, 'gate', gi); sys.exit()
                r = B.analyse(sw, q, st, cap=600); done += 1
                if r and r != 'split':
                    hits += 1
                    if hits <= 30 or r[0] == 'moving': print('HIT', r[0], 'q', q, 'gate', gi, 'period', r[1], 'drift', r[2], 'start', st, flush=True)
            if q == M.ONSITE and gi == len(sws)-1: print('installed turn done: starts', done, 'hits', hits, flush=True)
    print('END complete: starts', done, 'hits', hits)
