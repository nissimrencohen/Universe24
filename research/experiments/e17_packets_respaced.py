"""E17 H5-obs substitute generic controls (PREREG_D6_step5 note 7; DESCRIPTIVE): seeds 4000-4009 with their cluster bases
unchanged and quasi-energies re-spaced to equal gaps 2pi/18, through the identical packet pipeline (e17_packets.run_coin).
SEPARATE LAW (Universe24-Q).  Usage: python e17_packets_respaced.py <seed...>   (one output file per seed, no write race)
"""
from _common import RUNS, provenance
import sys, json
import numpy as np
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[1]))
from qca.u24q import random_covariant_coin
from qca.dispersion import clusters, PT
import e15_dispersion as E15
import e17_packets as P

OUT = RUNS / 'E17_universal_cone' / 'respaced_controls'


def respaced(seed):
    cl = clusters(random_covariant_coin(seed))
    assert len(cl) == 18
    order = np.argsort([c['omega'] for c in cl])
    U0 = sum(np.exp(-1j * 2 * np.pi * j / 18) * cl[i]['B'] @ cl[i]['B'].conj().T for j, i in enumerate(order))
    return np.linalg.inv(PT) @ U0


if __name__ == '__main__':
    OUT.mkdir(parents=True, exist_ok=True)
    for sd in map(int, sys.argv[1:]):
        f = OUT / f'{sd}.json'
        if f.exists():
            continue
        C = respaced(sd)
        res = {'generic_respaced': P.run_coin(f'generic_respaced_{sd}', C),
               'generic_respaced_matched': P.run_coin(f'generic_respaced_matched_{sd}', C, drop_slowest_T=True)}
        f.write_text(json.dumps({'provenance': provenance(), 'seed': sd, **res}, indent=1, default=E15._js) + '\n')
