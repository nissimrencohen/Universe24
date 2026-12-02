"""E11: pre-registered charge-transport measurement for D6 step 3 (qca/PREREG_D6_step3.md).

N=1: one particle on L=61 (T=30), averaged over the 6 start ports at the centre cell.
N=2: two particles on L=11 (T=5): particle 1 at the centre in port f0 (averaged over f0),
     particle 2 at centre+(1,0,0) in port -x (head-on with f0=+x).
No wrap-around within the horizon (L >= 2T+1). Variants: law, free, shadow.
Writes research/runs/E11_qca_transport/result.json. SEPARATE LAW.
"""
from _common import save
import sys, time
import numpy as np
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[1]))
from qca.transport import one_particle, TwoParticle, width, classify
from qca.fermions import NF

par = tuple(float(v) for v in np.random.default_rng(20261210).uniform(0, np.pi, 5))
res = {'params': par, 'N1': {}, 'N2': {}}
L1, T1, W1 = 61, 30, (10, 30)
L2, T2, W2 = 11, 5, (2, 5)
for variant in ('law', 'free', 'shadow'):
    t0 = time.time()
    dens, _ = one_particle(par, L1, T1, variant)
    sig = width(dens, L1)
    a, cls = classify(np.arange(T1 + 1), sig, W1)
    res['N1'][variant] = {'sigma': sig.tolist(), 'alpha': a, 'class': cls,
                          'N_total_err': float(np.abs(dens.reshape(T1 + 1, -1).sum(1) - 1).max()),
                          'origin_weight': dens[:, L1 // 2, L1 // 2, L1 // 2].tolist(), 'seconds': time.time() - t0}
    print('N1', variant, round(a, 3), cls, flush=True)
    t0 = time.time()
    tp = TwoParticle(par, L2, variant)
    c = L2 // 2
    centre = int(np.ravel_multi_index((c, c, c), (L2,) * 3))
    nb = int(np.ravel_multi_index((c + 1, c, c), (L2,) * 3))
    dens2 = np.zeros((T2 + 1, tp.N))
    for f0 in range(NF):
        Phi = np.zeros((tp.M, tp.M), dtype=complex)
        m1, m2 = NF * centre + f0, NF * nb + 1             # port 1 = -x
        Phi[m1, m2], Phi[m2, m1] = 1, -1
        for t in range(T2 + 1):
            if t:
                Phi = tp.step(Phi)
            dens2[t] += tp.density(Phi)
        del Phi
    dens2 /= NF
    sig2 = width(dens2, L2)
    a2, cls2 = classify(np.arange(T2 + 1), sig2, W2)
    res['N2'][variant] = {'sigma': sig2.tolist(), 'alpha': a2, 'class': cls2,
                          'N_total_err': float(np.abs(dens2.sum(1) - 2).max()), 'seconds': time.time() - t0}
    print('N2', variant, round(a2, 3), cls2, flush=True)
    del tp
print(save('E11_qca_transport', res))
