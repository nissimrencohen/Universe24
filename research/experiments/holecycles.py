"""PREREG_LOCAL_holecycles.md. Usage: control | 2 | 3 | N (4,5,6). One summary line; details in research/runs/holes/."""
import collections, itertools, json, random, sys, time
from multiprocessing import Pool
from pathlib import Path
import numpy as np
import p1w_search  # noqa: F401
from universe24 import model as M

TAB = M.TAB
F = [tuple(int(v) for v in M.FRAMES[g]) for g in range(48)]
EVEN = [TAB[g][M.TURN] for g in range(48)]
HELD = [TAB[g][M.G.inverses[M.ONSITE]] for g in range(48)]
COSET = [min(TAB[g][p] for p in M.EDGE_POWERS) for g in range(48)]
Z = TAB[M.EDGE_ROOT][M.EDGE_ROOT]
MATE = [TAB[g][Z] for g in range(48)]


def add(x, d):
    return (x[0] + d[0], x[1] + d[1], x[2] + d[2])


def key(h):
    x, g = h; y = add(x, F[g])
    return (min(x, y), max(x, y), COSET[g])


def step(S, L=None):
    """holes; returns (new holes, list of index groups that shared a quartet)."""
    cells = {}
    for i, h in enumerate(S):
        if L:
            x, g = h; y = tuple((x[j] + F[g][j]) % L for j in range(3))
            k = (min(x, y), max(x, y), COSET[g])
        else:
            k = key(h)
        cells.setdefault(k, []).append(i)
    out, groups = list(S), []
    for ids in cells.values():
        if len(ids) > 1:
            groups.append(ids)
        for i in ids:
            x, g = S[i]
            if len(ids) == 1:
                out[i] = (x, HELD[g])
            else:
                y = add(x, F[g])
                out[i] = (tuple(v % L for v in y) if L else y, EVEN[g])
    return out, groups


def norm(S):
    m = min(x for x, _ in S)
    return sorted(((x[0] - m[0], x[1] - m[1], x[2] - m[2]), g) for x, g in S), m


ORBIT = []                                             # channels of a held hole
for g in range(48):
    o = [g]
    while HELD[o[-1]] != g:
        o.append(HELD[o[-1]])
    ORBIT.append(o)


def meet_while_resting(a, b):
    """two holes, each held alone: do they ever share a quartet?"""
    oa, ob = ORBIT[a[1]], ORBIT[b[1]]
    return any(key((a[0], oa[t % len(oa)])) == key((b[0], ob[t % len(ob)])) for t in range(len(oa) * len(ob)))


def run(S0, tmax=2000):
    """(kind, period, drift). kind: rest (never interacts) | cycle | split (parts) | apart | far | open."""
    s0, m0 = norm(S0); S = list(S0); lab = list(range(len(S0))); acted = 0; idle = 0
    for t in range(1, tmax + 1):
        S, groups = step(S)
        for ids in groups:
            join = {lab[i] for i in ids}
            lab = [min(join) if a in join else a for a in lab]
        acted += bool(groups); idle = 0 if groups else idle + 1
        s, m = norm(S)
        if s == s0:
            drift = tuple(i - j for i, j in zip(m, m0))
            if not acted:
                return 'rest', t, drift
            # one more period so that the linking graph is complete
            for _ in range(t):
                S, groups = step(S)
                for ids in groups:
                    join = {lab[i] for i in ids}
                    lab = [min(join) if a in join else a for a in lab]
            return ('cycle' if len(set(lab)) == 1 else 'split'), t, drift
        if idle >= 8 and not any(meet_while_resting(a, b) for a, b in itertools.combinations(S, 2)):
            return 'apart', t, None
        if max(max(x[i] for x, _ in S) - min(x[i] for x, _ in S) for i in range(3)) > 40:
            return 'far', t, None
    return 'open', tmax, None


