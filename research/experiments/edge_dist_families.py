"""PREREG_LOCAL_distance.md: distinct motions (whole trajectory, up to translation, rotation, phase) among all hits.
usage: D. Summary lines; one representative per family in research/runs/dist/fam_D*.jsonl."""
import collections, json, sys, time
from multiprocessing import Pool
import edge as E, node as N, edge_dist as D
import edge_dist_robust as R


def key(line):
    ps, per, drift, tau = R.load(line)
    S, cur, states = R.Rule(tau), ps, []
    for _ in range(per):
        states.append(cur); cur = R.run(cur, S, 1)
    best = min(tuple(sorted(tuple(N.canon([(*N.M.m.rot(k, p[:3]), N.ACT[k][p[3]]) for p in s])) for s in states))
               for k in range(48))              # the WHOLE cycle, not one state of it
    return (best, per), line, D.cost(tau)


if __name__ == '__main__':
    d, t0 = sys.argv[1], time.time()
    fams = {}
    with Pool(11) as pool:
        for k, line, c in pool.imap_unordered(key, open(f'research/runs/dist/full_D{d}.jsonl'), chunksize=200):
            f = fams.setdefault(k, [0, c, line])
            f[0] += 1
            if c < f[1]:
                f[1], f[2] = c, line
    with open(f'research/runs/dist/fam_D{d}.jsonl', 'w') as out:
        for k, (n, c, line) in fams.items():
            r = json.loads(line)
            out.write(json.dumps(dict(r, hits=n, mincost=c)) + '\n')
    speed = lambda r: (round(sum(map(abs, json.loads(r[2])['drift'])) / json.loads(r[2])['period'], 3), json.loads(r[2])['period'])
    print(f'D={d} families={len(fams)} moving={sum(any(json.loads(f[2])["drift"]) for f in fams.values())} '
          f'by_mincost={dict(sorted(collections.Counter(f[1] for f in fams.values()).items()))} '
          f'by_speed_period={dict(collections.Counter(map(speed, fams.values())).most_common(12))} s={time.time() - t0:.0f}')
