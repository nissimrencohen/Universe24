"""Stage 2b of qca/PREREG_LOCAL_delay.md: uniform static matter; exact drift of a lone probe for every admissible set."""
import collections
from fractions import Fraction
from delay import M, T, h, HD, MV, F, add, free
from delay2 import qpow, cls
K = sorted({cls(c) for c in range(48)}); idx = {k: i for i, k in enumerate(K)}
nb = [0]*len(K)
for i, k in enumerate(K):
    for t in range(6):
        c = qpow(k, -t); j = idx[cls(qpow(T[c][h[1]], t))]
        nb[i] |= 1 << j; nb[j] |= 1 << i
def independent(i=0, S=0, banned=0):
    if i == len(K): yield S; return
    yield from independent(i+1, S, banned)
    if not (banned >> i & 1 or nb[i] >> i & 1): yield from independent(i+1, S | 1 << i, banned | nb[i])
hold_key = [[idx[cls(qpow(T[c][h[1]], t))] for t in range(6)] for c in range(48)]
self_key = [[idx[cls(qpow(c, t))] for t in range(6)] for c in range(48)]
FD = {c: free(c)[1] for c in range(48)}
def drift(S, c0, t0):
    """mean displacement per 6 ticks, as Fractions."""
    c, t, x, seen = c0, t0, (0, 0, 0), {}
    n = 0
    while (c, t % 6) not in seen:
        seen[c, t % 6] = (n, x)
        if S >> hold_key[c][t % 6] & 1: c = HD[c]
        else: x = add(x, F[c]); c = MV[c]
        t += 1; n += 1
    n0, x0 = seen[c, t % 6]
    return tuple(Fraction(6*(a-b), n-n0) for a, b in zip(x, x0))
def ratio(v, f):
    """lambda with v = lambda f, else None."""
    i = max(range(3), key=lambda i: abs(f[i])); lam = v[i]/f[i]
    return lam if all(v[j] == lam*f[j] for j in range(3)) else None
if __name__ == '__main__':
    count = good = 0; best = (0.0, None); sizes = collections.Counter()
    for S in independent():
        count += 1; sizes[bin(S).count('1')] += 1
        if not S: continue
        lams = []
        for c0 in range(48):
            for t0 in range(6):
                if S >> self_key[c0][t0] & 1: continue        # probe cannot sit on a matter carrier
                lams.append(ratio(drift(S, c0, t0), FD[c0]))
        top, num = collections.Counter(l for l in lams if l is not None and 0 < l < 1).most_common(1)[0] if any(l is not None and 0 < l < 1 for l in lams) else (None, 0)
        if num == len(lams): good += 1; print('refractive S', [K[i] for i in range(len(K)) if S >> i & 1], 'lambda', top)
        if num/len(lams) > best[0]: best = (num/len(lams), (bin(S).count('1'), str(top)))
    print(f'admissible sets {count} by size {dict(sorted(sizes.items()))}; refractive {good}; best fraction of probes slowed along own direction {best}')
