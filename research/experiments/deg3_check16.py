"""Which pair variables stay autonomous in the 16-slot gates of the given logs."""
import sys, numpy as np, deg3_sat16 as D
var = {'u': lambda c: c > 0, 'd': lambda c: c == 2, 's': lambda c: c == 1}
m = np.arange(1 << 16)
for f in sys.argv[1:]:
    for l in open(f):
        if not l.startswith('GATE'): continue
        low = {0: 0}; low.update({1 << i: 1 << i for i in range(16)})
        low.update({w: w for k in (2, 3) for w in D.words[k]})
        low.update({int(a): int(b) for a, b in (x.split(':') for x in l.split()[4:])})
        img = D.full(low); res = {}
        for name, fn in var.items():
            code = sum(fn(((m >> a) & 1) + ((m >> b) & 1)).astype(np.int64) << p for p, (a, b) in enumerate(D.PAIRS))
            out = code[img]; lo = np.full(256, 1 << 9); hi = np.full(256, -1); np.minimum.at(lo, code, out); np.maximum.at(hi, code, out)
            used = hi >= 0
            res[name] = ('identity' if np.all(lo[used] == np.arange(256)[used]) else 'autonomous') if np.all(lo[used] == hi[used]) else 'NOT autonomous'
        print(f.split('/')[-1], 'inverse degree', D.degree_of(img), 'words changed', int((img != m).sum()), res)
