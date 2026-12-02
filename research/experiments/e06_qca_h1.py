"""E06 / H1: does a local, 2O-covariant, exactly norm-conserving update exist that
creates genuine superposition on the Universe24 lattice? (Separate research law: research/qca.)

Checks: (1) exact central idempotents of C[2O] in integer Z[sqrt2] arithmetic;
(2) unitarity, covariance (all 48 k), reversibility, norm over 200 updates;
(3) genuine superposition from a basis state; (4) C = I reproduces the classical
free transport bit-for-bit; (5) H2 teaser: front anisotropy h(n)/t at t=12.
"""
from _common import save
import sys, itertools
import numpy as np
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[1]))
from qca.u24q import (conjugacy_classes, isotypic_projectors, characters, right_rep, central_phase_coin,
                      random_covariant_coin, step, act, CENTRAL)
from harness.u24h import step as classical_step

res = {}
cls = conjugacy_classes(); P = isotypic_projectors(); chars = characters()
res['class_sizes'] = sorted(len(c) for c in cls)
res['irrep_dims'] = sorted(d for d, _ in chars)
# (1) exact idempotents: 48P = A + B sqrt2 with integer A, B
exact_ok = True
I48 = np.eye(48, dtype=object) * 48
SA, SB = np.zeros((48, 48), dtype=object), np.zeros((48, 48), dtype=object)
blocks = []
for (d, ch), Pn in zip(chars, P):
    A = sum(d * a * right_rep(s).astype(int) for s, (a, b) in enumerate(ch)).astype(object)
    B = sum(d * b * right_rep(s).astype(int) for s, (a, b) in enumerate(ch)).astype(object)
    exact_ok &= np.allclose((A + B * 2**.5).astype(float) / 48, Pn, atol=1e-10)
    A2, B2 = A.dot(A) + 2 * B.dot(B), A.dot(B) + B.dot(A)          # (48P)^2
    exact_ok &= bool(np.all(A2 == 48 * A) and np.all(B2 == 48 * B))  # P^2 = P exactly
    exact_ok &= bool(np.all(A == A.T) and np.all(B == B.T))          # Hermitian (real symmetric)
    SA, SB = SA + A, SB + B; blocks.append((A, B))
exact_ok &= bool(np.all(SA == I48) and np.all(SB == 0))              # sum P = I exactly
for (A1, B1), (A2, B2) in itertools.combinations(blocks, 2):         # P_i P_j = 0 exactly
    exact_ok &= bool(np.all(A1.dot(A2) + 2 * B1.dot(B2) == 0) and np.all(A1.dot(B2) + B1.dot(A2) == 0))
res['exact_central_idempotents_Zsqrt2'] = exact_ok
res['characters_use_sqrt2'] = any(b for _, ch in chars for _, b in ch)

# coins
Rz = right_rep(CENTRAL)
coins = {'classical_I': np.eye(48, dtype=complex), 'C_z=(I+iR_z)/sqrt2': (np.eye(48) + 1j * Rz) / 2**.5}
rng = np.random.default_rng(6)
exact_phase_sets = [tuple(rng.choice([1, 1j, -1, -1j], size=8)) for _ in range(64)]
for i, ph in enumerate(exact_phase_sets[:4]):
    coins[f'exact_central_{i}'] = central_phase_coin(ph)
for i in range(3):
    coins[f'random_covariant_{i}'] = random_covariant_coin(100 + i)

