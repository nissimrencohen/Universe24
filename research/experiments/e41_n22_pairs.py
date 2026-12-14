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
    add = lambda i, j, v: T.__setitem__((min(i, j), max(i, j)), T.get((min(i, j), max(i, j)), 0.0) + float(v))
    n = len(allcl)
    for M in range(n):
        add(M, M, -s * np.real(np.vdot(Pp[M], Pp[M])))                                            # gauge
        for N in range(n):
            add(M, N, np.real(np.vdot(Pp[M], Kd * Pp[N])))                                         # <psi'|D|psi'>
        if M == own:
            continue
        g = 1 / (lam[M] - l0)
        add(M, M, np.real(np.conj(2 * lp * g) * np.vdot(Pp[M], PDb[M])))                          # out: 2 l' psi'
        for N in range(n):
            DPNDb = Kd * (P[N] @ Db)
            add(M, N, np.real(np.conj(l0 * g) * np.vdot(P[M] @ DPNDb, PDb[M])))                    # out: l0 D^2 b, via N
            add(M, N, np.real(np.conj(2j * lam[N] * g) * np.vdot(P[M] @ (Kd * Pp[N]), PDb[M])))     # out: 2i D U0 psi', via N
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
    V = np.zeros((18, 18))
    for (a, b), v in T.items():
        la, lb = sorted((lab[a], lab[b])); V[la, lb] += v / c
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


def run(pt):
    p = np.array(json.loads(PTS[pt].read_text())['p']); C = E17.coin(p[:48]); ref_omega = [q['omega'] for q in clusters(C)]
    K = kernel_nogap(p); out = {'pt': pt}
    for j in range(4):
        V0 = vec(p, j, ref_omega)
        G = np.array([(vec(p + H * e, j, ref_omega) - vec(p - H * e, j, ref_omega)).ravel() / (2 * H) for e in np.eye(49)]).T  # 324 x 49
        GF = G @ K; gn = np.linalg.norm(GF, axis=1); tot = np.linalg.norm(GF.sum(0)) / 3; totfull = np.linalg.norm(G.sum(0)) / 3
        order = np.argsort(-gn); top = order[:3]
        share3 = float(gn[top].sum() / gn.sum()); canc3 = float(np.linalg.norm(GF[top].sum(0)) / gn[top].sum())
        out[f'cl{j+1}'] = {'y3': float(V0.sum() / 3), 'family_grad_total': float(tot), 'full_grad_total': float(totfull),
                           'sum_pair_family_norms': float(gn.sum() / 3), 'cancellation_factor': float(gn.sum() / 3 / tot),
                           'top': [{'pair': [int(i // 18), int(i % 18)], 'value': float(V0.ravel()[i] / 3), 'family_grad': float(gn[i] / 3)} for i in order[:8]],
                           'top3_share': share3, 'top3_self_cancel': canc3,
                           'own': int(np.argmin([abs(np.angle(np.exp(1j * (w - matched(C)[j]['omega'])))) for w in ref_omega]))}
        log('N22', pt, f'cl{j+1}', 'y3 %.4f' % out[f'cl{j+1}']['y3'], 'tot fam %.4f' % tot, 'sum pairs %.4f' % (gn.sum() / 3),
            'top3 share %.2f self-cancel %.2f' % (share3, canc3), [t['pair'] for t in out[f'cl{j+1}']['top'][:3]])
    out['prediction_met'] = bool(all(out[f'cl{j+1}']['top3_share'] >= 0.8 and out[f'cl{j+1}']['top3_self_cancel'] <= 0.2 for j in range(4)))
    (OUT / f'n22_{pt}.json').write_text(json.dumps(out, indent=1) + '\n')
    log('N22 DONE', pt, 'prediction', out['prediction_met'])


if __name__ == '__main__':
    if sys.argv[1] == 'check':
        check()
    else:
        run(sys.argv[2])
