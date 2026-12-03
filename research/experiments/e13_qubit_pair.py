"""E13 (addendum part B, PRIMARY for H-slowdown): matched conserving / number-breaking qubit pair
on the 27-cell lattice (qca/qubitpair.py), dilute (N=3) and half (N=13) filling.

Usage: python e13_qubit_pair.py dil_cons|dil_brok|half_cons|half_brok
Writes research/runs/E13_qubit_pair/<id>.json (stages checkpointed). SEPARATE LAW, complex64.
"""
from _common import RUNS, provenance
import sys, time, json
import numpy as np
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[1]))
from qca.qubitpair import QubitPair
from qca.manybody import reduced, entropy
from _regions import ball_order

OUT = RUNS / 'E13_qubit_pair'
L, NQ, DR = 3, 27, 2
PAR = tuple(float(v) for v in np.random.default_rng(20261215).uniform(0, np.pi, 3))   # J, V, h
FILL = {'dil': 3, 'half': 13}
SIZES = [1, 3, 6, 9, 14, 18, 21]
TIMES = [0, 1, 2, 3, 4, 6, 8, 12]
OTOC_TIMES = [1, 2, 3, 4, 6, 8]
DT = np.complex64


def log(*a):
    print(time.strftime('%H:%M:%S'), *a, flush=True)


def spectators(N):
    rng = np.random.default_rng(20261216)
    return sorted(int(c) for c in rng.choice(np.arange(2, NQ), size=N - 1, replace=False))


def bitindex(cells):
    """C-order flat index: qubit 0 is the most significant bit."""
    return int(sum(1 << (NQ - 1 - c) for c in cells))


def initial(N):
    psi = np.zeros((2 ** NQ, DR), dtype=DT)
    sp = spectators(N)
    psi[bitindex([0] + sp), 0] = 1          # R=0: particle at cell 0
    psi[bitindex([1] + sp), 1] = 1          # R=1: particle at cell 1 = (0,0,1)
    return psi.reshape(-1)


def popcount_mask(N):
    idx = np.arange(2 ** NQ, dtype=np.int64)
    pc = np.zeros(2 ** NQ, dtype=np.int8)
    for x in range(NQ):
        pc += ((idx >> x) & 1).astype(np.int8)
    del idx
    return pc == N


def S_side(psi, keep, nq=NQ):
    """entropy of the qubits `keep` (index nq = the reference), via the smaller side.

    Memory-lean (deviation logged in FINDINGS, made after the first E13 attempts were OOM-killed):
    the Gram matrix is formed once in the state's dtype, promoted to complex128, normalised in
    place and diagonalised with eigvalsh (which reads one triangle, so no explicit Hermitisation
    copy). Mathematically identical to entropy(reduced(...)/tr); checked against it in E13 tests."""
    comp = [i for i in range(nq + 1) if i not in keep]
    side = sorted(keep if len(keep) <= len(comp) else comp)
    rest = [i for i in range(nq + 1) if i not in side]
    M = np.ascontiguousarray(np.transpose(psi.reshape([2] * nq + [DR]), side + rest)).reshape(2 ** len(side), -1)
    rho = M @ M.conj().T
    del M
    rho = rho.astype(np.complex128)
    rho /= np.trace(rho).real                          # psi holds DR unit-norm branches
    w = np.linalg.eigvalsh(rho)
    del rho
    w = w[w > 1e-14]
    return float(-(w * np.log2(w)).sum())


def info(psi, regions):
    out = {}
    for name, A in regions.items():
        SA, SAR = S_side(psi, A, NQ), S_side(psi, A + [NQ], NQ)
        out[name] = {'I': float(np.log2(DR) + SA - SAR), 'size': len(A)}
    return out


def haar(mask, ncols, seed):
    rng = np.random.default_rng(seed)
    out = np.zeros((2 ** NQ, ncols), dtype=DT)
    idx = np.flatnonzero(mask) if mask is not None else None
    n = len(idx) if idx is not None else 2 ** NQ
    for r in range(ncols):
        v = (rng.normal(size=n) + 1j * rng.normal(size=n)).astype(DT)
        full = np.zeros(2 ** NQ, dtype=DT)
        if idx is None:
            full[:] = v
        else:
            full[idx] = v
        del v
        for q in range(r):
            full -= np.vdot(out[:, q], full) * out[:, q]
        out[:, r] = full / np.linalg.norm(full)
        del full
    return out


