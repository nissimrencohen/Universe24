"""E14 (addendum part B, SECONDARY, not counted toward any verdict): the exact 6-port fermion law on
the periodic 2x2x1 slab (qca/slabfock.py), with and without number conservation, N=3 and N=12.

Usage: python e14_slab_pair.py 3_cons|3_brok|12_cons|12_brok
Writes research/runs/E14_slab_pair/<id>.json (stages checkpointed). SEPARATE LAW, complex128.
"""
from _common import RUNS, provenance
import sys, time, json
import numpy as np
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[1]))
from qca.slabfock import SlabFock
from qca.fermions import NF

OUT = RUNS / 'E14_slab_pair'
SHAPE = (2, 2, 1)
NC, M, DR = 4, 24, NF
PAR = tuple(float(v) for v in np.random.default_rng(20261210).uniform(0, np.pi, 5))   # main step-3 draw
DELTA = float(np.random.default_rng(20261217).uniform(0, np.pi))
REGIONS = {'ball_1': [0], 'ball_3': [0, 1, 2]}          # ball from cell 0: (0,0,0); (0,1,0), (1,0,0); (1,1,0)
TIMES = [0, 1, 2, 3, 4, 5, 6, 7, 8, 10, 12]
OTOC_TIMES = [1, 2, 3, 4, 5, 6, 7, 8]
FAR = 3


def log(*a):
    print(time.strftime('%H:%M:%S'), *a, flush=True)


def spectators(N):
    rng = np.random.default_rng(20261218)
    return sorted(int(m) for m in rng.choice(np.arange(NF, M), size=N - 1, replace=False))


def initial(N):
    psi = np.zeros((2 ** M, DR), dtype=complex)
    sp = spectators(N)
    for r in range(DR):
        psi[sum(1 << m for m in [r] + sp), r] = 1
    return psi.reshape(-1)


def masks(N, broken):
    idx = np.arange(2 ** M, dtype=np.int64)
    pc = np.zeros(2 ** M, dtype=np.int64)
    for m in range(M):
        pc += (idx >> m) & 1
    return (pc % 2 == N % 2) if broken else (pc == N)


def haar(mask, ncols, seed):
    rng = np.random.default_rng(seed)
    idx = np.flatnonzero(mask)
    out = np.zeros((2 ** M, ncols), dtype=complex)
    for r in range(ncols):
        v = np.zeros(2 ** M, dtype=complex)
        v[idx] = rng.normal(size=len(idx)) + 1j * rng.normal(size=len(idx))
        for q in range(r):
            v -= np.vdot(out[:, q], v) * out[:, q]
        out[:, r] = v / np.linalg.norm(v)
    return out


def run(cid):
    Ns, member = cid.split('_')
    N, broken = int(Ns), member == 'brok'
    OUT.mkdir(parents=True, exist_ok=True)
    part = OUT / f'{cid}.partial.json'
    out = json.loads(part.read_text()) if part.exists() else {}
    out.update({'config': cid, 'N': N, 'broken': broken, 'params': PAR, 'Delta': DELTA if broken else 0.0,
                'spectators': spectators(N), 'times': TIMES, 'otoc_times': OTOC_TIMES, 'regions': REGIONS})
    sf = SlabFock(PAR, 'broken' if broken else 'law', DELTA if broken else 0.0, SHAPE)

    def save():
        part.write_text(json.dumps(out, default=str))

    def info(psi):
        return {k: {'I': float(sf.mutual_info_R(psi, A, DR)), 'size': len(A)} for k, A in REGIONS.items()}
    if 'traj' not in out:
        psi = initial(N)
        rec = {'I': {}, 'number_weights': {}}
        for t in range(max(TIMES) + 1):
            if t:
                psi = sf.step(psi, DR)
            if t in TIMES:
                rec['I'][t] = info(psi)
                rec['number_weights'][t] = (sf.number_weights(psi, DR) / DR).tolist()
                log(cid, f't={t}', {k: round(v['I'] / (2 * np.log2(DR)), 3) for k, v in rec['I'][t].items()})
        out['traj'] = rec
        save()
    mask = masks(N, broken)
    if 'ideal' not in out:
        out['ideal'] = info(haar(mask, DR, 900).reshape(-1))
        save()
    if not out.get('otoc', {}).get('complete'):
        idx = np.arange(2 ** M, dtype=np.int64)
        V = np.where((idx >> 0) & 1, -1.0, 1.0)                     # mode (cell 0, +x)
        Wd = np.where((idx >> (NF * FAR)) & 1, -1.0, 1.0)           # mode (cell 3, +x)
        psi0 = haar(mask, 1, 7)[:, 0]
        C = {int(k): v for k, v in out.get('otoc', {}).get('C', {}).items()}
        v = float((V[mask]).mean())
        cid_ideal = (1 - v ** 2) ** 2

        def Wt(x, t):
            for _ in range(t):
                x = sf.step(x)
            x = x * Wd
            for _ in range(t):
                x = sf.step_inv(x)
            return x
        for t in OTOC_TIMES:
            if t in C:
                continue
            x = Wt(psi0.copy(), t) * V
            x = Wt(x, t) * V
            C[t] = float(1 - np.vdot(psi0, x).real)
            log(cid, f'OTOC t={t} C={C[t]:.5f}')
            out['otoc'] = {'C': C, 'C_ideal': cid_ideal, 'v': v}
            save()
        out['otoc'] = {'C': C, 'C_ideal': cid_ideal, 'v': v, 'complete': True}
        save()
    return out


if __name__ == '__main__':
    cid = sys.argv[1]
    t0 = time.time()
    res = run(cid)
    res['seconds'] = time.time() - t0
    (OUT / f'{cid}.json').write_text(json.dumps({'provenance': provenance(), **res}, indent=1, default=str) + '\n')
    log('saved', OUT / f'{cid}.json')
