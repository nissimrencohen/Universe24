"""E10: pre-registered collective-encoding measurements for D6 step 3 (qca/PREREG_D6_step3.md).

Usage: python e10_qca_conserved_measure.py A3|A4|B6|robust
Writes research/runs/E10_qca_conserved/<id>.json (stages checkpointed in <id>.partial.json).
SEPARATE LAW (Universe24-Q, number-conserving sector).
"""
from _common import RUNS, provenance
import sys, time, json
import numpy as np
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[1]))
from qca.fermions import Sector, Law, basis_index, NF
from _regions import ball_order, random_connected, is_connected

CONF = {'A3': (3, 3, 24), 'A4': (3, 4, 24), 'B6': (2, 6, 24)}
OUT = RUNS / 'E10_qca_conserved'
NR = NF                                      # reference R: which port the cell-0 particle occupies
IMAX = 2 * np.log2(NR)


def params(seed):
    return tuple(float(v) for v in np.random.default_rng(seed).uniform(0, np.pi, 5))


def log(*a):
    print(time.strftime('%H:%M:%S'), *a, flush=True)


def region_plan(L, cid):
    N = L ** 3
    far = int(np.ravel_multi_index((1, 1, 1), (L,) * 3))
    ball, anti = ball_order(L, 0), ball_order(L, far)
    if L == 3:
        sizes = [1, 3, 6, 9, 13, 14, 18, 21, 24, 26] if cid != 'A4' else [1, 6, 9, 14, 18, 21, 26]
        rsizes = [3, 6, 9, 14, 18, 21]
        times = [0, 2, 4, 8, 12, 16, 20, 24] if cid != 'A4' else [0, 4, 8, 16, 20, 24]
    else:
        sizes, rsizes, times = list(range(1, N)), [2, 3, 5, 6], [0, 1, 2, 3, 4, 6, 8, 12, 16, 20, 24]
    rng = np.random.default_rng(20261214)
    at_T = {f'ball_{k}': ball[:k] for k in sizes}
    at_T.update({f'anti_{k}': anti[:k] for k in sizes})
    for k in rsizes:
        for i in range(4):
            reg = random_connected(L, k, rng)
            assert is_connected(L, reg)
            at_T[f'rand_{k}_{i}'] = reg
    series = {f'ball_{k}': ball[:k] for k in sizes}
    return at_T, series, times


def initial(sec, seed=20261213):
    """R branch r: one particle at (cell 0, port r) plus Np-1 spectators at fixed seed-chosen
    distinct cells != 0 and ports (Fock basis states)."""
    rng = np.random.default_rng(seed)
    cells = rng.choice(np.arange(1, sec.N), size=sec.Np - 1, replace=False)
    spect = [int(NF * c + rng.integers(NF)) for c in cells]
    psi = np.zeros((sec.dim, NR), dtype=complex)
    for r in range(NR):
        psi[basis_index(sec, [r] + spect), r] = 1
    return psi, spect


def haar_isometry(dim, rng):
    psi = np.empty((dim, NR), complex)
    for r in range(NR):
        v = rng.normal(size=dim) + 1j * rng.normal(size=dim)
        for q in range(r):
            v -= np.vdot(psi[:, q], v) * psi[:, q]
        psi[:, r] = v / np.linalg.norm(v)
    return psi


def info(sec, psi, regions):
    out = {}
    for name, A in regions.items():
        SA, SAR = sec.entropy(psi, A, 'B'), sec.entropy(psi, A, 'A')
        out[name] = {'I': np.log2(NR) + SA - SAR, 'S_A': SA, 'S_AR': SAR, 'size': len(A)}
    return out


def evolve_and_measure(sec, law, psi, T, times, series, at_T, tag):
    rec = {'density': [], 'N_total_err': [], 'series': {}, 'at_T': None}
    for t in range(T + 1):
        if t:
            law.step(psi, inplace=True)
        n = sec.cell_density(psi) / NR
        rec['density'].append(n.tolist())
        rec['N_total_err'].append(abs(float(n.sum()) - sec.Np))
        if t in times:
            rec['series'][t] = info(sec, psi, series)
            log(tag, f't={t}', 'I/Imax ball:', {k: round(v['I'] / IMAX, 3) for k, v in rec['series'][t].items()})
    rec['at_T'] = info(sec, psi, at_T)
    log(tag, 'at T done')
    return rec


def run(cid):
    L, Np, T = CONF[cid]
    par = params(20261210)
    OUT.mkdir(parents=True, exist_ok=True)
    part = OUT / f'{cid}.partial.json'
    out = json.loads(part.read_text()) if part.exists() else {}
    t0 = time.time()
    sec = Sector(L, Np)
    at_T, series, times = region_plan(L, cid)
    psi0, spect = initial(sec)
    out.update({'config': cid, 'L': L, 'Np': Np, 'T': T, 'params': par, 'dim': sec.dim, 'Imax': IMAX,
                'spectators': spect, 'times': times, 'regions_at_T': at_T, 'regions_series': series})
    for variant in ('law', 'shadow', 'free'):
        if variant in out:
            log(cid, variant, 'cached'); continue
        log(cid, variant)
        law = Law(sec, par, variant)
        out[variant] = evolve_and_measure(sec, law, psi0.copy(), T, times, series, at_T, f'{cid}/{variant}')
        del law
        part.write_text(json.dumps(out, default=str))
    if 'haar' not in out:
        log(cid, 'haar')
        h = haar_isometry(sec.dim, np.random.default_rng(900))
        out['haar'] = {'at_T': info(sec, h, at_T)}
        del h
        part.write_text(json.dumps(out, default=str))
    out['seconds'] = time.time() - t0
    return out


def robust():
    L, Np, T = CONF['A3']
    sec = Sector(L, Np)
    at_T, _, _ = region_plan(L, 'A3')
    at_T = {k: v for k, v in at_T.items() if not k.startswith('rand')}
    psi0, _ = initial(sec)
    out = {'haar': {'at_T': info(sec, haar_isometry(sec.dim, np.random.default_rng(900)), at_T)}}
    for seed in (20261211, 20261212):
        par = params(seed)
        log('robust', seed, par)
        out[str(seed)] = {'params': par,
                          **evolve_and_measure(sec, Law(sec, par), psi0.copy(), T, [], {}, at_T, f'robust/{seed}')}
    return out


if __name__ == '__main__':
    cid = sys.argv[1]
    res = robust() if cid == 'robust' else run(cid)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f'{cid}.json').write_text(json.dumps({'provenance': provenance(), **res}, indent=1, default=str) + '\n')
    log('saved', OUT / f'{cid}.json')
