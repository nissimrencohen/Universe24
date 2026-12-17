"""N36 / N37 (PREREG_D6_step8).
N36: can the tensor-null family move one cone's axial c3/c away from -1/6?  Reuses e32 (N8) run() with rt patched to the
     single residual dev_j - target, dev_j = c3/s + 1/6 from the exact N33 closed form (z axis, + band, matched cluster j).
     usage: e48_n36_37.py n36 <j 0..3> <+|->      -> runs/E26_tnodes/n8_n36_<j><sgn>_14.json + n36_<j><sgn>.json
N37: symmetry lemma for the axial geometric weight m_b = <b|D^2|b>: every 2-dim (Weyl) cluster has m = 1/3; T clusters have
     m_+ = m_- and m_+ + m_0 + m_- = 1.   usage: e48_n36_37.py n37  -> runs/E26_tnodes/n37.json"""
import json, os, sys, time
import numpy as np
import e17_universal_cone as E17
import e19_second_order as E19
import e32_n8_family as N8
from e33_n9_sumrule import matched
from qca.dispersion import clusters, H1, NPRIME
import e46_n33_axial as A

Z = A.AX[0]; TARGET = 0.2; REF = None; J = None; SGN = None
JD = lambda o: o.item() if hasattr(o, 'item') else str(o)


def log(*a):
    print(time.strftime('%H:%M:%S'), *a, flush=True)


TOL = 0.12; TRACK_FAIL = [0]; PATH = []; PATHX = []                             # amendment 3/4
OBJ = os.environ.get('N36_OBJ', 'dev'); assert OBJ in ('dev', 'b', 'ball', 'ballc', 'bc', 'abc', 'devc'), OBJ
JSET = [int(x) for x in os.environ.get('N36_JSET', '0,1,2,3').split(',')]        # N65: clusters in 'ball*'; default all
C0 = None; WC = 40.0                                                     # N59: 'ballc' pins c to its start value          # N57: 'b' = cubic anisotropy + 1/6
XY = np.array([1.0, 1.0, 0.0]) / np.sqrt(2)


def ab(C, k, r=None):
    """c3/s = a + b*S4 from z (S4 = 1) and [110] (S4 = 1/2): exact for T clusters (N55). Returns (a, b)."""
    yz = float(np.real((r if r is not None else A.decomp(C, k, Z))['y']))
    e = np.linalg.eigvalsh(H1(k['B'], XY)); yxy = float(np.real(A.X.c123(C, k, XY, band=2)['c3'])) / float(e[2])
    b = 2 * (yz - yxy); return yz - b, b


def objval(C, k, r=None):
    r = r if r is not None else A.decomp(C, k, Z)
    if OBJ in ('ball', 'ballc'):                                       # N58: max_j |b_j| over the 4 T clusters
        return float(max(abs(ab(C, t)[1]) for j, t in enumerate(matched(C)) if j in JSET))
    if OBJ == 'abc':                                                   # N67: single-cluster isotropic null, max(|a_J|,|b_J|)
        return float(max(abs(x) for x in ab(C, k, r)))
    return r['dev'] if OBJ in ('dev', 'devc') else ab(C, k, r)[1] + 1 / 6   # 'b' and 'bc' (N62); 'devc' (N67)


def dev_j(p, track=True):
    C = E17.coin(p[:48]); tc = matched(C)
    if tc is None:
        return None
    k = tc[J]
    if track and abs(np.angle(np.exp(1j * (k['omega'] - REF)))) > TOL:
        TRACK_FAIL[0] += 1; return None
    return objval(C, k)


def rt36(p):
    if OBJ in ('ball', 'ballc'):                                       # N58: residual vector (b_0..b_3), target 0
        if dev_j(p) is None:
            return None
        C = E17.coin(p[:48]); r = [ab(C, t)[1] for j, t in enumerate(matched(C)) if j in JSET]
        return np.array(r + ([WC * (N8.cval(p) - C0)] if OBJ == 'ballc' else []))
    d = dev_j(p)
    if OBJ == 'abc':                                                   # N67: (a_J, b_J, pin) -> 0
        if d is None:
            return None
        C = E17.coin(p[:48]); a_, b_ = ab(C, matched(C)[J])
        return np.array([a_, b_, WC * (N8.cval(p) - C0)])
    if OBJ == 'devc':                                                  # N67 amended: axial null dev -> +1/6 with c pinned
        return None if d is None else np.array([d - float(os.environ.get('N36_DTARGET', 1 / 6)), WC * (N8.cval(p) - C0)])   # N77: target env, default +1/6
    if OBJ == 'bc':                                                    # N62: b_J -> 0 with c pinned
        return None if d is None else np.array([d - 1 / 6, WC * (N8.cval(p) - C0)])
    return None if d is None else np.array([d - SGN * TARGET])


