"""Deg-3, 16 slots: is there a degree<=3 gate on the whole edge with none of u, d, s autonomous? usage: CAP_S [require]
require: letters of the variables that must be non-autonomous (default uds)."""
import sys, time, itertools, random
import numpy as np
from pysat.solvers import Solver
from pysat.card import CardEnc, EncType
import support_check as S
n = 16; els = sorted(S.N); mul = S.mul; z = mul(S.h, S.h); idx = {x: i for i, x in enumerate(els)}
ACT = [[idx[mul(k, x)] for x in els] for k in els]
import os
for _k in [int(t) for t in os.environ.get('RIGHT', '').split(',') if t]:           # extra right-multiplication symmetry
    ACT.append([idx[mul(x, els[_k])] for x in els])
_seen = {tuple(p) for p in ACT}; _todo = list(_seen)
while _todo:
    p = _todo.pop()
    for q in ACT:
        r = tuple(q[i] for i in p)
        if r not in _seen: _seen.add(r); _todo.append(r)
ACT = [list(p) for p in sorted(_seen)]; G = len(ACT)
def act(k, w): return sum(1 << ACT[k][i] for i in range(n) if w >> i & 1)
def mask(c): return sum(1 << i for i in c)
words = {k: [mask(c) for c in itertools.combinations(range(n), k)] for k in (1, 2, 3, 4)}
def orbits(k):
    seen, out = set(), []
    for w in words[k]:
        if w not in seen: out.append(w); seen |= {act(g, w) for g in range(G)}
    return out
ORB = [(k, w) for k in (2, 3) for w in orbits(k)]
where = {}
for o, (k, w) in enumerate(ORB):
    for g in range(G): where.setdefault(act(g, w), (o, g))
top = 0; clauses = []
def new():
    global top; top += 1; return top
X = []
for k, w in ORB:
    stab = [g for g in range(G) if act(g, w) == w]
    X.append({m: new() for m in words[k] if all(act(g, m) == m for g in stab)})
def card(lits, lo, hi):
    global top
    for enc, bound, skip in ((CardEnc.atleast, lo, lo <= 0), (CardEnc.atmost, hi, hi >= len(lits))):
        if skip: continue
        c = enc(lits=lits, bound=bound, top_id=top, encoding=EncType.seqcounter); clauses.extend(c.clauses); top = max(top, c.nv)
for d in X: card(list(d.values()), 1, 1)
for k in (2, 3):
    for t in orbits(k):
        T = {act(g, t) for g in range(G)}
        card([v for o, (kk, _) in enumerate(ORB) if kk == k for m, v in X[o].items() if m in T], 0, 1)
bit = {}
def has(word, i):
    if bin(word).count('1') == 1: return TRUE if word >> i & 1 else -TRUE
    if (word, i) not in bit:
        o, g = where[word]; v = new(); bit[word, i] = v
        src = [x for m, x in X[o].items() if act(g, m) >> i & 1]
        clauses.append([-v]+src); clauses.extend([v, -x] for x in src)
    return bit[word, i]
TRUE = new(); clauses.append([TRUE])
for w in orbits(4):
    bits = [j for j in range(n) if w >> j & 1]
    for i in range(n):
        lits = [has(mask(c), i) for c in itertools.combinations(bits, 3)] + [-has(mask(c), i) for c in itertools.combinations(bits, 2)]
        s = w >> i & 1
        card(lits, 6-s, 7-s)
pid = [min(x, mul(x, z)) for x in els]; PAIRS = [[i for i in range(n) if pid[i] == p] for p in sorted(set(pid))]
F = {'u': lambda c: c > 0, 'd': lambda c: c == 2, 's': lambda c: c == 1}
def out_var(name, w, p):
    a, b = (has(w, i) for i in PAIRS[p]); y = new()
    if name == 'u': clauses.extend([[-y, a, b], [y, -a], [y, -b]])
    elif name == 'd': clauses.extend([[y, -a, -b], [-y, a], [-y, b]])
    else: clauses.extend([[-y, a, b], [-y, -a, -b], [y, -a, b], [y, a, -b]])
    return y
def require_non_autonomous(name):
    classes = {}
    for w in words[1]+words[2]+words[3]:
        classes.setdefault(tuple(F[name](sum(w >> i & 1 for i in P)) for P in PAIRS), []).append(w)
    wit = []
    for ws in classes.values():
        if len(ws) < 2: continue
        for p in range(len(PAIRS)):
            ys = [out_var(name, w, p) for w in ws]; a = new(); wit.append(a)
            clauses.append([-a]+ys); clauses.append([-a]+[-y for y in ys])
    clauses.append(wit)
SUB = [[i for i in range(n) if m >> i & 1] for m in range(1 << n)]
W = np.array([bin(m).count('1') for m in range(1 << n)])
def full(low):
    """whole truth table of the degree<=3 extension; None if not a bijection of {0,1}^16."""
    c = np.zeros((1 << n, n), dtype=np.int32)
    for w, v in low.items(): c[w] = [(v >> i) & 1 for i in range(n)]
    for b in range(n):                                             # Moebius
        m = np.arange(1 << n)[(np.arange(1 << n) >> b & 1) == 1]; c[m] -= c[m ^ (1 << b)]
    c[W > 3] = 0
    for b in range(n):                                             # zeta
        m = np.arange(1 << n)[(np.arange(1 << n) >> b & 1) == 1]; c[m] += c[m ^ (1 << b)]
    if c.min() < 0 or c.max() > 1:
        rows, cols = np.nonzero((c < 0) | (c > 1)); order = np.argsort(W[rows], kind='stable'); out = []; seen = set()
        for w, i in zip(rows[order].tolist(), cols[order].tolist()):
            key = min((act(g, w), ACT[g][i]) for g in range(G))
            if key not in seen: seen.add(key); out.append(key)
            if len(out) == 40: break
        return out
    img = c @ (1 << np.arange(n))
    return img if len(np.unique(img)) == 1 << n else None
