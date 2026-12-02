"""E12 (addendum A2): OTOC of the number-conserving port law, configs A3, A4, B6, main parameters.

C(t) = 1 - Re <psi| V W(t) V W(t) |psi>, V = 1 - 2 n_(cell 0, +x), W = 1 - 2 n_(far cell, +x),
psi Haar-random in the fixed-N sector (seed 7). C_ideal = (1 - v^2)^2 with v = 1 - 2N/M.
Usage: python e12_qca_conserved_otoc.py A3|A4|B6. SEPARATE LAW.
"""
from _common import RUNS, provenance
import sys, time, json
import numpy as np
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[1]))
from qca.fermions import Sector, Law, NF
from e10_qca_conserved_measure import CONF, params, region_plan, log

OUT = RUNS / 'E12_qca_conserved_otoc'


def run(cid):
    L, Np, T = CONF[cid]
    _, _, times = region_plan(L, cid)
    times = sorted(set(t for t in times if t > 0) | (set(range(1, 9)) if L == 2 else set()))
    sec = Sector(L, Np)
    law = Law(sec, params(20261210))
    far = int(np.ravel_multi_index((1, 1, 1), (L,) * 3))
    occ0 = (sec.configs == 0).any(1)
    occf = (sec.configs == NF * far).any(1)
    V = np.where(occ0, -1.0, 1.0)
    Wd = np.where(occf, -1.0, 1.0)
    del occ0, occf
    rng = np.random.default_rng(7)
    psi = rng.normal(size=sec.dim) + 1j * rng.normal(size=sec.dim)
    psi /= np.linalg.norm(psi)

    def Wt(x, t):
        for _ in range(t):
            x = law.step(x)
        x *= Wd
        for _ in range(t):
            x = law.step_inv(x)
        return x
    out = {'config': cid, 'L': L, 'Np': Np, 'times': times, 'C': {},
           'C_ideal': (1 - (1 - 2 * Np / sec.M) ** 2) ** 2, 'v': 1 - 2 * Np / sec.M,
           'v_measured': float(V.mean()), 'w_measured': float(Wd.mean())}
    for t in times:
        x = Wt(psi.copy(), t)
        x *= V
        x = Wt(x, t)
        x *= V
        out['C'][t] = float(1 - np.vdot(psi, x).real)
        log(cid, f'OTOC t={t} C={out["C"][t]:.5f} C/C_ideal={out["C"][t] / out["C_ideal"]:.3f}')
        del x
    return out


if __name__ == '__main__':
    cid = sys.argv[1]
    OUT.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    res = run(cid)
    res['seconds'] = time.time() - t0
    (OUT / f'{cid}.json').write_text(json.dumps({'provenance': provenance(), **res}, indent=1) + '\n')
    log('saved', OUT / f'{cid}.json')
