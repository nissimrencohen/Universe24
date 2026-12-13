"""E17 manifold (D6 round 5, Addendum C; supplementary robustness test of the kappa_1% gate): walk on the U1 solution set
(codim 12 in 49 parameters) from a recertified solution, polish back onto it, and track the speed-spread proxy S(k).
SEPARATE LAW (Universe24-Q).  Usage: python e17_manifold.py [cfg] -> runs/E17_universal_cone/manifold.json
"""
from _common import provenance
import sys, json, time
import numpy as np
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[1]))
from qca.dispersion import clusters, H1
import e15_dispersion as E15
import e17_universal_cone as E
from e17_descriptives import DIRS26, speeds, kappa1

OUT = E.OUT
STEP = 0.5


def log(*a):
    print(time.strftime('%H:%M:%S'), *a, flush=True)


def spread(C, kn, dirs=DIRS26):
    cl = clusters(C)
    lin = [i for i, c in enumerate(cl) if np.abs(np.linalg.eigvalsh(H1(c['B'], np.eye(3)))).max() >= 1e-6]
    s = 0.0
    for d in dirs:
        v = speeds(C, d, kn, cl, lin)
        if v is None:
            return np.inf
        s = max(s, float(v.max() / v.min() - 1))
    return s


def checks(p, cfg):
    rr = E.residuals(p, cfg)
    if rr is None or np.abs(rr).max() > 1e-10:
        return False, (np.inf if rr is None else float(np.abs(rr).max()))
    C = E.coin(p[:48])
    cl = E15.analyse_coin(C, chern=False)
    lin = [k for k in cl if k['linear']]
    species = {ir: sum(1 for k in lin if list(k['irreps']) == [ir]) for ir in ('E1/2', 'E5/2', 'T1', 'T2', 'G3/2')}
    ok = species == E.PATTERN[cfg]
    for k in clusters(C):
        e3 = np.abs(np.linalg.eigvalsh(H1(k['B'], E15.DIRS)))
        if np.abs(np.linalg.eigvalsh(H1(k['B'], np.eye(3)))).max() >= 1e-6:
            want = 1 if list(k['irreps'])[0] in E.VEC else 0
            ok &= bool(np.all((e3 < 1e-6).sum(1) == want))
    return bool(ok), float(np.abs(rr).max())


def null_space(p, cfg):
    ref = E.roles(p, cfg)
    r = E.smooth_residuals(p, ref)
    J = np.empty((len(r), len(p)))
    for a in range(len(p)):
        dp = np.zeros_like(p); dp[a] = 1e-6
        J[:, a] = (E.smooth_residuals(p + dp, ref) - E.smooth_residuals(p - dp, ref)) / 2e-6
    _, s, vh = np.linalg.svd(J[E.NGAP:])
    rank = int(np.sum(s > 1e-6 * s[0]))
    return vh[rank:], rank


def propose(p, cfg, seed):
    N, rank = null_space(p, cfg)
    rng = np.random.default_rng(seed)
    d = rng.normal(size=N.shape[0]) @ N
    d *= STEP / np.linalg.norm(d[:48])
    q, _ = E.polish(p + d, cfg)
    q = E.rewrap(q)
    q, _ = E.polish(q, cfg)
    ok, res = checks(q, cfg)
    return q, ok, res, rank


def main(cfg='U1'):
    f = OUT / 'manifold.json'
    out = json.loads(f.read_text()) if f.exists() else {'cfg': cfg, 'walk': [], 'greedy': []}
    rc = json.loads((OUT / 'recert.json').read_text())[cfg]
    part = json.loads((OUT / f'{cfg}.partial.json').read_text())[cfg]['restarts']
    r0 = rc['distinct_recertified'][0]
    p, _ = E.polish(E.rewrap(np.array(part[r0]['p'])), cfg)
    if 'start' not in out:
        out['start'] = {'restart': r0, 'S001': spread(E.coin(p[:48]), 0.01), 'c': 0.05 + p[48] ** 2, 'p': p.tolist()}
        f.write_text(json.dumps(out, default=E15._js))
    cur = np.array(out['walk'][-1]['p']) if out['walk'] else p
    step = len(out['walk']) + sum(1 for w in out.get('walk_rejected', []))
    while len(out['walk']) < 12:
        q, ok, res, rank = propose(cur, cfg, 6000 + step)
        rec = {'seed': 6000 + step, 'ok': ok, 'residual': res, 'rank': rank, 'c': 0.05 + q[48] ** 2}
        step += 1
        if ok:
            rec['S001'] = spread(E.coin(q[:48]), 0.01)
            rec['p'] = q.tolist()
            out['walk'].append(rec); cur = q
        else:
            out.setdefault('walk_rejected', []).append(rec)
        log('walk', rec['seed'], 'ok', ok, 'res', res, 'S(0.01)', rec.get('S001'), 'c', rec['c'])
        f.write_text(json.dumps(out, default=E15._js))
    best = min(out['walk'] + [out['start']], key=lambda w: w['S001'])
    cur, curS = np.array(best['p']), best['S001']
    if out['greedy']:
        acc = [g for g in out['greedy'] if g.get('accepted')]
        if acc:
            cur, curS = np.array(acc[-1]['p']), acc[-1]['S001']
    while len(out['greedy']) < 30:
        seed = 7000 + len(out['greedy'])
        q, ok, res, rank = propose(cur, cfg, seed)
        rec = {'seed': seed, 'ok': ok, 'residual': res, 'c': 0.05 + q[48] ** 2}
        if ok:
            rec['S001'] = spread(E.coin(q[:48]), 0.01)
            rec['accepted'] = bool(rec['S001'] < curS)
            if rec['accepted']:
                rec['p'] = q.tolist(); cur, curS = q, rec['S001']
        log('greedy', seed, 'ok', ok, 'S(0.01)', rec.get('S001'), 'accepted', rec.get('accepted'), 'best', curS)
        out['greedy'].append(rec)
        f.write_text(json.dumps(out, default=E15._js))
    if 'final' not in out:
        C = E.coin(cur[:48])
        k1, prof = kappa1(C)
        cert = E.certify(C, 0.05 + cur[48] ** 2, cfg)
        out['final'] = {'S001': curS, 'kappa1': k1, 'kappa_profile': prof, 'certified': cert['certified'],
                        'max_A': cert['max_A'], 'speed_rel_dev_max': cert['speed_rel_dev_max'], 'c': 0.05 + cur[48] ** 2,
                        'p': cur.tolist()}
        (OUT / 'manifold.json').write_text(json.dumps({'provenance': provenance(), **out}, indent=1, default=E15._js) + '\n')
        log('final kappa1', k1, 'S(0.01)', curS, 'certified', cert['certified'])


if __name__ == '__main__':
    main(*(sys.argv[1:2] or ['U1']))
