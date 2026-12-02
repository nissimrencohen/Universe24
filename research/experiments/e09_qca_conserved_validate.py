"""E09: validation of the number-conserving Universe24-Q law (D6 step 3) BEFORE any measurement.

Random parameters (seed 7), not the pre-registered ones. Checks: number conservation of every
building block, unitarity, joint cube covariance (24 rotations), one-edge light cone, classical
shadow = free transport of populations, free variant = Slater determinants of the one-body walk
(validates every fermionic sign), fermionic entanglement vs the exact free-fermion formula,
and agreement of the transport solvers with the Fock-space code.
"""
from _common import save
import sys, time
import numpy as np
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[1]))
from qca.fermions import Sector, Law, slater, cell_hamiltonian
from qca.manybody import ROTATIONS, _expmi
from qca.transport import TwoParticle, one_particle

rng = np.random.default_rng(7)
par = tuple(rng.uniform(0, np.pi, 5))
res = {'params': list(par), 'configs': {}}


def tdist(a, b):
    return float(0.5 * np.abs(np.linalg.eigvalsh(a - b)).sum())


for L, Np in ((3, 1), (3, 2), (3, 3), (2, 4)):
    t0 = time.time()
    sec = Sector(L, Np)
    law = Law(sec, par)
    psi = rng.normal(size=sec.dim) + 1j * rng.normal(size=sec.dim)
    psi /= np.linalg.norm(psi)
    r = {'dim': sec.dim, 'modes': sec.M}
    off = 0.0
    for k in range(7):
        pk = [q for q in range(64) if bin(q).count('1') == k]
        ok = [q for q in range(64) if bin(q).count('1') != k]
        off = max(off, float(np.abs(law.Ucell[np.ix_(pk, ok)]).max()))
    r['cell_offblock_number_change'] = off
    a = law.step(psi)
    r['norm_err'] = abs(float(np.linalg.norm(a)) - 1)
    r['unitarity_err'] = float(np.abs(law.step_inv(a) - psi).max())
    r['particles_err'] = abs(float(sec.cell_density(a).sum()) - Np)
    cov = 0.0
    for R in ROTATIONS:
        P = sec.perm_map(sec.rotation_perm(R))
        cov = max(cov, float(np.abs(sec.apply_perm(a, *P) - law.step(sec.apply_perm(psi, *P))).max()))
    r['covariance_err_24'] = cov
    loc = law._blocks(_expmi(cell_hamiltonian(0.7, 0.3, 0.2, 0.9)))
    b = law.step(sec.apply_cell(psi.copy(), 0, loc))
    dist = [int(sum(min(u, L - u) for u in x)) for x in sec.coords]
    far = [y for y in range(sec.N) if dist[y] >= 2]
    r['light_cone_violation'] = max((tdist(sec.cell_rho(a, y), sec.cell_rho(b, y)) for y in far), default=0.0)
    r['light_cone_dist1_change'] = max(tdist(sec.cell_rho(a, y), sec.cell_rho(b, y)) for y in range(sec.N) if dist[y] == 1)
    sh = Law(sec, par, 'shadow')
    r['shadow_population_vs_free_transport'] = float(np.abs(np.abs(sh.step(psi)) ** 2 -
                                                       np.abs(sec.apply_perm(psi, *sh.S)) ** 2).max())
    fr = Law(sec, par, 'free')
    U1 = fr.single_particle_unitary()
    phis = rng.normal(size=(Np, sec.M)) + 1j * rng.normal(size=(Np, sec.M))
    v = slater(sec, phis)
    for _ in range(3):
        v = fr.step(v)
    w = slater(sec, (np.linalg.matrix_power(U1, 3) @ phis.T).T)
    r['free_vs_slater_rel'] = float(np.abs(v - w).max() / np.abs(w).max())
    Q, _ = np.linalg.qr(rng.normal(size=(sec.M, Np)) + 1j * rng.normal(size=(sec.M, Np)))
    v = slater(sec, Q.T); v /= np.linalg.norm(v)
    worst = 0.0
    for A in ([0], [0, 1], list(range(sec.N // 2)), list(range(sec.N - 1))):
        mA = np.zeros(sec.M, bool)
        for c in A:
            mA[6 * c:6 * c + 6] = True
        nu = np.clip(np.linalg.eigvalsh(Q[mA].T @ Q[mA].conj()), 1e-15, 1 - 1e-15)
        ex = float(-(nu * np.log2(nu) + (1 - nu) * np.log2(1 - nu)).sum())
        worst = max(worst, abs(ex - sec.entropy(v[:, None], A, 'B')))
    r['fermionic_entropy_vs_exact'] = worst
    r['seconds'] = round(time.time() - t0, 1)
    res['configs'][f'L{L}_N{Np}'] = r
    print(f'L{L}_N{Np}', r, flush=True)

# transport solvers vs Fock code
sec = Sector(3, 2); cf = sec.configs.astype(int)
tr = {}
for variant in ('law', 'free', 'shadow'):
    law, tp = Law(sec, par, variant), TwoParticle(par, 3, variant)
    Phi = rng.normal(size=(162, 162)) + 1j * rng.normal(size=(162, 162)); Phi = Phi - Phi.T
    v = Phi[cf[:, 0], cf[:, 1]].copy()
    for _ in range(3):
        v, Phi = law.step(v), tp.step(Phi)
    tr[f'two_particle_vs_fock_{variant}'] = float(np.abs(Phi[cf[:, 0], cf[:, 1]] - v).max() / np.abs(v).max())
sec = Sector(3, 1); law = Law(sec, par)
d, _ = one_particle(par, 3, 4, start_ports=[2])
v = np.zeros(sec.dim, complex); v[6 * 13 + 2] = 1
for _ in range(4):
    v = law.step(v)
tr['one_particle_vs_fock'] = float(np.abs((np.abs(v.reshape(27, 6)) ** 2).sum(1) - d[4].reshape(27)).max())
res['transport_solvers'] = tr
print('transport', tr)
print(save('E09_qca_conserved_validate', res))
