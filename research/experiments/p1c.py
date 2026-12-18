"""P1c (PREREG_LOCAL_composite_P1c.md): velocity-matched contact interaction. Same model as P1b2/P1b3, but the contact
phase acts only on internal pair states (i, j) whose shift vectors are related in a fixed way:
  same: n_i = n_j (both particles shift the same way; 96 of 576 states), opp: n_i = -n_j (96), perp: n_i . n_j = 0 (384).
W = 1 + (e^{i phi} - 1) P0 (x) Pi_mask. Bound states: eigenvalue of Pi H(E) Pi = cot(phi/2) (H as p1b2/KSector).
Every root is refined (no classifier). Usage: python p1c.py tests|pilot|run|analyze [procs]
"""
import p1b2 as Q                 # first: 1 thread per process, EcoQoS opt-out (via p1w_search)
import sys, json, time, os
import multiprocessing as mp
import numpy as np
from scipy.optimize import brentq

S, P, B = Q.S, Q.P, Q.B
OUT = S.RUNS / 'P1c_composite'
TWO_PI = 2 * np.pi
NV = np.array([np.real(np.diag(P.sector_block(np.diag(P.NPRIME[:, i]).astype(complex), 's'))) for i in range(3)]).T  # (24, 3)
MASKS = {'same': np.all(NV[:, None, :] == NV[None, :, :], axis=2),
         'opp': np.all(NV[:, None, :] == -NV[None, :, :], axis=2),
         'perp': (NV @ NV.T) == 0}
COINS = {46: 8, 17: 8}
PHIS = [np.pi * k / 6 for k in range(1, 12)]
TOL_H = 1e-11
CHUNK = 64


class PairPi(Q.Pair):
    def __init__(self, C, K, n, mask, shift=(0., 0., 0.)):
        if shift == (0., 0., 0.):
            super().__init__(C, K, n)
        else:                                            # finite-difference test only
            self.ks = B.KSector(C, 'ss', K, n, shift); self.n, self.N = n, n ** 3
        self.mask = np.asarray(mask, bool)
        self.m = np.flatnonzero(self.mask.ravel())
        I, J = np.divmod(self.m, 24)
        self.Z1I = self.ks.Z1[:, I, :]                   # (nk, d, 24)
        self.Z2J = self.ks.Z2[:, J, :]

    def H_dH(self, E, deriv=True):
        """Pi H(E) Pi and its E-derivative on the d masked states: sum_k,a,b c u u^H / N, u_m = Z1[I_m, a] Z2[J_m, b]"""
        d = len(self.m)
        H = np.zeros((d, d), complex); D = np.zeros((d, d), complex) if deriv else None
        th = self.ks.theta
        for a in range(0, len(th), CHUNK):
            x = np.mod(th[a:a + CHUNK] - E, TWO_PI) / 2
            c = 1.0 / np.tan(x)
            X = (self.Z1I[a:a + CHUNK, :, :, None] * self.Z2J[a:a + CHUNK, :, None, :])   # (k, d, 24, 24)
            X = X.transpose(1, 0, 2, 3).reshape(d, -1)
            H += (X * c.reshape(-1)) @ X.conj().T
            if deriv:
                D += (X * (0.5 / np.sin(x) ** 2).reshape(-1)) @ X.conj().T
        H = (H + H.conj().T) / (2 * self.N)
        return (H, (D + D.conj().T) / (2 * self.N)) if deriv else H

    def eig(self, E):
        return np.linalg.eigvalsh(self.H_dH(E, deriv=False))

    def V(self, psi, phi):
        u = np.einsum('kij,kjl,kml->kim', self.U1, psi, self.U2)
        return u + (np.exp(1j * phi) - 1) * self.mask * u.mean(0, keepdims=True), u

    def analyse(self, E, phi):
        h, Vh = np.linalg.eigh(self.H_dH(E, deriv=False))
        t = 1.0 / np.tan(phi / 2)
        j = int(np.argmin(np.abs(h - t)))
        hgap = float(np.min(np.abs(np.delete(h, j) - h[j]))) if len(h) > 1 else np.inf
        chi = np.zeros(576, complex); chi[self.m] = Vh[:, j]
        psi = self.psi(E, chi.reshape(24, 24), phi)
        nrm = float(np.sum(np.abs(psi) ** 2))
        lam = np.exp(-1j * E)
        Vp, Up = self.V(psi, phi)
        res = float(np.sqrt(np.sum(np.abs(Vp - lam * psi) ** 2) / nrm))
        c0 = psi.sum(0)
        p0 = float(np.sum(np.abs(c0) ** 2) / (self.N * nrm))
        p0m = float(np.sum(np.abs(c0 * self.mask) ** 2) / (self.N * nrm))        # contact weight inside the mask
        vv = np.empty((2, 3))
        for x in range(3):
            M = -1j * self.Ns[x]
            for p_, d in enumerate((np.einsum('li,kij->klj', M, Up), np.einsum('kij,lj->kil', Up, M))):
                d = d + (np.exp(1j * phi) - 1) * self.mask * d.mean(0, keepdims=True)
                vv[p_, x] = float(np.real(1j * (np.sum(psi.conj() * d) / nrm) / lam))
        v = vv.mean(0)
        swap = float(np.real(np.sum(c0.conj() * c0.T)) / max(np.sum(np.abs(c0) ** 2), 1e-300))
        return {'E': float(E), 'p0': p0, 'p0_mask': p0m, 'v': v.tolist(), 'v1': vv[0].tolist(), 'v2': vv[1].tolist(),
                'speed': float(np.linalg.norm(v)), 'dv12': float(np.linalg.norm(vv[0] - vv[1])), 'swap': swap,
                'res': res, 'hgap': hgap, 'h_err': float(abs(h[j] - t))}


