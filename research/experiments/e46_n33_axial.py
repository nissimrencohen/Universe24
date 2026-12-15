"""N33 (PREREG_D6_step8): exact axial decomposition of the cone third order.
Along an axis D^3 = D, so e^{-ikD} = I - i sin k D + (cos k - 1) D^2. The Schur (Feshbach) reduction of U(k) = E(k) U0 to a
cone cluster P (U0 P = l0 P, l0 = e^{-i w}) gives, for an h = PDP eigenband b (eigenvalue s = c),
  c3 = -s/6 + s^3/6 + Re(-A/2 + i C) + c*R_in
  A    = <b|D G D^2|b> + <b|D^2 G D|b>,  G = U0 R0,  R0 = (l0 - U0)^-1 on Q = 1 - P
  C    = i <b|D G (Q D U0 - l0 s) R0 D|b>
  R_in = -(1/c) Re sum_{b'!=b} Y_bb' Y_b'b / (s - s'),  Y = -P D^2 P / 2 - P D G D P   (in-cluster O(k^2) mixing)
so c3/c = -1/6 + c^2/6 + R_out + R_in with R_out = Re(-A/2 + iC)/c. Also c2 = Re(i (Y_bb + s^2/2)).
usage: python e46_n33_axial.py dev | run   -> runs/E26_tnodes/n33.json"""
import json, sys, time
import numpy as np
import e17_universal_cone as E17
import e19_second_order as E19
from e33_n9_sumrule import matched
from e32_n8_family import OUT
from qca.dispersion import U_of_k, NPRIME, H1, clusters
import e38_n15_c3exact as X

AX = [np.array(v, float) for v in ((0, 0, 1), (1, 0, 0), (0, 1, 0))]
JD = lambda o: o.item() if hasattr(o, 'item') else str(o)


def log(*a):
    print(time.strftime('%H:%M:%S'), *a, flush=True)


def decomp(C, k, d, band=2):
    U0 = U_of_k(np.zeros(3), C); Kd = NPRIME @ d
    assert np.allclose(Kd ** 3, Kd)
    l0 = np.exp(-1j * k['omega'])
    e, W = np.linalg.eigh(H1(k['B'], d)); Bc = k['B'] @ W; b = Bc[:, band]; s = e[band]
    lam, V = np.linalg.eig(U0); inc = np.abs(np.angle(lam / l0)) < 1e-6
    Vo, _ = np.linalg.qr(V[:, ~inc]); lo, Wo = np.linalg.eig(Vo.conj().T @ U0 @ Vo); Vo, _ = np.linalg.qr(Vo @ Wo)
    lo = np.array([Vo[:, j].conj() @ U0 @ Vo[:, j] for j in range(Vo.shape[1])])
    R0 = lambda v: Vo @ ((Vo.conj().T @ v) / (l0 - lo))
    G = lambda v: Vo @ ((Vo.conj().T @ v) * lo / (l0 - lo))
    Q = lambda v: v - Bc @ (Bc.conj().T @ v)
    Db, D2b = Kd * b, Kd ** 2 * b
    A = Db.conj() @ G(D2b) + D2b.conj() @ G(Db)
    v = R0(Db); w = Q(Kd * (U0 @ v)) - l0 * s * v
    Cc = 1j * (Db.conj() @ G(w))
    DB = Kd[:, None] * Bc
    Y = -0.5 * (Bc.conj().T @ (Kd[:, None] ** 2 * Bc)) - DB.conj().T @ np.stack([G(DB[:, j]) for j in range(Bc.shape[1])], 1)
    rin = sum(Y[band, j] * Y[j, band] / (s - e[j]) for j in range(len(e)) if j != band)
    out = {'c': float(s), 'R_out': float(np.real(-A / 2 + 1j * Cc) / s), 'R_in': float(-np.real(rin) / s),
           'c2_pred': float(np.real(1j * (Y[band, band] + s ** 2 / 2))), 'c2_imag': float(np.imag(1j * (Y[band, band] + s ** 2 / 2))),
           'offdiag_Y': float(max(abs(Y[band, j]) for j in range(len(e)) if j != band)),
           'gap': float(np.min(np.abs(np.angle(lo / l0)))), 'normQDb': float(np.linalg.norm(Q(Db)))}
    # closed form (derived from the above with G = -1/2 + iK, K = cot((w0 - w_m)/2)/2 on Q, D^3 = D, h b = s b):
    #   R_out = (1 - m_b)/4 + <Ku|(D - s)|Ku>/s,  u = Q D b,  m_b = <b|D^2|b>;   c2 = <u|K|u>
    kap = 0.5 / np.tan((np.angle(lo) - np.angle(l0)) / 2)           # angle(lo) - angle(l0) = w0 - w_m (w = -angle)
    u = Vo.conj().T @ Db; Ku = Vo @ (kap * u); mb = float(np.real(b.conj() @ D2b))
    out['T1_P0weight'] = (1 - mb) / 4; out['T2_K'] = float(np.real(Ku.conj() @ (Kd * Ku) - s * (Ku.conj() @ Ku)) / s)
    out['T0_c2over6'] = s ** 2 / 6; out['closed_vs_Rout'] = abs(out['T1_P0weight'] + out['T2_K'] - out['R_out'])
    out['c2_closed'] = float(np.real(u.conj() @ (kap * u)))
    out['c3_pred'] = -s / 6 + s ** 3 / 6 + out['R_out'] * s + out['R_in'] * s
    # crude analytic bound on |R_out| (triangle inequality; ||G|| = max|lo/(l0-lo)|, ||R0|| = max 1/|l0-lo|)
    g, r = np.max(np.abs(lo / (l0 - lo))), np.max(1 / np.abs(l0 - lo))
    out['bound_out'] = float((g * out['normQDb'] * np.linalg.norm(Q(D2b)) + g * r * out['normQDb'] ** 2 * (1 + abs(s))) / abs(s))
    x = X.c123(C, k, d, band); out['c3_e38'] = x['c3']; out['c2_e38'] = x['c2']
    out['y'] = out['c3_e38'] / s; out['dev'] = out['y'] + 1 / 6
    return out


