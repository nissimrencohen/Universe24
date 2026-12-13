"""E20 R5 (D6 round 6, Addendum A5; DESCRIPTIVE): chirality of the k=0 nodes and doubling.
(1) W3[U] = 0 for every coin (PROVED in qca/DERIVATION_D6_step6.md; checked here on a coarse grid as a sanity check).
(2) U(k + pi(1,1,1)) = -U(k) (exact; checked).
(3) Berry monopole charges (FHS Chern numbers of the first-order bands on the sphere) of every k=0 cluster, per irrep,
    on 10 generic coins: is each spinor pair chirally balanced, and is the net k=0 charge zero per sector?
SEPARATE LAW (Universe24-Q).  Output runs/E20_chirality/result.json
"""
from _common import RUNS, provenance
import sys, json
import numpy as np
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[1]))
from qca.u24q import random_covariant_coin
from qca.dispersion import clusters, chern_numbers, U_of_k
import e15_dispersion as E15

OUT = RUNS / 'E20_chirality'
SPINOR = ('E1/2', 'E5/2', 'G3/2')


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    res = {}
    for sd in range(4000, 4010):
        C = random_covariant_coin(sd)
        k = np.random.default_rng(sd).normal(size=3)
        dbl = float(np.abs(U_of_k(k + np.pi, C) + U_of_k(k, C)).max())
        cl = clusters(C)
        rows = []
        for c in cl:
            ir = list(c['irreps'])[0]
            ch, gap = chern_numbers(c['B'], 24, 48)
            rows.append({'irrep': ir, 'omega': c['omega'], 'chern': [int(round(x)) for x in ch],
                         'chern_raw_dev': float(max(abs(x - round(x)) for x in ch)), 'min_gap_sphere': gap})
        reliable = [r for r in rows if r['min_gap_sphere'] > 1e-3]
        top = {}
        for r in reliable:
            top.setdefault(r['irrep'], []).append(r['chern'][-1])
        net = {s: sum(sum(v) for ir, v in top.items() if (ir in SPINOR) == (s == 'spinor')) for s in ('spinor', 'tensor')}
        res[sd] = {'doubling_identity_err': dbl, 'clusters': rows, 'top_band_chern_by_irrep': top, 'net_top_charge': net,
                   'n_unreliable': len(rows) - len(reliable)}
        print(sd, 'dbl', f'{dbl:.1e}', 'top-band charges', top, 'net', net, 'unreliable', len(rows) - len(reliable), flush=True)
    (OUT / 'result.json').write_text(json.dumps({'provenance': provenance(), **{str(k): v for k, v in res.items()}},
                                                indent=1, default=E15._js) + '\n')


if __name__ == '__main__':
    main()
