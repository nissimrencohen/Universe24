"""Control for delay4.score: compare with the plain Fraction drift of delay3 on uniform media."""
import numpy as np, collections
from delay4 import *
from delay3 import drift, ratio, independent
rng = np.random.default_rng(1); sets = list(independent()); buf = np.zeros(72, np.int64); bad = 0
for S in [sets[i] for i in rng.integers(len(sets), size=200)]:
    occ = np.zeros(8*NK, np.int64)
    for n in range(8):
        for i in range(NK):
            if S >> i & 1: occ[n*NK+i] = 1
    valid = score(occ, 2, HK, SK, MVa, HDa, Fa, FD, buf)
    want = collections.Counter(); n = 0
    for c in range(48):
        for t in range(6):
            if S >> int(SK[c, t]) & 1: continue
            l = ratio(drift(S, c, t), [int(a) for a in FD[c]]); n += 8
            want[1+int(float(l)*70.0) if l is not None and 0 < l < 1 else 0] += 8
    bad += valid != n or any(buf[m] != want[m] for m in range(72))
print('uniform-media control mismatches', bad, 'of 200')
# non-uniform media: plain walker
bad = 0
for trial in range(20):
    P = 2 if trial % 2 else 4; nb = neighbours(P); occ = np.zeros(P**3*NK, np.int64)
    for v in rng.permutation(len(occ))[:len(occ)//4]:
        if not occ[nb[v]].any() and v not in nb[v]: occ[v] = 1
    valid = score(occ, P, HK, SK, MVa, HDa, Fa, FD, buf); want = collections.Counter(); cache = {}
    for c0 in range(48):
        for x0 in np.ndindex(P, P, P):
            for t0 in range(6):
                if occ[((x0[0]*P+x0[1])*P+x0[2])*NK+SK[c0, t0]]: continue
                c, x, t, seen, n = c0, list(x0), t0, {}, 0
                while True:
                    key = (c, tuple(a % P for a in x), t % 6)
                    if key in cache: v = cache[key]; break
                    if key in seen:
                        n0, xa = seen[key]; v = [6*(x[i]-xa[i])/(n-n0) for i in range(3)]; break
                    seen[key] = (n, list(x)); y = [(x[i]+F[c][i]) % P for i in range(3)]
                    if occ[((y[0]*P+y[1])*P+y[2])*NK+HK[c, t % 6]]: c = HD[c]
                    else: x = [x[i]+F[c][i] for i in range(3)]; c = MV[c]
                    t += 1; n += 1
                for key in seen: cache[key] = v
                l = ratio(v, [float(a) for a in FD[c0]])
                want[1+int(l*70.0) if l is not None and 1e-9 < l < 1-1e-9 else 0] += 1
    bad += valid != sum(want.values()) or any(buf[m] != want[m] for m in range(72))
    assert not any(occ[v] and occ[nb[v]].any() for v in range(len(occ)))
print('periodic-media control mismatches', bad, 'of 20')
