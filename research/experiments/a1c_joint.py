"""A1 follow-up (amendment 'tensor fit'): place the spinor G* log-gas equilibrium (fixed S) and the point's own
tensor omegas on one circle with a free relative shift (and optional reflection of the spinor set); report the best
18-cluster min gap. Relaxation only: S, tensor omegas held fixed. -> runs/A1_loggas/joint.json"""
import json
import numpy as np
import e17_universal_cone as E17
import a1_loggas as A
from qca.dispersion import clusters
import e19_second_order as E19


def mingap(x):
    s = np.sort(np.mod(x, 2 * np.pi)); return np.diff(np.concatenate([s, [s[0] + 2 * np.pi]])).min()


def main():
    res = json.loads((A.OUT / 'result.json').read_text())['points']
    pts = dict(A.points()); out = []
    for r in res:
        C = E17.coin(pts[r['point']][:48])
        S, _, _ = A.sector(C, True)
        wt = np.array([k['omega'] for k in clusters(C) if not E19.is_spinor(k['B'])])
        ws, mg, gr = A.maximise(tuple(r['order']), S)
        best = (-1, 0, 1)
        for sgn in (1, -1):
            for sh in np.linspace(0, 2 * np.pi, 20001)[:-1]:
                g = mingap(np.concatenate([sgn * ws + sh, wt]))
                if g > best[0]:
                    best = (g, sh, sgn)
        out.append({'point': r['point'], 'spinor_Gstar': mg, 'tensor_mingap': mingap(wt), 'joint_best_mingap': best[0],
                    'shift': best[1], 'reflect': best[2] < 0})
        A.log(r['point'], 'spinor %.3f tensor %.3f joint %.4f' % (mg, mingap(wt), best[0]))
    (A.OUT / 'joint.json').write_text(json.dumps(out, indent=1) + '\n')


if __name__ == '__main__':
    main()
