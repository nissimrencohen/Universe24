"""N22 (PREREG_D6_step8): cluster-pair decomposition of the axial (z) c3 of each cone + band, and of its family gradient.
c3 = (1/3) sum over unordered cluster pairs {M,N} of gauge-free terms built from projectors P_M (own cluster = 'own').
usage: e41_n22_pairs.py check | run <pt>  -> runs/E26_tnodes/n22_<pt>.json"""
import json, sys, time
import numpy as np
import e17_universal_cone as E17
from e33_n9_sumrule import matched, DIRS
from e32_n8_family import OUT, kernel_nogap, cval
from qca.dispersion import H1, clusters, NPRIME, U_of_k
import e38_n15_c3exact as X
import e19_second_order as E19

PTS = {'T8': E19.OUT / 'lm_tensor_8.json', 'N8end': OUT / 'n8_14.json'}
H = 1e-5


def log(*a):
    print(time.strftime('%H:%M:%S'), *a, flush=True)


def pair_terms(C, k, d, allcl, band=2):
    """dict {(i,j) i<=j cluster indices in allcl}: contribution to 3*c3. Uses the exact e38 psi' (incl. in-cluster)."""
    Kd = NPRIME @ d; l0 = np.exp(-1j * k['omega'])
    e, W = np.linalg.eigh(H1(k['B'], d)); b = (k['B'] @ W)[:, band]; s = e[band]
    own = [n for n, q in enumerate(allcl) if np.linalg.norm(q['B'].conj().T @ k['B']) > 1.7][0]
    P = [q['B'] @ q['B'].conj().T for q in allcl]; lam = [np.exp(-1j * q['omega']) for q in allcl]
    psi1 = X.c123(C, k, d, band)['in1'] + sum(P[M] @ (Kd * b) * 1j * l0 / (lam[M] - l0) for M in range(len(allcl)) if M != own)
    lp = -1j * s * l0
    Db = Kd * b; PDb = [P[M] @ Db for M in range(len(allcl))]; Pp = [P[M] @ psi1 for M in range(len(allcl))]
    T = {}
    def add(i, j, v, ty):
        key = (min(i, j), max(i, j), ty); T[key] = T.get(key, 0.0) + float(v)
    n = len(allcl)
    for M in range(n):
        add(M, M, -s * np.real(np.vdot(Pp[M], Pp[M])), 0)                                         # gauge
        for N in range(n):
            add(M, N, np.real(np.vdot(Pp[M], Kd * Pp[N])), 1)                                      # <psi'|D|psi'>
        if M == own:
            continue
        g = 1 / (lam[M] - l0)
        add(M, M, np.real(np.conj(2 * lp * g) * np.vdot(Pp[M], PDb[M])), 2)                       # out: 2 l' psi'
        for N in range(n):
            DPNDb = Kd * (P[N] @ Db)
            add(M, N, np.real(np.conj(l0 * g) * np.vdot(P[M] @ DPNDb, PDb[M])), 3)                 # out: l0 D^2 b, via N
            add(M, N, np.real(np.conj(2j * lam[N] * g) * np.vdot(P[M] @ (Kd * Pp[N]), PDb[M])), 4)  # out: 2i D U0 psi', via N
    return T, own


def label(allcl, ref_omega):
    """map cluster index -> base label by nearest omega (gaps >= 0.15 make this unique)."""
    return [int(np.argmin([abs(np.angle(np.exp(1j * (q['omega'] - w)))) for w in ref_omega])) for q in allcl]


def vec(p, j, ref_omega):
    """3*c3/c pair-term vector (in base labels, 18x18 upper) for matched cluster j, z, + band."""
    C = E17.coin(p[:48]); tc = matched(C); allcl = clusters(C); c = cval(p)
    lab = label(allcl, ref_omega)
    if len(set(lab)) != len(allcl):
        return None
    k = [q for q in allcl if np.linalg.norm(q['B'].conj().T @ tc[j]['B']) > 1.7][0]
    T, own = pair_terms(C, k, DIRS[0], allcl)
    V = np.zeros((18, 18, 5))                                   # sub-term types: gauge, pp, out_2l', out_D2b, out_2iDU0psi'
    for (a, b, ty), v in T.items():
        la, lb = sorted((lab[a], lab[b])); V[la, lb, ty] += v / c
    return V


def check():
    worst = 0.0
    for lab_, f in PTS.items():
        p = np.array(json.loads(f.read_text())['p']); C = E17.coin(p[:48]); allcl = clusters(C)
        for k in matched(C):
            for d in DIRS:
                for band in (0, 2):
                    T, _ = pair_terms(C, k, d, allcl, band)
                    worst = max(worst, abs(sum(T.values()) / 3 - X.c123(C, k, d, band)['c3']))
    log('N22 check: max |sum of pair terms/3 - e38 c3| = %.2e' % worst)
    return worst


