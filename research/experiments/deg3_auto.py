"""Deg-3: which pair variable (u occupied, d full, s half) is autonomous in each sampled gate, as a map on block words."""
import sys, collections, itertools, deg3_bind as B
els, mul, z = B.els, B.mul, B.z
pid = [min(x, mul(x, z)) for x in els]; P = sorted(set(pid)); h = B.Q.h
var = {'u': lambda n: n > 0, 'd': lambda n: n == 2, 's': lambda n: n == 1}
gates = []
for f in sys.argv[1:]:
    for l in open(f):
        if l.startswith('GATE'): gates.append({int(a): int(b) for a, b in (x.split(':') for x in l.split()[1:])})
uniq = list({tuple(sorted(g.items())): g for g in gates}.values())
tally = collections.Counter()
for low in uniq:
    S = B.full(low); auto = ''
    for name, f in var.items():
        v = lambda w: tuple(f(sum(w >> i & 1 for i in range(8) if pid[i] == p)) for p in P); out = {}
        for w in range(256): out.setdefault(v(w), set()).add(v(S[w]))
        if all(len(o) == 1 for o in out.values()): auto += name
    tally[auto or 'none'] += 1
print(len(uniq), 'distinct gates; autonomous variables:', dict(tally))
