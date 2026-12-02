"""E01: README headline burst (size 7, radius 1) with the real Engine.

Claims: total occupation 366 conserved over 24 updates; occupied-node support
25/137/32 at updates 0/5/12; no-halo control identical to free transport.
Also: same halo preparation under free transport (is the gate helping?).
"""
from _common import save
import numpy as np
from harness.u24h import engine_evolve, evolve, metrics
from universe24.model import make_model_bundle

L, T = 7, 24
res = {}
for name, halo in (('halo', True), ('no_halo', False)):
    seed = make_model_bundle(L=L, pattern='burst', radius=1, halo=halo).seed
    bits = np.asarray(seed.b - 1, dtype=np.int8)
    eng, _ = engine_evolve(bits, L, T)
    free = evolve(bits, L, T, 'free')
    res[name] = {
        'engine': [metrics(h, L) for h in eng],
        'free': [metrics(h, L) for h in free],
        'engine_equals_free_every_step': all(np.array_equal(a, b) for a, b in zip(eng, free)),
        'first_step_engine_differs_from_free': next((t for t, (a, b) in enumerate(zip(eng, free)) if not np.array_equal(a, b)), None),
    }
h = res['halo']['engine']
res['claims'] = {
    'Q_conserved_366': all(m['Q'] == 366 for m in h),
    'support_0_5_12': [h[0]['support'], h[5]['support'], h[12]['support']],
    'support_0_5_12_expected': [25, 137, 32],
    'no_halo_matches_free': res['no_halo']['engine_equals_free_every_step'],
    'no_halo_gate_activations': sum(m['blocked_quartets'] for m in res['no_halo']['engine']),
    'halo_gate_activations': sum(m['blocked_quartets'] for m in h),
}
print(save('E01_headline', res))
for law in ('engine', 'free'):
    print(law, 'support', [m['support'] for m in res['halo'][law]])
    print(law, 'conc   ', [round(m['conc'], 1) for m in res['halo'][law]])
print(res['claims'])
