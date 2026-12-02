"""E03: four-run causal contrast, momentum-proxy counterexample, smaller README claims (Engine only)."""
from _common import save, RUNS
import gzip, json
import numpy as np
from collections import Counter
from harness.u24h import engine_evolve, evolve, momentum_proxy, metrics
from universe24.model import (G, EDGE_ROOT, edge_quartets, make_model_bundle, coupling_tensor)
from universe24.load import integer_work_profile, face_load_profile

res = {}
# --- four-run causal contrast (MODEL.md): probe at source, two downstream occupants
L, N = 5, 125
src, dn = np.ravel_multi_index((2, 2, 2), (L,) * 3), np.ravel_multi_index((3, 2, 2), (L,) * 3)
empty = np.zeros((48, N), dtype=np.int8); probe = empty.copy(); bg = empty.copy()
probe[0, src] = 1; bg[EDGE_ROOT, dn] = 1; bg[G.power(EDGE_ROOT, 3), dn] = 1
runs = {law: [(engine_evolve(b, L, 4)[0] if law == 'capacity' else evolve(b, L, 4, 'free'))
              for b in (empty, probe, bg, probe + bg)] for law in ('capacity', 'free')}
for law, (e, p, b, c) in runs.items():
    res[f'contrast_{law}'] = [int(np.abs((c[t] - b[t] - p[t] + e[t]).sum(0)).sum()) for t in range(5)]
# --- momentum counterexample (PHYSICS.md): quartet rooted at channel 0, word (1,1,1,0)
L = 3
q0 = next(q for q in edge_quartets(L) if q[0][0] == 0)
bits = np.zeros((48, 27), dtype=np.int8)
for (g, n), v in zip(q0, (1, 1, 1, 0)):
    bits[g, n] = v
h, _ = engine_evolve(bits, L, 1)
res['momentum'] = {'before': momentum_proxy(h[0]), 'after': momentum_proxy(h[1]), 'Q': [int(x.sum()) for x in h],
                   'expected': [[1, 3, 1], [-1, 3, -1]]}
# isolated carrier: proxy conserved
iso = np.zeros((48, 27), dtype=np.int8); iso[5, 13] = 1
res['momentum_isolated_series'] = [momentum_proxy(x) for x in engine_evolve(iso, 3, 6)[0]]
# --- default radius-0 total 54; work schedule; clicks only C0
b0 = make_model_bundle(L=7)
res['default_radius0_total'] = int((b0.seed.b - 1).sum())
w = integer_work_profile(b0.seed, b0.tensor)['canonical_scalar_schedule_per_node']
res['work_schedule'] = w
t = coupling_tensor()
res['monomials'] = len(t.monomials); res['max_degree'] = max(m.degree for m in t.monomials)
with gzip.open(RUNS / 'phase1' / 'output' / 'clicks.jsonl.gz', 'rt') as s:
    kinds = Counter(json.loads(l)['kind'] for l in s)
res['headline_click_kinds'] = dict(kinds)
rep = json.loads((RUNS / 'phase1' / 'output' / 'validation.json').read_text())
res['headline_max_integer_bits'] = max(rep['maximum_integer_bits_by_step'])
# --- halo root invariance: all 48 roots give identical metric series (2O covariance)
ref = None; same = True
for root in range(48):
    bb = np.asarray(make_model_bundle(L=7, radius=1, root=root).seed.b - 1, dtype=np.int8)
    ser = [(m['support'], m['S2'], m['blocked_quartets']) for m in (metrics(x, 7) for x in evolve(bb, 7, 24))]
    ref = ref or ser; same &= ser == ref
res['halo_root_invariant_metrics'] = same
print(save('E03_causal_momentum_misc', res))
for k, v in res.items():
    print(k, v)