def run(cid):
    fill, member = cid.split('_')
    N, broken = FILL[fill], member == 'brok'
    OUT.mkdir(parents=True, exist_ok=True)
    part = OUT / f'{cid}.partial.json'
    out = json.loads(part.read_text()) if part.exists() else {}
    ball = ball_order(L, 0)
    regions = {f'ball_{k}': ball[:k] for k in SIZES}
    out.update({'config': cid, 'N': N, 'broken': broken, 'params_JVh': PAR, 'spectators': spectators(N),
                'times': TIMES, 'otoc_times': OTOC_TIMES, 'regions': regions, 'dtype': 'complex64'})
    q = QubitPair(L, *PAR, broken, DT)

    def save():
        part.write_text(json.dumps(out, default=str))
    if 'traj' not in out:
        # per-time checkpoint (state vector on disk, atomic rename) so container restarts resume
        # mid-trajectory; the dynamics are deterministic, so a resumed run is identical.
        ck = OUT / f'{cid}.traj_psi.npy'
        prog = out.get('traj_progress')
        if prog is not None and ck.exists():
            psi, t_done = np.load(ck), prog['t']
            rec = {'I': {int(k): v for k, v in prog['rec']['I'].items()},
                   'number_weights': {int(k): v for k, v in prog['rec']['number_weights'].items()}}
            log(cid, f'resume trajectory after t={t_done}')
        else:
            psi, t_done, rec = initial(N), -1, {'I': {}, 'number_weights': {}}
        for t in range(t_done + 1, max(TIMES) + 1):
            if t:
                q.step(psi, dR=DR, inplace=True)
            if t in TIMES:
                rec['I'][t] = info(psi, regions)
                rec['number_weights'][t] = (q.number_weights(psi, DR) / DR).tolist()
                log(cid, f't={t}', {k: round(v['I'] / 2, 3) for k, v in rec['I'][t].items()})
                tmp = OUT / f'{cid}.traj_psi.tmp.npy'
                np.save(tmp, psi)
                tmp.replace(ck)
                out['traj_progress'] = {'t': t, 'rec': rec}
                save()
        out['traj'] = rec
        out.pop('traj_progress', None)
        del psi
        save()
        ck.unlink(missing_ok=True)
    mask = None if broken else popcount_mask(N)
    if 'ideal' not in out:
        h = haar(mask, DR, 900)
        out['ideal'] = info(h.reshape(-1), regions)
        del h
        log(cid, 'ideal', {k: round(v['I'] / 2, 3) for k, v in out['ideal'].items()})
        save()
    if not out.get('otoc', {}).get('complete'):
        # V = Z on cell 0, W = Z on far cell (1,1,1); Haar state in the member's space
        far = int(np.ravel_multi_index((1, 1, 1), (L,) * 3))
        idx = np.arange(2 ** NQ, dtype=np.int64)
        V = np.where((idx >> (NQ - 1)) & 1, -1, 1).astype(np.float32)
        Wd = np.where((idx >> (NQ - 1 - far)) & 1, -1, 1).astype(np.float32)
        del idx
        psi0 = haar(mask, 1, 7)[:, 0]
        del mask
        C = {int(k): v for k, v in out.get('otoc', {}).get('C', {}).items()}     # resume

        def Wt(x, t):
            for _ in range(t):
                q.step(x, inplace=True)
            x *= Wd
            for _ in range(t):
                q.step(x, inverse=True, inplace=True)
            return x
        for t in OTOC_TIMES:
            if t in C:
                continue
            x = Wt(psi0.copy(), t)
            x *= V
            x = Wt(x, t)
            x *= V
            C[t] = float(1 - np.vdot(psi0, x).real)
            del x
            log(cid, f'OTOC t={t} C={C[t]:.5f}')
            out['otoc'] = {'C': C, 'C_ideal': 1.0 if broken else (1 - (1 - 2 * N / NQ) ** 2) ** 2}
            save()
        out['otoc'] = {'C': C, 'C_ideal': 1.0 if broken else (1 - (1 - 2 * N / NQ) ** 2) ** 2, 'complete': True}
        save()
    return out


if __name__ == '__main__':
    cid = sys.argv[1]
    t0 = time.time()
    res = run(cid)
    res['seconds'] = time.time() - t0
    (OUT / f'{cid}.json').write_text(json.dumps({'provenance': provenance(), **res}, indent=1, default=str) + '\n')
    log('saved', OUT / f'{cid}.json')
