"""E15 (D6 step 4A, PRIMARY; pre-registered in qca/PREREG_D6_step4.md): single-particle dispersion,
long-wavelength isotropy, Weyl/Dirac classification of Universe24-Q (SEPARATE LAW, qca/dispersion.py).

Usage: python e15_dispersion.py   -> research/runs/E15_dispersion/result.json (stages checkpointed)
"""
from _common import RUNS, provenance
import sys, time, json
import numpy as np
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[1]))
from qca.u24q import (random_covariant_coin, central_phase_coin, right_rep, isotypic_projectors, step, CENTRAL)
from qca.dispersion import (U_of_k, velocities, clusters, H1, fibonacci_sphere, special_directions, chern_numbers,
                            irreps, LEFT, ROT, NPRIME, NVEC, PT)

OUT = RUNS / 'E15_dispersion'
SPEC = special_directions()
DIRS = np.concatenate([fibonacci_sphere(4000), SPEC['axis'], SPEC['face'], SPEC['body']])
DIRS_FAST = np.concatenate([fibonacci_sphere(287), SPEC['axis'], SPEC['face'], SPEC['body']])
ISO, LIN = 1.01, 1e-6
SPINOR, VECTOR = ('E1/2', 'E5/2'), ('T1', 'T2')


def _js(o):
    return o.item() if hasattr(o, 'item') else str(o)


def log(*a):
    print(time.strftime('%H:%M:%S'), *a, flush=True)


def circ(a, b):
    return abs(np.angle(np.exp(1j * (a - b))))


# ---------------------------------------------------------------- coins
def step1_coins():
    Rz = right_rep(CENTRAL)
    c = {'C_z': (np.eye(48) + 1j * Rz) / 2 ** .5}
    for i in range(3):
        c[f'random_covariant_{i}'] = random_covariant_coin(100 + i)
    return c


def central_coins():
    rng = np.random.default_rng(6)
    sets = [tuple(rng.choice([1, 1j, -1, -1j], size=8)) for _ in range(64)]
    return {f'central_{i}': central_phase_coin(p) for i, p in enumerate(sets)}


# ---------------------------------------------------------------- validation
def validate(coins):
    res = {}
    rng = np.random.default_rng(15)
    L = 5
    xyz = np.indices((L, L, L))
    for name, C in coins.items():
        v1 = 0.0
        for m in np.ndindex(L, L, L):
            k = 2 * np.pi * np.array(m) / L
            phi = rng.normal(size=48) + 1j * rng.normal(size=48)
            wave = np.exp(1j * np.tensordot(k, xyz, axes=1))
            psi = phi[:, None, None, None] * wave[None]
            v1 = max(v1, float(np.abs(step(psi, C) - (U_of_k(k, C) @ phi)[:, None, None, None] * wave[None]).max()))
        ks = rng.uniform(-np.pi, np.pi, size=(50, 3))
        Us = U_of_k(ks, C)
        v2 = float(np.abs(Us @ np.conj(np.swapaxes(Us, -1, -2)) - np.eye(48)).max())
        v3 = 0.0
        for k in ks[:10]:
            Uk = U_of_k(k, C)
            for q in range(48):
                v3 = max(v3, float(np.abs(LEFT[q] @ Uk @ LEFT[q].T - U_of_k(ROT[q] @ k, C)).max()))
        # V5: Richardson finite-difference slopes vs H1 eigenvalues
        v5 = 0.0
        for c in clusters(C):
            for kh in DIRS[[4000, 4003, 4009]]:
                s = np.sort(np.linalg.eigvalsh(H1(c['B'], kh)))
                def slopes(eps):
                    w = np.mod(-np.angle(np.linalg.eigvals(U_of_k(eps * kh, C))), 2 * np.pi)
                    d = np.array([np.angle(np.exp(1j * (x - c['omega']))) for x in w])
                    idx = np.argsort(np.abs(d))[:c['dim']]
                    return np.sort(d[idx]) / eps
                fd = 2 * slopes(1e-5) - slopes(2e-5)
                v5 = max(v5, float(np.abs(fd - s).max()))
        res[name] = {'V1_planewave_L5': v1, 'V2_unitarity': v2, 'V3_covariance': v3, 'V5_first_order': v5}
        log('validate', name, res[name])
    # V4 classical shadow: bands omega = k.u + 2 pi j / 6
    C = np.eye(48, dtype=complex)
    cycles, seen = [], set()
    for g in range(48):
        if g in seen:
            continue
        cyc, h = [], g
        while h not in cyc:
            cyc.append(h); seen.add(h); h = int(np.flatnonzero(PT[:, h])[0])
        cycles.append(cyc)
    us = [NVEC[c].sum(0) / len(c) for c in cycles]
    ok_u = all(np.allclose(np.abs(u), 1 / 3) for u in us)
    v4 = 0.0
    for k in np.random.default_rng(16).uniform(-np.pi, np.pi, size=(20, 3)):
        w = np.sort(np.mod(-np.angle(np.linalg.eigvals(U_of_k(k, C))), 2 * np.pi))
        pred = np.sort(np.mod([k @ u + 2 * np.pi * j / len(c) for u, c in zip(us, cycles) for j in range(len(c))], 2 * np.pi))
        v4 = max(v4, float(np.abs(np.angle(np.exp(1j * (w - pred)))).max()))
    res['V4_classical'] = {'cycle_lengths': sorted(len(c) for c in cycles), 'u_all_body_diag_over_3': ok_u,
                           'u': [u.tolist() for u in us], 'max_err': v4}
    log('V4', res['V4_classical']['cycle_lengths'], ok_u, v4)
    return res


