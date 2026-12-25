"""Deg-4: every left-covariant number-conserving degree<=3 map on the 16-slot edge. usage: SHARD NSHARDS CAP_S"""
import sys, time, itertools
import numpy as np
from pysat.solvers import Solver
from pysat.card import CardEnc, EncType
import support_check as S
n = 16; els = sorted(S.N); mul = S.mul; idx = {x: i for i, x in enumerate(els)}
ACT = [[idx[mul(k, x)] for x in els] for k in els]
E = next(i for i in range(16) if all(ACT[i][j] == j for j in range(16)))
INVG = [next(h for h in range(16) if ACT[h][g] == E) for g in range(16)]
def automorphisms():
    T = [[ACT[a][b] for b in range(16)] for a in range(16)]
    def span(gen):
        word = {E: ()}; todo = [E]
        while todo:
            a = todo.pop()
            for i, g in enumerate(gen):
                c = T[a][g]
                if c not in word: word[c] = word[a]+(i,); todo.append(c)
        return word
    gen = next(list(p) for r in (1, 2, 3, 4) for p in itertools.combinations(range(16), r) if len(span(p)) == 16)
    word = span(gen); out = []
    for img in itertools.product(range(16), repeat=len(gen)):
        a = [None]*16
        for x, w in word.items():
            v = E
            for i in w: v = T[v][img[i]]
            a[x] = v
        if len(set(a)) == 16 and all(a[T[x][y]] == T[a[x]][a[y]] for x in range(16) for y in range(16)): out.append(a)
    return out
AUT = automorphisms()
def classes():
    seen, out = set(), []
    for rest in itertools.combinations([i for i in range(16) if i != E], 9):
        J = frozenset(rest) | {E}
        if J not in seen: out.append(sorted(J)); seen |= {frozenset(a[i] for i in J) for a in AUT}
    return out
def rot(g, m): return sum(1 << ACT[g][i] for i in range(16) if m >> i & 1)
REPS = []
_s = set()
for k in (2, 3):
    for c in itertools.combinations(range(16), k):
        m = sum(1 << i for i in c)
        if m not in _s: REPS.append((k, m)); _s |= {rot(g, m) for g in range(16)}
def solve(J, deadline):
    """yields truth tables of f on {0,1}^J (index bit p = slot J[p])."""
    top = 1024; cl = []
    def lit(a): return a+1
    def equal(lits, bound):
        nonlocal top
        for enc in (CardEnc.atleast, CardEnc.atmost):
            c = enc(lits=lits, bound=bound, top_id=top, encoding=EncType.seqcounter if bound < 3 else EncType.mtotalizer)
            cl.extend(c.clauses); top = max(top, c.nv)
    cl.append([-lit(0)])
    for p, j in enumerate(J): cl.append([lit(1 << p) if j == E else -lit(1 << p)])
    for D in itertools.combinations(range(10), 4):
        sub = [(sum(1 << d for d in c), (4-r) & 1) for r in range(5) for c in itertools.combinations(D, r)]
        dm = sum(1 << d for d in D)
        for base in range(1024):
            if base & dm: continue
            equal([-lit(base | s) if odd else lit(base | s) for s, odd in sub], 8)
    pos = {j: p for p, j in enumerate(J)}
    for k, m in REPS:
        words = [rot(INVG[g], m) for g in range(16)]
        equal([lit(sum(1 << pos[i] for i in J if w >> i & 1)) for w in words], k)
    main = [sum(1 << p for p in c) for k in (2, 3) for c in itertools.combinations(range(10), k)]
    with Solver(name='cd15', bootstrap_with=cl) as sol:
        while sol.solve():
            v = sol.get_model(); f = np.array([v[i] > 0 for i in range(1024)], dtype=np.int8)
            sol.add_clause([-lit(a) if f[a] else lit(a) for a in main]); yield f
            if time.time() > deadline: raise TimeoutError
M16 = np.arange(1 << 16)
def table(f, J):
    """the whole gate as image words."""
    img = np.zeros(1 << 16, dtype=np.int64)
    for g in range(16):
        a = np.zeros(1 << 16, dtype=np.int64)
        for p, j in enumerate(J): a |= ((M16 >> ACT[g][j]) & 1) << p            # (g^-1 x)_j = x_{g j}
        img |= f[a].astype(np.int64) << g
    return img
if __name__ == '__main__':
    shard, ns, cap = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]); C = classes()
    print('aut', len(AUT), 'classes', len(C), flush=True); t0 = time.time(); seen = set(); done = 0
    out = open(f'../runs/deg3/full_{shard}.txt', 'w')
    for ci in range(shard, len(C), ns):
        t = time.time(); models = new = 0
        try:
            for f in solve(C[ci], t0+cap):
                models += 1; img = table(f, C[ci]); key = img.tobytes()
                if key in seen: continue
                seen.add(key)
                if len(np.unique(img)) != 1 << 16: continue
                new += 1; out.write(f'{ci} {",".join(map(str, C[ci]))} {"".join(map(str, f))}\n'); out.flush()
        except TimeoutError:
            print('END TIMEOUT in class', ci, 'classes done', done, f'{time.time()-t0:.0f}s'); sys.exit()
        done += 1; print('class', ci, 'models', models, 'new bijective', new, f'{time.time()-t:.1f}s', flush=True)
    print('END complete: classes', done, f'{time.time()-t0:.0f}s')
