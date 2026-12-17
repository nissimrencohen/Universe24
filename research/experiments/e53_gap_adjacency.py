"""N82 (frozen scoring script): at an endpoint (final p), is the tracked T cluster J adjacent to an active Γ gap?
Gaps: cyclic spacings of the 18 cluster quasi-energies mod 2π (as e32 gaps()). Active: spacing < floor + 2e-4.
J is matched()[J] at the endpoint, located among the 18 sorted clusters by its ω. Base rate: share of the 18 clusters
bounding an active gap. usage: e53_gap_adjacency.py <n8 json in OUT> <J> <floor> ..."""
import json, sys
import numpy as np
import e32_n8_family as N8
import e48_n36_37 as M


def adjacency(f, J, floor):
    p = np.array(json.load(open(N8.OUT / f))['p']); C = M.E17.coin(p[:48]); cl = N8.clusters(C); tc = M.matched(C)
    w = np.sort(np.mod([k['omega'] for k in cl], 2 * np.pi)); n = len(w)
    g = np.diff(np.concatenate([w, [w[0] + 2 * np.pi]]))                    # g[i] = gap between cluster i and i+1 (cyclic)
    act = [i for i in range(n) if g[i] < floor + 2e-4]
    wJ = np.mod(tc[J]['omega'], 2 * np.pi); d = np.abs(np.angle(np.exp(1j * (w - wJ)))); iJ = int(np.argmin(d))
    bounding = set(act) | {(i + 1) % n for i in act}
    return {'file': f, 'J': J, 'floor': floor, 'n_active': len(act), 'J_pos': iJ, 'J_match_err': float(d[iJ]),
            'J_adjacent': bool(iJ in bounding) if act else None, 'base_rate': len(bounding) / n}


if __name__ == '__main__':
    a = sys.argv[1:]
    for i in range(0, len(a), 3):
        print(json.dumps(adjacency(a[i], int(a[i + 1]), float(a[i + 2]))))
