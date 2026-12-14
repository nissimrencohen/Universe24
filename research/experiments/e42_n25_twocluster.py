"""N25 (PREREG_D6_step8): two-cluster reduction of the axial c3 of each cone + band.
y3_red = (1/3c) * sum of e41 pair terms with both labels in {own, partner}, partner = nearest T cluster (in omega) of the
opposite irrep (T1<->T2). Points: the 6 N21 bases + N10b.  -> runs/E26_tnodes/n25.json"""
import json, time
import numpy as np
import e17_universal_cone as E17
import e19_second_order as E19
from e33_n9_sumrule import matched, DIRS
from e32_n8_family import OUT, cval
from qca.dispersion import clusters
import e41_n22_pairs as P

PTS = {b: E19.OUT / f'lm_tensor_{b}.json' for b in ('8', '10', '12', '16', '18')}
PTS.update({'n8end': OUT / 'n8_14.json', 'n10b': OUT / 'n8_g0.15_c0.06_end_14.json'})


def point(p):
    C = E17.coin(p[:48]); allcl = clusters(C); c = cval(p); res = []
    Tl = [n for n, q in enumerate(allcl) if not E19.is_spinor(q['B']) and q['dim'] == 3 and list(q['irreps'])[0] in ('T1', 'T2')]
    for j, k in enumerate(matched(C)):
        own = [n for n, q in enumerate(allcl) if np.linalg.norm(q['B'].conj().T @ k['B']) > 1.7][0]
        ir = list(allcl[own]['irreps'])[0]
        cand = [(abs(np.angle(np.exp(1j * (allcl[n]['omega'] - k['omega'])))), n) for n in Tl if n != own and list(allcl[n]['irreps'])[0] != ir]
        dth, partner = min(cand)
        T, _ = P.pair_terms(C, k, DIRS[0], allcl)
        full = sum(T.values()) / 3 / c
        red = sum(v for (a, b, ty), v in T.items() if a in (own, partner) and b in (own, partner)) / 3 / c
        res.append({'cl': j + 1, 'own_irrep': ir, 'partner_dtheta': float(dth), 'y3': float(full), 'y3_red': float(red),
                    'lattice': float(-1 / 6 + c ** 2 / 6), 'red_minus_lattice': float(red - (-1 / 6 + c ** 2 / 6)),
                    'full_minus_red': float(full - red)})
    return c, res


if __name__ == '__main__':
    out = {}
    for b, f in PTS.items():
        c, res = point(np.array(json.loads(f.read_text())['p'])); out[b] = {'c': c, 'clusters': res}
        print(time.strftime('%H:%M:%S'), 'N25', b, 'c %.4f' % c, [(r['cl'], round(r['y3_red'], 4), round(r['red_minus_lattice'], 4), round(r['full_minus_red'], 4)) for r in res], flush=True)
    d34 = [abs(r['red_minus_lattice']) for v in out.values() for r in v['clusters'] if r['cl'] in (3, 4)]
    out['h25_max_abs_red_minus_lattice_cl34'] = float(max(d34)); out['prediction_met'] = bool(max(d34) <= 0.01)
    (OUT / 'n25.json').write_text(json.dumps(out, indent=1) + '\n')
    print('N25 DONE prediction', out['prediction_met'], 'max %.4f' % max(d34), flush=True)
