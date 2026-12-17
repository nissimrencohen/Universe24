"""N79 fixed rule: retract a CSTOP stop point to convergence (next move < 1e-11) at floor B. usage: e52_retract_stop.py <src> <dst> (in OUT)"""
import json, sys, numpy as np, e32_n8_family as N8, e17_universal_cone as E17
E17.GAP, N8.CMIN = 0.15, 0.06
src, dst = sys.argv[1], sys.argv[2]
d = json.load(open(N8.OUT / src)); p0 = np.array(d['p']); p = p0.copy()
for i in range(60):
    q, _, _ = N8.retract(p); m = np.linalg.norm(q - p); p = q
    if m < 1e-11: break
print('calls', i + 1, 'last move', m, 'total', np.linalg.norm(p - p0), 'dc', N8.cval(p) - N8.cval(p0))
d['p'] = [float(x) for x in p]; d['note'] = 'retracted to convergence (fixed rule)'; (N8.OUT / dst).write_text(json.dumps(d) + '\n')
