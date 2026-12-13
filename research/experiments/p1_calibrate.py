"""P1 v2 calibration (registered before the search): same-estimator speeds of generic coins, seeds 4000-4009.
Writes runs/P1_composite/calibration.json; the medians become the frozen speed bars."""
import os
os.environ.setdefault('OMP_NUM_THREADS', '1')
import json
import numpy as np
from _common import RUNS
import p1_composite as P

rows = []
for seed in range(4000, 4010):
    C = P.coin(P.x_from_seed(seed))
    r = {'seed': seed}
    for s in ('v', 's'):
        r[f'v_rms_{s}'], r[f'v_max_{s}'] = P.sector_speeds(C, s, n=8)
        r[f'cone_{s}'] = P.cone_slope(C, s)
    rows.append(r)
    print(r, flush=True)
med = {k: float(np.median([r[k] for r in rows])) for k in rows[0] if k != 'seed'}
print('MEDIANS', med)
out = RUNS / 'P1_composite'; out.mkdir(parents=True, exist_ok=True)
(out / 'calibration.json').write_text(json.dumps({'rows': rows, 'median': med}, indent=1))