def refine(pr, j, t, Ea, Eb, E0):
    E, n_ev = E0, 0
    for _ in range(30):
        Hm, dH = pr.H_dH(E); n_ev += 1
        h, Vv = np.linalg.eigh(Hm)
        f = h[j] - t
        if abs(f) < TOL_H:
            return E, n_ev
        s = float(np.real(Vv[:, j].conj() @ dH @ Vv[:, j]))
        En = E - f / s
        if not (Ea < En < Eb):
            break
        E = En
    E = brentq(lambda e: pr.eig(e)[j] - t, Ea, Eb, xtol=1e-13, rtol=1e-13, maxiter=80)
    return E, n_ev + 40


def roots(pr, win, phis):
    lo, width = win['lo'], win['width']
    Es = lo + width * (0.5 - 0.5 * np.cos(np.pi * (np.arange(Q.NE) + 0.5) / Q.NE))
    hs = np.array([pr.eig(E) for E in Es])
    out, n_ev = {}, Q.NE
    for phi in phis:
        t = 1.0 / np.tan(phi / 2)
        rows, n_br = [], 0
        for j in range(hs.shape[1]):
            for i in np.flatnonzero((hs[:-1, j] < t) & (hs[1:, j] >= t)):
                n_br += 1
                Ea, Eb = Es[i], Es[i + 1]
                E0 = Ea + (t - hs[i, j]) * (Eb - Ea) / (hs[i + 1, j] - hs[i, j])
                Er, ev = refine(pr, j, t, Ea, Eb, E0); n_ev += ev
                r = pr.analyse(Er, phi); r['j'] = j
                rows.append(r)
        out[f'{phi:.6f}'] = {'n_roots': n_br, 'refined': rows}
    return out, n_ev


def job(t):
    return Q.retry_mem(_job, t)


def _job(t):
    kind, idx, K, n, mname, phis = t
    _, C = Q.coin(idx)
    win = json.loads((Q.OUT / 'windows.json').read_text())[str(idx)]
    t0 = time.time()
    pr = PairPi(C, K, n, MASKS[mname])
    r, n_ev = roots(pr, win, phis)
    return {'kind': kind, 'idx': idx, 'K': list(map(float, K)), 'n': n, 'mask': mname, 'res': r, 'n_evals': n_ev,
            'sec': time.time() - t0}