# ---------------------------------------------------------------- per-coin long-wavelength analysis
def analyse_coin(C, chern=True, dirs=DIRS):
    out = []
    for c in clusters(C):
        h = H1(c['B'], dirs)
        e = np.linalg.eigvalsh(h)                                    # (ndir, m)
        norm = float(np.abs(e).max())
        rec = {'omega': c['omega'], 'dim': c['dim'], 'irreps': c['irreps'], 'linear': norm >= LIN, 'max_slope': norm}
        if rec['linear']:
            front = np.abs(e).max(1)
            rec['A'] = float(front.max() / front.min()) if front.min() > 0 else float('inf')
            rec['speed_mean'] = float(front.mean())
            rec['speed_range'] = [float(front.min()), float(front.max())]
            for key, sl in (('axis', slice(4000, 4003)), ('face', slice(4003, 4009)), ('body', slice(4009, 4013))):
                if len(dirs) == len(DIRS):
                    rec[f'front_{key}'] = float(front[sl].mean())
            bands = []
            for b in range(c['dim']):
                col = np.abs(e[:, b])
                if col.max() < LIN:
                    bands.append(0.0)
                else:
                    bands.append(float(col.max() / col.min()) if col.min() > 0 else float('inf'))
            rec['band_A'] = bands
            rec['trace_max'] = float(np.abs(e.sum(1)).max())
            names = list(c['irreps'])
            if chern and len(names) == 1 and names[0] in SPINOR + VECTOR and c['irreps'][names[0]] == 1:
                ch, gap = chern_numbers(c['B'])
                rec['chern'] = [round(x, 8) for x in ch]
                rec['chern_min_gap'] = gap
        out.append(rec)
    return out


