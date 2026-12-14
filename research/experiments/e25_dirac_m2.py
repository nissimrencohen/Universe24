"""R4' (qca/PREREG_D6_step8.md, amended): zero-parameter second-order prediction P2 for the E1/2 Dirac block.
H_eff = m(Q+ - Q-) + PKP + sum_{a,b} sum_{c' not in block} 1/4[cot((w_a-w_c')/2)+cot((w_b-w_c')/2)] Q_a K P_c' K Q_b.
Bar: R4-norm rel. error of eps^2 scales with slope >= 1.8 in m at fixed x=k/m (M0 and P2-without-nu <= 1.2).
SEPARATE LAW (Universe24-Q). Usage: python e25_dirac_m2.py -> runs/E25_dirac_m2/result.json"""
from _common import RUNS, provenance
import json
import numpy as np
from qca.u24q import random_covariant_coin
from qca.dispersion import clusters, PT, U_of_k, NPRIME
from e18_dirac_mass import block_paulis, axis, DIRS, log

OUT = RUNS / 'E25_dirac_m2'
MS = (1e-4, 1e-3, 1e-2); XS = (0.1, 1.0, 10.0)


def parts(seed, m, phi, ir='E1/2'):
    """replicates e18_dirac_mass.build, returning the pieces."""
    cl = clusters(random_covariant_coin(seed))
    (i1, i2), P, taus = block_paulis(cl, ir)
    a, _ = axis(P, taus)
    perp = np.cross(a, [1, 0, 0] if abs(a[0]) < 0.9 else [0, 1, 0]); perp /= np.linalg.norm(perp)
    n = np.cos(phi) * a + np.sin(phi) * perp
    Nt = sum(n[i] * taus[i] for i in range(3)); Qp, Qm = (P + Nt) / 2, (P - Nt) / 2
    others = [i for i in range(18) if i not in (i1, i2)]
    slots = 2 * np.pi * np.arange(17) / 17
    oth = [(cl[i]['B'] @ cl[i]['B'].conj().T, slots[j + 1]) for j, i in enumerate(others)]
    U0 = np.exp(-1j * m) * Qp + np.exp(1j * m) * Qm + sum(np.exp(-1j * w) * Pc for Pc, w in oth)
    C = np.linalg.inv(PT) @ U0
    return C, P, Qp, Qm, oth, taus, a, n


def bands(C, kv):
    w = np.angle(np.exp(-1j * np.angle(np.linalg.eigvals(U_of_k(kv, C)))))
    return np.sort(w[np.argsort(np.abs(w))[:4]])


def second(kv, m, Qp, Qm, oth):
    K = np.diag(NPRIME @ kv)
    M = 0
    for Qa, wa in ((Qp, m), (Qm, -m)):
        for Qb, wb in ((Qp, m), (Qm, -m)):
            for Pc, wc in oth:
                M = M + 0.25 * (1 / np.tan((wa - wc) / 2) + 1 / np.tan((wb - wc) / 2)) * (Qa @ K @ Pc @ K @ Qb)
    return M, K


def predict(kv, m, P, Qp, Qm, oth, taus, a, drop_nu=False, order2=True):
    M, K = second(kv, m, Qp, Qm, oth)
    info = None
    k2 = kv @ kv
    beta = np.trace(M).real / 4 / k2; b = np.array([np.trace(M @ t).real / 4 / k2 for t in taus])
    resid = np.abs(M - k2 * (beta * P + sum(b[i] * taus[i] for i in range(3)))).max() / max(np.abs(M).max(), 1e-300)
    info = {'beta': beta, 'b': b.tolist(), 'nu': float(b @ a), 'sigma_part_rel': float(resid)}
    if drop_nu:
        M = M - k2 * (b @ a) * sum(a[i] * taus[i] for i in range(3))
    H = m * (Qp - Qm) + P @ K @ P + (M if order2 else 0)
    w, V = np.linalg.eigh(P); Vb = V[:, w > 0.5]
    return np.sort(np.linalg.eigvalsh(Vb.conj().T @ H @ Vb)), info


def relerr(got, pred):
    return float(np.abs(got ** 2 - pred ** 2).max() / (pred ** 2).max())


def slope(errs):
    return float(np.polyfit(np.log(MS), np.log(np.maximum(errs, 1e-300)), 1)[0])


