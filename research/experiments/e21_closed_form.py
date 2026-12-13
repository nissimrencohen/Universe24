"""E21 R1 (D6 round 6, pre-registered qca/PREREG_D6_step6.md R1 + Addendum A1): closed-form U1 / U1' coins and c_max.

Structure used (qca/DERIVATION_D6_step6.md, R1 section):
- each irrep rho with multiplicity m: copies W_a (48 x d, a = 1..m) related by intertwiners; P N'_z P blocks are
  W_a^+ N'_z W_b = sum_alpha (A_alpha)_ab T^alpha_z;
- E1/2, E5/2, T1, T2 have one vector operator; G3/2 has two, rotated to (Sigma, Sigma') where Sigma is the doubled-Weyl
  operator (Sigma_i Sigma_j + Sigma_j Sigma_i = 2 delta_ij);
- a cluster is a multiplicity vector v; its first-order generator is sum_alpha <v|A_alpha|v> T^alpha.
The coin eigenbases are written down in closed form (rotation angles), no optimiser. Quasi-energies 2 pi j/18.
SEPARATE LAW (Universe24-Q).  Usage: python e21_closed_form.py   -> runs/E21_closed_form/result.json
"""
from _common import RUNS, provenance
import sys, json, time
import numpy as np
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[1]))
from qca.u24q import random_covariant_coin
from qca.dispersion import clusters, NPRIME, LEFT, PT
import e15_dispersion as E15
import e17_universal_cone as E17

OUT = RUNS / 'E21_closed_form'


def log(*a):
    print(time.strftime('%H:%M:%S'), *a, flush=True)


def copies(seed=4000):
    cl = clusters(random_covariant_coin(seed))
    by = {}
    for k in cl:
        by.setdefault(list(k['irreps'])[0], []).append(k['B'])
    X = np.random.default_rng(3).normal(size=(48, 48)) + 1j * np.random.default_rng(4).normal(size=(48, 48))
    Tav = sum(LEFT[q] @ X @ LEFT[q].T for q in range(48)) / 48               # commutes with every L_q
    out = {}
    for ir, Bs in by.items():
        W = [Bs[0]]
        for B in Bs[1:]:
            M = B @ B.conj().T @ Tav @ Bs[0]
            s = np.linalg.svd(M, compute_uv=False)
            W.append(M / s.mean())                                         # isometric intertwiner image of copy 0
        err = max(np.abs(Wa.conj().T @ LEFT[q] @ Wa - W[0].conj().T @ LEFT[q] @ W[0]).max() for Wa in W for q in range(48))
        iso = max(np.abs(Wa.conj().T @ Wa - np.eye(Wa.shape[1])).max() for Wa in W)
        out[ir] = {'W': W, 'rep_err': float(err), 'iso_err': float(iso)}
    return out


def blocks(W, i=2):
    return [[Wa.conj().T @ (NPRIME[:, i][:, None] * Wb) for Wb in W] for Wa in W]


def mult_single(W):
    """irreps with one vector operator: A with N_z blocks = A_ab T_z, T_z Hermitian with max |eig| = 1."""
    Nz = blocks(W)
    a0 = int(np.argmax([np.linalg.norm(Nz[a][a]) for a in range(len(W))]))
    Tz = Nz[a0][a0]
    Tz = Tz / np.abs(np.linalg.eigvalsh(Tz)).max()
    A = np.array([[np.trace(Tz @ Nz[a][b]) / np.trace(Tz @ Tz) for b in range(len(W))] for a in range(len(W))])
    rec = max(np.abs(Nz[a][b] - A[a, b] * Tz).max() for a in range(len(W)) for b in range(len(W)))
    return A, float(rec)


