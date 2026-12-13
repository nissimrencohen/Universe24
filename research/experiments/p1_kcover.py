"""P1 registered descriptive: fraction of the 8^3 K grid with an (uncertified) sector gap >= 0.05 at n = 24,
for the top distinct coin per sigma. Writes runs/P1_composite/kcover.json."""
import os
os.environ.setdefault('OMP_NUM_THREADS', '4')
import json
import numpy as np
import p1_composite as P
import p1_search as S

OUT = S.OUT
n, nK = 24, 8
an = json.loads((OUT / 'analysis.json').read_text())
cert = json.loads((OUT / 'certify.json').read_text())
cands = cert if isinstance(cert, list) else cert.get('candidates', cert.get('certified'))
res = {}
for sig, v in an['per_sigma'].items():
    top = v['distinct'][0]
    c = next(c for c in cands if c['sig'] == sig and c['h'] == top['h'] and c['dir'] == top['dir']
             and c.get('G96') is not None and abs(c['G96'] - top['G96']) < 1e-12)
    C = S.coin_sig(c['h'], np.array(c['y']), sig)
    W = P.bands(C, P.kgrid(n))
    Ks = [(a * n // nK, b * n // nK, d * n // nK) for a in range(nK) for b in range(nK) for d in range(nK)]
    g = P.continuum_gaps(W, n, Ks)
    gs = np.array([g[(K, sig)] for K in Ks])
    res[sig] = {'h': c['h'], 'dir': c['dir'], 'G96_K0': top['G96'], 'frac_ge_0.05': float((gs >= 0.05).mean()),
                'frac_ge_0.25': float((gs >= 0.25).mean()), 'min': float(gs.min()), 'median': float(np.median(gs)),
                'gap_by_K': {str(K): float(x) for K, x in zip(Ks, gs)}}
    print(sig, {k: (round(x, 3) if isinstance(x, float) else x) for k, x in res[sig].items() if k != 'gap_by_K'}, flush=True)
(OUT / 'kcover.json').write_text(json.dumps(res))