def heavy_constraint(w, i, lit=None):
    lit = lit or has
    """S(w)_i in {0,1} for a word of weight k >= 5, as a cardinality constraint (literals repeated by coefficient)."""
    bits = [j for j in range(n) if w >> j & 1]; k = len(bits); c2 = k-3; c1 = (k-2)*(k-3)//2
    lits = [lit(mask(c), i) for c in itertools.combinations(bits, 3)]
    pairs_ = [-lit(mask(c), i) for c in itertools.combinations(bits, 2)]
    lits += pairs_*c2
    base = c1*(w >> i & 1) - c2*len(pairs_)
    card(lits, -base, 1-base)
ibit = {}
def has_inv(t, i):                                            # literal: slot i is in S^-1(t), t of weight 1, 2 or 3
    k = bin(t).count('1')
    if k == 1: return TRUE if t >> i & 1 else -TRUE
    if (t, i) not in ibit:
        v = new(); ibit[t, i] = v; src = []
        for o, (kk, w) in enumerate(ORB):
            if kk != k: continue
            for g in range(G):
                if not act(g, w) >> i & 1: continue
                src += [x for m, x in X[o].items() if act(g, m) == t]
        src = sorted(set(src)); clauses.append([-v]+src); clauses.extend([v, -x] for x in src)
    return ibit[t, i]
def inverse_violations(img):
    inv = np.empty(1 << n, dtype=np.int64); inv[img] = np.arange(1 << n)
    c = ((inv[:, None] >> np.arange(n)) & 1).astype(np.int32)
    for b in range(n):
        m = np.arange(1 << n)[(np.arange(1 << n) >> b & 1) == 1]; c[m] -= c[m ^ (1 << b)]
    c[W > 3] = 0
    for b in range(n):
        m = np.arange(1 << n)[(np.arange(1 << n) >> b & 1) == 1]; c[m] += c[m ^ (1 << b)]
    rows, cols = np.nonzero((c < 0) | (c > 1)); order = np.argsort(W[rows], kind='stable'); out = []; seen = set()
    for w, i in zip(rows[order].tolist(), cols[order].tolist()):
        key = min((act(g, w), ACT[g][i]) for g in range(G))
        if key not in seen: seen.add(key); out.append(key)
        if len(out) == 40: break
    return out
def degree_of(img):
    inv = np.empty(1 << n, dtype=np.int64); inv[img] = np.arange(1 << n)
    c = ((inv[:, None] >> np.arange(n)) & 1).astype(np.int32)
    for b in range(n):
        m = np.arange(1 << n)[(np.arange(1 << n) >> b & 1) == 1]; c[m] -= c[m ^ (1 << b)]
    return int(W[np.any(c != 0, axis=1)].max())
if __name__ == '__main__':
    cap = float(sys.argv[1]); req = sys.argv[2] if len(sys.argv) > 2 else 'uds'
    for name in req: require_non_autonomous(name)
    print('orbits', len(ORB), 'vars', top, 'clauses', len(clauses), 'require non-autonomous', req, flush=True)
    t0 = time.time(); models = heavy = 0
    with Solver(name=sys.argv[3] if len(sys.argv) > 3 else 'cd15', bootstrap_with=clauses) as sol:
        while True:
            if not sol.solve(): print(f'UNSAT: no such gate. models rejected {models} ({time.time()-t0:.0f}s)'); break
            model = set(l for l in sol.get_model() if l > 0)
            choice = [next(m for m, v in X[o].items() if v in model) for o in range(len(ORB))]
            models += 1
            low = {0: 0}; low.update({1 << i: 1 << i for i in range(n)})
            low.update({act(g, w): act(g, choice[o]) for o, (k, w) in enumerate(ORB) for g in range(G)})
            img = full(low)
            if isinstance(img, list):                         # violated heavy words: add their constraints
                before = len(clauses)
                for w, i in img: heavy_constraint(w, i)
                for cl in clauses[before:]: sol.add_clause(cl)
                heavy += len(img)
            else:
                sol.add_clause([-X[o][m] for o, m in enumerate(choice)])
                if img is not None and os.environ.get('INV'):
                    before = len(clauses)
                    for w, i in inverse_violations(img): heavy_constraint(w, i, has_inv)
                    for cl in clauses[before:]: sol.add_clause(cl)
            if img is not None and not isinstance(img, list):
                dg = degree_of(img)
                print('GATE inverse degree', dg, ' '.join(f'{w}:{v}' for w, v in low.items() if w != v), flush=True)
                if dg <= 3: print(f'FOUND degree-3 gate with non-autonomous {req} after {models} models ({time.time()-t0:.0f}s)'); break
            if models % 20 == 0: print('models', models, 'heavy constraints', heavy, f'{time.time()-t0:.0f}s', flush=True)
            if time.time()-t0 > cap: print('TIMEOUT models', models); break
