"""N53 (PREREG_D6_step8): lemma c <= 1/3. For each endpoint in a frozen list: cval, and for every Weyl cluster
(both bands) on x, y, z: s (eigenvalue of H1), m = <b|D^2|b>, w- = <b|P_-|b>. -> runs/E26_tnodes/n53.json"""
import json, sys
import numpy as np
import e17_universal_cone as E17
import e19_second_order as E19
from e32_n8_family import OUT, cval
from qca.dispersion import clusters, H1, NPRIME

files = (OUT / 'n53_files.txt').read_text().split()
res, worst = {}, {'c_minus_third': -1, 's_minus_c': 0, 'm_minus_third': 0, 'wminus_identity': 0}
for f in files:
    p = np.array(json.loads((OUT / f).read_text())['p']); C = E17.coin(p[:48]); c = float(cval(p))
    ws = [k for k in clusters(C) if E19.is_spinor(k['B']) and k['dim'] == 2]
    rows = []
    for k in ws:
        for ax in range(3):
            d = np.eye(3)[ax]; Kd = NPRIME @ d
            e, W = np.linalg.eigh(H1(k['B'], d)); Bc = k['B'] @ W
            for band in range(2):
                b = Bc[:, band]; s = float(e[band])
                m = float(np.real(b.conj() @ (Kd ** 2 * b))); wm = float(np.real(b.conj() @ ((Kd < -0.5) * b)))
                rows.append((ax, band, s, m, wm))
                worst['m_minus_third'] = max(worst['m_minus_third'], abs(m - 1 / 3))
                if s > 0:
                    worst['s_minus_c'] = max(worst['s_minus_c'], abs(s - c))
                    worst['wminus_identity'] = max(worst['wminus_identity'], abs(wm - (1 / 3 - s) / 2))
                    worst['c_minus_third'] = max(worst['c_minus_third'], s - 1 / 3)
    worst['c_minus_third'] = max(worst['c_minus_third'], c - 1 / 3)
    res[f] = {'c': c, 'n_weyl': len(ws), 'max_s': max(r[2] for r in rows), 'min_wminus_pos': min(r[4] for r in rows if r[2] > 0)}
    print(f, len(ws), '%.6f' % c, '%.3e' % (c - 1 / 3), flush=True)
json.dump({'files': res, 'worst': worst}, open(OUT / 'n53.json', 'w'), indent=1)
print('N53 DONE', worst)
