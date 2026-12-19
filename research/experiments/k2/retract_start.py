"""Re-retract an n8 endpoint onto the U1/tensor manifold so that e32's preflight (a) (retraction move <= 1e-10) accepts it as a start.
Uses e32's own retract() with the driver's module state (E17.GAP = floor, N8.CMIN = 0.06, as e57 sets them).
Writes <out> with 'p' replaced and provenance fields; reports the move, |dc|, residuals and a second-retraction move.
Usage (from research/experiments): python k2/retract_start.py <in n8 json> <out n8 json> <floor gap>"""
import json, sys, hashlib, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
import numpy as np
import e17_universal_cone as E17
import e32_n8_family as N8
src, dst, g = sys.argv[1], sys.argv[2], float(sys.argv[3])
E17.GAP, N8.CMIN = g, 0.06
d = json.loads((N8.OUT / src).read_text()); p = np.array(d['p'])
q, u1, t2 = N8.retract(p); q2, _, _ = N8.retract(q)
rep = {'floor': g, 'move': float(np.linalg.norm(q - p)), 'dc': float(abs(N8.cval(q) - N8.cval(p))), 'u1': u1, 't2': t2,
       'second_move': float(np.linalg.norm(q2 - q))}
out = {'p': q.tolist(), 'retracted_from': src, 'retracted_from_sha256': hashlib.sha256((N8.OUT / src).read_bytes()).hexdigest(), 'retract_report': rep}
(N8.OUT / dst).write_text(json.dumps(out) + '\n')
print(json.dumps(rep), hashlib.sha256((N8.OUT / dst).read_bytes()).hexdigest())
