"""E04: red team -- lattice size, recurrence and long-horizon mixing.

(a) Radius-1 halo burst on L in {7,9,11,13,15}: is 25/137/32 (and reconcentration) a periodic-box effect?
(b) Exact recurrence (first return) of the headline preparation under both laws.
(c) Long-horizon coarse relaxation: time-averaged concentration over late windows,
    capacity vs free vs the random-placement baseline. Free transport is a permutation
    of single carriers (no mixing); does the gate mix?
"""
from _common import save
import time
import numpy as np
from harness.u24h import evolve, metrics, first_return, step, validate_fast
from universe24.model import make_model_bundle

res = {'size_scan': {}}
for L in (7, 9, 11, 13, 15):
    b = np.asarray(make_model_bundle(L=L, radius=1).seed.b - 1, dtype=np.int8)
    if L == 9:
        assert validate_fast(b, L, 6)
    cap = [metrics(x, L) for x in evolve(b, L, 3 * L + 3)]
    free = [metrics(x, L) for x in evolve(b, L, 3 * L + 3, 'free')]
    res['size_scan'][L] = {
        'support_0_5_12': [cap[t]['support'] for t in (0, 5, 12)],
        'support_series': [m['support'] for m in cap],
        'support_equal_free_all_steps': [m['support'] for m in cap] == [m['support'] for m in free],
        'conc_series_cap': [round(m['conc'], 2) for m in cap],
        'conc_series_free': [round(m['conc'], 2) for m in free],
        'peak_support_step': int(np.argmax([m['support'] for m in cap])),
    }
    print(L, res['size_scan'][L]['support_0_5_12'], 'peak@', res['size_scan'][L]['peak_support_step'],
          'equal_free', res['size_scan'][L]['support_equal_free_all_steps'])

b7 = np.asarray(make_model_bundle(L=7, radius=1).seed.b - 1, dtype=np.int8)
t0 = time.time()
res['recurrence_L7_free'] = first_return(b7, 7, 'free', 10000)
res['recurrence_L7_capacity'] = first_return(b7, 7, 'capacity', 300000)
res['recurrence_seconds'] = time.time() - t0
print('recurrence free', res['recurrence_L7_free'], 'capacity', res['recurrence_L7_capacity'])

# (c) long horizon mixing on L=7 sparse-ish random preparations localized in a side-3 cube
rng = np.random.default_rng(777)
coords = np.indices((7, 7, 7)).reshape(3, -1)
keep = np.all((coords >= 2) & (coords <= 4), axis=0)
L, N, T = 7, 343, 3000
rows = []
for case in range(24):
    f = (rng.random((48, N)) < (0.25 if case < 12 else 0.75)).astype(np.int8); f[:, ~keep] = 0
    Q = int(f.sum()); M = 48 * N
    # random placement baseline: E[S2] for Q slots uniformly among M slots, 48 per node
    ES2 = Q + Q * (Q - 1) * (48 - 1) / (M - 1)
    base = N * ES2 / Q**2
    out = {'Q': Q, 'baseline_conc': base}
    for law in ('capacity', 'free'):
        x, late = f, []
        for t in range(1, T + 1):
            x = step(x, L, law)
            if t > T - 1000:
                q = x.sum(0).astype(np.int64); late.append(N * int((q * q).sum()) / Q**2)
        out[law] = float(np.mean(late))
    rows.append(out)
res['long_horizon'] = rows
for r in rows:
    print(f"Q={r['Q']:5d} baseline={r['baseline_conc']:.3f} cap={r['capacity']:.3f} free={r['free']:.3f}")
print(save('E04_redteam', res))