_tcl0 = N8.tcl


def tcl_hook(p):
    """run() calls tcl on the current (accepted) p for every history row: record signed dev and re-anchor REF."""
    global REF
    C = E17.coin(p[:48]); tc = matched(C)
    if tc is not None:
        r = A.decomp(C, tc[J], Z); REF = tc[J]['omega']; PATH.append(objval(C, tc[J], r))
        aa, bb = ab(C, tc[J], r) if OBJ != 'dev' else (None, None)
        s110 = float(np.linalg.eigvalsh(H1(tc[J]['B'], XY))[2]) - r['c'] if OBJ != 'dev' else None   # N57 amendment 3
        PATHX.append({'ab_all': [list(ab(C, t)) for t in tc] if OBJ in ('ball', 'ballc', 'bc', 'abc', 'devc') else None, 'a': aa, 'b': bb, 's110_minus_c': s110, 'dev': r['dev'], 'c': r['c'], 'T0': r['T0_c2over6'], 'T1': r['T1_P0weight'], 'T2': r['T2_K'],
                      'min_gap': float(N8.gaps(p).min()) if N8.gaps(p) is not None else None})   # N40 amendments 5-6
        CS = os.environ.get('N36_CSTOP')                               # N66 amendment 1: stage-1 stop once |c-C0| <= CSTOP
        if CS is not None and abs(r['c'] - C0) <= float(CS):
            (N8.OUT / ('stop' + os.environ.get('N36_SUFFIX', '') + '.json')).write_text(json.dumps({'p': [float(x) for x in p], 'c': float(r['c']), 'n_rows': len(PATHX), 'ab_all': PATHX[-1]['ab_all']}) + '\n')
            log('N36 CSTOP', r['c']); raise SystemExit(0)
    return _tcl0(p)


_grt0 = N8.gap_rank_trunc


def grt(Jm):                                                           # amendment 1: 1-row Jacobian
    U, s, Vt = np.linalg.svd(Jm, full_matrices=False)
    if len(s) <= 1 or OBJ in ('ball', 'ballc', 'bc', 'abc', 'devc'):                                    # N58 amendment 1: no rank cut for 'ball'
        return Jm, len(s), U[:, len(s):], s
    return _grt0(Jm)


def n36(j, sgn):
    global REF, J, SGN
    J, SGN = int(j), (1 if sgn == '+' else -1)
    START = os.environ.get('N36_START', 'n8_14.json')                  # N40: continue from an N36 endpoint; default unchanged
    SUF = os.environ.get('N36_SUFFIX', '')
    p0 = np.array(json.loads((N8.OUT / START).read_text())['p'])
    global C0; C0 = float(os.environ.get('N36_C0', N8.cval(p0)))      # N66: optional pin target; default start c
    REF = matched(E17.coin(p0[:48]))[J]['omega']
    d0 = dev_j(p0)
    K = N8.kernel_nogap(p0); t = 1e-4
    g0 = np.array([(dev_j(p0 + t * K[:, i]) - dev_j(p0 - t * K[:, i])) / (2 * t) for i in range(K.shape[1])])
    log('N36 start', J, sgn, 'dev0 %.5f target %+.2f c %.4f |K^T grad| %.4f' % (d0, SGN * TARGET, N8.cval(p0), np.linalg.norm(g0)))
    N8.rt = rt36; N8.tcl = tcl_hook; N8.gap_rank_trunc = grt
    FL = os.environ.get('N36_FLOOR', 'A')
    assert FL in ('A', 'B', 'C', 'D', 'E', 'F'), FL                                     # N44 amendment 4                               # N38: floor B = (gap 0.15, CMIN 0.06); default unchanged
    if FL == 'B':
        E17.GAP, N8.CMIN = 0.15, 0.06
    elif FL == 'C':                                                     # N44: intermediate gap floor
        E17.GAP, N8.CMIN = 0.20, 0.06
    elif FL == 'D':                                                     # N47: low gap floor
        E17.GAP, N8.CMIN = 0.10, 0.06
    elif FL == 'E':                                                     # N56: low gap floor, CMIN as floor A
        E17.GAP, N8.CMIN = 0.10, 0.10
    elif FL == 'F':                                                     # N59: floor B's gap with floor A's CMIN
        E17.GAP, N8.CMIN = 0.15, 0.10
    tag = f'_n36_{J}{sgn}' + ('' if FL == 'A' else '_' + FL) + SUF
    N8.run(14, maxit=int(os.environ.get('N36_MAXIT', '40')), start=START, tag=tag)
    d = json.loads((N8.OUT / f'n8{tag}_14.json').read_text())
    pe = np.array(d['p']) if 'p' in d else None
    de = dev_j(pe, track=False) if pe is not None else None
    hist = d['hist']; res = [h['norm_rt'] for h in hist]
    last = hist[-1]['rejects'] if hist else {}
    st = d.get('status')
    floor_keys = ('acc:gap', 'acc:c<CMIN', 'acc:cone', 'acc:clusters', 'retraction')
    maxdev = float(max(abs(x) for x in [d0] + PATH + ([de] if de is not None else [])))
    if maxdev >= 0.10:
        cls = 'refuted'
    elif st == 'maxit':
        cls = 'budget-limited'
    elif st == 'trust region collapsed' and set(last) <= {'no decrease'}:
        cls = 'confined'
    elif st == 'trust region collapsed' and any(k in last for k in floor_keys):
        cls = 'floor-limited'
    else:
        cls = 'other:' + str(st)
    summ = {'j': J, 'sgn': sgn, 'dev_start': d0, 'dev_final': de, 'dev_change': (de - d0) if de is not None else None,
            'start_family_grad_norm': float(np.linalg.norm(g0)), 'status': st, 'n_it': len(hist),
            'path': hist[-1]['path'] if hist else 0.0, 'c_final': float(N8.cval(pe)) if pe is not None else None,
            'res_min': float(min(res)) if res else None, 'last_rejects': last, 'dev_path': PATH, 'max_abs_dev_path': maxdev,
            'tracking_failures': TRACK_FAIL[0], 'path_terms': PATHX, 'structural_obstruction': 'N/A (rank-1 residual)', 'class': cls,
            'H36_refuted': cls == 'refuted', 'H36_confined_claim': cls == 'confined'}
    summ['floor'] = FL; summ['GAP'] = E17.GAP; summ['CMIN'] = N8.CMIN
    summ['start_file'] = START
    (N8.OUT / (f'n36_{J}{sgn}' + ('' if FL == 'A' else '_' + FL) + SUF + '.json')).write_text(json.dumps(summ, indent=1, default=JD) + '\n'); log('N36 DONE', summ)


