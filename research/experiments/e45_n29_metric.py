"""N29 (PREREG_D6_step8): chart/metric robustness of the axial lock. Ratio of family-restricted to full dual norm of
the z c3/c gradient (4 cone clusters, + band) in (a) the Euclidean p metric (= N14/N21 ratio) and (b) the coin metric
G = J_C^T J_C + (dc/dp48)^2 e48 e48^T, J_C = d vec(C)/dp (real and imaginary parts).  -> runs/E26_tnodes/n29.json"""
import json, time
import numpy as np
import e17_universal_cone as E17
import e19_second_order as E19
from e32_n8_family import OUT, kernel_nogap, cval
from e40_n21_lockmap import yz
from e33_n9_sumrule import matched, cplus, DIRS
from qca.dispersion import H1


def ymeas(p):
    """amendment 1: c3 / measured cone slope (H1 eigenvalue of the + band along z); no dependence on p48."""
    C = E17.coin(p[:48]); tc = matched(C)
    return np.array([cplus(C, k, DIRS[0]) / np.linalg.eigvalsh(H1(k['B'], DIRS[0]))[2] for k in tc])

PTS = {'N8end': OUT / 'n8_14.json', 'T8': E19.OUT / 'lm_tensor_8.json', 'n10b': OUT / 'n8_g0.15_c0.06_end_14.json'}
H = 1e-5


def coin_metric(p, h=1e-6):
    cols = []
    for e in np.eye(48):
        d = (E17.coin(p[:48] + h * e) - E17.coin(p[:48] - h * e)) / (2 * h)
        cols.append(np.concatenate([d.real.ravel(), d.imag.ravel()]))
    J = np.array(cols).T                                         # (2*48*48) x 48
    G = np.zeros((49, 49)); G[:48, :48] = J.T @ J; G[48, 48] = (2 * p[48]) ** 2
    return G


def dual(g, G, rc=1e-10):
    w, V = np.linalg.eigh(G); keep = w > rc * w.max()
    return float(np.sqrt(np.sum((V[:, keep].T @ g) ** 2 / w[keep]))), int(keep.sum())


def chol_null(G, K, n=200, seed=29):
    L = np.linalg.cholesky(G); GK = K.T @ G @ K; rng = np.random.default_rng(seed); out = []
    for _ in range(n):
        g = L @ rng.normal(size=G.shape[0]); a, _ = dual(g, G); b, _ = dual(K.T @ g, GK); out.append(b / a)
    return float(np.median(out))


if __name__ == '__main__':
    res = {}
    for lab, f in PTS.items():
        p = np.array(json.loads(f.read_text())['p']); K = kernel_nogap(p)
        Jr = np.array([(yz(p + H * e) - yz(p - H * e)) / (2 * H) for e in np.eye(49)]).T        # registered y = c3/c(p48)
        Jm = np.array([(ymeas(p + H * e) - ymeas(p - H * e)) / (2 * H) for e in np.eye(49)]).T   # amended y = c3/slope
        G = coin_metric(p); GK = K.T @ G @ K
        GC = G[:48, :48]; KC = K[:48]; GKC = KC.T @ GC @ KC
        chk_y = float(np.abs(ymeas(p) - yz(p)).max()); chk_K = float(np.abs(K.T @ Jm.T - K.T @ Jr.T).max())
        rows = []
        for j in range(4):
            g, gm = Jr[j], Jm[j]
            full, _ = dual(g, G); fam, _ = dual(K.T @ g, GK)
            fullC, rC = dual(gm[:48], GC); famC, rKC = dual(KC.T @ gm[:48], GKC)
            rows.append({'cl': j + 1, 'ratio_euclid_registered': float(np.linalg.norm(K.T @ g) / np.linalg.norm(g)),
                         'ratio_coin_registered': fam / full,
                         'ratio_euclid_meas': float(np.linalg.norm(K.T @ gm) / np.linalg.norm(gm)),
                         'ratio_coin_meas': famC / fullC, 'p48_share_registered': float(abs(g[48]) / np.linalg.norm(g)),
                         'dy_dp48_meas': float(gm[48]), 'rank_GC': rC, 'rank_GKC': rKC})
        res[lab] = {'c': cval(p), 'clusters': rows, 'check_y_meas_vs_y': chk_y, 'check_Ktg': chk_K,
                    'null_coin_chol': chol_null(GC, KC), 'null_euclid': float(np.sqrt(K.shape[1] / 49)), 'cond_GC': float(np.linalg.cond(GC))}
        print(time.strftime('%H:%M:%S'), 'N29', lab, 'chk %.1e %.1e' % (chk_y, chk_K),
              [(r['cl'], round(r['ratio_euclid_registered'], 4), round(r['ratio_euclid_meas'], 4), round(r['ratio_coin_meas'], 4)) for r in rows],
              'null %.3f' % res[lab]['null_coin_chol'], flush=True)
    res['prediction_met_primary'] = bool(all(r['ratio_coin_meas'] <= 0.05 for l in PTS for r in res[l]['clusters']))
    res['prediction_met_registered'] = bool(all(r['ratio_coin_registered'] <= 0.05 for l in PTS for r in res[l]['clusters']))
    (OUT / 'n29.json').write_text(json.dumps(res, indent=1) + '\n')
    print('N29 DONE primary', res['prediction_met_primary'], 'registered', res['prediction_met_registered'], flush=True)
