"""Perturbations and collisions for the valid movers (rule completed with identity / closed chains)."""
import itertools, json, random, sys
import numpy as np
import edge as E, node as N
from edge_verify import load, run

INV = [None] * 48
for g in range(48):
    INV[E.FREE[g][0]] = g


def back(p, t):
    """state t free ticks before p."""
    x, y, z, g = p
    for _ in range(t):
        g = INV[g]; o = E.FREE[g][1]; x, y, z = x - o[0], y - o[1], z - o[2]
    return (x, y, z, g)


def span(ps):
    return max(abs(p[j] - q[j]) for p in ps for q in ps for j in range(3))


def valid(T):
    return all(len({E.AXIS[g] for g in N.slots(a)} | {E.AXIS[g] for g in N.slots(b)}) == 1 for a, b in T.items())


def mover_left(end, T, per, drift):
    """is there a trio in end that alone moves like the mover?"""
    for trio in itertools.combinations(end, 3):
        ps = list(trio)
        if span(ps) <= 1:
            q = run(ps, T, per)
            if N.canon(q) == N.canon(ps) and sum(map(abs, [min(p[j] for p in q) - min(p[j] for p in ps) for j in range(3)])) == sum(map(abs, drift)):
                return True
    return False


if __name__ == '__main__':
    rng = random.Random(5)
    for i, line in enumerate(open(f'research/runs/edge/full_{(sys.argv[1:] or ["A"])[0]}.jsonl')):
        ps, per, drift, T = load(line)
        if not valid(T) or not any(drift):
            continue
        near = []
        for j in range(3):
            x, y, z, g = ps[j]
            for d in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)):
                near.append(ps[:j] + [(x + d[0], y + d[1], z + d[2], g)] + ps[j + 1:])
            near += [ps[:j] + [(x, y, z, h)] + ps[j + 1:] for h in range(48) if h != g]
        near = [q for q in near if len(set(q)) == 3]
        ok = 0
        for q in near:
            cur, good = q, True
            for t in range(100):
                cur = run(cur, T, 100)
                if span(cur) > 10:
                    good = False; break
            ok += good
        line_out = f'hit{i} perturbations_stay={ok}/{len(near)}'
        for k in (1, 2):
            tried = stay = 0
            while tried < 300:
                extra, touched = [], True
                for _ in range(k):
                    t = rng.randrange(20, 40); at = run(ps, T, t)[rng.randrange(3)]
                    h = rng.randrange(48)
                    extra.append(back((at[0], at[1], at[2], h), t))
                all_ps = ps + extra
                if len(set(all_ps)) != 3 + k:
                    continue
                cur = run(all_ps, T, 600)
                alone = run(ps, T, 600) + [run([e], T, 600)[0] for e in extra]
                if sorted(cur) == sorted(alone):
                    continue                                   # they never really interacted
                tried += 1
                stay += mover_left(cur, T, per, drift)
            line_out += f' collide{k}_mover_left={stay}/{tried}'
        print(line_out, flush=True)
