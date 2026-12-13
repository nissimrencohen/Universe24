"""E17 packets (D6 round 5, H5-obs; pre-registered in qca/PREREG_D6_step5.md): real-space propagation of a
massless-sector wave packet, exact in momentum space on a periodic L=256 lattice. SEPARATE LAW.

Usage: python e17_packets.py   (after e17_universal_cone.py) -> runs/E17_universal_cone/packets.json
"""
from _common import RUNS, provenance
import sys, time, json
import numpy as np
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[1]))
from qca.u24q import random_covariant_coin
from qca.dispersion import U_of_k, clusters, H1
import e15_dispersion as E15
import e17_universal_cone as E17

OUT = RUNS / 'E17_universal_cone'
L, SIGK = 256, 0.05
SIGX = 1 / (2 * SIGK)
COS15 = np.cos(np.radians(15))
OMEGA0 = 2 * np.pi * (1 - COS15)


def log(*a):
    print(time.strftime('%H:%M:%S'), *a, flush=True)


def kball():
    K = []
    rng = int(np.ceil(4 * SIGK / (2 * np.pi / L))) + 1
    for a in range(-rng, rng + 1):
        for b in range(-rng, rng + 1):
            for c in range(-rng, rng + 1):
                k = 2 * np.pi * np.array([a, b, c]) / L
                n = np.linalg.norm(k)
                if 0 < n <= 4 * SIGK:
                    K.append(((a % L, b % L, c % L), k))
    return K


BETA = 0.6180339887498949


def eig_unitary(U):
    """orthonormal eigenvectors of a normal matrix via eigh of A + beta*B (A, B the commuting Hermitian parts)."""
    A = (U + U.conj().T) / 2
    B = (U - U.conj().T) / 2j
    _, V = np.linalg.eigh(A + BETA * B)
    w = np.einsum('gj,gh,hj->j', V.conj(), U, V)
    return w, V


def packet_modes(C, chi, drop_slowest_T=False):
    """per k in the ball: list of (omega_b, P_b chi g(k)) over the selected continued bands.
    Continuation (implementation note 3): each eigenvector of U(k) goes to the k=0 cluster holding most of its weight;
    inside a linear cluster, sorted frequency offsets are matched to sorted first-order slopes * |k|, and bands whose
    first-order slope is nonzero (>= 1e-6) are selected. Degenerate pairs are thus selected as whole subspaces."""
    cl = clusters(C)
    Bs = [c['B'] for c in cl]
    lin = [i for i, c in enumerate(cl) if np.abs(np.linalg.eigvalsh(H1(c['B'], np.eye(3)))).max() >= 1e-6]
    if drop_slowest_T:      # Addendum B4 matched-selection control: drop the slowest spin-1 cluster of each T block
        for ir in ('T1', 'T2'):
            ts = [i for i in lin if list(cl[i]['irreps']) == [ir]]
            if len(ts) == 3:
                lin.remove(min(ts, key=lambda i: np.abs(np.linalg.eigvalsh(H1(cl[i]['B'], np.eye(3)))).max()))
    modes = []
    diag = {'min_weight': 1.0, 'max_rel_slope_err': 0.0, 'assign_failures': 0}
    for idx, k in kball():
        n = np.linalg.norm(k); kh = k / n
        w, V = eig_unitary(U_of_k(k, C))
        om = -np.angle(w)
        W = np.stack([np.sum(np.abs(B.conj().T @ V) ** 2, axis=0) for B in Bs])      # (18, 48)
        owner = W.argmax(0)
        g = np.exp(-n ** 2 / (4 * SIGK ** 2))
        amps = []
        for i in lin:
            js = np.where(owner == i)[0]
            if len(js) != cl[i]['dim']:
                diag['assign_failures'] += 1
                continue
            sl = np.sort(np.linalg.eigvalsh(H1(Bs[i], kh)))
            d = np.angle(np.exp(1j * (om[js] - cl[i]['omega'])))
            o = np.argsort(d)
            for jj, sv in zip(js[o], sl):
                if abs(sv) < 1e-6:
                    continue
                diag['min_weight'] = min(diag['min_weight'], float(W[i, jj]))
                dj = float(np.angle(np.exp(1j * (om[jj] - cl[i]['omega']))))
                diag['max_rel_slope_err'] = max(diag['max_rel_slope_err'], abs(dj / n - sv) / abs(sv))
                amps.append((float(om[jj]), V[:, jj] * (np.vdot(V[:, jj], chi) * g)))
        modes.append((idx, amps))
    return modes, diag, len(lin)


