"""N15 (PREREG_D6_step8): exact third-order coefficient of a non-degenerate-in-cluster band of U(k) = e^{-ikD} U0.
Identity: omega' = <psi|D|psi>. Parallel-transport gauge <psi|psi'> = 0.
  c1 = s (eigenvalue of P D P on the cluster), c2 = Re<psi'|D|psi>, c3 = (1/3) Re(<psi''|D|psi> + <psi'|D|psi'>).
psi', psi'' are obtained from the order-1 and order-2 equations
  (U0 - l0) psi'  = i l0 (D - w') psi
  (U0 - l0) psi'' = l'' psi + 2 l' psi' + l0 D^2 psi + 2 i D U0 psi'
with the in-cluster components fixed by solvability at the next order (see derivation in the prereg)."""
import numpy as np
from qca.dispersion import U_of_k, NPRIME, H1


def c123(C, k, d, band=2):
    """k: cluster dict (B: 48 x dim orthonormal basis, omega); returns c1, c2, c3 and parts of c3 for the chosen H1 band."""
    U0 = U_of_k(np.zeros(3), C); Kd = NPRIME @ d; D = np.diag(Kd)
    lam, V = np.linalg.eig(U0)
    w = -np.angle(lam); l0 = np.exp(-1j * k['omega'])
    inc = np.abs(np.angle(lam / l0)) < 1e-6
    # orthonormal eigenbasis: cluster from k['B'] diagonalising H1; others from eig (unitary -> orthogonal up to degeneracy)
    e, W = np.linalg.eigh(H1(k['B'], d)); Bc = k['B'] @ W; b = Bc[:, band]; s = e[band]
    Vo, _ = np.linalg.qr(V[:, ~inc]); lo = lam[~inc]
    # re-diagonalise U0 in the out-of-cluster span to get exact eigenvectors (handles other degeneracies)
    A = Vo.conj().T @ U0 @ Vo
    lo, Wo = np.linalg.eig(A); Vo = Vo @ Wo
    Vo, _R = np.linalg.qr(Vo)                                         # orthonormalise within degenerate blocks
    lo = np.array([Vo[:, j].conj() @ U0 @ Vo[:, j] for j in range(Vo.shape[1])])
    # order 1: out-of-cluster components
    Db = Kd * b
    a1 = (Vo.conj().T @ Db) * 1j * l0 / (lo - l0)                     # <m|psi'>
    out1 = Vo @ a1
    # in-cluster components (b' != b) from order-2 solvability
    lp = -1j * s * l0
    in1 = np.zeros(48, complex)
    for j in range(Bc.shape[1]):
        if j == band:
            continue
        bp = Bc[:, j]; sp = e[j]
        t = (bp.conj() @ (Kd ** 2 * b)) + 2j * np.sum((bp.conj() * Kd) @ Vo * (lo / l0) * a1)
        in1 += bp * t / (2j * (s - sp))
    psi1 = out1 + in1
    # second derivative of lambda from in-cluster projection on b (gives c2 cross-check)
    DU0psi1 = Kd * (U0 @ psi1)
    l2 = -(2 * lp * (b.conj() @ psi1) + l0 * (b.conj() @ (Kd ** 2 * b)) + 2j * (b.conj() @ DU0psi1))
    # order 2: out-of-cluster components of psi''
    rhs = l2 * b + 2 * lp * psi1 + l0 * (Kd ** 2 * b) + 2j * DU0psi1
    a2 = (Vo.conj().T @ rhs) / (lo - l0)
    c2 = float(np.real(psi1.conj() @ (Kd * b)))
    norm1 = float(np.real(psi1.conj() @ psi1))
    t_gauge = -s * norm1                                               # Re<psi''|b> s, with Re<psi|psi''> = -|psi'|^2
    t_out = float(np.real(np.sum(a2.conj() * (Vo.conj().T @ Db))))    # sum_m conj<m|psi''> <m|D|b>
    t_pp = float(np.real(psi1.conj() @ (Kd * psi1)))
    c3 = (t_gauge + t_out + t_pp) / 3
    # w'' check: w'' = 2 c2 ; from l2: l'' = (-w'' - i w'^2)... report l2 for diagnostics
    return {'c1': float(s), 'c2': c2, 'c3': float(c3), 'parts': {'gauge': t_gauge / 3, 'out': t_out / 3, 'psi1Dpsi1': t_pp / 3},
            'w2_from_l2': float(np.real(1j * (l2 / l0 + s ** 2)) / 2), 'in1': in1, 'in1_norm': float(np.linalg.norm(in1)), 'psi1_norm': float(np.linalg.norm(psi1))}
