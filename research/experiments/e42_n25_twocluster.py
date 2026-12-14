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
from qca.dispersion import NPRIME, H1

INSAMPLE = ('8', 'n8end')                                  # amendment 3: N22 points (T8 = base 8); decision on the other 5


def compressed_c3(k, allcl, own, partner, d, r=0.02, M=32):
    """amendment 1: exact c3 (Cauchy) of U_red(t) = exp(-i t Q^+ D Q) Lam on span(own + partner), + band of own."""
    Q = np.hstack([allcl[own]['B'], allcl[partner]['B']])
    lam = np.concatenate([np.full(allcl[own]['dim'], np.exp(-1j * allcl[own]['omega'])), np.full(allcl[partner]['dim'], np.exp(-1j * allcl[partner]['omega']))])
    A = Q.conj().T @ ((NPRIME @ d)[:, None] * Q); ev, V = np.linalg.eigh(A)
    s = np.linalg.eigvalsh(H1(k['B'], d))[2]; w0 = k['omega']; vals = []
    for th in 2 * np.pi * np.arange(M) / M:
        t = r * np.exp(1j * th)
        U = (V * np.exp(-1j * t * ev)) @ V.conj().T @ np.diag(lam)
        w = 1j * np.log(np.linalg.eigvals(U)); w = w0 + np.angle(np.exp(1j * (w.real - w0))) + 1j * w.imag
        vals.append(w[np.argmin(np.abs(w - (w0 + s * t)))])
    return (np.fft.fft(vals) / M)[3].real / r ** 3

PTS = {b: E19.OUT / f'lm_tensor_{b}.json' for b in ('8', '10', '12', '16', '18')}
PTS.update({'n8end': OUT / 'n8_14.json', 'n10b': OUT / 'n8_g0.15_c0.06_end_14.json'})


def point(p):
    C = E17.coin(p[:48]); allcl = clusters(C); c = cval(p); res = []
    Tl = [n for n, q in enumerate(allcl) if not E19.is_spinor(q['B']) and q['dim'] == 3 and list(q['irreps'])[0] in ('T1', 'T2')]
    for j, k in enumerate(matched(C)):
        own = [n for n, q in enumerate(allcl) if np.linalg.norm(q['B'].conj().T @ k['B']) > 1.7][0]
        ir = list(allcl[own]['irreps'])[0]
        cand = [(abs(np.angle(np.exp(1j * (allcl[n]['omega'] - k['omega'])))), n) for n in Tl if n != own and list(allcl[n]['irreps'])[0] != ir]
        cand = sorted(cand); dth, partner = cand[0]; margin = float(cand[1][0] - dth) if len(cand) > 1 else None
        pir = list(allcl[partner]['irreps'])[0]
        pc = [(abs(np.angle(np.exp(1j * (allcl[n]['omega'] - allcl[partner]['omega'])))), n) for n in Tl if n != partner and list(allcl[n]['irreps'])[0] != pir]
        mutual = bool(min(pc)[1] == own)
        T, _ = P.pair_terms(C, k, DIRS[0], allcl)
        full = sum(T.values()) / 3 / c
        red = sum(v for (a, b, ty), v in T.items() if a in (own, partner) and b in (own, partner)) / 3 / c
        cc3 = compressed_c3(k, allcl, own, partner, DIRS[0]) / c
        res.append({'cl': j + 1, 'own': own, 'own_irrep': ir, 'partner': partner, 'partner_irrep': pir, 'partner_omega': float(allcl[partner]['omega']),
                    'partner_dtheta': float(dth), 'margin_to_second': margin, 'mutual': mutual,
                    'y3_compressed_cauchy': float(cc3), 'equiv_diff': float(abs(cc3 - red)), 'full_minus_lattice': float(full - (-1 / 6 + c ** 2 / 6)), 'y3': float(full), 'y3_red': float(red),
                    'lattice': float(-1 / 6 + c ** 2 / 6), 'red_minus_lattice': float(red - (-1 / 6 + c ** 2 / 6)),
                    'full_minus_red': float(full - red)})
    return c, res


if __name__ == '__main__':
    out = {}
    for b, f in PTS.items():
        c, res = point(np.array(json.loads(f.read_text())['p'])); out[b] = {'c': c, 'clusters': res}
        print(time.strftime('%H:%M:%S'), 'N25', b, 'c %.4f' % c, [(r['cl'], r['partner'], round(r['y3_red'], 4), round(r['red_minus_lattice'], 4), round(r['full_minus_lattice'], 4), '%.1e' % r['equiv_diff']) for r in res], flush=True)
    pts = {b: v for b, v in out.items()}
    oos = [b for b in pts if b not in INSAMPLE]
    # amendment 4: cl3 and cl4 count as one test per point (max of the two)
    per_pt = {b: max(abs(r['red_minus_lattice']) for r in pts[b]['clusters'] if r['cl'] in (3, 4)) for b in pts}
    out['h25_per_point_cl34'] = per_pt
    out['equiv_max'] = float(max(r['equiv_diff'] for v in pts.values() for r in v['clusters']))
    out['equiv_ok'] = bool(out['equiv_max'] <= 1e-6)
    out['prediction_met'] = bool(all(per_pt[b] <= 0.01 for b in oos))
    out['in_sample_pass'] = {b: bool(per_pt[b] <= 0.01) for b in INSAMPLE}
    d34 = [per_pt[b] for b in oos]
    (OUT / 'n25.json').write_text(json.dumps(out, indent=1) + '\n')
    print('N25 DONE prediction (out-of-sample)', out['prediction_met'], 'max %.4f' % max(d34), 'equiv max %.2e' % out['equiv_max'], flush=True)