def coin_summary(cl):
    lin = [c for c in cl if c['linear']]
    maxA = max(c['A'] for c in lin) if lin else None
    iso = [c for c in lin if c['A'] <= ISO]
    sp = [c['speed_mean'] for c in iso]
    weyl_ok = True
    for c in cl:
        nm = list(c['irreps'])
        if len(nm) == 1 and nm[0] in SPINOR:
            ok = c['linear'] and c.get('trace_max', 1) <= 1e-9 and c['dim'] == 2 and \
                'chern' in c and sorted(round(x) for x in c['chern']) == [-1, 1] and \
                all(abs(x - round(x)) < 1e-6 for x in c['chern'])
            weyl_ok &= ok
        elif any(n in SPINOR for n in nm):
            weyl_ok = False                                           # accidental merge: not a clean Weyl cluster
    # Dirac candidates: opposite-chirality spinor Weyl clusters
    weyls = []
    for c in cl:
        nm = list(c['irreps'])
        if len(nm) == 1 and nm[0] in SPINOR and 'chern' in c:
            upper = c['chern'][-1]
            weyls.append((c['omega'], int(round(upper)), nm[0]))
    dmin = None
    for i in range(len(weyls)):
        for j in range(i + 1, len(weyls)):
            if weyls[i][1] == -weyls[j][1]:
                d = circ(weyls[i][0], weyls[j][0])
                dmin = d if dmin is None or d < dmin else dmin
    return {'n_clusters': len(cl), 'n_linear': len(lin), 'max_A': maxA, 'isotropic': maxA is not None and maxA <= ISO,
            'weyl_ok': bool(weyl_ok), 'iso_speeds': sp,
            'universal': bool(len(sp) > 0 and max(sp) / min(sp) <= 1.01),
            'speed_ratio': float(max(sp) / min(sp)) if sp else None,
            'dirac_min_gap': dmin,
            'nonlinear_irreps': [list(c['irreps']) for c in cl if not c['linear']]}


def curvatures(C, cl):
    """second-order coefficient of non-linear clusters along axis/face/body (kappa = 1e-3)."""
    res = []
    for c in cl:
        if c['linear']:
            continue
        row = {'irreps': c['irreps'], 'omega': c['omega']}
        for key in ('axis', 'face', 'body'):
            kh = SPEC[key][0]
            kap = 1e-3
            w = np.mod(-np.angle(np.linalg.eigvals(U_of_k(kap * kh, C))), 2 * np.pi)
            d = np.array([np.angle(np.exp(1j * (x - c['omega']))) for x in w])
            idx = np.argsort(np.abs(d))[:c['dim']]
            row[key] = sorted(float(2 * x / kap ** 2) for x in d[idx])
        res.append(row)
    return res


# ---------------------------------------------------------------- G3/2 identification (ID4A)
def g32_reference(C_ref):
    B0 = [c for c in clusters(C_ref) if list(c['irreps']) == ['G3/2']][0]['B']
    rho0 = np.array([B0.conj().T @ LEFT[q] @ B0 for q in range(48)])
    # equivariant triples: rho0(q) H_i rho0(q)^+ = sum_j R_q[j,i] H_j, H_i Hermitian 4x4
    basis = []
    for a in range(4):
        for b in range(a, 4):
            M = np.zeros((4, 4), complex); M[a, b] = M[b, a] = 1; basis.append(M)
            if a != b:
                M = np.zeros((4, 4), complex); M[a, b] = 1j; M[b, a] = -1j; basis.append(M)
    params = [(i, M) for i in range(3) for M in basis]                    # 48 real directions
    cols = []
    for i, M in params:
        H = [np.zeros((4, 4), complex) for _ in range(3)]; H[i] = M
        res = []
        for q in range(48):
            for ii in range(3):
                r = rho0[q] @ H[ii] @ rho0[q].conj().T - sum(ROT[q][j, ii] * H[j] for j in range(3))
                res.append(r.ravel())
        r = np.concatenate(res)
        cols.append(np.concatenate([r.real, r.imag]))
    A = np.array(cols).T
    _, s, Vt = np.linalg.svd(A, full_matrices=True)
    null = Vt[np.sum(s > 1e-9):]
    K = []
    for v in null:
        H = [np.zeros((4, 4), complex) for _ in range(3)]
        for coef, (i, M) in zip(v, params):
            H[i] += coef * M
        K.append(np.array(H))
    # orthonormalise (Frobenius over the triple)
    Ko = []
    for H in K:
        for P in Ko:
            H = H - np.vdot(P, H).real * P
        Ko.append(H / np.sqrt(np.vdot(H, H).real))
    return B0, rho0, Ko, s


