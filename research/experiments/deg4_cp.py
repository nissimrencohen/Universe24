"""Deg-4 with CP-SAT: integer monomial coefficients of f, one solution test. usage: CLASS SECONDS WORKERS"""
import io, contextlib, sys, itertools, time
from ortools.sat.python import cp_model
with contextlib.redirect_stdout(io.StringIO()):
    import deg4_full as D
J = None; pos = {}
if __name__ == "__main__": J = D.classes()[int(sys.argv[1])]; pos = {j: p for p, j in enumerate(J)}
def build():
    m = cp_model.CpModel(); y = [m.new_bool_var(f'y{x}') for x in range(1024)]
    c = {}
    for k in (1, 2, 3):
        for T in itertools.combinations(range(10), k):
            t = sum(1 << p for p in T)
            c[t] = m.new_constant(int(J[T[0]] == D.E)) if k == 1 else m.new_int_var(-8, 8, f'c{t}')
    for x in range(1024):
        terms = []; t = x
        while t:
            if t in c: terms.append(c[t])
            t = (t-1) & x
        m.add(y[x] == sum(terms))
    for k, w in D.REPS:                                          # number conservation, on words and on coefficients
        words = [D.rot(D.INVG[g], w) for g in range(16)]
        keys = [sum(1 << pos[i] for i in J if v >> i & 1) for v in words]
        m.add(sum(y[a] for a in keys) == k)
        m.add(sum(c[sum(1 << pos[i] for i in J if v >> i & 1)] for v in words if all(i in pos for i in range(16) if v >> i & 1)) == 0)
    for k in (2, 3):                                             # reversibility on k carriers: one source per output word
        words = [sum(1 << i for i in q) for q in itertools.combinations(range(16), k)]
        key = lambda g, w: sum(1 << pos[i] for i in J if D.rot(D.INVG[g], w) >> i & 1)
        for kk, t in D.REPS:
            if kk != k: continue
            outs = [i for i in range(16) if t >> i & 1]; hits = []
            for w in words:
                keys = sorted({key(g, w) for g in outs})
                z = m.new_bool_var('')
                m.add_bool_or([y[a].Not() for a in keys]+[z])
                for a in keys: m.add_implication(z, y[a])
                hits.append(z)
            m.add(sum(hits) == 1)
    return m, y, c
if __name__ == '__main__':
    m, y, c = build(); s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = float(sys.argv[2]); s.parameters.num_workers = int(sys.argv[3])
    t = time.time(); r = s.solve(m); print('CP', s.status_name(r), f'{time.time()-t:.1f}s', 'nontrivial', sum(abs(s.value(v)) for k, v in c.items() if bin(k).count('1') > 1) if r in (2, 4) else None)

class Collect(cp_model.CpSolverSolutionCallback):
    def __init__(s, y, on): super().__init__(); s.y, s.on = y, on
    def on_solution_callback(s): s.on(tuple(int(s.value(v)) for v in s.y))
def enumerate_class(J_, on, seconds):
    """all f on class J_; returns True if the enumeration completed."""
    global J, pos
    J = J_; pos = {j: p for p, j in enumerate(J)}; m, y, c = build(); s = cp_model.CpSolver()
    p = s.parameters; p.enumerate_all_solutions = True; p.num_workers = 1; p.max_time_in_seconds = seconds
    return s.solve(m, Collect(y, on)) == cp_model.OPTIMAL
