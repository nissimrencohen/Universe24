"""P1b tests: Green-function bound states vs brute-force diagonalisation of V = W (U x U) on a small torus."""
import json
import numpy as np
import p1_composite as P
import p1_search as S
import p1b_core as B

TWO_PI = 2 * np.pi


def top_coin(sig):
    an = json.loads((S.OUT / 'analysis.json').read_text())
    cert = json.loads((S.OUT / 'certify.json').read_text())
    t = an['per_sigma'][sig]['distinct'][0]
    c = next(c for c in cert if c['sig'] == sig and c['h'] == t['h'] and c['dir'] == t['dir']
             and c.get('G96') is not None and abs(c['G96'] - t['G96']) < 1e-12)
    return S.coin_sig(c['h'], np.array(c['y']), sig)


def brute(C, sig, K, n, phi):
    k1 = P.kgrid(n)
    U1 = P.U_of_k(k1, C); U2 = P.U_of_k(np.asarray(K)[None] - k1, C)
    B1, B2 = P.SECT[sig[0]], P.SECT[sig[1]]
    nk = len(k1)
    D = np.zeros((nk * 576, nk * 576), complex)
    for i in range(nk):
        D[i*576:(i+1)*576, i*576:(i+1)*576] = np.kron(B1.conj().T @ U1[i] @ B1, B2.conj().T @ U2[i] @ B2)
    W = np.eye(nk * 576, dtype=complex) + (np.exp(1j * phi) - 1) * np.kron(np.ones((nk, nk)) / nk, np.eye(576))
    lam = np.linalg.eigvals(W @ D)
    return np.mod(-np.angle(lam), TWO_PI), np.abs(np.abs(lam) - 1).max()


def in_arc(x, lo, hi, eps=1e-7):
    return (np.mod(x - lo, TWO_PI) > eps) & (np.mod(x - lo, TWO_PI) < np.mod(hi - lo, TWO_PI) - eps)


if __name__ == '__main__':
    C = top_coin('ss')
    for K, phi in (((0., 0., 0.), np.pi / 2), ((np.pi, 0., 0.), 2.0), ((0.7, 0.3, -0.2), np.pi)):
        ks = B.KSector(C, 'ss', K, 2)
        herm = ks.H(ks.gap()[0] + 0.1)[1]
        r = ks.bound_states(phi)
        Eb, unit = brute(C, 'ss', K, 2, phi)
        lo, hi = r['gap']
        inside = np.sort(np.mod(Eb[in_arc(Eb, lo, hi)], TWO_PI))
        g = np.sort(np.array(r['E']))
        ok = len(inside) == len(g) and (len(g) == 0 or np.abs(inside - g).max() < 1e-7)
        print(f'K={K} phi={phi:.3f} gap=({lo:.4f},{hi:.4f}) green={len(g)} brute={len(inside)} '
              f'maxdiff={np.abs(inside - g).max() if ok and len(g) else "-"} |H-H^+|={herm:.1e} unit={unit:.1e} {"OK" if ok else "FAIL"}')
        assert ok
    # phi = 0 (no interaction): no bound state
    assert B.KSector(C, 'ss', (0., 0., 0.), 2).bound_states(1e-9)['n_branches_crossing'] == 0
    print('ALL PASS')
