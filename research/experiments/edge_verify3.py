import json, edge as E, node as N
from multiprocessing import Pool
def job(c): return (c, E.search(c, 'A', lambda k, m: k == 'BOUND' and m, limit=20000))
if __name__ == '__main__':
    cs = list(E.three()); cs = cs[::len(cs) // 220]
    with Pool(11) as pool:
        for c, r in pool.imap_unordered(job, cs):
            if r[1]: break
    tag, per, drift, T = r[1]
    json.dump(dict(c=c, period=per, drift=drift, T=T), open('research/runs/edge/A3hit.json', 'w'))
    assert all(bin(a).count('1') == bin(b).count('1') for a, b in T.items()) and len(set(T.values())) == len(T)
    assert all(T.get(N.act(k, a)) == N.act(k, b) for a, b in T.items() for k in range(48))
    ps = [tuple(p) for p in c]; cur = ps; gap = 0; lab = set(); free = ps; I = {w: w for w in T}
    I = type('I', (dict,), {'__missing__': lambda s, w: w})()
    for t in range(1, 601):
        cur, _ = E.update(cur, T); free, _ = E.update(free, I)
        gap = max(gap, max(abs(p[i] - q[i]) for p in cur for q in cur for i in range(3)))
        lab.add(tuple(sorted(N.MOM[p[3]] for p in cur)))
        if t % per == 0:
            assert N.canon(cur) == N.canon(ps)
            assert all(min(p[i] for p in cur) - min(p[i] for p in ps) == drift[i] * t // per for i in range(3))
    print(f'verify start={c} period={per} drift={drift} max_gap_600={gap} free_gap_600={max(abs(p[i]-q[i]) for p in free for q in free for i in range(3))} label_sets={len(lab)} words={len(T)}')
