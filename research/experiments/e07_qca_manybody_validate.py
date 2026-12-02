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
for cell, L in CONFIGS:
    t0 = time.time()
    nJ, nT = NPAR[cell]
    J, th = rng.uniform(0, np.pi, nJ), rng.uniform(0, np.pi, nT)
    m = Model(cell, L, J, th)
    psi = random_product(m, rng)
    back = m.step_inv(m.step(psi))
    rots = ROTATIONS if L == 2 else ROTATIONS[1:4]
    cov = max(float(np.abs(m.act(m.step(psi), R) - m.step(m.act(psi, R))).max()) for R in rots)
    # light cone: perturb cell 0, one step, cells at graph distance >= 2 unchanged
    dims = [m.d] * m.N
    a, b = m.step(psi), m.step(m.apply_local(psi, shift_op(m.d), 0))
    dist = [int(sum(min(v, L - v) for v in x)) for x in m.coords]
    far = [y for y in range(m.N) if dist[y] >= 2]
    lc = max((trace_distance(reduced(a, dims, [y]), reduced(b, dims, [y])) for y in far), default=0.0)
    # classical shadow: populations frozen
    sh = Model(cell, L, J, th, mixing=False)
    p0 = np.abs(psi) ** 2
    q = psi
    for _ in range(3):
        q = sh.step(q)
    res['configs'][f'{cell}_L{L}'] = {
        'd': m.d, 'cells': m.N, 'qubits': round(m.N * np.log2(m.d), 2), 'edges': len(m.edges),
        'unitarity_err': float(np.abs(back - psi).max()), 'norm_err': abs(float(np.linalg.norm(m.step(psi))) - 1),
        'covariance_err': cov, 'rotations_checked': len(rots),
        'light_cone_violation': lc, 'shadow_population_change': float(np.abs(np.abs(q) ** 2 - p0).max()),
        'seconds': round(time.time() - t0, 1)}
    print(f'{cell}_L{L}', res['configs'][f'{cell}_L{L}'], flush=True)
    del m, sh, psi, back, a, b, q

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
