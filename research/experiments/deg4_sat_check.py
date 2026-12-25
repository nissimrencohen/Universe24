"""Second solver for Deg-4: per class, SAT (cadical) with every listed gate blocked must be UNSAT. usage: CAP_S CLASS..."""
import io, contextlib, sys, itertools, time, glob
import numpy as np
from pysat.solvers import Solver
from pysat.card import CardEnc, EncType
with contextlib.redirect_stdout(io.StringIO()):
    import deg4_full as D
M16 = D.M16
known = {}
for fn in glob.glob('../runs/deg3/full_[0-9].txt'):
    for line in open(fn):
        ci, J, bits = line.split(); img = D.table(np.array([int(c) for c in bits], np.int8), [int(x) for x in J.split(',')]); known[img.tobytes()] = img
C = D.classes()
def check(ci, cap):
    J = C[ci]; pos = {j: p for p, j in enumerate(J)}; top = 1024; cl = []
    lit = lambda a: a+1
    def card(lits, bound, lo=True):
        nonlocal top
        for enc in ([CardEnc.atleast] if lo else [])+[CardEnc.atmost]:
            c = enc(lits=lits, bound=bound, top_id=top, encoding=EncType.kmtotalizer); cl.extend(c.clauses); top = max(top, c.nv)
    cl.append([-lit(0)])
    for p, j in enumerate(J): cl.append([lit(1 << p) if j == D.E else -lit(1 << p)])
    for Dm in itertools.combinations(range(10), 4):
        sub = [(sum(1 << d for d in c), (4-r) & 1) for r in range(5) for c in itertools.combinations(Dm, r)]
        dm = sum(1 << d for d in Dm)
        for base in range(1024):
            if not base & dm: card([-lit(base | s) if odd else lit(base | s) for s, odd in sub], 8)
    key = lambda g, w: sum(1 << pos[i] for i in J if D.rot(D.INVG[g], w) >> i & 1)
    for k, m in D.REPS: card([lit(key(g, m)) for g in range(16)], k)
    for k in (2, 3):
        words = [sum(1 << i for i in c) for c in itertools.combinations(range(16), k)]
        for kk, t in D.REPS:
            if kk != k: continue
            outs = [i for i in range(16) if t >> i & 1]; hits = []
            for w in words:
                keys = sorted({key(g, w) for g in outs}); top += 1; z = top
                cl.append([-lit(a) for a in keys]+[z]); cl.extend([-z, lit(a)] for a in keys); hits.append(z)
            card(hits, 1)
    # block every listed gate whose f depends only on J
    blocked = 0
    words_J = [sum(1 << J[p] for p in range(10) if x >> p & 1) for x in range(1024)]
    for img in known.values():
        f = img & (1 << D.E) != 0                      # S_e
        rest = M16 & ~sum(1 << j for j in J)
        if not np.all(f == f[M16 & ~rest]): continue
        cl.append([-lit(x) if f[words_J[x]] else lit(x) for x in range(1024)]); blocked += 1
    t = time.time(); skipped = 0; verdict = 'timeout'
    with Solver(name='cd15', bootstrap_with=cl) as s:
        import threading
        timer = threading.Timer(cap, s.interrupt); timer.start()
        while True:
            r = s.solve_limited(expect_interrupt=True)
            if r is False: verdict = 'UNSAT (complete)'; break
            if r is None: break
            v = s.get_model(); f = np.array([v[x] > 0 for x in range(1024)], dtype=np.int8)
            if len(np.unique(D.table(f, J))) == 65536: verdict = 'SAT: A MISSED SOLUTION'; break
            s.add_clause([-lit(x) if f[x] else lit(x) for x in range(1024)]); skipped += 1     # not reversible overall
        timer.cancel()
    print('class', ci, 'blocked', blocked, 'irreversible skipped', skipped, verdict, f'{time.time()-t:.0f}s', flush=True)
if __name__ == '__main__':
    for ci in map(int, sys.argv[2:]): check(ci, float(sys.argv[1]))