def ranked_units(GF, V0, nz):
    """amendment 2: merge pairs whose values AND family gradients are exactly opposite (structural ties) into one unit."""
    units = [[i] for i in nz]; merged = []
    gn = {i: np.linalg.norm(GF[i]) for i in nz}
    used = set()
    for a in nz:
        for b in nz:
            if a < b and a not in used and b not in used and abs(V0[a] + V0[b]) <= 1e-10 * max(abs(V0[a]), 1e-300) and abs(V0[a]) > 1e-12:
                exact = bool(np.linalg.norm(GF[a] + GF[b]) <= 1e-6 * max(gn[a], 1e-300))
                merged.append({'pair_idx': [int(a), int(b)], 'value': float(V0[a]), 'grads_exactly_opposite': exact})
                if exact:
                    used |= {a, b}
    units = [[i] for i in nz if i not in used] + [m['pair_idx'] for m in merged if m['grads_exactly_opposite']]
    ug = [GF[u].sum(0) for u in units]; un = np.array([np.linalg.norm(g) for g in ug])
    return units, ug, un, merged


def h22(ug, un):
    """top-3 share and self-cancellation; amendment 3: if rank 3/4 tie (rel < 1e-6), both choices must pass."""
    order = list(np.argsort(-un)); choices = [order[:3]]
    if len(order) > 3 and abs(un[order[2]] - un[order[3]]) <= 1e-6 * un[order[2]]:
        choices.append(order[:2] + [order[3]])
    res = []
    for top in choices:
        share = float(un[top].sum() / un.sum()); canc = float(np.linalg.norm(sum(ug[t] for t in top)) / un[top].sum())
        res.append({'top': [int(t) for t in top], 'share': share, 'self_cancel': canc, 'pass': share >= 0.8 and canc <= 0.2})
    return res


def run(pt):
    p = np.array(json.loads(PTS[pt].read_text())['p']); C = E17.coin(p[:48]); allcl = clusters(C); ref_omega = [q['omega'] for q in allcl]
    K = kernel_nogap(p)
    out = {'pt': pt, 'labels': [{'omega': float(q['omega']), 'irrep': str(list(q['irreps'])[0]), 'dim': int(q['dim'])} for q in allcl],
           'convention': 'pair attribution frozen as in e41 (D^2 b split through P_N; sub-terms summed within a pair)', 'fd_none': 0}
    TY = ['gauge', 'pp', 'out_2lp', 'out_D2b', 'out_2iDU0psi1']
    for j in range(4):
        V0 = vec(p, j, ref_omega); rows = []
        for e in np.eye(49):
            a, b = vec(p + H * e, j, ref_omega), vec(p - H * e, j, ref_omega)
            if a is None or b is None:
                out['fd_none'] += 1; rows = None; break
            rows.append(((a - b) / (2 * H)).reshape(324, 5))
        if rows is None:
            out[f'cl{j+1}'] = {'failed': 'vec None under FD'}; log('N22', pt, f'cl{j+1}', 'FD failed'); continue
        Gt = np.array(rows).transpose(1, 2, 0)                 # 324 x 5 x 49
        G = Gt.sum(1); GF = G @ K; V0p = V0.sum(2).ravel()
        nz = [i for i in range(324) if np.linalg.norm(G[i]) > 1e-9 or abs(V0p[i]) > 1e-12]
        units, ug, un, merged = ranked_units(GF, V0p, nz)
        tot = np.linalg.norm(GF.sum(0)) / 3
        hres = h22(ug, un); order = np.argsort(-un)
        top = []
        for r in order[:8]:
            u = units[r]
            top.append({'pairs': [[int(i // 18), int(i % 18)] for i in u], 'value': float(V0p[u].sum() / 3), 'family_grad': float(un[r] / 3),
                        'by_type_family_grad': {TY[t]: float(np.linalg.norm(sum(Gt[i, t] for i in u) @ K) / 3) for t in range(5)}})
        out[f'cl{j+1}'] = {'y3': float(V0p.sum() / 3), 'family_grad_total': float(tot), 'full_grad_total': float(np.linalg.norm(G.sum(0)) / 3),
                           'n_nonzero_pairs': len(nz), 'n_units': len(units), 'uniform_null_top3_share': 3 / len(units),
                           'sum_unit_family_norms': float(un.sum() / 3), 'cancellation_factor': float(un.sum() / 3 / tot),
                           'structural_opposite_pairs': [{**m, 'pairs': [[m['pair_idx'][0] // 18, m['pair_idx'][0] % 18], [m['pair_idx'][1] // 18, m['pair_idx'][1] % 18]]} for m in merged],
                           'h22': hres, 'top': top}
        log('N22', pt, f'cl{j+1}', 'y3 %.4f' % (V0p.sum() / 3), 'tot fam %.4f' % tot, 'sum units %.4f' % (un.sum() / 3), 'units', len(units),
            'h22', [(round(h['share'], 2), round(h['self_cancel'], 2)) for h in hres], [t['pairs'] for t in top[:3]])
    out['prediction_met'] = bool(all(f'cl{j+1}' in out and 'h22' in out[f'cl{j+1}'] and all(h['pass'] for h in out[f'cl{j+1}']['h22']) for j in range(4)))
    (OUT / f'n22_{pt}.json').write_text(json.dumps(out, indent=1, default=lambda o: o.item() if hasattr(o, 'item') else str(o)) + '\n')
    log('N22 DONE', pt, 'prediction', out['prediction_met'])


if __name__ == '__main__':
    if sys.argv[1] == 'check':
        check()
    else:
        run(sys.argv[2])