def to_reference(B, rho0):
    rhoB = np.array([B.conj().T @ LEFT[q] @ B for q in range(48)])
    Y = np.random.default_rng(3).normal(size=(4, 4)) + 1j * np.random.default_rng(4).normal(size=(4, 4))
    T = sum(rhoB[q] @ Y @ rho0[q].conj().T for q in range(48))
    u, _, vh = np.linalg.svd(T)
    X = u @ vh
    err = float(max(np.abs(rhoB[q] @ X - X @ rho0[q]).max() for q in range(48)))
    return X, err


def triple(B):
    return np.array([B.conj().T @ np.diag(NPRIME[:, i]) @ B for i in range(3)])


def aniso_of_triple(Ht, dirs):
    h = np.einsum('di,iab->dab', dirs, Ht)
    e = np.linalg.eigvalsh(h)
    f = np.abs(e).max(1)
    return float(f.max() / f.min()) if f.min() > 0 else float('inf')


def theta_of_cluster(B, rho0, K):
    X, err = to_reference(B, rho0)
    Ht = np.array([X.conj().T @ h @ X for h in triple(B)])
    a, b = (np.vdot(Kk, Ht).real for Kk in K)
    resid = float(np.abs(Ht - a * K[0] - b * K[1]).max())
    return float(np.arctan2(b, a)), float(np.hypot(a, b)), resid, err


def build_isotropic_coin(C_base, K_unused=None):
    PG = [P for P in isotypic_projectors() if abs(np.trace(P) - 16) < 1e-6][0]
    herm = []
    for s in range(48):
        R = right_rep(s)
        for M in (R + R.T, 1j * (R - R.T)):
            M = PG @ M @ PG
            for P in herm:
                M = M - np.vdot(P, M).real * P
            n = np.sqrt(np.vdot(M, M).real)
            if n > 1e-8:
                herm.append(M / n)
    gens = np.array(herm)

    def coin(x):
        H = np.tensordot(x, gens, axes=1)
        w, V = np.linalg.eigh((H + H.conj().T) / 2)
        return C_base @ ((V * np.exp(1j * w)) @ V.conj().T)

    def f(x, dirs=DIRS_FAST):
        tot = 0.0
        for c in clusters(coin(x)):
            if 'G3/2' in c['irreps']:
                tot += max(0.0, aniso_of_triple(triple(c['B']), dirs) - 1.0)
        return tot
    best = None
    rng = np.random.default_rng(4242)
    for r in range(20):
        x = rng.normal(size=len(gens))
        fx, sig = f(x), 0.5
        for it in range(400):
            cand = [x + sig * rng.normal(size=len(gens)) for _ in range(8)]
            vals = [f(c) for c in cand]
            i = int(np.argmin(vals))
            if vals[i] < fx:
                x, fx, sig = cand[i], vals[i], sig * 1.3
            else:
                sig *= 0.85
            if fx < 1e-7 or sig < 1e-6:
                break
        log('ID4A restart', r, 'f', fx, 'it', it)
        if best is None or fx < best[1]:
            best = (x.copy(), fx, r)
    return coin(best[0]), {'n_generators': len(gens), 'best_restart': best[2], 'f_fast': best[1], 'x': best[0].tolist()}


# ---------------------------------------------------------------- finite k (tracking, Hellmann-Feynman)
def finite_k(C, cl, kappas=(0.01, 0.03, 0.1, 0.3, 1.0), dk=0.002):
    res = []
    for c in cl:
        if not c['linear']:
            continue
        cc = [x for x in clusters(C) if abs(circ(x['omega'], c['omega'])) < 1e-8][0]
        row = {'irreps': c['irreps'], 'omega': c['omega'], 'front': {}}
        for key in ('axis', 'face', 'body'):
            kh = SPEC[key][0]
            k0 = 1e-4
            w, V = np.linalg.eig(U_of_k(k0 * kh, C))
            om = np.mod(-np.angle(w), 2 * np.pi)
            d = np.array([circ(x, c['omega']) for x in om])
            idx = np.argsort(d)[:c['dim']]
            vec = V[:, idx]
            kap, fronts = k0, {}
            targets = list(kappas)
            while targets:
                kap_next = min(kap + dk, targets[0])
                w, V = np.linalg.eig(U_of_k(kap_next * kh, C))
                ov = np.abs(vec.conj().T @ V)
                new = []
                used = set()
                for b in range(vec.shape[1]):
                    order = np.argsort(-ov[b])
                    j = next(int(j) for j in order if int(j) not in used)
                    used.add(j); new.append(V[:, j])
                vec = np.array(new).T
                kap = kap_next
                if abs(kap - targets[0]) < 1e-12:
                    v = (np.abs(vec) ** 2).T @ (NPRIME @ kh)
                    fronts[targets[0]] = float(np.abs(v).max())
                    targets.pop(0)
            row['front'][key] = fronts
        A = {}
        for kp in kappas:
            vals = [row['front'][key][kp] for key in ('axis', 'face', 'body')]
            A[kp] = float(max(vals) / min(vals))
        row['A_kappa'] = A
        x = np.log([0.01, 0.03, 0.1]); y = np.log([max(A[k] - 1, 1e-16) for k in (0.01, 0.03, 0.1)])
        row['fit_p'] = float(np.polyfit(x, y, 1)[0])
        res.append(row)
    return res