def splits(S0, period):
    """is there a two-part split that evolves to the same whole?"""
    n = len(S0)
    for r in range(1, n // 2 + 1):
        for part in itertools.combinations(range(n), r):
            a, b, w = [S0[i] for i in part], [S0[i] for i in range(n) if i not in part], list(S0)
            for _ in range(2 * period):
                a, b, w = step(a)[0], step(b)[0], step(w)[0]
                if sorted(a + b) != sorted(w):
                    break
            else:
                return True
    return False


def engine_check(S0, period, L=None):
    """replay on a torus with the reference step, bits = 1 except the holes."""
    L = L or 9
    holes = [(tuple(v % L for v in x), g) for x, g in S0]
    bits = np.ones((48, L**3), int)
    for x, g in holes:
        bits[g, np.ravel_multi_index(x, (L, L, L))] = 0
    cur = holes
    for _ in range(2 * period):
        bits = M.sector_map(bits + 1, L) - 1
        cur = step(cur, L)[0]
        exp = np.ones_like(bits)
        for x, g in cur:
            exp[g, np.ravel_multi_index(x, (L, L, L))] = 0
        if not np.array_equal(bits, exp):
            return False
    return True


def words(k):
    for g in range(48):
        ch = [TAB[g][p] for p in M.EDGE_POWERS]
        slots = [((0, 0, 0) if j % 2 == 0 else F[g], ch[j]) for j in range(4)]
        yield from (list(c) for c in itertools.combinations(slots, k))


def mated(S):
    occ = set(S)
    return any((x, MATE[g]) in occ for x, g in S)


def unique(starts):
    seen = set()
    for S in starts:
        k = tuple(norm(S)[0])
        if len(set(S)) == len(S) and not mated(S) and k not in seen:
            seen.add(k); yield S


BOX = [((a, b, c), g) for a in range(-1, 2) for b in range(-1, 2) for c in range(-1, 2) for g in range(48)]


def starts(n):
    two = list(unique(words(2)))
    if n == 2:
        return two
    if n == 3:
        return list(unique(itertools.chain(words(3), (p + [e] for p in two for e in BOX if e not in p))))
    rng = random.Random(n)
    cube = [((a, b, c), g) for a in range(2) for b in range(2) for c in range(2) for g in range(48)]
    return list(unique(rng.sample(cube, n) for _ in range(200000)))


def work(S):
    r = run(S)
    if r[0] == 'cycle' and splits(S, r[1]):
        r = ('split', r[1], r[2])
    return S, r


def control():
    rng, bad = random.Random(1), 0
    for _ in range(60):
        S = list({((tuple(rng.randrange(2) for _ in range(3))), rng.randrange(48)) for _ in range(12)})
        bad += not engine_check(S, 6)
    lone = {(run([((0, 0, 0), g)])[0], run([((0, 0, 0), g)])[1]) for g in range(48)}
    mate = [((0, 0, 0), 0), ((0, 0, 0), MATE[0])]
    print(f'control engine_mismatch={bad}/60 lone_hole={lone} mate_pair={run(mate)}')


if __name__ == '__main__':
    if sys.argv[1] == 'control':
        control(); sys.exit()
    n, t0 = int(sys.argv[1]), time.time()
    cs = starts(n)
    out = Path('research/runs/holes'); out.mkdir(parents=True, exist_ok=True)
    tally, periods, found = collections.Counter(), collections.Counter(), 0
    with Pool(11) as pool, (out / f'N{n}.jsonl').open('w') as f:
        for S, r in pool.imap_unordered(work, cs, chunksize=50):
            moving = r[0] == 'cycle' and any(r[2])
            tally[r[0] + ('_moving' if moving else '')] += 1
            if r[0] == 'cycle':
                periods[r[1]] += 1
                if found < 2000 or moving:
                    f.write(json.dumps(dict(S=S, period=r[1], drift=r[2])) + '\n'); found += 1
            if time.time() - t0 > 3000:
                print('stopped at time cap'); break
    print(f'N={n} starts={len(cs)} {dict(tally)} cycle_periods={dict(periods.most_common(8))} s={time.time() - t0:.0f}', flush=True)
