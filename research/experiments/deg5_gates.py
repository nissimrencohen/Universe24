"""Deg-5: the Aut-closed list of degree-3 (both ways) gates with all their one-way types. writes runs/deg3/gates5.bin/.txt"""
import io, contextlib, glob, collections
import numpy as np
with contextlib.redirect_stdout(io.StringIO()):
    import deg4_analyse as A
D, O, m = A.D, A.O, A.m
def types(img):
    out = ''
    for a, b in (('u', 'd'), ('s', 'd'), ('d', 's')):
        x, y = A.code[a], A.code[b]
        lo = np.full(256, 999); hi = np.full(256, -1); np.minimum.at(lo, x, x[img]); np.maximum.at(hi, x, x[img])
        if not np.all(lo == hi) or not A.is_perm(np.arange(256), lo): continue
        key = x*256+y; lo2 = np.full(65536, 999); hi2 = np.full(65536, -1); np.minimum.at(lo2, key, y[img]); np.maximum.at(hi2, key, y[img])
        used = hi2 >= 0
        if not np.all(lo2[used] == hi2[used]): continue
        dom = lambda v: A.SUB[v] if a == 'u' else A.SUB[255 ^ v]
        if all(A.is_perm(dom(v), lo2[v*256+dom(v)]) for v in range(256)): out += a
    return out
reps = {}
for fn in sorted(glob.glob('../runs/deg3/full_[0-9].txt')):
    for line in open(fn):
        ci, J, bits = line.split(); img = D.table(np.array([int(c) for c in bits], np.int8), [int(x) for x in J.split(',')])
        reps.setdefault(img.tobytes(), img)
low = [g for g in reps.values() if O.degree_of(g) <= 3]
allg = {}
for img in low:
    for a in D.AUT:
        P = np.zeros(1 << 16, np.int64)
        for i in range(16): P |= ((m >> i) & 1) << a[i]
        new = np.empty(1 << 16, np.int64); new[P] = P[img]; allg.setdefault(new.tobytes(), new)
G = [allg[k] for k in sorted(allg)]
T = [types(g) for g in G]
np.array(G, np.uint16).tofile('../runs/deg3/gates5.bin')
open('../runs/deg3/gates5.txt', 'w').write('\n'.join(t or '-' for t in T)+'\n')
c = collections.Counter(T); print('reps', len(low), 'gates', len(G), dict(c))
print('ordered pairs with no common type:', sum(c[a]*c[b] for a in c for b in c if not set(a) & set(b)))