def mult_g(W):
    """G3/2: find the doubled-Weyl operator Sigma in the 2-dim real span of Hermitian vector operators, return (A_Sigma, B)."""
    N = [blocks(W, i) for i in range(3)]
    m = len(W)
    ops = []
    for a in range(m):
        for b in range(m):
            for ph in (1, 1j):
                S = [ph * N[i][a][b] for i in range(3)]
                S = [(x + x.conj().T) / 2 for x in S]
                ops.append(np.concatenate([np.r_[x.real.ravel(), x.imag.ravel()] for x in S]))
    u, s, vh = np.linalg.svd(np.array(ops))
    dim = int(np.sum(s > 1e-9 * s[0]))
    H1, H2 = vh[0], vh[1]

    def unpack(v):
        out = []
        for i in range(3):
            seg = v[32 * i: 32 * (i + 1)]
            out.append((seg[:16] + 1j * seg[16:]).reshape(4, 4))
        return out

    def dw_err(th):
        S = unpack(np.cos(th) * H1 + np.sin(th) * H2)
        n = np.sqrt(np.trace(S[2] @ S[2]).real / 4)
        S = [x / n for x in S]
        return max(np.abs(S[i] @ S[j] + S[j] @ S[i] - 2 * (i == j) * np.eye(4)).max() for i in range(3) for j in range(3)), S
    ths = np.linspace(0, np.pi, 20001)
    errs = np.array([dw_err(t)[0] for t in ths])
    # local minima = candidate doubled-Weyl directions (mod sign)
    mins = [i for i in range(1, len(ths) - 1) if errs[i] <= errs[i - 1] and errs[i] <= errs[i + 1]]
    sols = []
    for i in mins:
        lo, hi = ths[i - 1], ths[i + 1]
        for _ in range(200):                                                 # golden-section refine
            m1, m2 = lo + (hi - lo) * 0.382, lo + (hi - lo) * 0.618
            if dw_err(m1)[0] < dw_err(m2)[0]:
                hi = m2
            else:
                lo = m1
        th = (lo + hi) / 2
        e, S = dw_err(th)
        sols.append((float(th), float(e), S))
    good = [s for s in sols if s[1] < 1e-10]
    th, _, Sig = good[0]
    Sp = unpack(-np.sin(th) * H1 + np.cos(th) * H2)                         # orthogonal partner in the real span
    Sp = [x / np.sqrt(np.trace(Sp[2] @ Sp[2]).real / 4) for x in Sp]
    A = np.array([[np.trace(Sig[2] @ N[2][a][b]) / 4 for b in range(m)] for a in range(m)])
    B = np.array([[np.trace(Sp[2] @ N[2][a][b]) / 4 for b in range(m)] for a in range(m)])
    rec = max(np.abs(N[i][a][b] - A[a, b] * Sig[i] - B[a, b] * Sp[i]).max() for i in range(3) for a in range(m) for b in range(m))
    info = {'vector_op_real_dim': dim, 'doubled_weyl_solutions': [(t, e) for t, e, _ in sols],
            'n_exact_doubled_weyl_lines': len(good), 'decomposition_residual': float(rec),
            'spec_A_Sigma': np.linalg.eigvalsh(A).tolist(), 'spec_B': np.linalg.eigvalsh(B).tolist(),
            'comm_AB': float(np.abs(A @ B - B @ A).max())}
    return A, B, info


def herm_eig(A):
    e, V = np.linalg.eigh((A + A.conj().T) / 2)
    return e, V


def mult_vectors(ir, mats, c, config):
    """closed-form multiplicity vectors (columns) giving the U1 / U1' slopes."""
    if ir in ('E1/2', 'E5/2'):
        e, V = herm_eig(mats)                       # e = (-1/3, +1/3)
        fm, fp = V[:, 0], V[:, 1]
        th = np.arccos(c / e[1])
        return np.stack([np.cos(th / 2) * fp + np.sin(th / 2) * fm, -np.sin(th / 2) * fp + np.cos(th / 2) * fm], 1)
    if ir in ('T1', 'T2'):
        e, V = herm_eig(mats)                       # (-1/2, 0, 1/2)
        fm, f0, fp = V[:, 0], V[:, 1], V[:, 2]
        b = np.arccos(c / e[2]) / 2
        return np.stack([np.cos(b) * fp + np.sin(b) * fm, -np.sin(b) * fp + np.cos(b) * fm, f0], 1)
    if ir == 'G3/2':
        A, B = mats
        e, V = herm_eig(A + 0.1 * B)                # A, B commute: joint eigenbasis
        a = np.real(np.einsum('ij,ik,kj->j', V.conj(), A, V)); bb = np.real(np.einsum('ij,ik,kj->j', V.conj(), B, V))
        pick = lambda sa, sb: V[:, [j for j in range(4) if np.sign(a[j]) == sa and np.sign(bb[j]) == sb][0]]
        e1, e2, e3, e4 = pick(1, 1), pick(1, -1), pick(-1, 1), pick(-1, -1)
        al = np.arccos(c / a.max()) / 2
        p, q = (e1 + e2) / np.sqrt(2), (e3 + e4) / np.sqrt(2)
        r, s = (e1 - e2) / np.sqrt(2), (e3 - e4) / np.sqrt(2)
        if config == 'U1':
            return np.stack([np.cos(al) * p + np.sin(al) * q, np.cos(al) * r + np.sin(al) * s,
                             -np.sin(al) * p + np.cos(al) * q, -np.sin(al) * r + np.cos(al) * s], 1)
        return np.stack([np.cos(al) * p + np.sin(al) * q, -np.sin(al) * p + np.cos(al) * q,
                         (r + s) / np.sqrt(2), (r - s) / np.sqrt(2)], 1)              # U1': two zero clusters
    return np.eye(mats.shape[0] if hasattr(mats, 'shape') else mats)