def tclusters_generic(C):
    return [k for k in clusters(C) if not E19.is_spinor(k['B']) and k['dim'] == 3 and list(k['irreps'])[0] in ('T1', 'T2')]


def family_points():
    pts = {f'T{i}': E19.OUT / f'lm_tensor_{i}.json' for i in range(20)}
    pts.update({'N8end': OUT / 'n8_14.json', 'N11end': OUT / 'n11_2_n8end_A.json', 'N10b': OUT / 'n8_g0.15_c0.06_end_14.json'})
    out = {}
    for lab, f in pts.items():
        if not f.exists():
            continue
        p = np.array(json.loads(f.read_text())['p'])
        r2, mask = E19.so_residuals(p, E19.roles_full(p), with_mask=True)
        t2 = float(np.abs(r2[~mask]).max()); C = E17.coin(p[:48]); tc = matched(C)
        out[lab] = (p, C, tc, t2)
    return out


def dev():
    """derivation check on a coin NOT in the registered test set (seed 99)"""
    rng = np.random.default_rng(99); C = E17.coin(rng.normal(size=48))
    for k in tclusters_generic(C):
        for d in AX:
            e = np.linalg.eigvalsh(H1(k['B'], d))
            if np.min(np.diff(e)) > 0.03:
                r = decomp(C, k, d)
                log('dev', 'closed %.1e c2c %.1e T1 %.3f T2 %.3f' % (r['closed_vs_Rout'], r['c2_closed'] - r['c2_e38'], r['T1_P0weight'], r['T2_K']))
                log('dev', 'c3 %.3e diff %.2e | c2 %.3e diff %.2e imag %.1e | R_in %.3f R_out %.3f' % (
                    r['c3_e38'], r['c3_pred'] - r['c3_e38'], r['c2_e38'], r['c2_pred'] - r['c2_e38'], r['c2_imag'], r['R_in'], r['R_out']))


def run():
    res = {'family': {}, 'generic': []}
    for lab, (p, C, tc, t2) in family_points().items():
        if tc is None or t2 > 1e-6:
            res['family'][lab] = {'skipped': True, 't2': t2, 'matched': tc is not None}; log('N33 skip', lab, t2); continue
        rows = [[decomp(C, k, d) for d in AX] for k in tc]
        res['family'][lab] = {'t2': t2, 'rows': [[{q: v for q, v in r.items()} for r in rr] for rr in rows]}
        log('N33 fam', lab, 't2 %.1e' % t2, [[(round(r['dev'], 4), round(r['R_out'], 4), '%.0e' % r['R_in']) for r in rr] for rr in rows])
    rng = np.random.default_rng(7)
    for _ in range(5):
        C = E17.coin(rng.normal(size=48))
        for k in tclusters_generic(C):
            for d in AX:
                e = np.linalg.eigvalsh(H1(k['B'], d))
                if np.min(np.diff(e)) > 0.03:
                    res['generic'].append(decomp(C, k, d))
        log('N33 generic coin done', len(res['generic']))
    fam_all = [r for v in res['family'].values() if 'rows' in v for rr in v['rows'] for r in rr]
    fam = [rr[0] for v in res['family'].values() if 'rows' in v for rr in v['rows']]      # amendment 4: one row per cluster (z)
    gen_all = res['generic']; assert len(gen_all) % 3 == 0; gen = gen_all[::3]                                          # generic appended as x,y,z triplets per cluster
    S = {}
    S['axis_spread_max'] = float(max(max(abs(rr[0]['dev'] - rr[j]['dev']) for j in (1, 2)) for v in res['family'].values() if 'rows' in v for rr in v['rows']))
    S['n_family_points'] = sum('rows' in v for v in res['family'].values()); S['n_family_clusters'] = len(fam); S['n_generic_clusters'] = len(gen)
    S['P1_identity_max'] = float(max(abs(r['c3_pred'] - r['c3_e38']) for r in fam_all + gen_all))
    S['P1_c2_max'] = float(max(abs(r['c2_pred'] - r['c2_e38']) for r in fam_all + gen_all))
    S['P2_Rin_family_max'] = float(max(abs(r['R_in']) for r in fam_all)); S['Rin_generic_max'] = float(max(abs(r['R_in']) for r in gen_all))
    S['Rout_family_max'] = float(max(abs(r['R_out']) for r in fam))
    S['dev_family_max'] = float(max(abs(r['dev']) for r in fam)); S['dev_family_median'] = float(np.median([abs(r['dev']) for r in fam]))
    S['family_gap_min'] = float(min(r['gap'] for r in fam))
    gf = [r for r in gen if r['gap'] >= 0.05]                                              # amendment 3
    S['n_generic_gapfiltered'] = len(gf)
    S['generic_dev_median_gap005'] = float(np.median([abs(r['dev']) for r in gf])) if gf else None
    S['generic_dev_median_nofilter'] = float(np.median([abs(r['dev']) for r in gen]))
    S['generic_Rout_median'] = float(np.median([abs(r['R_out']) for r in gen]))
    S['terms_family_median'] = {t: float(np.median([r[t] for r in fam])) for t in ('T0_c2over6', 'T1_P0weight', 'T2_K')}
    S['terms_generic_median'] = {t: float(np.median([r[t] for r in gf or gen])) for t in ('T0_c2over6', 'T1_P0weight', 'T2_K')}
    S['bound_tightness_family_median'] = float(np.median([abs(r['R_out']) / r['bound_out'] for r in fam]))
    S['bound_family_max'] = float(max(r['bound_out'] for r in fam))
    S['P1'] = S['P1_identity_max'] <= 1e-9 and S['P1_c2_max'] <= 1e-9
    S['P2'] = S['P2_Rin_family_max'] <= 1e-8
    S['P3'] = S['dev_family_max'] <= 0.02                                                  # amendment 1
    S['P4'] = bool(gf) and S['generic_dev_median_gap005'] >= 5 * S['dev_family_median']    # amendment 2 (decisive: gap-filtered)
    S['P4_nofilter'] = S['generic_dev_median_nofilter'] >= 5 * S['dev_family_median']
    res['summary'] = S
    (OUT / 'n33.json').write_text(json.dumps(res, indent=1, default=JD) + '\n'); log('N33 DONE', S)


