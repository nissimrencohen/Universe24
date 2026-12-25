"""PREREG_LOCAL_mom3.md: momentum exchange on a 12-channel block gH (H = stabiliser of a diagonal line), degree <= DEG.
usage: DEG [bijective 0/1]"""
import sys, itertools, collections
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from universe24.algebra.group_2o import group
G = group(); TAB = G.multiplication
def rot(k, v): return tuple(sum(G.rotations[k][i][j]*v[j] for j in range(3)) for i in range(3))
P0, D = (1, 1, 1), (1, 1, -1)
H = [k for k in range(48) if rot(k, D) in (D, tuple(-a for a in D))]
assert len(H) == 12
e = next(k for k in H if all(TAB[k][h] == h for h in H)); H.remove(e); H.insert(0, e)
n = 12
mom = [rot(h, P0) for h in H]; assert len(set(mom)) == 6
ACT = [[H.index(TAB[k][h]) for h in H] for k in H]             # left action on slots
W = [(1, *mom[a]) for a in range(n)]
words = np.arange(1 << n)
PULL = np.stack([sum(((words >> ACT[a][i]) & 1) << i for i in range(n)) for a in range(n)], 1)   # a^-1 w
def solve(deg, cap=600):
    T = [sum(1 << p for p in c) for k in range(1, deg+1) for c in itertools.combinations(range(n), k)]
    T = np.array(T); M = ((T[None, :] & words[:, None]) == T[None, :]).astype(float)    # f = M c (f(0) = 0)
    nc, N = len(T), 1 << n
    eq = np.hstack([M, -np.eye(N)])
    cons = [LinearConstraint(eq, 0, 0)]
    rows, rhs = [], []
    for w in range(N):
        for r in range(4):
            row = np.zeros(nc+N)
            for a in range(n): row[nc+PULL[w, a]] += W[a][r]
            want = sum(W[a][r] for a in range(n) if w >> a & 1)
            rows.append(row); rhs.append(want)
    Ab = np.unique(np.column_stack([rows, rhs]), axis=0)
    cons.append(LinearConstraint(Ab[:, :-1], Ab[:, -1], Ab[:, -1]))
    classes = collections.defaultdict(list)
    for a in range(n): classes[mom[a]].append(a)
    obj = np.zeros(nc+N)
    for w in range(N):
        if bin(w).count('1') <= deg:
            for outs in classes.values():
                if not any(w >> a & 1 for a in outs):
                    for a in outs: obj[nc+PULL[w, a]] -= 1
    lb = np.r_[np.full(nc, -8.0), np.zeros(N)]; ub = np.r_[np.full(nc, 8.0), np.ones(N)]
    r = milp(obj, constraints=cons, bounds=Bounds(lb, ub), integrality=np.r_[np.zeros(nc), np.ones(N)], options={'time_limit': cap})
    return r, (None if r.x is None else np.rint(r.x[nc:]).astype(int))
def check(f):
    img = sum(f[PULL[:, a]] << a for a in range(n))
    exch = bad = 0
    for w in range(1 << n):
        y = int(img[w])
        p = lambda v: (bin(v).count('1'), *(sum(mom[a][i] for a in range(n) if v >> a & 1) for i in range(3)))
        c = lambda v: collections.Counter(mom[a] for a in range(n) if v >> a & 1)
        bad += p(w) != p(y); exch += c(w) != c(y)
    return bad, exch, len(set(img.tolist())) == 1 << n, img
def degree(values):
    c = values.copy()
    for i in range(n):
        hit = (words >> i) & 1 == 1; c[hit] -= c[words[hit] ^ (1 << i)]
    return max([bin(w).count('1') for w in range(1 << n) if c[w]] or [0])
if __name__ == '__main__':
    for deg in map(int, sys.argv[1:]):
        r, f = solve(deg)
        if f is None: print(f'degree {deg}: status {r.status} {r.message[:40]}'); continue
        bad, exch, bij, img = check(f)
        inv = None
        if bij:
            back = np.argsort(img); inv = max(degree((back >> a) & 1) for a in range(n))
        print(f'degree {deg}: status {r.status} objective {-r.fun:.0f} bound {r.mip_dual_bound}; conservation violations {bad}, words exchanging {exch}, bijective {bij}, degree {degree(f)}, inverse degree {inv}')