def build_coin(c, config, cp, mats):
    Bs = []
    for ir, d in cp.items():
        W = d['W']
        V = mult_vectors(ir, mats.get(ir, len(W)), c, config)
        for j in range(V.shape[1]):
            Bs.append(sum(V[a, j] * W[a] for a in range(len(W))))
    assert len(Bs) == 18
    U0 = sum(np.exp(-1j * 2 * np.pi * j / 18) * B @ B.conj().T for j, B in enumerate(Bs))
    return np.linalg.inv(PT) @ U0


def p_of(C, c):
    w, V = np.linalg.eig(C)
    H = V @ np.diag(np.angle(w)) @ np.linalg.inv(V); H = (H + H.conj().T) / 2
    x = np.array([np.vdot(G, H).real for G in E17.BASIS])
    return np.concatenate([x, [np.sqrt(c - 0.05)]]), float(np.abs(E17.coin(x) - C).max())


def recert(C, c, config):
    """Addendum B2 recertification of a given coin (same checks as E17.recertify, note-5 tolerances)."""
    p, perr = p_of(C, c)
    rr = E17.residuals(p, config)
    res = float(np.abs(rr).max()) if rr is not None else np.inf
    cert = E17.certify(C, c, config)
    cl = clusters(C)
    lin = [k for k in cl if np.abs(np.linalg.eigvalsh(E15.H1(k['B'], np.eye(3)))).max() >= 1e-6]
    zero_ok = True
    for k in lin:
        e3 = np.abs(np.linalg.eigvalsh(E15.H1(k['B'], E15.DIRS)))
        nz = (e3 < 1e-6).sum(1)
        want = 1 if list(k['irreps'])[0] in E17.VEC else 0
        zero_ok &= bool(np.all(nz == want))
    pattern_ok = cert['species'] == E17.PATTERN[config]
    rank, sv = E17.smooth_codim(p, config)
    unitary = float(np.abs(C @ C.conj().T - np.eye(48)).max())
    cov = float(max(np.abs(LEFT[q] @ C - C @ LEFT[q]).max() for q in range(48)))
    ok = bool(res <= 1e-10 and cert['certified'] and pattern_ok and zero_ok)
    return {'c': c, 'config': config, 'recertified': ok, 'residual': res, 'certify_original': cert['certified'],
            'max_A': cert['max_A'], 'speed_rel_dev_max': cert['speed_rel_dev_max'], 'species': cert['species'],
            'pattern_ok': bool(pattern_ok), 'zero_bands_ok': bool(zero_ok), 'codim_smooth': rank,
            'validation': cert['validation'], 'coin_from_p_err': perr, 'unitarity': unitary, 'covariance': cov}


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    cp = copies()
    mats, info = {}, {ir: {'rep_err': d['rep_err'], 'iso_err': d['iso_err'], 'multiplicity': len(d['W'])} for ir, d in cp.items()}
    for ir in ('E1/2', 'E5/2', 'T1', 'T2'):
        A, rec = mult_single(cp[ir]['W'])
        mats[ir] = A
        info[ir].update({'spec_A': np.linalg.eigvalsh((A + A.conj().T) / 2).tolist(), 'decomposition_residual': rec})
    A, B, gi = mult_g(cp['G3/2']['W'])
    mats['G3/2'] = (A, B)
    info['G3/2'].update(gi)
    log('structure', json.dumps(info, default=E15._js)[:1500])
    cmax = 1 / 3
    runs = []
    for config in ('U1', 'U1p'):
        for c in (0.1, 0.2, 0.3, cmax - 1e-6, cmax):
            C = build_coin(c, config, cp, mats)
            r = recert(C, c, config)
            runs.append(r)
            log(config, f'c={c:.9f}', 'recertified', r['recertified'], 'res', f"{r['residual']:.1e}",
                'speed dev', f"{r['speed_rel_dev_max']:.1e}", 'maxA', r['max_A'], 'species', r['species'],
                'codim', r['codim_smooth'], 'unit', f"{r['unitarity']:.1e}", 'cov', f"{r['covariance']:.1e}")
    (OUT / 'result.json').write_text(json.dumps({'provenance': provenance(), 'structure': info, 'runs': runs},
                                                indent=1, default=E15._js) + '\n')


if __name__ == '__main__':
    main()
