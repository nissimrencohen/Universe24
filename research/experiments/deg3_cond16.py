"""For each 16-slot gate: with the identity variable A held fixed, is the other variable B moved by a position permutation?"""
import sys, itertools, numpy as np, deg3_sat16 as D
var = {'u': lambda c: c > 0, 'd': lambda c: c == 2, 's': lambda c: c == 1}
m = np.arange(1 << 16); N = len(D.PAIRS)
vec = lambda fn: sum(fn(((m >> a) & 1) + ((m >> b) & 1)).astype(np.int64) << p for p, (a, b) in enumerate(D.PAIRS))
for f in sys.argv[1:]:
    for l in open(f):
        if not l.startswith('GATE'): continue
        low = {0: 0}; low.update({1 << i: 1 << i for i in range(16)}); low.update({w: w for k in (2, 3) for w in D.words[k]})
        low.update({int(a): int(b) for a, b in (x.split(':') for x in l.split()[4:])})
        img = D.full(low)
        A, B = ('u', 'd') if 'sat16_s' in f else ('s', 'd')
        a, b = vec(var[A]), vec(var[B]); assert np.all(a[img] == a)
        bad = []; kinds = {}
        for val in range(1 << N):
            idx = np.nonzero(a == val)[0]; table = {}
            for w, v in zip(b[idx].tolist(), b[img[idx]].tolist()): table.setdefault(w, set()).add(v)
            if any(len(x) > 1 for x in table.values()): bad.append((val, 'depends on more than A,B')); continue
            T = {w: next(iter(x)) for w, x in table.items()}
            if not any(all(T[w] == sum((w >> p[i] & 1) << i for i in range(N)) for w in T) for p in itertools.permutations(range(N))):
                bad.append((val, {w: v for w, v in T.items() if w != v}))
        print(f.split('/')[-1], f'A={A} B={B}: patterns of A where B is not a permutation: {len(bad)} of {1<<N}', bad[:2])
