"""E02: README/MODEL.md comparison table vs unconditional edge flow.

Sparse: rng(73613), skip 4 draws, 16 Bernoulli-1/4 side-3 cubes in a 7-cube; S2 at update 8.
Dense: seeds 9200..9215, Bernoulli-1/2 side-2 cubes in a 5-cube; sum S2 over updates 1..30.
Fast stepper is validated against the Engine for the full claimed window of every case.
Robustness: outcome at every single update 1..30 and on fresh seeds (window/seed sensitivity).
"""
from _common import save
import numpy as np
from harness.u24h import evolve, validate_fast

def sparse_cases(seed=73613, n=16, skip=4):
    rng = np.random.default_rng(seed)
    for _ in range(skip):
        rng.integers(0, 2, (48, 125))
    coords = np.indices((7, 7, 7)).reshape(3, -1)
    keep = np.all((coords >= 2) & (coords <= 4), axis=0)
    out = []
    for _ in range(n):
        f = (rng.random((48, 343)) < 0.25).astype(np.int8)
        f[:, ~keep] = 0
        out.append(f)
    return out

def dense_cases(seeds):
    coords = np.indices((5, 5, 5)).reshape(3, -1)
    keep = np.all((coords >= 1) & (coords <= 2), axis=0)
    out = []
    for s in seeds:
        f = np.zeros((48, 125), dtype=np.int8)
        f[:, keep] = np.random.default_rng(s).integers(0, 2, (48, int(keep.sum())))
        out.append(f)
    return out

def s2_series(bits, L, T, law):
    return [int((h.sum(0).astype(np.int64) ** 2).sum()) for h in evolve(bits, L, T, law)]

def tally(cases, L, T, validate_steps):
    rows = []
    for f in cases:
        if validate_steps:
            assert validate_fast(f, L, validate_steps)
        cap, free = s2_series(f, L, T, 'capacity'), s2_series(f, L, T, 'free')
        rows.append([c - g for c, g in zip(cap, free)])   # <0 means capacity law less concentrated
    return np.array(rows)

def counts(d):
    return {'lower': int((d < 0).sum()), 'higher': int((d > 0).sum()), 'equal': int((d == 0).sum())}

res = {}
sp = tally(sparse_cases(), 7, 30, 8)
res['sparse_update8'] = counts(sp[:, 8]); res['sparse_expected'] = {'lower': 13, 'higher': 3}
res['sparse_by_update'] = {t: counts(sp[:, t]) for t in range(1, 31)}
res['sparse_integrated_1_30'] = counts(sp[:, 1:31].sum(1))
de = tally(dense_cases(range(9200, 9216)), 5, 30, 30)
res['dense_integrated_1_30'] = counts(de[:, 1:31].sum(1)); res['dense_expected'] = {'lower': 5, 'higher': 11}
res['dense_by_update'] = {t: counts(de[:, t]) for t in range(1, 31)}
# fresh seeds, 128 cases each, same construction
sp2 = tally(sparse_cases(seed=20261202, n=128, skip=0), 7, 30, 0)
de2 = tally(dense_cases(range(50000, 50128)), 5, 30, 0)
res['fresh_sparse_128_update8'] = counts(sp2[:, 8])
res['fresh_sparse_128_integrated_1_30'] = counts(sp2[:, 1:31].sum(1))
res['fresh_dense_128_integrated_1_30'] = counts(de2[:, 1:31].sum(1))
res['fresh_dense_128_update8'] = counts(de2[:, 8])
print(save('E02_comparisons', res))
for k in ('sparse_update8', 'sparse_integrated_1_30', 'dense_integrated_1_30', 'fresh_sparse_128_update8',
          'fresh_sparse_128_integrated_1_30', 'fresh_dense_128_integrated_1_30', 'fresh_dense_128_update8'):
    print(k, res[k])
print('sparse lower-count by update 1..30:', [res['sparse_by_update'][t]['lower'] for t in range(1, 31)])
print('dense  lower-count by update 1..30:', [res['dense_by_update'][t]['lower'] for t in range(1, 31)])