def n37():
    S = sum(np.diag(NPRIME @ e) ** 2 for e in np.eye(3)); out = {'sum_D2_minus_I': float(np.abs(S - np.eye(48)).max()), 'weyl': [], 'T': [], 'other2': []}
    rng = np.random.default_rng(7)
    for _ in range(5):
        C = E17.coin(rng.normal(size=48))
        for k in clusters(C):
            for d in A.AX:
                D2 = (NPRIME @ d) ** 2
                e, W = np.linalg.eigh(H1(k['B'], d)); Bc = k['B'] @ W
                m = np.real(np.einsum('ij,i,ij->j', Bc.conj(), D2, Bc))
                if E19.is_spinor(k['B']) and k['dim'] == 2:
                    out['weyl'].append(float(np.abs(m - 1 / 3).max()))
                elif not E19.is_spinor(k['B']) and k['dim'] == 3:
                    out['T'].append({'mpm_diff': float(abs(m[0] - m[2])), 'trace_dev': float(abs(m.sum() - 1)), 'm_plus': float(m[2])})
                else:
                    out['other2'].append({'dim': k['dim'], 'spinor': bool(E19.is_spinor(k['B'])), 'trace_over_dim': float(m.sum() / k['dim'])})
    out['weyl_max'] = max(out['weyl']); out['T_mpm_max'] = max(t['mpm_diff'] for t in out['T'])
    out['T_trace_max'] = max(t['trace_dev'] for t in out['T']); out['T_mplus_range'] = [min(t['m_plus'] for t in out['T']), max(t['m_plus'] for t in out['T'])]
    out['other_trace_over_dim_maxdev'] = max(abs(t['trace_over_dim'] - 1 / 3) for t in out['other2']) if out['other2'] else None
    out['P37'] = out['weyl_max'] <= 1e-12 and out['T_mpm_max'] <= 1e-12 and out['T_trace_max'] <= 1e-12 and out['sum_D2_minus_I'] == 0
    out['T_control_spread'] = out['T_mplus_range'][1] - out['T_mplus_range'][0]
    (N8.OUT / 'n37.json').write_text(json.dumps(out, indent=1, default=JD) + '\n')
    log('N37 DONE', {q: v for q, v in out.items() if q not in ('weyl', 'T', 'other2')})


if __name__ == '__main__':
    if sys.argv[1] == 'n36':
        n36(sys.argv[2], sys.argv[3])
    else:
        n37()