# ---------------------------------------------------------------- Brillouin zone
def brillouin(C, n=24):
    g = (np.arange(n) / n) * 2 * np.pi - np.pi
    K = np.stack(np.meshgrid(g, g, g, indexing='ij'), -1).reshape(-1, 3)
    vmax, frac, comp = 0.0, 0, 0.0
    tot = 0
    for s in range(0, len(K), 2048):
        Us = U_of_k(K[s:s + 2048], C)
        w, V = np.linalg.eig(Us)
        v = velocities(V)                                            # (batch, 48, 3)
        sp = np.linalg.norm(v, axis=-1)
        vmax = max(vmax, float(sp.max())); comp = max(comp, float(np.abs(v).max()))
        frac += int((sp > 1 / np.sqrt(3) + 1e-12).sum()); tot += sp.size
    return {'max_group_speed': vmax, 'max_component': comp, 'frac_states_faster_than_1_over_sqrt3': frac / tot}


# ---------------------------------------------------------------- main
def main():
    OUT.mkdir(parents=True, exist_ok=True)
    part = OUT / 'result.partial.json'
    out = json.loads(part.read_text()) if part.exists() else {}

    def save():
        part.write_text(json.dumps(out, default=_js))
    t0 = time.time()
    s1 = step1_coins()
    if 'validation' not in out:
        vc = dict(s1); vc['classical_I'] = np.eye(48, dtype=complex); vc['generic_4000'] = random_covariant_coin(4000)
        out['validation'] = validate(vc); save()
    if 'irreps' not in out:
        out['irreps'] = [(n, d) for n, d, _ in irreps()]
    if 'classical' not in out:
        cl = analyse_coin(np.eye(48, dtype=complex), chern=False)
        out['classical'] = {'clusters': cl, 'summary': coin_summary(cl)}; save()
        log('classical', out['classical']['summary'])
    if 'generic' not in out:
        gen = {}
        for s in range(4000, 4200):
            C = random_covariant_coin(s)
            cl = analyse_coin(C)
            gen[s] = {'clusters': cl, 'summary': coin_summary(cl), 'curvature': curvatures(C, cl)}
            if s % 20 == 0:
                log('generic', s, gen[s]['summary']['max_A'], gen[s]['summary']['weyl_ok'])
        out['generic'] = gen; save()
    for tag, coins in (('step1', s1), ('central', central_coins())):
        if tag not in out:
            res = {}
            for name, C in coins.items():
                cl = analyse_coin(C)
                res[name] = {'clusters': cl, 'summary': coin_summary(cl)}
            out[tag] = res; save(); log(tag, 'done')
    if 'ID4A' not in out:
        B0, rho0, K, sv = g32_reference(random_covariant_coin(4000))
        th = np.linspace(0, 2 * np.pi, 3600, endpoint=False)
        Ath = [aniso_of_triple(np.cos(t) * K[0] + np.sin(t) * K[1], DIRS) for t in th]
        iso_set = [float(t) for t, a in zip(th, Ath) if a <= ISO]
        # isotropic intervals
        intervals, cur = [], None
        for t, a in zip(th, Ath):
            if a <= ISO and cur is None:
                cur = [float(t), float(t)]
            elif a <= ISO:
                cur[1] = float(t)
            elif cur is not None:
                intervals.append(cur); cur = None
        if cur is not None:
            intervals.append(cur)
        # thetas of generic G3/2 clusters
        thetas = []
        for s in range(4000, 4200):
            for c in clusters(random_covariant_coin(s)):
                if list(c['irreps']) == ['G3/2']:
                    thetas.append(theta_of_cluster(c['B'], rho0, K))
        # named isotropic couplings: k.J (spin 3/2) and k.sigma (x) 1 recognised by spectrum ratios
        spec = []
        for t in th[::100]:
            e = np.linalg.eigvalsh(np.einsum('i,iab->ab', SPEC['axis'][0], np.cos(t) * K[0] + np.sin(t) * K[1]))
            spec.append([float(t), e.tolist()])
        log('ID4A: null-space dim', len(K), 'isotropic intervals', intervals)
        Ciso, info = build_isotropic_coin(random_covariant_coin(4000))
        cl = analyse_coin(Ciso)
        info.update({'clusters': cl, 'summary': coin_summary(cl), 'finite_k': finite_k(Ciso, cl)})
        out['ID4A'] = {'equivariant_dim': len(K), 'singular_values_tail': [float(x) for x in sv[-4:]],
                       'A_theta': [float(a) for a in Ath], 'iso_intervals': intervals,
                       'generic_thetas': thetas, 'axis_spectra_vs_theta': spec, 'constructed': info}
        save(); log('ID4A constructed max_A', info['summary']['max_A'])
    if 'finite_k' not in out:
        out['finite_k'] = {name: finite_k(C, analyse_coin(C, chern=False)) for name, C in s1.items()}
        save(); log('finite_k done')
    if 'dirac_hybrid' not in out:
        gaps = [(v['summary']['dirac_min_gap'], int(s)) for s, v in out['generic'].items() if v['summary']['dirac_min_gap'] is not None]
        g, s = min(gaps)
        C = random_covariant_coin(s)
        cl = analyse_coin(C)
        ws = [c for c in cl if len(c['irreps']) == 1 and list(c['irreps'])[0] in SPINOR and 'chern' in c]
        pair = None
        for i in range(len(ws)):
            for j in range(i + 1, len(ws)):
                if round(ws[i]['chern'][-1]) == -round(ws[j]['chern'][-1]) and abs(circ(ws[i]['omega'], ws[j]['omega']) - g) < 1e-12:
                    pair = (ws[i], ws[j])
        mid = float(np.angle(np.exp(1j * pair[0]['omega']) + np.exp(1j * pair[1]['omega'])))
        rows = []
        for kap in np.linspace(0, 6 * g / max(pair[0]['speed_mean'], 1e-9), 31):
            w = np.mod(-np.angle(np.linalg.eigvals(U_of_k(kap * SPEC['axis'][0], C))), 2 * np.pi)
            d = sorted(float(np.angle(np.exp(1j * (x - mid)))) for x in w)
            d = sorted(d, key=abs)[:4]
            rows.append([float(kap), sorted(d)])
        out['dirac_hybrid'] = {'seed': s, 'gap': g, 'pair': [{k: p[k] for k in ('omega', 'irreps', 'chern', 'speed_mean')} for p in pair],
                               'mid': mid, 'axis_bands': rows}
        save(); log('dirac hybrid', s, g)
    if 'brillouin' not in out:
        bz = {}
        for s in range(4000, 4200):
            bz[s] = brillouin(random_covariant_coin(s))
            if s % 20 == 0:
                log('BZ', s, bz[s])
        bz['classical_I'] = brillouin(np.eye(48, dtype=complex))
        out['brillouin'] = bz; save()
    out['seconds'] = out.get('seconds', 0) + time.time() - t0
    (OUT / 'result.json').write_text(json.dumps({'provenance': provenance(), **out}, indent=1, default=_js) + '\n')
    log('saved')


if __name__ == '__main__':
    main()