def run_coin(seed, phi, ir='E1/2', floor=0.0):
    E = {key: np.zeros((len(XS), len(MS))) for key in ('P2', 'M0', 'noNu')}; desc = []
    for j, m in enumerate(MS):
        C, P, Qp, Qm, oth, taus, a, n = parts(seed, m, phi, ir)
        for i, x in enumerate(XS):
            for d in DIRS:
                kv = x * m * d; got = bands(C, kv)
                p2, info = predict(kv, m, P, Qp, Qm, oth, taus, a)
                pn, _ = predict(kv, m, P, Qp, Qm, oth, taus, a, drop_nu=True)
                k = x * m; cph = float(n @ a)
                m0 = np.sort([s * np.sqrt((m + t * cph * k / 3) ** 2 + (1 - cph ** 2) * k * k / 9) for s in (1, -1) for t in (1, -1)])
                for key, pr in (('P2', p2), ('M0', m0), ('noNu', pn)):
                    E[key][i, j] = max(E[key][i, j], relerr(got, pr))
                if i == 2:
                    desc.append({'m': m, 'dir': d.tolist(), **info})
    def fslope(e):
        ok = e >= floor
        return float(np.polyfit(np.log(np.array(MS)[ok]), np.log(e[ok]), 1)[0]) if ok.sum() >= 2 else None
    sl = {key: [fslope(E[key][i]) for i in range(len(XS))] for key in E}
    return {'errors': {k: v.tolist() for k, v in E.items()}, 'slopes': sl, 'desc': desc}


def main():
    OUT.mkdir(parents=True, exist_ok=True); res = {'coins': []}
    for seed in (4000, 4001, 4002):
        r = run_coin(seed, np.pi / 2); r['seed'] = seed
        r['barA'] = min(r['slopes']['P2']) >= 1.8
        r['barB'] = max(r['slopes']['M0']) <= 1.2
        r['noNu_x10'] = r['slopes']['noNu'][2]
        res['coins'].append(r)
        log(seed, 'slopes P2', np.round(r['slopes']['P2'], 3).tolist(), 'M0', np.round(r['slopes']['M0'], 3).tolist(),
            'noNu', np.round(r['slopes']['noNu'], 3).tolist(), 'P2 err@1e-3', np.round(np.array(r['errors']['P2'])[:, 1], 9).tolist())
    nm = run_coin(4000, np.arccos(1e-3)); res['near_mass_4000'] = {'slopes': nm['slopes'], 'errors': nm['errors']}
    log('near-mass slopes P2', np.round(nm['slopes']['P2'], 3).tolist())
    res['barC'] = any(c['noNu_x10'] <= 1.2 for c in res['coins'])
    res['PASS'] = all(c['barA'] and c['barB'] for c in res['coins']) and res['barC']
    log('A', [c['barA'] for c in res['coins']], 'B', [c['barB'] for c in res['coins']], 'C', res['barC'], 'PASS', res['PASS'])
    (OUT / 'result.json').write_text(json.dumps({'provenance': provenance(), **res}, indent=1) + '\n')


def main_n3():
    """N3 (PREREG_D6_step8 own ideas): E5/2 block, float-floor exemption 1e-10."""
    import sys
    res = {'coins': []}
    for seed in (4000, 4001, 4002):
        r = run_coin(seed, np.pi / 2, 'E5/2', 1e-10); r['seed'] = seed
        E2 = np.array(r['errors']['P2']); r['dropped'] = [[XS[i], MS[j]] for i in range(3) for j in range(3) if E2[i, j] < 1e-10]
        full_hi = all(E2[i, j] >= 1e-10 for i in (1, 2) for j in range(3))
        P2 = r['slopes']['P2']
        r['inconclusive'] = (not full_hi) or any(s is None for s in P2)
        r['barA'] = (not r['inconclusive']) and min(P2) >= 1.8
        r['barB'] = max(s for s in r['slopes']['M0'] if s is not None) <= 1.2
        res['coins'].append(r)
        log(seed, 'E5/2 slopes P2', r['slopes']['P2'], 'dropped', r['dropped'], 'inconcl', r['inconclusive'], 'M0', r['slopes']['M0'], 'noNu', r['slopes']['noNu'],
            'err@1e-3', np.round(np.array(r['errors']['P2'])[:, 1], 9).tolist())
    res['barC'] = any(c['slopes']['noNu'][2] is not None and c['slopes']['noNu'][2] <= 1.2 for c in res['coins'])
    res['PASS'] = all(c['barA'] and c['barB'] for c in res['coins']) and res['barC']
    log('N3 A', [c['barA'] for c in res['coins']], 'B', [c['barB'] for c in res['coins']], 'C', res['barC'], 'PASS', res['PASS'])
    (OUT / 'n3_e52.json').write_text(json.dumps({'provenance': provenance(), **res}, indent=1) + '\n')


if __name__ == '__main__':
    import sys
    main_n3() if 'n3' in sys.argv[1:] else main()
