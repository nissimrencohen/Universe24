"""E16 (D6 step 4B, pre-registered in qca/PREREG_D6_step4.md): pairwise mutual information between cells.

Usage: python e16_info_geometry.py E_law|E_shadow|E_haar|L2|A3
Writes research/runs/E16_info_geometry/<id>.json (per-time checkpoints; E_* also checkpoint the state).
SEPARATE LAW (Universe24-Q). Step-2 states are recomputed bit-for-bit (E08 parameters, seed, dtype).
"""
from _common import RUNS, provenance
import sys, time, json, itertools
import numpy as np
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[1]))
from qca.manybody import Model, random_product, haar_state, reduced, entropy
from e08_qca_measure import params as params2, CONF as CONF2

OUT = RUNS / 'E16_info_geometry'


def log(*a):
    print(time.strftime('%H:%M:%S'), *a, flush=True)


_PSI = None


def pair_entropy(psi, dims, keep):
    """entropy of the cells `keep`: one transposed copy M, Gram matrix by row vdots (no conj() copy;
    replaces M @ M.conj().T after a worker was OOM-killed). Equal to entropy(reduced(...)) to rounding."""
    rest = [i for i in range(len(dims)) if i not in keep]
    dk = int(np.prod([dims[i] for i in keep]))
    M = np.ascontiguousarray(np.transpose(psi.reshape(dims), list(keep) + rest)).reshape(dk, -1)
    rho = np.empty((dk, dk), dtype=complex)
    for a in range(dk):
        for b in range(a, dk):
            rho[a, b] = np.vdot(M[b], M[a])
            rho[b, a] = np.conj(rho[a, b])
    del M
    return entropy(rho)


def _pair_worker(args):
    pairs, d, N = args
    dims = [d] * N
    return [(i, j, pair_entropy(_PSI, dims, [i, j])) for i, j in pairs]


def pair_mi(psi, d, N, workers=2):
    """S_i and I_ij for all pairs. Pair entropies are computed by `workers` forked processes that read
    the state copy-on-write (engineering only: identical numbers; added after the first E_law time point
    took 13 min serially). Peak for 27 qubits: psi 2 GB + diagonal 2 GB + workers x 2 GB transposition copies (= 8 GB with 2)."""
    global _PSI
    dims = [d] * N
    S1 = [entropy(reduced(psi, dims, [i])) for i in range(N)]
    pairs = list(itertools.combinations(range(N), 2))
    I = np.zeros((N, N))
    if workers > 1 and psi.size >= 2 ** 20:
        import multiprocessing as mp
        _PSI = psi
        chunks = [(pairs[w::workers], d, N) for w in range(workers)]
        with mp.get_context('fork').Pool(workers) as pool:
            res = [r for part in pool.map(_pair_worker, chunks) for r in part]
        _PSI = None
    else:
        res = [(i, j, pair_entropy(psi, dims, [i, j])) for i, j in pairs]
    for i, j, Sij in res:
        I[i, j] = I[j, i] = S1[i] + S1[j] - Sij
    return S1, I


def run_step2(cid, out, save, mixing, times, ck_state):
    """Trajectory of step-2 config cid (law or shadow) from E08's initial state (seed 1)."""
    cell, L, T = CONF2[cid]
    J, th = params2(20261202)[cell]
    model = Model(cell, L, J, th, mixing=mixing, dtype=np.complex128)
    d, N = model.d, model.N
    rec = {int(k): v for k, v in out.get('per_t', {}).items()}
    ck = OUT / f'{out["id"]}.psi.npy'
    if ck_state and rec and ck.exists():
        t0, psi = max(rec), np.load(ck)
        log(out['id'], f'resume after t={t0}')
    else:
        psi, t0, rec = random_product(model, np.random.default_rng(1)), -1, {}
    start = t0 + 1
    for t in range(start, max(times) + 1):
        if t:
            psi = model.step(psi)
        if t in times:
            S1, I = pair_mi(psi, d, N)
            rec[t] = {'S1': S1, 'I': I.tolist()}
            out['per_t'] = rec
            if ck_state:
                tmp = OUT / f'{out["id"]}.psi.tmp.npy'
                np.save(tmp, psi); tmp.replace(ck)
            save()
            log(out['id'], f't={t}', f'S1mean={np.mean(S1):.4f}', f'Imax={I.max():.3e}')
    if ck_state:
        ck.unlink(missing_ok=True)
    out['L'], out['d'], out['N'], out['cell'] = L, d, N, cell


def run_A3(out, save):
    from qca.fermions import Sector, Law
    from e10_qca_conserved_measure import CONF as CONF3, params as params3, initial as initial3
    L, Np, T = CONF3['A3']
    sec = Sector(L, Np)
    psi, _ = initial3(sec)
    law = Law(sec, params3(20261210), 'law')
    N = sec.N
    times = [2, 4, 8, 16, 24]
    rec = {}
    for t in range(max(times) + 1):
        if t:
            law.step(psi, inplace=True)
        if t in times:
            S1 = [sec.entropy(psi, [i], 'B') for i in range(N)]
            I = np.zeros((N, N))
            for i, j in itertools.combinations(range(N), 2):
                I[i, j] = I[j, i] = S1[i] + S1[j] - sec.entropy(psi, [i, j], 'B')
            rec[t] = {'S1': S1, 'I': I.tolist()}
            out['per_t'] = rec
            save()
            log('A3', f't={t}', f'Imax={I.max():.3e}')
    out['L'], out['N'], out['Np'] = L, N, Np


def main(cid):
    OUT.mkdir(parents=True, exist_ok=True)
    part = OUT / f'{cid}.partial.json'
    out = json.loads(part.read_text()) if part.exists() else {}
    out['id'] = cid

    def save():
        part.write_text(json.dumps(out, default=str))
    t0 = time.time()
    if cid == 'E_law':
        run_step2('E', out, save, True, list(range(9)), True)
    elif cid == 'E_shadow':
        run_step2('E', out, save, False, list(range(9)), True)
    elif cid == 'E_haar':
        rec = {int(k): v for k, v in out.get('per_seed', {}).items()}
        for s in (700, 701, 702):
            if s in rec:
                continue
            h = haar_state(2 ** 27, np.random.default_rng(s))
            S1, I = pair_mi(h, 2, 27)
            del h
            rec[s] = {'S1': S1, 'I': I.tolist()}
            out['per_seed'] = rec
            save()
            log('haar', s, f'Imax={I.max():.3e}')
        out['L'], out['d'], out['N'] = 3, 2, 27
    elif cid == 'L2':
        for c in 'ABCD':
            for name, mix in (('law', True), ('shadow', False)):
                key = f'{c}_{name}'
                if key in out:
                    continue
                sub = {'id': key}
                run_step2(c, sub, lambda: None, mix, list(range(13)), False)
                out[key] = sub
                save()
                log('L2', key, 'done')
    elif cid == 'A3':
        run_A3(out, save)
    else:
        raise SystemExit(cid)
    out['seconds'] = out.get('seconds', 0) + time.time() - t0
    (OUT / f'{cid}.json').write_text(json.dumps({'provenance': provenance(), **out}, indent=1, default=str) + '\n')
    log('saved', OUT / f'{cid}.json')


if __name__ == '__main__':
    main(sys.argv[1])
