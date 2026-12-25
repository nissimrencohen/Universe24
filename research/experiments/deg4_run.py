"""Deg-4 full run. usage: SHARD NSHARDS PER_CLASS_S TOTAL_S"""
import io, contextlib, sys, time, glob
import numpy as np
with contextlib.redirect_stdout(io.StringIO()):
    import deg4_cp as P
D = P.D
shard, ns, per, total = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4])
C = D.classes(); t0 = time.time(); seen = set()
out = open(f'../runs/deg3/full_{shard}.txt', 'a')                        # append: a restarted run keeps earlier gates
done = {int(l.split()[1]) for f in glob.glob('../runs/deg3/deg4_*.log') for l in open(f) if l.startswith('class') and ' complete ' in l}
for ci in range(shard, len(C), ns):
    if ci in done: continue
    if time.time()-t0 > total: print('END cap reached before class', ci); break
    t = time.time(); n = [0, 0]
    def on(f, J=C[ci]):
        n[0] += 1; a = np.array(f, np.int8); img = D.table(a, J); key = hash(img.tobytes())
        if key in seen: return
        seen.add(key)
        if len(np.unique(img)) == 65536: n[1] += 1; out.write(f'{ci} {",".join(map(str, J))} {"".join(map(str, f))}\n'); out.flush()
    ok = P.enumerate_class(C[ci], on, min(per, total-(t-t0)+1))
    print('class', ci, 'solutions', n[0], 'new bijective', n[1], 'complete' if ok else 'OPEN', f'{time.time()-t:.1f}s', flush=True)
else: print('END all classes of this shard', f'{time.time()-t0:.0f}s')
