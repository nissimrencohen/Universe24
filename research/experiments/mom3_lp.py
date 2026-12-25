"""Is the plain LP relaxation of mom3_milp already 0? (If so the result needs no integer search.) usage: PROCS"""
import sys, itertools, collections
from multiprocessing import Pool
import numpy as np
from scipy.optimize import milp
import p1w_search  # noqa: F401
import mom3_milp as Q
def relaxed(*a, **k):
    k['integrality'] = 0 * k['integrality']
    return milp(*a, **k)
def one(i):
    Q.milp = relaxed
    r = Q.solve(Q.SETS[i], 600)
    return None if r.status else round(-r.fun, 6)
if __name__ == '__main__':
    with Pool(int(sys.argv[1])) as pool: v = pool.map(one, range(len(Q.SETS)), chunksize=5)
    c = collections.Counter(v)
    print(f'LP relaxation over {len(v)} sets: zero {c[0.0]}, positive {sum(n for k, n in c.items() if k)}, failed {c[None]}, values {sorted(c.items(), key=str)[:6]}')
