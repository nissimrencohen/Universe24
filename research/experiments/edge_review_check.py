"""Re-check of the reviewer's three points on the class-A movers."""
import itertools, sys
import edge as E, node as N
from edge_verify import load, run, Rule


def rot_orbit(ps, T, n):
    seen, cur = set(), ps
    for _ in range(n):
        for k in range(48):
            seen.add(tuple(N.canon([(*N.M.m.rot(k, p[:3]), N.ACT[k][p[3]]) for p in cur])))
        cur = run(cur, T, 1)
    return seen


orbits = []
for i, line in enumerate(open(f'research/runs/edge/full_{(sys.argv[1:] or ["A"])[0]}.jsonl')):
    ps, per, drift, T = load(line)
    orbit = rot_orbit(ps, T, per)
    same = next((j for j, o in enumerate(orbits) if tuple(N.canon(ps)) in o), None)
    orbits.append(orbit)
    pairs = []
    for a, b in itertools.combinations(range(3), 2):
        cur, together = [ps[a], ps[b]], 0
        for _ in range(2 * per):
            cur = run(cur, T, 1); together += cur[0][:3] == cur[1][:3]
        free = run([ps[a], ps[b]], Rule({}), 600)
        if max(abs(free[0][j] - free[1][j]) for j in range(3)) == 0:
            alone = [ps[a], ps[b]]
            end = run(alone, T, 12)
            pairs.append((together, 2 * per, sum(abs(min(p[j] for p in end) - min(p[j] for p in alone)) for j in range(3)) / 12))
    kinds = {'same_orbit': 0, 'has_free_part': 0, 'other_linked': 0}
    for j in range(3):
        x, y, z, g = ps[j]
        near = [(x + d[0], y + d[1], z + d[2], g) for d in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))]
        near += [(x, y, z, h) for h in range(48) if h != g]
        for p in near:
            q = ps[:j] + [p] + ps[j + 1:]
            if len(set(q)) < 3:
                continue
            cur = run(q, T, 10000)
            if max(abs(a[c] - b[c]) for a in cur for b in cur for c in range(3)) > 10:
                continue
            if tuple(N.canon(q)) in orbit:
                kinds['same_orbit'] += 1
            elif E.linked(q, T, per):
                kinds['other_linked'] += 1
            else:
                kinds['has_free_part'] += 1
    print(f'hit{i} same_orbit_as_hit={same} free_comoving_pair(ticks_same_site,of,speed_alone)={pairs} stayers={kinds}', flush=True)
