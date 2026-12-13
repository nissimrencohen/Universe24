"""P1 implementation tests and registered controls (PREREG_LOCAL_composite.md). Single-threaded, about a minute."""
import os
os.environ.setdefault('OMP_NUM_THREADS', '1')
import time
import numpy as np
import scipy.linalg as sl
import p1_composite as P
from qca.dispersion import U_of_k, LEFT

t0 = time.time()
ok = True


def check(name, cond, val):
    global ok
    ok &= bool(cond)
    print(f"{'PASS' if cond else 'FAIL'}  {name}: {val}")


# 1. L_z commutes with U(k) for a generic and a flat coin; sector bases are orthonormal and complete
rng = np.random.default_rng(1)
Cg = P.coin(P.x_from_seed(4000))
ks = rng.uniform(-np.pi, np.pi, (5, 3))
comm = max(np.abs(LEFT[P.Z] @ U_of_k(k, C) - U_of_k(k, C) @ LEFT[P.Z]).max() for k in ks for C in (Cg, P.Rh(2)))
check('[L_z, U(k)] = 0', comm < 1e-12, f'{comm:.1e}')
B = np.hstack([P.SECT['v'], P.SECT['s']])
check('sector bases orthonormal, 24+24', np.abs(B.T @ B - np.eye(48)).max() < 1e-12 and P.SECT['v'].shape[1] == 24, B.shape)

# 2. Hellmann-Feynman velocity vs central finite difference (step 1e-6) at random non-degenerate points
d, worst, used = 1e-6, 0.0, 0
for k in rng.uniform(-np.pi, np.pi, (20, 3)):
    b0 = P.bands(Cg, k[None], with_vel=True)
    for s in ('v', 's'):
        w, vel = b0[s][0][0], b0[s][1][0]
        sep = np.abs((w[:, None] - w[None, :] + np.pi) % P.TWO_PI - np.pi) + np.eye(24) * 9
        good = sep.min(axis=1) > 1e-3
        for ax in range(3):
            e = np.zeros(3); e[ax] = d
            wp, wm = P.bands(Cg, (k + e)[None])[s][0], P.bands(Cg, (k - e)[None])[s][0]
            for a in np.flatnonzero(good):
                ip = np.argmin(np.abs((wp - w[a] + np.pi) % P.TWO_PI - np.pi))
                im = np.argmin(np.abs((wm - w[a] + np.pi) % P.TWO_PI - np.pi))
                fd = (((wp[ip] - wm[im]) + np.pi) % P.TWO_PI - np.pi) / (2 * d)
                worst = max(worst, abs(fd - vel[a, ax])); used += 1
check('HF velocity = finite difference (<= 1e-5)', worst <= 1e-5, f'max diff {worst:.1e} over {used} band-components')

# 3. controls: flat coins give G = pi/2 and v_max = 0; generic coins give G_n small
n = 8
W = None
for h in P.FLAT_H:
    W = P.bands(P.Rh(h), P.kgrid(n))
    g = P.continuum_gaps(W, n, [(0, 0, 0), (3, 1, 0)])
    vr, vm = P.speeds(P.Rh(h), n=6)
    check(f'flat coin h={h}: G = pi (sector-resolved), v_max = 0', abs(max(g.values()) - np.pi) < 2 * P.TWO_PI / P.NBIN and vm < 1e-9,
          f'G {max(g.values()):.4f}, v_max {vm:.1e}')
for seed in (4000, 4001, 4002):
    C = P.coin(P.x_from_seed(seed))
    W = P.bands(C, P.kgrid(n))
    g = P.continuum_gaps(W, n, [(0, 0, 0), (3, 1, 0), (4, 4, 4)])
    vr, vm = P.speeds(C, n=8)
    check(f'generic coin {seed}: G_8 small (descriptive at n=8)', max(g.values()) < 0.05,
          f'G_8 {max(g.values()):.4f}, v_rms {vr:.3f}, v_max {vm:.3f}')

# 4. reproduce the builder probe (my_flat_check.py): h=2, direction coin 4001, K=(3,1,0), n=8, eps=0.05 -> 1.111 rad
H = -1j * sl.logm(P.coin(P.x_from_seed(4001))); H = (H + H.conj().T) / 2
w_, V_ = np.linalg.eigh(H)
C = P.Rh(2) @ ((V_ * np.exp(1j * 0.05 * w_)) @ V_.conj().T)
W = P.bands(C, P.kgrid(n))
g = P.continuum_gaps(W, n, [(3, 1, 0)])
gall = max(g.values())
check('probe reproduced: sector-resolved gap >= unresolved 1.111 rad', gall >= 1.111 - 2e-3, {k[1]: round(v, 4) for k, v in g.items()})
print('speeds of that coin (v_rms, v_max):', [round(x, 4) for x in P.speeds(C)])
print(f'ALL {"PASS" if ok else "FAIL"}  ({time.time() - t0:.0f} s)')
