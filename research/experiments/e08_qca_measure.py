"""E08: pre-registered measurements for D6 step 2 (see research/qca/PREREG_D6_step2.md).

Usage: python e08_qca_measure.py A|B|C|D|E|robust
Writes research/runs/E08_qca_measure/<id>.json. SEPARATE LAW (Universe24-Q).
"""
from _common import save, RUNS
import sys, time, json
import numpy as np
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[1]))
from qca.manybody import (Model, random_product, haar_state, reduced, entropy, trace_distance,
                          page_entropy, shift_op, clock_op)

NPAR = {'tet2': (1, 1), 'diag4': (3, 1), 'face6': (3, 2), 'vert8': (2, 3)}
CONF = {'A': ('tet2', 2, 12), 'B': ('diag4', 2, 12), 'C': ('face6', 2, 12), 'D': ('vert8', 2, 12), 'E': ('tet2', 3, 8)}


def params(seed):
    rng = np.random.default_rng(seed)
    out = {}
    for c in ('tet2', 'diag4', 'face6', 'vert8'):
        nJ, nT = NPAR[c]
        out[c] = (rng.uniform(0, np.pi, nJ), rng.uniform(0, np.pi, nT))
    return out


def log(*a):
    print(time.strftime('%H:%M:%S'), *a, flush=True)


class RandomCircuit:
    """Control (ii): fresh Haar 2-cell gates on axis pairings, 3 layers per update (L=2)."""

    def __init__(self, d, L, seed):
        assert L == 2
        self.d, self.N, self.rng = d, 8, np.random.default_rng(seed)
        coords = [np.array(np.unravel_index(n, (2, 2, 2))) for n in range(8)]
        self.layers = []
        for i in range(3):
            pairs = []
            for n, x in enumerate(coords):
                if x[i] == 0:
                    y = x.copy(); y[i] = 1
                    pairs.append((n, int(np.ravel_multi_index(tuple(y), (2, 2, 2)))))
            self.layers.append(pairs)

    def gates(self):
        D = self.d ** 2
        out = []
        for pairs in self.layers:
            for p in pairs:
                Z = (self.rng.normal(size=(D, D)) + 1j * self.rng.normal(size=(D, D))) / np.sqrt(2)
                Q, R = np.linalg.qr(Z)
                out.append((p, Q * (np.diag(R) / np.abs(np.diag(R)))))
        return out

    def apply(self, psi, gates):
        d, N = self.d, self.N
        t = psi.reshape((d,) * N)
        for (p, q), U in gates:
            t = np.tensordot(U.reshape(d, d, d, d), t, axes=([2, 3], [p, q]))
            t = np.moveaxis(t, [0, 1], [p, q])
        return np.ascontiguousarray(t).reshape(-1)


def single_entropies(psi, dims, N):
    return [entropy(reduced(psi, dims, [y])) for y in range(N)]


def run_trajectory(model, T, far, half, seed, rc=None, full_half=True, measure_D=True):
    """M1-M4 from one random product state; rc = RandomCircuit replaces the law."""
    N, d = model.N, model.d
    dims = [d] * N
    rng = np.random.default_rng(seed)
    psi = random_product(model, rng)
    pert = model.apply_local(psi, shift_op(d), 0) if measure_D else None
    rec = {'S1': [], 'S_half': [], 'MI_0_far': [], 'D': []}
    for t in range(T + 1):
        if t:
            if rc is None:
                psi = model.step(psi)
                if measure_D:
                    pert = model.step(pert)
            else:
                g = rc.gates()
                psi = rc.apply(psi, g)
                pert = rc.apply(pert, g)
        S1 = single_entropies(psi, dims, N)
        rec['S1'].append(S1)
        r2 = reduced(psi, dims, [0, far])
        rec['MI_0_far'].append(S1[0] + S1[far] - entropy(r2))
        if half is not None and (full_half or t == T):
            rec['S_half'].append((t, entropy(reduced(psi, dims, half))))
        if measure_D:
            rec['D'].append([trace_distance(reduced(psi, dims, [y]), reduced(pert, dims, [y])) for y in range(N)])
        log(f'  t={t} S1mean={np.mean(S1):.4f} MI={rec["MI_0_far"][-1]:.4f}' +
            (f' Dmin={min(rec["D"][-1][1:]):.4f}' if measure_D else ''))
    return rec


