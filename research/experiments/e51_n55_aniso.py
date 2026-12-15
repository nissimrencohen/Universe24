"""N55 (PREREG_D6_step8): is the - drift axial only? dev_d = c3/s + 1/6 of the tracked cluster j (top band) along
z and along [110]/sqrt2, at fixed endpoints (exact e38 c123). -> runs/E26_tnodes/n55.json"""
import json
import numpy as np
import e17_universal_cone as E17
import e38_n15_c3exact as X
from e33_n9_sumrule import matched
from e32_n8_family import OUT, cval
from qca.dispersion import H1

PTS = [('N8end', 'n8_14.json', None), ('3-_B_c', 'n8_n36_3-_B_c_14.json', 3), ('3-_D', 'n8_n36_3-_D_14.json', 3),
       ('2-_B_c', 'n8_n36_2-_B_c_14.json', 2), ('2-_D', 'n8_n36_2-_D_14.json', 2), ('0+_D', 'n8_n36_0+_D_14.json', 0)]
DIRS = {'z': np.array([0, 0, 1.0]), 'xy': np.array([1, 1, 0]) / np.sqrt(2), 'xyz': np.ones(3) / np.sqrt(3)}
S4 = {'z': 1.0, 'xy': 0.5, 'xyz': 1 / 3}   # sum of khat^4; lattice baseline c3/c = -S4/6
out = {}
for lab, f, _ in PTS:
    p = np.array(json.loads((OUT / f).read_text())['p']); C = E17.coin(p[:48]); c = float(cval(p))
    tc = matched(C); row = {'c': c}
    for j in range(4):
        for dn, d in DIRS.items():
            e = np.linalg.eigvalsh(H1(tc[j]['B'], d))
            x = X.c123(C, tc[j], d, band=2)
            row[f'{j}_{dn}'] = {'s': float(e[2]), 'split': float(min(np.diff(e))), 'c3': float(np.real(x['c3'])),
                                'dev': float(np.real(x['c3'])) / float(e[2]) + 1 / 6}
    for j in range(4):                      # fit c3/s = a + b*S4 over the 3 directions (amendment 2)
        y = np.array([row[f'{j}_{dn}']['c3'] / row[f'{j}_{dn}']['s'] for dn in DIRS]); A = np.array([[1, S4[dn]] for dn in DIRS])
        (a, b), *_ = np.linalg.lstsq(A, y, rcond=None); row[f'{j}_fit'] = {'a': float(a), 'b': float(b), 'resid': float(np.abs(A @ [a, b] - y).max())}
    out[lab] = row
    print(lab, 'c %.4f' % c, {k: (round(v['dev'], 4) if 'dev' in v else {q: round(w, 5) for q, w in v.items()}) for k, v in row.items() if k != 'c'}, flush=True)
json.dump(out, open(OUT / 'n55.json', 'w'), indent=1)
print('N55 DONE')
