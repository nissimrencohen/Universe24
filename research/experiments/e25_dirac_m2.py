"""R4' (qca/PREREG_D6_step8.md): Dirac block with explicit second-order lattice terms.
eps(k) = beta k^2 +- sqrt((m + mu k^2)^2 + v^2 k^2); fit on m = 1e-3, predict m = 1e-2 and 1e-4.
SEPARATE LAW (Universe24-Q). Usage: python e25_dirac_m2.py -> runs/E25_dirac_m2/result.json"""
from _common import RUNS, provenance
import json
import numpy as np
from e18_dirac_mass import build, DIRS, log
from e18_dirac_scaling import bands

OUT = RUNS / 'E25_dirac_m2'


def data(seed, m, phi=np.pi / 2):
    C, _, info = build(seed, 'E1/2', m, phi)
    ks = np.geomspace(m / 10, 10 * m, 21)
    return [(k, di, bands(C, k * d)) for k in ks for di, d in enumerate(DIRS)], info


def model(th, k, m):
    beta, mu, v = th
    r = np.sqrt((m + mu * k ** 2) ** 2 + v ** 2 * k ** 2)
    return np.array([beta * k * k - r, beta * k * k - r, beta * k * k + r, beta * k * k + r])


def resid(th, rows, m, free):
    full = np.array([0.0, 0.0, 1 / 3]); full[free] = th
    return np.concatenate([(b - model(full, k, m)) / np.sqrt(m * m + k * k / 9) for k, _, b in rows])


def fit(rows, m, free=(0, 1, 2)):
    free = list(free); th0 = np.array([0.0, 0.0, 1 / 3])[free]
    if not free:
        return np.array([0.0, 0.0, 1 / 3])
    th = th0.copy()
    for _ in range(50):
        r = resid(th, rows, m, free)
        J = np.array([(resid(th + h, rows, m, free) - resid(th - h, rows, m, free)) / (2e-7)
                      for h in np.eye(len(th)) * 1e-7]).T
        d = np.linalg.lstsq(J, -r, rcond=None)[0]; th = th + d
        if np.abs(d).max() < 1e-14:
            break
    full = np.array([0.0, 0.0, 1 / 3]); full[free] = th
    return full


def relerr(th, rows, m):
    worst = 0.0
    for k, _, b in rows:
        p = model(th, k, m)
        worst = max(worst, np.abs(np.sort(b) ** 2 - np.sort(p) ** 2).max() / (p ** 2).max())
    return float(worst)


def main():
    OUT.mkdir(parents=True, exist_ok=True); res = {'coins': []}
    for seed in (4000, 4001, 4002):
        D = {m: data(seed, m)[0] for m in (1e-4, 1e-3, 1e-2)}
        row = {'seed': seed}
        for name, free in (('M0', ()), ('M1', (0,)), ('M2', (0, 1, 2))):
            th = fit(D[1e-3], 1e-3, free)
            row[name] = {'theta': th.tolist(), 'err_in_1e-3': relerr(th, D[1e-3], 1e-3),
                         'err_out_1e-2': relerr(th, D[1e-2], 1e-2), 'err_out_1e-4': relerr(th, D[1e-4], 1e-4)}
        th2 = np.array(row['M2']['theta'])
        perdir = [fit([r for r in D[1e-3] if r[1] == di], 1e-3) for di in range(len(DIRS))]
        pd = np.array(perdir)
        row['perdir_theta'] = pd.tolist()
        row['iso_rel'] = [float(np.abs(pd[:, j] - th2[j]).max() / max(abs(th2[j]), 1e-300)) for j in range(3)]
        ctl = data(seed, 1e-3, 0.0)[0]
        thc = fit(ctl, 1e-3)
        row['ctl_phi0'] = {'theta': thc.tolist(), 'err': relerr(thc, ctl, 1e-3)}
        M2 = row['M2']
        row['bars'] = {'v': abs(th2[2] - 1 / 3) <= 1e-6, 'in': M2['err_in_1e-3'] <= 1e-4,
                       'out': M2['err_out_1e-2'] <= 1e-3 and M2['err_out_1e-4'] <= 1e-4,
                       'iso': max(row['iso_rel'][:2]) <= 1e-3, 'ctl_fails': row['ctl_phi0']['err'] > 1e-4}
        res['coins'].append(row)
        log(seed, 'M2 th', np.round(th2, 6).tolist(), 'in %.1e out2 %.1e out4 %.1e' % (M2['err_in_1e-3'], M2['err_out_1e-2'], M2['err_out_1e-4']),
            'M0 out2 %.1e' % row['M0']['err_out_1e-2'], 'M1 out2 %.1e' % row['M1']['err_out_1e-2'], 'iso', np.round(row['iso_rel'], 4).tolist(),
            'ctl %.1e' % row['ctl_phi0']['err'], row['bars'])
    res['M0_reproduces_R4_fail'] = any(c['M0']['err_out_1e-2'] >= 1e-3 for c in res['coins'])
    res['PASS'] = all(all(c['bars'].values()) for c in res['coins'])
    log('PASS', res['PASS'], 'M0 control', res['M0_reproduces_R4_fail'])
    (OUT / 'result.json').write_text(json.dumps({'provenance': provenance(), **res}, indent=1) + '\n')


if __name__ == '__main__':
    main()