def evolve_density(modes, t):
    p = np.zeros((L, L, L), dtype=np.float64)
    vecs = [(idx, sum(a * np.exp(-1j * om * t) for om, a in amps)) for idx, amps in modes if amps]
    for gl in range(48):
        F = np.zeros((L, L, L), dtype=np.complex64)
        for idx, v in vecs:
            F[idx] = v[gl]
        f = np.fft.ifftn(F) * (L ** 3)
        p += np.abs(f) ** 2
        del F, f
    return p / p.sum()


_GEOM = None


def geometry():
    global _GEOM
    if _GEOM is None:
        m = np.arange(L, dtype=np.float32); m[m >= L // 2] -= L
        X, Y, Z = np.meshgrid(m, m, m, indexing='ij')
        r = np.sqrt(X ** 2 + Y ** 2 + Z ** 2)
        rs = np.maximum(r, 1e-9)
        ax = np.maximum(np.maximum(np.abs(X), np.abs(Y)), np.abs(Z)) / rs
        fc = np.maximum(np.maximum(np.abs(X) + np.abs(Y), np.abs(Y) + np.abs(Z)), np.abs(X) + np.abs(Z)) / (np.sqrt(2) * rs)
        bd = (np.abs(X) + np.abs(Y) + np.abs(Z)) / (np.sqrt(3) * rs)
        _GEOM = (r, ax >= COS15, fc >= COS15, bd >= COS15)
    return _GEOM


def metrics(p):
    r, ax, fc, bd = geometry()
    rb = np.round(r).astype(np.int32).ravel()
    hist = np.bincount(rb, weights=p.ravel())
    best, rstar = 0.0, 0
    for rc in range(len(hist)):
        lo, hi = max(0, int(rc - 3 * SIGX)), int(rc + 3 * SIGX)
        f = hist[lo:hi + 1].sum()
        if f > best:
            best, rstar = f, rc
    shell = np.abs(r - rstar) <= 3 * SIGX
    cls = {}
    for name, mask, n in (('axis', ax, 6), ('face', fc, 12), ('body', bd, 8)):
        m = shell & mask
        P = float(p[m].sum())
        cls[name] = {'P': P, 'density': P / (n * OMEGA0), 'mean_r': float((p[m] * r[m]).sum() / P) if P > 0 else None}
    dmax = max(v['density'] for v in cls.values())
    signal = all(v['density'] >= 0.01 * dmax and v['mean_r'] is not None for v in cls.values())
    rr = [v['mean_r'] for v in cls.values() if v['mean_r'] is not None]
    Rp = max(rr) / min(rr) if signal else float('inf')
    m = np.arange(L); m[m >= L // 2] -= L
    edge = np.abs(m) > 118
    wrap = float(p[edge, :, :].sum() + p[:, edge, :].sum() + p[:, :, edge].sum())   # upper bound (overlaps counted)
    return {'wrap_zone_prob_upper': wrap, 'F_shell': float(best), 'r_star': int(rstar), 'classes': cls, 'signal_all_classes': bool(signal),
            'R_prop': float(Rp), 'pass': bool(best >= 0.9 and Rp <= 1.02 and signal),
            'radial_hist': [float(x) for x in hist[:200]]}


def run_coin(name, C, chi_seed=5050, drop_slowest_T=False):
    rng = np.random.default_rng(chi_seed)
    chi = rng.normal(size=48) + 1j * rng.normal(size=48)
    chi /= np.linalg.norm(chi)
    cl = E15.analyse_coin(C, chern=False)
    vfast = max(c['speed_range'][1] for c in cl if c['linear'])
    t = int(np.floor(100 / vfast))
    modes, diag, nlin = packet_modes(C, chi, drop_slowest_T)
    p = evolve_density(modes, t)
    m = metrics(p)
    m.update({'t': t, 'v_fastest': vfast, 'continuation': diag, 'n_linear_clusters': nlin,
              'speeds': sorted(round(c['speed_mean'], 6) for c in cl if c['linear'])})
    log(name, 't', t, 'F_shell', round(m['F_shell'], 4), 'R_prop', round(m['R_prop'], 4), 'signal', m['signal_all_classes'],
        'r*', m['r_star'], 'cont', diag, 'pass', m['pass'])
    return m


def control_seeds():
    seeds, s = [], 4000
    while len(seeds) < 10:
        cl = clusters(random_covariant_coin(s))
        om = np.array([c['omega'] for c in cl])
        gaps = [abs(np.angle(np.exp(1j * (a - b)))) for i, a in enumerate(om) for b in om[i + 1:]]
        if len(cl) == 18 and min(gaps) >= E17.GAP:
            seeds.append(s)
        s += 1
    return seeds


def tuned_coins(cfg='U1', n=3):
    """up to n distinct recertified solutions (Addendum B2), rewrapped and re-polished exactly as in recertify."""
    rc = json.loads((OUT / 'recert.json').read_text())[cfg]
    part = json.loads((OUT / f'{cfg}.partial.json').read_text())[cfg]['restarts']
    out = []
    for r in rc['distinct_recertified'][:n]:
        p, _ = E17.polish(E17.rewrap(np.array(part[r]['p'])), cfg)
        out.append((r, E17.coin(p[:48]), rc['solutions'][r]['kappa1']))
    return out


def main(what):
    out_f = OUT / ('packets.tuned.partial.json' if what == 'tuned' else 'packets.partial.json')   # separate files: no write race
    out = json.loads(out_f.read_text()) if out_f.exists() else {}

    def do(key, fn):
        if key not in out:
            out[key] = fn(); out_f.write_text(json.dumps(out, default=E15._js))
    if what in ('controls', 'all'):
        seeds = control_seeds(); out['generic_seeds'] = seeds
        for sd in seeds:
            do(f'generic_{sd}', lambda: run_coin(f'generic_{sd}', random_covariant_coin(sd)))
        do('classical', lambda: run_coin('classical', np.eye(48, dtype=complex)))
        for sd in seeds:     # supplementary (B4)
            do(f'generic_matched_{sd}', lambda: run_coin(f'generic_matched_{sd}', random_covariant_coin(sd), drop_slowest_T=True))
    if what in ('tuned', 'all'):
        cfg = json.loads((OUT / 'result.json').read_text())['richest_passing'] if (OUT / 'result.json').exists() else 'U1'
        for r, C, k1 in tuned_coins(cfg):
            do(f'tuned_{cfg}_{r}', lambda: {**run_coin(f'tuned_{cfg}_{r}', C), 'kappa1': k1})
            for cs in (5051, 5052):  # supplementary (B4)
                do(f'tuned_{cfg}_{r}_chi{cs}', lambda: run_coin(f'tuned_{cfg}_{r}_chi{cs}', C, chi_seed=cs))
    for other in ('packets.partial.json', 'packets.tuned.partial.json'):
        if (OUT / other).exists() and OUT / other != out_f:
            for k, v in json.loads((OUT / other).read_text()).items():
                out.setdefault(k, v)
    seeds = out.get('generic_seeds', [])
    tk = [k for k in out if k.startswith('tuned_') and '_chi' not in k]
    if seeds and tk and all(f'generic_{sd}' in out for sd in seeds):
        valid = {k: out[k]['continuation']['assign_failures'] == 0 and out[k]['continuation']['min_weight'] >= 0.9 for k in tk}
        gen_fail = sum(1 for sd in seeds if not out[f'generic_{sd}']['pass'])
        out['generic_failing'] = gen_fail
        out['tuned_continuation_valid'] = valid
        out['H5_obs_pass'] = bool(all(out[k]['pass'] for k in tk) and gen_fail >= 9)
        out['kappa_conjunct_pass'] = bool(all((out[k].get('kappa1') or 0) >= 0.05 for k in tk))
        (OUT / 'packets.json').write_text(json.dumps({'provenance': provenance(), **out}, indent=1, default=E15._js) + '\n')
        log('H5-obs', out['H5_obs_pass'], 'generic failing', gen_fail, 'kappa conjunct', out['kappa_conjunct_pass'])


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'all')