# ---------------- tests ----------------
def tests():
    import p1b_tests as T
    _, C = Q.coin(46)
    win = json.loads((Q.OUT / 'windows.json').read_text())['46']
    lo, hi = win['lo'], win['lo'] + win['width']
    print('mask sizes', {k: int(v.sum()) for k, v in MASKS.items()}, 'sum', sum(int(v.sum()) for v in MASKS.values()))
    assert sum(MASKS.values()).max() == 1 and sum(int(v.sum()) for v in MASKS.values()) == 576
    for v in MASKS.values():
        assert (v == v.T).all()                          # swap symmetric
    # 1. restricted builder == restriction of the reviewed full builder (n = 3), and derivative by finite difference
    K = np.array([0.7, 1.9, 4.1])
    for mname, mask in MASKS.items():
        pr = PairPi(C, K, 3, mask)
        E = lo + 0.3 * win['width']
        H, D = pr.H_dH(E)
        Hf = pr.ks.H(E)[0][np.ix_(pr.m, pr.m)]
        Dfd = (pr.H_dH(E + 1e-6, False) - pr.H_dH(E - 1e-6, False)) / 2e-6
        e1, e2 = np.abs(H - Hf).max(), np.abs(D - Dfd).max() / np.abs(D).max()
        print(f'builder {mname}: |H - H_full| {e1:.1e}  rel |dH - FD| {e2:.1e}', flush=True)
        assert e1 < 1e-10 and e2 < 1e-6
    # 2. roots vs brute force with the masked W at n = 2
    for K in np.random.default_rng(5).uniform(0, TWO_PI, (2, 3)):
        k1 = P.kgrid(2)
        U1 = P.U_of_k(k1, C); U2 = P.U_of_k(K[None] - k1, C)
        Bs = P.SECT['s']; nk = len(k1)
        Dm = np.zeros((nk * 576, nk * 576), complex)
        for i in range(nk):
            Dm[i*576:(i+1)*576, i*576:(i+1)*576] = np.kron(Bs.conj().T @ U1[i] @ Bs, Bs.conj().T @ U2[i] @ Bs)
        for mname, mask in MASKS.items():
            pr = PairPi(C, K, 2, mask)
            for phi in (np.pi / 3, np.pi):
                W = np.eye(nk * 576, dtype=complex) + (np.exp(1j * phi) - 1) * np.kron(np.ones((nk, nk)) / nk, np.diag(mask.ravel().astype(float)))
                lam = np.linalg.eigvals(W @ Dm)
                Eb = np.mod(-np.angle(lam), TWO_PI)
                inside = np.sort(Eb[T.in_arc(Eb, lo, hi)])
                r, _ = roots(pr, win, [phi])
                rr = r[f'{phi:.6f}']['refined']
                g = np.sort([x['E'] for x in rr])
                d = np.abs(np.mod(inside - g + np.pi, TWO_PI) - np.pi).max() if len(g) == len(inside) and len(g) else (0.0 if len(g) == len(inside) else None)
                print(f'brute n=2 {mname} phi/pi={phi/np.pi:.3f}: green {len(g)} brute {len(inside)} maxdiff {d} '
                      f'max_res {max([x["res"] for x in rr], default=0):.1e} unit {np.abs(np.abs(lam) - 1).max():.1e}', flush=True)
                assert d is not None and d < 1e-8
    # 3. velocities by finite differences at n = 3 (v2: twist K; v1: grid shift of k1 with K moved with it)
    worst = 0.0
    K = np.random.default_rng(6).uniform(0, TWO_PI, 3)
    for mname, mask in MASKS.items():
        for phi in (np.pi / 3, 5 * np.pi / 3):
            t = 1.0 / np.tan(phi / 2)
            pr = PairPi(C, K, 3, mask)
            r, _ = roots(pr, win, [phi])
            rows = [x for x in sorted(r[f'{phi:.6f}']['refined'], key=lambda x: -x['p0']) if x['hgap'] > 1e-6][:3]
            for x in rows:
                for ax in range(3):
                    e = np.zeros(3); e[ax] = 1e-5
                    def fd(KK, sh):
                        q = PairPi(C, KK, 3, mask, shift=tuple(sh))
                        return brentq(lambda E: q.eig(E)[x['j']] - t, x['E'] - 0.05, x['E'] + 0.05, xtol=1e-13, rtol=1e-13)
                    v2 = (fd(K + e, (0., 0., 0.)) - fd(K - e, (0., 0., 0.))) / 2e-5
                    sh = e * 3 / TWO_PI
                    v1 = (fd(K + e, sh) - fd(K - e, -sh)) / 2e-5
                    worst = max(worst, abs(v2 - x['v2'][ax]), abs(v1 - x['v1'][ax]))
            print(f'velocity FD n=3 {mname} phi/pi={phi/np.pi:.3f}: {len(rows)} roots, worst so far {worst:.1e}', flush=True)
    assert worst < 1e-5
    print('ALL PASS')


def pilot(procs):
    """timing only (no speeds printed): one K of coin 46, each mask, all 11 phi, n = 8"""
    K = Q.kpoints(Q.NK_MAIN, 1)[0]
    jobs = [('pilot', 46, K, Q.N_MAIN, m, PHIS) for m in MASKS]
    with mp.get_context('spawn').Pool(min(procs, 3), maxtasksperchild=1) as pool:
        for r in pool.imap_unordered(job, jobs):
            print('pilot', r['mask'], 'sec', round(r['sec']), 'evals', r['n_evals'],
                  'roots per phi', [v['n_roots'] for v in r['res'].values()], flush=True)


