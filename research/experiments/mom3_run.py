"""PREREG_LOCAL_mom3.md, all slot sets. usage: PROCS TOTAL_S"""
import sys, time, json
from multiprocessing import Pool
import numpy as np
import p1w_search  # noqa: F401
import mom3_milp as Q
def one(i):
    t = time.time(); r = Q.solve(Q.SETS[i], 600)
    best = None if r.x is None else -r.fun
    ok = r.status == 0 and best is not None and abs(best) < 1e-6 and abs(r.mip_dual_bound) < 1e-6
    return i, r.status, best, ok, time.time()-t
if __name__ == '__main__':
    procs, total = int(sys.argv[1]), float(sys.argv[2]); t0 = time.time(); n = z = 0; bad = []
    with Pool(procs) as pool, open('research/runs/mom3/sets.jsonl', 'a') as f:
        for i, status, best, ok, s in pool.imap_unordered(one, range(len(Q.SETS))):
            f.write(json.dumps([i, status, best, ok, round(s, 1)])+'\n'); f.flush(); n += 1; z += ok
            if not ok: bad.append((i, status, best)); print('NOT ZERO', i, status, best, flush=True)
            if time.time()-t0 > total: print('END cap'); break
    print(f'sets done {n}/{len(Q.SETS)}, zero-exchange {z}, other {len(bad)} {bad[:5]}, s={time.time()-t0:.0f}')
