"""Deg-3, complete: all-SAT enumeration of 8-slot degree<=3 covariant number-conserving bijections. usage: CAP_S"""
import sys, time, itertools, json
from pysat.solvers import Solver
from pysat.card import CardEnc, EncType
import deg3_bind as B
els, mul = B.els, B.mul
idx = {x: i for i, x in enumerate(els)}
ACT = [[idx[mul(k, x)] for x in els] for k in els]
def act(k, w): return sum(1 << ACT[k][i] for i in range(8) if w >> i & 1)
words = {k: [w for w in range(256) if bin(w).count('1') == k] for k in range(9)}
def orbits(k):
    seen, out = set(), []
    for w in words[k]:
        if w not in seen: out.append(w); seen |= {act(g, w) for g in range(8)}
    return out
ORB = [(k, w) for k in (2, 3) for w in orbits(k)]
where = {}
for o, (k, w) in enumerate(ORB):
    for g in range(8): where.setdefault(act(g, w), (o, g))
top = 0
def new():
    global top; top += 1; return top
X = []
for k, w in ORB:
    stab = [g for g in range(8) if act(g, w) == w]
    X.append({m: new() for m in words[k] if all(act(g, m) == m for g in stab)})
clauses = []
def card(lits, lo, hi):
    global top
    for enc, bound in ((CardEnc.atleast, lo), (CardEnc.atmost, hi)):
        if (enc is CardEnc.atleast and bound <= 0) or (enc is CardEnc.atmost and bound >= len(lits)): continue
        c = enc(lits=lits, bound=bound, top_id=top, encoding=EncType.seqcounter); clauses.extend(c.clauses); top = max(top, c.nv)
for d in X: clauses.append(list(d.values())); card(list(d.values()), 1, 1)
for k in (2, 3):                                              # different orbits have different image orbits
    for t in orbits(k):
        T = {act(g, t) for g in range(8)}; lits = [v for o, (kk, _) in enumerate(ORB) if kk == k for m, v in X[o].items() if m in T]
        card(lits, 0, 1)
bit = {}
def has(word, i):                                             # literal: slot i is in S(word), word of weight 2 or 3
    if (word, i) not in bit:
        o, g = where[word]; v = new(); bit[word, i] = v
        src = [x for m, x in X[o].items() if act(g, m) >> i & 1]
        clauses.append([-v]+src); clauses.extend([v, -x] for x in src)
    return bit[word, i]
for w in orbits(4):
    bits = [j for j in range(8) if w >> j & 1]
    for i in range(8):
        lits = [has(sum(1 << j for j in c), i) for c in itertools.combinations(bits, 3)]
        lits += [-has(sum(1 << j for j in c), i) for c in itertools.combinations(bits, 2)]
        s = w >> i & 1                                        # S(lone) = lone
        card(lits, 6-s, 7-s)                                  # sum3 - sum2 + s in {0,1}
if __name__ == '__main__':
    cap = float(sys.argv[1]); t0 = time.time(); n = 0; good = 0; out = open('../runs/deg3/all_sat.out', 'w')
    with Solver(name='cd15', bootstrap_with=clauses) as S:
        complete = True
        while True:
            if not S.solve(): break
            model = set(l for l in S.get_model() if l > 0)
            choice = [next(m for m, v in X[o].items() if v in model) for o in range(len(ORB))]
            S.add_clause([-X[o][m] for o, m in enumerate(choice)]); n += 1
            low = {act(g, w): act(g, choice[o]) for o, (k, w) in enumerate(ORB) for g in range(8)}
            try:
                full = B.full(low)
            except AssertionError:
                continue                                      # fails above weight 4 or not bijective
            good += 1; out.write('GATE'+''.join(f' {a}:{b}' for a, b in sorted(low.items()))+'\n'); out.flush()
            if n % 200 == 0: print('models', n, 'gates', good, f'{time.time()-t0:.0f}s', flush=True)
            if time.time()-t0 > cap: complete = False; break
    print('END models', n, 'gates', good, 'complete' if complete else 'TIMEOUT', f'{time.time()-t0:.0f}s')
