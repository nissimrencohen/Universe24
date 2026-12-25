"""Deg-4b: binding with changed positions. usage: SHARD NSHARDS CAP_S"""
import io, contextlib, sys, time, itertools, collections
import numpy as np
with contextlib.redirect_stdout(io.StringIO()):
    import deg4_full as D, deg3_bind16 as T
B, M, C = T.B, T.M, T.C
def gates():
    reps = []
    for l in open('../runs/deg3/full_fail.txt'):
        _, ci, J, bits = l.split(); reps.append(D.table(np.array([int(c) for c in bits], np.int8), [int(x) for x in J.split(',')]))
    m = np.arange(1 << 16); seen = {}
    for img in reps:
        for a in D.AUT:
            P = np.zeros(1 << 16, np.int64)
            for i in range(16): P |= ((m >> i) & 1) << a[i]
            new = np.empty(1 << 16, np.int64); new[P] = P[img]
            seen.setdefault(new.tobytes(), new)
    return [seen[k] for k in sorted(seen)]
def pos(s): return sorted(x for x, _ in s)
def spread(s): return max(sum(abs(a-b) for a, b in zip(x, y)) for x, _ in s for y, _ in s)
if __name__ == '__main__':
    shard, n, cap = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]); G = gates(); t0 = time.time(); tally = collections.Counter()
    word = lambda w: frozenset(T.els[i] for i in range(16) if w >> i & 1)
    threes = [sum(1 << i for i in c) for c in itertools.combinations(range(16), 3)]
    print('gate images', len(G), flush=True)
    for q in [M.ONSITE]+[q for q in range(48) if q != M.ONSITE]:
        for gi in range(shard, len(G), n):
            if time.time()-t0 > cap: print('END cap at q', q, 'gate', gi, dict(tally)); sys.exit()
            sw = {word(w): word(int(G[gi][w])) for w in range(1 << 16) if G[gi][w] != w}
            for W in sw:
                if len(W) != 3: continue
                st = [T.place(k) for k in sorted(W)]; a, b = list(st), list(st); differ = False
                for t in range(24):
                    a = T.step(a, sw, q)[0]; b = T.step(b, {}, q)[0]
                    if pos(a) != pos(b): differ = True
                    if differ and spread(a) > 20: break
                tally['starts'] += 1
                if not differ or spread(a) > 20: continue
                tally['positions changed, still close'] += 1
                r = B.analyse(sw, q, st, cap=600)
                if not r or r == 'split': continue
                for t in range(24, 96): b = T.step(b, {}, q)[0]
                holds = spread(b) > 8; tally['HIT', r[0], 'holds' if holds else 'free also close'] += 1
                if tally['HIT', r[0], 'holds' if holds else 'free also close'] <= 5: print('HIT', r[0], 'holds' if holds else 'close', 'q', q, 'gate', gi, 'period', r[1], 'drift', r[2], 'start', st, flush=True)
        print('turn', q, 'done', dict(tally), flush=True)
    print('END complete', dict(tally))