def otoc(model, times, far, seed, Wop):
    """The Haar state is regenerated from `seed` instead of kept, so only two full vectors live."""
    d = model.d
    def psi0():
        return haar_state(d ** model.N, np.random.default_rng(seed), model.dtype)
    V = shift_op(d)
    out = {}
    for t in times:
        a = model.apply_local(psi0(), V, 0)
        for _ in range(t):
            a = model.step(a)
        a = model.apply_local(a, Wop, far)
        for _ in range(t):
            a = model.step_inv(a)
        b = psi0()
        for _ in range(t):
            b = model.step(b)
        b = model.apply_local(b, Wop, far)
        for _ in range(t):
            b = model.step_inv(b)
        b = model.apply_local(b, V, 0)
        out[t] = float(1 - np.vdot(b, a).real)
        log(f'  OTOC t={t} C={out[t]:.4f}')
        del a, b
    return out


def recoverability(model, T, seed, region_sizes, times_single):
    N, d = model.N, model.d
    rng = np.random.default_rng(seed)
    rest = np.ones(1, dtype=model.dtype)
    for _ in range(N - 1):
        v = rng.normal(size=d) + 1j * rng.normal(size=d)
        rest = np.kron(rest, (v / np.linalg.norm(v)).astype(model.dtype))
    psi = np.zeros((d, d ** (N - 1), d), dtype=model.dtype)
    for a in range(d):
        psi[a, :, a] = rest / np.sqrt(d)
    psi = psi.reshape(-1); del rest
    dims = [d] * N + [d]
    R = N
    dist = [int(sum(min(v, model.L - v) for v in x)) for x in model.coords]
    order = sorted(range(N), key=lambda y: (dist[y], y))
    res = {'I_R_single_over_time': {}, 'I_R_region_at_T': {}, 'max': 2 * np.log2(d), 'S_R': None}

    def S(keep):
        comp = [i for i in range(N + 1) if i not in keep]
        side = keep if len(keep) <= len(comp) else comp
        return entropy(reduced(psi, dims, sorted(side)))
    for t in range(T + 1):
        if t:
            psi = model.step(psi, dR=d)
        if t in times_single:
            SR = S([R])
            res['S_R'] = SR
            res['I_R_single_over_time'][t] = [SR + S([y]) - S([y, R]) for y in range(N)]
            log(f'  recover t={t} I(R:0)={res["I_R_single_over_time"][t][0]:.4f} maxI(R:y)={max(res["I_R_single_over_time"][t]):.4f}')
    SR = S([R])
    for k in region_sizes:
        A = order[:k]
        res['I_R_region_at_T'][k] = SR + S(A) - S(A + [R])
        log(f'  region |A|={k} I(R:A)={res["I_R_region_at_T"][k]:.4f}')
    return res


