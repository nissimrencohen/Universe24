"""E18b (DESCRIPTIVE, post hoc; not part of the R4 bar): where does the R4 error come from?
(1) scaling at fixed x = k/m as m -> 0 (continuum limit), m in {1e-4,1e-3,1e-2};
(2) common-mode removal: compare ((w+ - w-)/2)^2 (pair half-splitting) instead of |w - wbar|^2;
(3) fit of the common-mode shift (w+ + w-)/2 = beta k^2 per direction.
SEPARATE LAW (Universe24-Q).  Output runs/E18_dirac_mass/scaling.json
"""
from _common import RUNS, provenance
import json
import numpy as np
import e15_dispersion as E15
from e18_dirac_mass import build, DIRS, log
from qca.dispersion import U_of_k

OUT = RUNS / 'E18_dirac_mass'


def bands(C, kv, n=4):
    w = -np.angle(np.linalg.eigvals(U_of_k(kv, C)))
    w = np.angle(np.exp(1j * w))
    return np.sort(w[np.argsort(np.abs(w))[:n]])


def main():
    res = {'cases': []}
    for seed in (4000, 4001, 4002):
        for m in (1e-4, 1e-3, 1e-2):
            C, _, info = build(seed, 'E1/2', m, np.pi / 2)
            for x in (0.1, 1.0, 10.0):
                k = x * m
                e_full, e_split, shifts = 0.0, 0.0, []
                for d in DIRS:
                    b = bands(C, k * d)                     # 2 negative, 2 positive
                    pred = m ** 2 + k ** 2 / 9
                    e_full = max(e_full, np.abs(b ** 2 - pred).max() / pred)
                    half = (b[2:] - b[:2][::-1]) / 2        # pairs (+,-) matched outermost/innermost
                    e_split = max(e_split, np.abs(np.sort(half) ** 2 - pred).max() / pred)
                    shifts.append(float((b[2:].mean() + b[:2].mean()) / 2 / k ** 2))
                row = {'seed': seed, 'm': m, 'x': x, 'rel_err_full': e_full, 'rel_err_split': e_split,
                       'beta_common_mode': shifts}
                res['cases'].append(row)
                log(seed, f'm={m:.0e} x={x:5.1f}', 'full', f'{e_full:.2e}', 'split', f'{e_split:.2e}',
                    'beta', np.round(shifts, 4).tolist())
    (OUT / 'scaling.json').write_text(json.dumps({'provenance': provenance(), **res}, indent=1, default=E15._js) + '\n')


if __name__ == '__main__':
    main()
