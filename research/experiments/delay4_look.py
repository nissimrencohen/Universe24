"""Break down the best medium of delay4 by probe class. usage: delay4_look.py RESULT.json P"""
import sys, json, collections
import numpy as np
from fractions import Fraction
from delay import MV, HD, F
from delay4 import HK, SK, FD, NK, neighbours
from delay3 import ratio
P = int(sys.argv[2]); pairs = json.load(open(sys.argv[1]))['best'][str(P)][3]
occ = np.zeros(P**3*NK, int); occ[pairs] = 1; nb = neighbours(P)
assert not any(occ[nb[v]].any() for v in pairs), 'inadmissible'
at = lambda y, k: occ[((y[0]*P+y[1])*P+y[2])*NK+int(k)]
cache = {}; res = {}
for c0 in range(48):
    for x0 in np.ndindex(P, P, P):
        for t0 in range(6):
            if at(x0, SK[c0, t0]): continue
            c, x, t, seen, n = c0, list(x0), t0, {}, 0
            while True:
                key = (c, tuple(a % P for a in x), t % 6)
                if key in cache: v = cache[key]; break
                if key in seen:
                    n0, xa = seen[key]; v = [Fraction(6*(x[i]-xa[i]), n-n0) for i in range(3)]; break
                seen[key] = (n, list(x)); y = [(x[i]+F[c][i]) % P for i in range(3)]
                if at(y, HK[c, t % 6]): c = HD[c]
                else: x = [x[i]+F[c][i] for i in range(3)]; c = MV[c]
                t += 1; n += 1
            for key in seen: cache[key] = v
            l = ratio(v, [Fraction(int(a)) for a in FD[c0]])
            kind = 'rest' if not any(v) else 'turned' if l is None else str(l)
            res[c0, x0, t0] = kind
print('total', len(res), dict(collections.Counter(res.values()).most_common(8)))
for par in np.ndindex(2, 2):
    sub = [k for r, k in res.items() if ((r[1][0]-r[1][1]) % 2, (r[1][0]-r[1][2]) % 2) == par]
    print('parity', par, len(sub), dict(collections.Counter(sub).most_common(4)))
