"""Deg-4 analysis: controls, inverse degree, one-way structure of every reversible gate. writes runs/deg3/full_fail.txt"""
import io, contextlib, glob, collections
import numpy as np
with contextlib.redirect_stdout(io.StringIO()):
    import deg4_full as D
    import deg3_sat16 as O
m = np.arange(1 << 16); PAIRS = O.PAIRS; assert len(PAIRS) == 8
var = {'u': lambda c: c > 0, 'd': lambda c: c == 2, 's': lambda c: c == 1}
code = {v: sum(f(((m >> a) & 1) + ((m >> b) & 1)).astype(np.int64) << p for p, (a, b) in enumerate(PAIRS)) for v, f in var.items()}
SUB = [np.array([w for w in range(256) if w & ~a == 0]) for a in range(256)]
def is_perm(dom, img):
    """is the map dom -> img (dom = all subsets of a set) induced by moving positions?"""
    T = dict(zip(dom.tolist(), img.tolist())); top = int(dom.max()); ones = {}
    for i in range(8):
        if top >> i & 1:
            v = T[1 << i]
            if bin(v).count('1') != 1 or v in ones.values(): return False
            ones[i] = v
    return T[0] == 0 and all(T[w] == sum(v for i, v in ones.items() if w >> i & 1) for w in T)
def structure(img):
    for A, B in (('u', 'd'), ('s', 'd'), ('d', 's')):
        a, b = code[A], code[B]
        lo = np.full(256, 999); hi = np.full(256, -1); np.minimum.at(lo, a, a[img]); np.maximum.at(hi, a, a[img])
        if not np.all(lo == hi) or not is_perm(np.arange(256), lo): continue
        key = a*256+b; lo2 = np.full(65536, 999); hi2 = np.full(65536, -1); np.minimum.at(lo2, key, b[img]); np.maximum.at(hi2, key, b[img])
        used = hi2 >= 0
        if not np.all(lo2[used] == hi2[used]): continue
        dom = lambda x: SUB[x] if A == 'u' else SUB[255 ^ x]
        if all(is_perm(dom(x), lo2[x*256+dom(x)]) for x in range(256)): return A
    return None
h = D.S.h; h1 = D.idx[h]
def installed(back):
    """quartet rule on the left cosets g<h>: exactly three occupied -> relative motion by h^back."""
    H = [D.E, h1, D.ACT[h1][h1]]; H.append(D.ACT[H[2]][h1]); img = m.copy(); seen = set()
    for g in range(16):
        if g in seen: continue
        c = [D.ACT[g][k] for k in H]; seen |= set(c)
        three = sum((m >> i) & 1 for i in c) == 3
        for p, i in enumerate(c):
            j = c[(p+back) % 4]
            img[three] = img[three] & ~(1 << j) | (((m[three] >> i) & 1) << j)
    return img
if __name__ == '__main__':
    ctl = {'free': m.tobytes(), 'installed-a': installed(1).tobytes(), 'installed-b': installed(3).tobytes()}
    found = set(); tally = collections.Counter(); seen = set(); fail = open('../runs/deg3/full_fail.txt', 'w')
    for fn in sorted(glob.glob('../runs/deg3/full_[0-9].txt')):
        for line in open(fn):
            ci, J, bits = line.split(); J = [int(x) for x in J.split(',')]
            img = D.table(np.array([int(c) for c in bits], np.int8), J); key = img.tobytes()
            if key in seen: continue
            seen.add(key); found |= {k for k, v in ctl.items() if v == key}
            inv = O.degree_of(img); A = structure(img)
            tally['inverse degree <= 3' if inv <= 3 else 'inverse degree > 3', 'one-way, A=' + A if A else 'FAILS structure'] += 1
            if not A: fail.write(f'{inv} {line}')
    print('distinct reversible gates', len(seen), 'controls found', sorted(found))
    for k, v in sorted(tally.items()): print(' ', k, v)
