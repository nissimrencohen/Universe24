"""N27 (PREREG_D6_step8): on the tensor-null family, descend the spinor (Weyl) cones' third-order coefficients.
Reuses e32 (N8) run() with rt patched to the Weyl residual vector. usage: e44_n27_weyl_descent.py <n8end|8> [maxit]
-> runs/E26_tnodes/n8_n27weyl_<start>_<node>.json (+ n27_<start>.json summary)"""
import json, os, sys
import numpy as np
import e17_universal_cone as E17
import e19_second_order as E19
from e22_weyl_iso import band_coeffs
import e32_n8_family as N8
from e33_n9_sumrule import DIRS
from qca.dispersion import clusters, H1
from e29_n6_tensor3 import c3_res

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
    if 'N27_START' in os.environ:                            # N28: continue from a given file in OUT, with its own CMIN
        start = os.environ['N27_START']
    if 'N27_CMIN' in os.environ:
        N8.CMIN = float(os.environ['N27_CMIN'])
    TAGX = os.environ.get('N27_TAG', '')
    p0 = np.array(json.loads(((N8.OUT / start) if start else (E19.OUT / f'lm_tensor_{st}.json')).read_text())['p'])
    w = np.sort(np.mod([k['omega'] for k in clusters(E17.coin(p0[:48])) if E19.is_spinor(k['B']) and k['dim'] == 2], 2 * np.pi))
    gaps_ = np.diff(np.concatenate([w, [w[0] + 2 * np.pi]])); j = int(np.argmax(gaps_)); CUT = float(w[j] + gaps_[j] / 2)
    N8.rt = weyl_rt
    print('N27 start', st, 'CUT %.3f' % CUT, 'weyl rt0', np.round(weyl_rt(p0), 4), flush=True)
    node = 14 if st == 'n8end' else int(st)
    N8.run(node, maxit=maxit, start=start, tag=f'_n27weyl{TAGX}_{st}')
    d = json.loads((N8.OUT / f'n8_n27weyl{TAGX}_{st}_{node}.json').read_text())
    pe = np.array(d['p']) if 'p' in d else None
    hist = [h['max_c3_over_c'] for h in d['hist']]
    summ = {'start': st, 'status': d.get('status'), 'weyl_max_start': float(np.abs(weyl_rt(p0)).max()),
            'weyl_max_final': float(np.abs(weyl_rt(pe)).max()) if pe is not None else (hist[-1] if hist else None),
            'weyl_max_min_hist': float(min(hist)) if hist else None,
            'vector_max_start': float(np.abs(c3_res(p0)).max() / N8.cval(p0)),
            'vector_max_final': float(np.abs(c3_res(pe)).max() / N8.cval(pe)) if pe is not None else None,
            'c_final': float(N8.cval(pe)) if pe is not None else None, 'ranks': d.get('ranks'),
            'structural_obstruction_tensor_rule_not_used': d.get('structural_obstruction')}
    summ['bar_point'] = bool(summ['weyl_max_final'] is not None and summ['weyl_max_final'] <= 0.01)
    summ['CMIN'] = N8.CMIN; summ['start_file'] = start
    (N8.OUT / f'n27{TAGX}_{st}.json').write_text(json.dumps(summ, indent=1, default=str) + '\n')
    print('N27 DONE', st, summ, flush=True)