def run(cid):
    """Stages are checkpointed to <id>.partial.json so a killed run resumes where it stopped.

    Precision as pre-registered: complex128 everywhere except E's reference (recoverability)
    run, which is complex64. E was OOM-killed once in its OTOC stage (it held the Haar state
    plus two evolved copies); the OTOC now regenerates the Haar state instead.
    """
    cell, L, T = CONF[cid]
    J, th = params(20261202)[cell]
    big = L == 3
    dt = np.complex128
    dt_rec = np.complex64 if big else np.complex128
    t0 = time.time()
    part = RUNS / 'E08_qca_measure' / f'{cid}.partial.json'
    part.parent.mkdir(parents=True, exist_ok=True)
    out = json.loads(part.read_text()) if part.exists() else {}
    out.update({'config': cid, 'cell': cell, 'L': L, 'T': T, 'J': J.tolist(), 'theta': th.tolist(),
                'dtype': np.dtype(dt).name, 'dtype_recover': np.dtype(dt_rec).name})

    def stage(key, fn):
        if key in out:
            log(cid, key, 'cached'); return
        log(cid, key)
        out[key] = fn()
        part.write_text(json.dumps(out, default=str))
    model = None
    def law():
        nonlocal model
        if model is None:
            model = Model(cell, L, J, th, dtype=dt)
        return model
    d = {'tet2': 2, 'diag4': 4, 'face6': 6, 'vert8': 8}[cell]; N = L ** 3
    far = int(np.ravel_multi_index((1, 1, 1), (L,) * 3))
    half = list(range(N // 2))            # C-order: x=0 plane first; 4 of 8 (L=2), 13 of 27 (L=3)
    out['P1'] = page_entropy(d, d ** (N - 1)); out['log2d'] = float(np.log2(d))
    out['P_half'] = page_entropy(d ** len(half), d ** (N - len(half)))
    coords = [np.array(np.unravel_index(n, (L,) * 3)) for n in range(N)]
    out['dist'] = [int(sum(min(v, L - v) for v in x)) for x in coords]
    stage('law', lambda: run_trajectory(law(), T, far, half, 1, full_half=not big))
    if not big:
        stage('random_circuit', lambda: run_trajectory(law(), T, far, half, 1, rc=RandomCircuit(d, L, 99)))
        def haar():
            hs = [haar_state(d ** N, np.random.default_rng(500 + s)) for s in range(3)]
            dims = [d] * N
            return {'S1': float(np.mean([entropy(reduced(h, dims, [0])) for h in hs])),
                    'MI_0_far': float(np.mean([entropy(reduced(h, dims, [0])) + entropy(reduced(h, dims, [far]))
                                               - entropy(reduced(h, dims, [0, far])) for h in hs]))}
        stage('haar', haar)
    else:
        out['haar'] = {'S1': out['P1'], 'MI_0_far': 2 * out['P1'] - page_entropy(d * d, d ** (N - 2))}
    times = [1, 2, 3, 4, 6, 8, 12] if not big else [2, 4, 8]
    stage('otoc_law', lambda: otoc(law(), times, far, 7, shift_op(d)))
    model = None
    shadow = None
    def sh():
        nonlocal shadow
        if shadow is None:
            shadow = Model(cell, L, J, th, mixing=False, dtype=dt)
        return shadow
    stage('shadow', lambda: run_trajectory(sh(), T, far, half, 1, full_half=not big))
    stage('otoc_shadow_shift', lambda: otoc(sh(), times, far, 7, shift_op(d)))
    stage('otoc_shadow_clock', lambda: otoc(sh(), times, far, 7, clock_op(d)))
    shadow = None
    sizes = list(range(1, N)) if not big else [1, 3, 6, 9, 12, 15, 18, 21, 24, 26]
    tsingle = set(range(T + 1)) if not big else {0, 2, 4, 6, 8}
    for name, mix in (('recover_law', True), ('recover_shadow', False)):
        stage(name, lambda: recoverability(Model(cell, L, J, th, mixing=mix, dtype=dt_rec), T, 3, sizes, tsingle))
    out['seconds'] = time.time() - t0
    return out


def robust():
    out = {}
    for seed in (20261203, 20261204):
        P = params(seed)
        for cid in 'ABCD':
            cell, L, T = CONF[cid]
            J, th = P[cell]
            log('robust', seed, cid)
            m = Model(cell, L, J, th)
            r = run_trajectory(m, T, int(np.ravel_multi_index((1, 1, 1), (L,) * 3)), None, 1)
            out[f'{seed}_{cid}'] = {'J': J.tolist(), 'theta': th.tolist(), 'P1': page_entropy(m.d, m.d ** (m.N - 1)), **r}
    return out


if __name__ == '__main__':
    cid = sys.argv[1]
    res = robust() if cid == 'robust' else run(cid)
    d = RUNS / 'E08_qca_measure'
    d.mkdir(parents=True, exist_ok=True)
    from _common import provenance
    (d / f'{cid}.json').write_text(json.dumps({'provenance': provenance(), **res}, indent=1, default=str) + '\n')
    log('saved', d / f'{cid}.json')