# (2) unitarity, covariance, reversibility, norm
L = 3
psi0 = rng.normal(size=(48, L, L, L)) + 1j * rng.normal(size=(48, L, L, L))
checks = {}
for name, C in coins.items():
    unit = float(np.abs(C @ C.conj().T - np.eye(48)).max())
    cov = max(float(np.abs(act(step(psi0, C), k) - step(act(psi0, k), C)).max()) for k in range(48))
    back = step(psi0, C)
    # inverse: undo shift then coin^dagger
    from qca.u24q import TAB, FRAMES, TURN
    und = np.empty_like(back)
    for g in range(48):
        d = FRAMES[g]; ax = next(i for i in range(3) if d[i])
        und[g] = np.roll(back[TAB[g][TURN]], -d[ax], axis=ax)
    rev = float(np.abs((C.conj().T @ und.reshape(48, -1)).reshape(und.shape) - psi0).max())
    x = np.zeros((48, 5, 5, 5), dtype=complex); x[0, 2, 2, 2] = 1
    norms = []
    for _ in range(200):
        x = step(x, C); norms.append(float((np.abs(x) ** 2).sum()))
    y = np.zeros((48, 7, 7, 7), dtype=complex); y[0, 3, 3, 3] = 1; y = step(y, C)
    checks[name] = {'unitarity_err': unit, 'covariance_err_all48': cov, 'reverse_err': rev,
                    'norm_drift_200': max(abs(n - 1) for n in norms),
                    'nonzero_amplitudes_after_1_step_from_basis': int((np.abs(y) > 1e-12).sum())}
res['checks'] = checks
# (4) classical limit
bits = rng.integers(0, 2, (48, 125)).astype(np.int8)
q = step(bits.reshape(48, 5, 5, 5).astype(complex), coins['classical_I']).real.round().astype(np.int8).reshape(48, -1)
res['classical_limit_equals_free_transport'] = bool(np.array_equal(q, classical_step(bits, 5, 'free')))

# (5) H2 teaser: front support h(n)/t, symmetrized over the 2O rotations
def front(C, t=12):
    L = 2 * t + 3; c = L // 2
    x = np.zeros((48, L, L, L), dtype=complex); x[0, c, c, c] = 1
    for _ in range(t):
        x = step(x, C)
    p = (np.abs(x) ** 2).sum(0)
    xyz = np.indices((L, L, L)).reshape(3, -1) - c
    from qca.u24q import G
    ps = np.zeros(L**3)
    for k in range(48):
        dest = (np.array(G.rotations[k]) @ xyz + c) % L
        ps[np.ravel_multi_index(tuple(dest), (L, L, L))] += p.reshape(-1) / 48
    out = {}
    for name, n in (('axis', (1, 0, 0)), ('face_diag', (1, 1, 0)), ('body_diag', (1, 1, 1))):
        n = np.array(n) / np.linalg.norm(n); proj = n @ xyz
        order = np.argsort(-proj); cum = np.cumsum(ps[order])
        out[name] = float(proj[order][np.searchsorted(cum, 0.01)] / t)
    out['anisotropy_max_over_min'] = max(out.values()) / min(out.values())
    out['rms_speed'] = float(np.sqrt((ps * (xyz ** 2).sum(0)).sum()) / t)
    return out

fr = {name: front(C) for name, C in coins.items()}
an = [front(central_phase_coin(ph))['anisotropy_max_over_min'] for ph in exact_phase_sets]
res['front'] = fr
res['exact_central_64_anisotropy'] = {'min': min(an), 'median': float(np.median(an)), 'max': max(an)}
print(save('E06_qca_h1', res))
print('classes', res['class_sizes'], 'irreps', res['irrep_dims'], 'exact idempotents', exact_ok, 'sqrt2 in chars', res['characters_use_sqrt2'])
for k, v in checks.items():
    print(f"{k:24s} unit={v['unitarity_err']:.1e} cov={v['covariance_err_all48']:.1e} rev={v['reverse_err']:.1e} "
          f"norm={v['norm_drift_200']:.1e} spread1={v['nonzero_amplitudes_after_1_step_from_basis']}")
print('classical limit == free transport:', res['classical_limit_equals_free_transport'])
for k, v in fr.items():
    print(f"{k:24s} axis={v['axis']:.3f} face={v['face_diag']:.3f} body={v['body_diag']:.3f} aniso={v['anisotropy_max_over_min']:.3f} rms={v['rms_speed']:.3f}")
print('64 exact central-phase coins anisotropy:', res['exact_central_64_anisotropy'])
