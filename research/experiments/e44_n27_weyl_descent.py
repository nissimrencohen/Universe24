"""N27 (PREREG_D6_step8): on the tensor-null family, descend the spinor (Weyl) cones' third-order coefficients.
Reuses e32 (N8) run() with rt patched to the Weyl residual vector. usage: e44_n27_weyl_descent.py <n8end|8> [maxit]
-> runs/E26_tnodes/n8_n27weyl_<start>.json"""
import json, sys
import numpy as np
import e17_universal_cone as E17
import e19_second_order as E19
from e22_weyl_iso import band_coeffs
import e32_n8_family as N8
from e33_n9_sumrule import DIRS
from qca.dispersion import clusters, H1

CUT = None


def weyl_sorted(C):
    ws = [k for k in clusters(C) if E19.is_spinor(k['B']) and k['dim'] == 2]
    return sorted(ws, key=lambda k: np.mod(k['omega'] - CUT, 2 * np.pi))


def weyl_rt(p):
    """12 residuals: 4 Weyl clusters x (z, 110, 111) x + band, c3/c."""
    C = E17.coin(p[:48]); ws = weyl_sorted(C)
    if len(ws) != 4 or len(clusters(C)) != 18:
        return None
    out = []
    for k in ws:
        for d in DIRS:
            s = np.linalg.eigvalsh(H1(k['B'], d))[1]
            out.append(band_coeffs(C, k['omega'], s, d, r=0.02, M=16)[3].real)
    return np.array(out) / N8.cval(p)


if __name__ == '__main__':
    st = sys.argv[1]; maxit = int(sys.argv[2]) if len(sys.argv) > 2 else 60
    start = 'n8_14.json' if st == 'n8end' else None
    p0 = np.array(json.loads(((N8.OUT / start) if start else (E19.OUT / f'lm_tensor_{st}.json')).read_text())['p'])
    w = np.sort(np.mod([k['omega'] for k in clusters(E17.coin(p0[:48])) if E19.is_spinor(k['B']) and k['dim'] == 2], 2 * np.pi))
    gaps_ = np.diff(np.concatenate([w, [w[0] + 2 * np.pi]])); j = int(np.argmax(gaps_)); CUT = float(w[j] + gaps_[j] / 2)
    N8.rt = weyl_rt
    print('N27 start', st, 'CUT %.3f' % CUT, 'weyl rt0', np.round(weyl_rt(p0), 4), flush=True)
    N8.run(14 if st == 'n8end' else int(st), maxit=maxit, start=start, tag=f'_n27weyl_{st}')
    print('N27 DONE', st, flush=True)
