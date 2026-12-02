"""E07: validation of the Universe24-Q many-body law BEFORE any pre-registered measurement.

Checks per configuration: unitarity (U^-1 U psi = psi, norm), joint cube covariance
A_R U = U A_R (all 24 rotations; 3 on the 27-cell lattice), strict one-edge light cone,
classical-shadow (W=I) population freezing, and the exact cyclotomic tet2 variant.
"""
from _common import save
import sys, time
import numpy as np
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[1]))
from qca.manybody import Model, ROTATIONS, random_product, reduced, trace_distance, shift_op
from qca.exact16 import evolve_exact, norm_exact, to_complex

rng = np.random.default_rng(7)
PART = sys.argv[1] if len(sys.argv) > 1 else 'all'   # 'L2' (A-D + exact), 'L3' (E), or 'all'
CONFIGS = [c for c in [('tet2', 2), ('diag4', 2), ('face6', 2), ('vert8', 2), ('tet2', 3)]
           if PART == 'all' or (PART == 'L2') == (c[1] == 2)]
NPAR = {'tet2': (1, 1), 'diag4': (3, 1), 'face6': (3, 2), 'vert8': (2, 3)}
res = {'configs': {}}
def _check(cell, L, J, th):
    """All checks for one configuration, holding as few full state vectors as possible.

    L=3 (2^27 amplitudes) runs in complex64 because complex128 does not fit next to the
    intermediates on a 15 GB machine (E07 L3 was OOM-killed twice). Tolerances therefore
    differ: ~1e-6 for complex64 vs ~1e-15 for complex128; a real defect gives O(1) errors.
    """
    dt = np.complex64 if L == 3 else np.complex128
    m = Model(cell, L, J, th, dtype=dt)
    psi = random_product(m, rng)
    out = {'d': m.d, 'cells': m.N, 'qubits': round(m.N * np.log2(m.d), 2), 'edges': len(m.edges),
           'dtype': np.dtype(dt).name}
    x = m.step(psi)
    out['norm_err'] = abs(float(np.linalg.norm(x)) - 1)
    x = m.step_inv(x)
    out['unitarity_err'] = float(np.abs(x - psi).max()); del x
    rots = ROTATIONS if L == 2 else ROTATIONS[1:4]
    cov = 0.0
    for R in rots:
        x = m.act(m.step(psi), R)
        y = m.act(psi, R)
        y = m.step(y)
        np.subtract(x, y, out=x); del y
        cov = max(cov, float(np.abs(x).max())); del x
    out['covariance_err'], out['rotations_checked'] = cov, len(rots)
    # light cone: perturb cell 0, one step, cells at graph distance >= 2 unchanged
    dims = [m.d] * m.N
    dist = [int(sum(min(v, L - v) for v in x)) for x in m.coords]
    far = [y for y in range(m.N) if dist[y] >= 2]
    if dt == np.complex64:
        # float32 accumulation over 2^26 terms leaves ~1e-4 noise in single-cell marginals, so the
        # light cone is checked in complex128 (one model, two full vectors at a time)
        del m
        m = Model(cell, L, J, th)
        psi = psi.astype(np.complex128)
        out['light_cone_dtype'] = 'complex128'
    a = m.step(psi)
    ra = {y: reduced(a, dims, [y]) for y in far}; del a
    b = m.step(m.apply_local(psi, shift_op(m.d), 0))
    out['light_cone_violation'] = max((trace_distance(ra[y], reduced(b, dims, [y])) for y in far), default=0.0)
    del b, m
    psi = psi.astype(dt)
    # classical shadow: populations frozen
    sh = Model(cell, L, J, th, mixing=False, dtype=dt)
    q = psi
    for _ in range(3):
        q = sh.step(q)
    del sh
    out['shadow_population_change'] = float(np.abs(np.abs(q) ** 2 - np.abs(psi) ** 2).max())
    del q, psi
    return out


for cell, L in CONFIGS:
    t0 = time.time()
    nJ, nT = NPAR[cell]
    J, th = rng.uniform(0, np.pi, nJ), rng.uniform(0, np.pi, nT)
    r = _check(cell, L, J, th)
    r['seconds'] = round(time.time() - t0, 1)
    res['configs'][f'{cell}_L{L}'] = r
    print(f'{cell}_L{L}', r, flush=True)

# exact cyclotomic variant
if PART == 'L3':
    print(save('E07_qca_manybody_validate_L3', res)); raise SystemExit
m = Model('tet2', 2, (np.pi / 8,), (np.pi / 8,))
ex = evolve_exact(m, 0, 12)
psi = np.zeros(256, dtype=complex); psi[0] = 1
dev, norms = 0.0, []
for c, k in ex[1:]:
    psi = m.step(psi)
    dev = max(dev, float(np.abs(to_complex(c, k) - psi).max()))
    norms.append(norm_exact(c, k))
res['exact_pi8_tet2_L2'] = {'steps': 12, 'float_vs_exact_max_dev': dev, 'exact_norm_one_every_step': all(norms),
                            'max_integer_bits': max(int(abs(v)).bit_length() for v in ex[-1][0].flat), 'denominator_exponent': ex[-1][1]}
print('exact', res['exact_pi8_tet2_L2'])
print(save('E07_qca_manybody_validate' + ('' if PART == 'all' else '_' + PART), res))