def key(r):
    return (r['kind'], str(r['idx']), tuple(np.round(r['K'], 9)), r['mask'])


def run(procs):
    OUT.mkdir(parents=True, exist_ok=True)
    jobs = [('main', idx, K, Q.N_MAIN, m, PHIS) for m in ('perp', 'same', 'opp') for idx, nk in COINS.items()
            for K in Q.kpoints(Q.NK_MAIN, 1)[:nk]]                 # slowest (perp) first
    f = OUT / 'p1c_runs.json'
    res = json.loads(f.read_text()) if f.exists() else []
    done = {key(r) for r in res}
    jobs = [j for j in jobs if (j[0], str(j[1]), tuple(np.round(j[2], 9)), j[4]) not in done]
    S.log('P1c jobs left', len(jobs), 'done', len(done))
    with mp.get_context('spawn').Pool(procs, maxtasksperchild=1) as pool:
        for r in pool.imap_unordered(job, jobs, chunksize=1):
            res.append(r)
            S.log('done', r['idx'], r['mask'], round(r['sec']), r['n_evals'])
            tmp = f.with_suffix('.tmp'); tmp.write_text(Q.jdump(res)); os.replace(tmp, f)
    S.log('P1c saved', len(res))


def analyze():
    res = json.loads((OUT / 'p1c_runs.json').read_text())
    keys = [key(r) for r in res]
    assert len(keys) == len(set(keys)), 'duplicate jobs'
    out, passed, incomplete = {'per': {}}, [], []
    for idx, nk in COINS.items():
        vr, vm = Q.constituent_speed(idx)
        for m in MASKS:
            rs = [r for r in res if r['kind'] == 'main' and r['idx'] == idx and r['mask'] == m]
            if len(rs) != nk:
                incomplete.append(f'{idx}_{m}')
            for phi in PHIS:
                kk = f'{phi:.6f}'
                row = {}
                for cut in (Q.P0_TIGHT, 0.6):
                    perK = []
                    for r in rs:
                        tt = [x for x in r['res'][kk]['refined'] if Q.good(x) and x['p0'] >= cut]
                        perK.append((len(tt), Q.rms([x['speed'] for x in tt]), max([x['speed'] for x in tt], default=0.0)))
                    ok1 = len(rs) == nk and min(p[0] for p in perK) >= 1
                    mrms = float(np.mean([p[1] for p in perK])) if perK else 0.0
                    row[str(cut)] = {'tight_perK': [p[0] for p in perK], 'mean_perK_rms': mrms,
                                     'vmax': max([p[2] for p in perK], default=0.0), 'bar1': ok1,
                                     'bar2': ok1 and mrms >= vr / np.sqrt(2)}
                good = [x for r in rs for x in r['res'][kk]['refined']]
                row.update(phi_over_pi=phi / np.pi, free_pair=vr / np.sqrt(2), constituent_vrms=vr,
                           n_excluded=sum(not Q.good(x) for x in good),
                           max_res=max([x['res'] for x in good], default=0.0))
                out['per'][f'{idx}_{m}_{phi / np.pi:.3f}'] = row
                if row[str(Q.P0_TIGHT)]['bar2'] and row['0.6']['bar2']:
                    passed.append(f'{idx}_{m}_{phi / np.pi:.3f}')
    out['passed'] = passed
    if incomplete:
        out['H_P1c'] = 'INCOMPLETE: ' + ', '.join(incomplete)
    elif passed:
        out['H_P1c'] = 'bars met by ' + ', '.join(passed) + ' -> fresh K (seed 2), n = 12, break-it'
    else:
        out['H_P1c'] = 'FAIL'
    (OUT / 'analysis.json').write_text(Q.jdump(out, indent=1))
    S.log('H-P1c', out['H_P1c'])
    for k, v in out['per'].items():
        a, b = v[str(Q.P0_TIGHT)], v['0.6']
        S.log(k, 'tight/K', a['tight_perK'], 'rms', round(a['mean_perK_rms'], 4), 'rms06', round(b['mean_perK_rms'], 4),
              'bar', round(v['free_pair'], 4), 'vmax', round(a['vmax'], 3), 'excl', v['n_excluded'])


if __name__ == '__main__':
    cmd = sys.argv[1]
    procs = int(sys.argv[2]) if len(sys.argv) > 2 else 12
    {'tests': lambda p: tests(), 'pilot': pilot, 'run': run, 'analyze': lambda p: analyze()}[cmd](procs)