# ---------------- N34: which closed-form term carries the partial axial lock ----------------
N34_PTS = {'N8end': OUT / 'n8_14.json', 'T8': E19.OUT / 'lm_tensor_8.json', 'N10b': OUT / 'n8_g0.15_c0.06_end_14.json'}
TERMS = ('T0_c2over6', 'T1_P0weight', 'T2_K', 'dev')


def terms(p, ref):
    C = E17.coin(p[:48]); tc = matched(C)
    if tc is None:
        return None
    out = []
    for k, w0 in zip(tc, ref):
        if abs(np.angle(np.exp(1j * (k['omega'] - w0)))) > 1e-3:
            return None
        r = decomp(C, k, AX[0]); out.append([r[t] for t in TERMS])
    return np.array(out)                                               # 4 clusters x 4 terms


def n34():
    from e32_n8_family import kernel_nogap
    H = 1e-5; res = {}
    for lab, f in N34_PTS.items():
        p = np.array(json.loads(f.read_text())['p']); C = E17.coin(p[:48]); ref = [k['omega'] for k in matched(C)]
        base = terms(p, ref); K = kernel_nogap(p); J = []
        for e in np.eye(49):
            a, b = terms(p + H * e, ref), terms(p - H * e, ref)
            if a is None or b is None:
                res[lab] = {'failed': 'FD None'}; break
            J.append((a - b) / (2 * H))
        if 'failed' in res.get(lab, {}):
            continue
        J = np.array(J)                                                # 49 x 4 x 4
        full = np.linalg.norm(J, axis=0); fam = np.linalg.norm(np.einsum('pct,pk->kct', J, K), axis=0)
        ratio = fam / full
        res[lab] = {'base': base.tolist(), 'full': full.tolist(), 'family': fam.tolist(), 'ratio': ratio.tolist(),
                    'terms': TERMS, 'sum_check': float(np.abs(base[:, :3].sum(1) - base[:, 3]).max()), 'dimK': int(K.shape[1])}
        # H34: for >= 3 of 4 clusters, ratio(T1) > 2 ratio(dev) and ratio(T2) > 2 ratio(dev)
        res[lab]['h34_clusters'] = int(np.sum((ratio[:, 1] > 2 * ratio[:, 3]) & (ratio[:, 2] > 2 * ratio[:, 3])))
        log('N34', lab, 'base', np.round(base, 4).tolist(), 'ratio', np.round(ratio, 4).tolist(), 'sum_check %.1e' % res[lab]['sum_check'])
    ok = [l for l in N34_PTS if 'failed' not in res[l]]
    res['H34_met'] = bool(len(ok) == len(N34_PTS) and all(res[l]['h34_clusters'] >= 3 for l in ok))
    (OUT / 'n34.json').write_text(json.dumps(res, indent=1, default=JD) + '\n'); log('N34 DONE H34', res['H34_met'])


if __name__ == '__main__':
    {'dev': dev, 'run': run, 'n34': n34}[sys.argv[1]]()
