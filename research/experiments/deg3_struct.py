"""Deg-3: structure of every gate in runs/deg3/all_sat.out; consistency with the backtracking samples."""
import glob, itertools, collections, deg3_bind as B
els, mul, z = B.els, B.mul, B.z
def load(f): return [{int(a): int(b) for a, b in (x.split(':') for x in l.split()[1:])} for l in open(f) if l.startswith('GATE')]
key = lambda g: tuple(sorted(g.items()))
allg = {key(g): g for g in load('../runs/deg3/all_sat.out')}
samp = {key(g) for f in glob.glob('../runs/deg3/*.out') if 'all_sat' not in f for g in load(f)}
print('all-SAT gates', len(allg), '; backtracking samples', len(samp), 'missing from all-SAT', len(samp-set(allg)))
pid = [min(x, mul(x, z)) for x in els]; P = sorted(set(pid))
var = {'u': lambda n: n > 0, 'd': lambda n: n == 2, 's': lambda n: n == 1}
vec = lambda f, w: tuple(int(f(sum(w >> i & 1 for i in range(8) if pid[i] == p))) for p in P)
tally = collections.Counter(); invdeg = 0; bad = []
for low in allg.values():
    S = B.full(low)
    inv = {v: w for w, v in S.items()}
    c = {i: [inv[w] >> i & 1 for w in range(256)] for i in range(8)}; hi = False
    for i in range(8):
        for b in range(8):
            for m in range(256):
                if m >> b & 1: c[i][m] -= c[i][m ^ (1 << b)]
        hi |= any(c[i][m] and bin(m).count('1') > 3 for m in range(256))
    if hi: continue
    invdeg += 1; kinds = []
    for name, f in var.items():
        out = {}
        for w in range(256): out.setdefault(vec(f, w), set()).add(vec(f, S[w]))
        if any(len(o) > 1 for o in out.values()): continue
        identity = all(next(iter(o)) == k for k, o in out.items())
        other = var[{'u': 'd', 'd': 's', 's': 'd'}[name]]
        linear = all(any(all(vec(other, S[w]) == tuple(vec(other, w)[i] for i in p) for w in ws) for p in itertools.permutations(range(4)))
                     for ws in (([w for w in range(256) if vec(f, w) == a]) for a in out))
        # is A moved by one fixed permutation (no interaction among A carriers)?
        perm = any(all(next(iter(o)) == tuple(k[i] for i in p) for k, o in out.items()) for p in itertools.permutations(range(4)))
        kinds.append((name, identity, linear, perm))
    good = [k for k in kinds if k[1] and k[2]]
    soft = [k for k in kinds if k[2] and k[3]]
    tally['A free and B permuted' if good else 'A permuted and B permuted' if soft else 'autonomous but not of that form' if kinds else 'no autonomous variable'] += 1
    if not good and not soft:
        bad.append((key(low), kinds)); n, f = [(k[0], var[k[0]]) for k in kinds][0]
        tab = {}
        for w in range(256): tab[vec(f, w)] = vec(f, S[w])
        if len(bad) == 1: print(' example A =', n, 'map on patterns that move:', {k: v for k, v in tab.items() if k != v})
print('gates with inverse degree <= 3:', invdeg, dict(tally))
for g, k in bad[:4]: print(k)
