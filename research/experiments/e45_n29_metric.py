"""N29 (PREREG_D6_step8): chart/metric robustness of the axial lock. Ratio of family-restricted to full dual norm of
the z c3/c gradient (4 cone clusters, + band) in (a) the Euclidean p metric (= N14/N21 ratio) and (b) the coin metric
G = J_C^T J_C + (dc/dp48)^2 e48 e48^T, J_C = d vec(C)/dp (real and imaginary parts).  -> runs/E26_tnodes/n29.json"""
import json, time
import numpy as np
import e17_universal_cone as E17
import e19_second_order as E19
from e32_n8_family import OUT, kernel_nogap, cval
from e40_n21_lockmap import yz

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


if __name__ == '__main__':
    res = {}
    for lab, f in PTS.items():
        p = np.array(json.loads(f.read_text())['p']); K = kernel_nogap(p)
        J = np.array([(yz(p + H * e) - yz(p - H * e)) / (2 * H) for e in np.eye(49)]).T   # 4 x 49
        G = coin_metric(p); GK = K.T @ G @ K
        rows = []
        for j in range(4):
            g = J[j]; eu = float(np.linalg.norm(K.T @ g) / np.linalg.norm(g))
            full, rG = dual(g, G); fam, rGK = dual(K.T @ g, GK)
            rows.append({'cl': j + 1, 'ratio_euclid': eu, 'ratio_coin': fam / full, 'rank_G': rG, 'rank_GK': rGK})
        # null: random covectors in the coin metric
        rng = np.random.default_rng(29); nul = []
        for _ in range(200):
            g = rng.normal(size=49); a, _ = dual(g, G); b, _ = dual(K.T @ g, GK); nul.append(b / a)
        res[lab] = {'c': cval(p), 'clusters': rows, 'null_coin_median': float(np.median(nul)), 'cond_G': float(np.linalg.cond(G))}
        print(time.strftime('%H:%M:%S'), 'N29', lab, [(r['cl'], round(r['ratio_euclid'], 4), round(r['ratio_coin'], 4)) for r in rows],
              'null %.3f' % res[lab]['null_coin_median'], 'rank', rows[0]['rank_G'], rows[0]['rank_GK'], flush=True)
    res['prediction_met'] = bool(all(r['ratio_coin'] <= 0.05 for l in PTS for r in res[l]['clusters']))
    (OUT / 'n29.json').write_text(json.dumps(res, indent=1) + '\n')
    print('N29 DONE prediction', res['prediction_met'], flush=True)
