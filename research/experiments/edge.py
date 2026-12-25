"""PREREG_LOCAL_edgegate.md. One summary line per part; details in research/runs/edge/."""
import os
import itertools, json, random, sys, time
from multiprocessing import Pool
from pathlib import Path
import p1w_search  # noqa: F401
import numpy as np
from universe24 import model as U
import node as N

FREE, ACT, MOM = N.FREE, N.ACT, N.MOM
F = [tuple(int(v) for v in U.FRAMES[g]) for g in range(48)]
assert all(FREE[g][1] == F[g] for g in range(48))
AXIS = [next(i for i in range(3) if F[g][i]) for g in range(48)]
LOW = [tuple(min(0, v) for v in F[g]) for g in range(48)]
EDGE = [[g for g in range(48) if AXIS[g] == a] for a in range(3)]
assert [len(e) for e in EDGE] == [16, 16, 16]
KEY = [N.hops(g) for g in range(48)]
H = [U.TAB[g][U.EDGE_ROOT] for g in range(48)]          # quartet rotation c -> c h
H3 = [H[H[H[g]]] for g in range(48)]
assert all(H[H3[g]] == g for g in range(48))

PATH, DRIFT = [], []
for g in range(48):
    h, r, path, t = g, (0, 0, 0), [], 0
    while True:
        path.append((AXIS[h], tuple(r[i] + LOW[h][i] for i in range(3))))
        r = tuple(r[i] + FREE[h][1][i] for i in range(3)); h = FREE[h][0]; t += 1
        if h == g and t % 6 == 0:
            break
    PATH.append(path); DRIFT.append(r)


def can_meet(p, q):
    """can two free carriers ever be on the same edge?"""
    a, b = p[3], q[3]
    la, lb = len(PATH[a]), len(PATH[b])
    L = int(np.lcm(la, lb))
    D = [DRIFT[a][i] * (L // la) - DRIFT[b][i] * (L // lb) for i in range(3)]
    for t in range(L):
        (ea, ra), (eb, rb) = PATH[a][t % la], PATH[b][t % lb]
        if ea != eb:
            continue
        n = None
        for i in range(3):
            r = p[i] + ra[i] + DRIFT[a][i] * (t // la) - q[i] - rb[i] - DRIFT[b][i] * (t // lb)
            if D[i] == 0:
                if r:
                    break
            elif r % D[i] or -r // D[i] < 0 or (n is not None and n != -r // D[i]):
                break
            else:
                n = -r // D[i]
        else:
            return True
    return False


def slots(w):
    return list(N.slots(w))


def word(gs):
    return sum(1 << g for g in gs)


def update(ps, T):
    cells, acted = {}, False
    for x, y, z, g in ps:
        low = LOW[g]
        k = (x + low[0], y + low[1], z + low[2], AXIS[g])
        cells[k] = cells.get(k, 0) | 1 << g
    out = []
    for (x, y, z, _), w in cells.items():
        v = w
        if w & (w - 1):
            v = T[w]
            acted |= v != w
        for g in N.slots(v):
            h, o = FREE[g]
            low = LOW[g]
            out.append((x - low[0] + o[0], y - low[1] + o[1], z - low[2] + o[2], h))
    return out, acted


def step_linked(ps, lab, T):
    """one tick; carriers whose word S changes get one common group label."""
    cells = {}
    for i, (x, y, z, g) in enumerate(ps):
        low = LOW[g]
        cells.setdefault((x + low[0], y + low[1], z + low[2], AXIS[g]), []).append(i)
    out, newlab, merge = [], [], []
    for (x, y, z, _), ids in cells.items():
        gs = sorted(ps[i][3] for i in ids)
        by = {ps[i][3]: lab[i] for i in ids}
        v = gs
        if len(gs) > 1:
            v = list(N.slots(T[word(gs)]))
        if v != gs:
            joined = {by[g] for g in gs}
            merge.append(joined)
            first = min(joined)
            by = {g: first for g in v}
        for g in v:
            h, o = FREE[g]
            low = LOW[g]
            out.append((x - low[0] + o[0], y - low[1] + o[1], z - low[2] + o[2], h))
            newlab.append(by[g])
    for joined in merge:
        first = min(joined)
        newlab = [first if a in joined else a for a in newlab]
    return out, newlab


def linked(ps, T, period):
    """STRICT=1 only. It counts fired changes, so it misses interaction by blocking (reviewer, 2026-12-25);
    by default the two-way test alone rules out independent parts."""
    if os.environ.get('STRICT') != '1':
        return True
    cur, lab = ps, list(range(len(ps)))
    for _ in range(2 * period):
        cur, lab = step_linked(cur, lab, T)
    return len(set(lab)) == 1


def free_forever(ps, T):
    groups = []
    for p in ps:
        hit = [g for g in groups if any(can_meet(p, q) for q in g)]
        groups = [g for g in groups if g not in hit] + [[p] + [q for g in hit for q in g]]
    return len(groups) > 1 and all(len(g) == 1 or classify(g, T)[0] == 'periodic_free' for g in groups)


def classify(ps, T, tmax=300):
    start, cur, acted, unequal, start_ps = N.canon(ps), ps, False, False, ps
    m0 = min(p[:3] for p in ps)
    for t in range(1, tmax + 1):
        cur, a = update(cur, T)
        acted |= a
        unequal |= len({MOM[p[3]] for p in cur}) > 1
        if N.canon(cur) == start:
            if not acted:
                return 'periodic_free', t, None
            drift = tuple(i - j for i, j in zip(min(p[:3] for p in cur), m0))
            if not linked(start_ps, T, t):
                return 'parts', t, drift
            return ('BOUND' if unequal else 'comoving'), t, drift
        if len(cur) > 1 and not any(can_meet(p, q) for p, q in itertools.combinations(cur, 2)):
            return 'escape', t, None
    if free_forever(cur, T):
        return 'free_forever', tmax, None
    span = max(max(p[i] for p in cur) - min(p[i] for p in cur) for i in range(3))
    return ('spread' if span > 40 else 'undecided'), tmax, None


BY = {}


def same(n, p):
    if n not in BY:
        d = BY[n] = {}
        for e in EDGE:
            for c in itertools.combinations(e, n):
                d.setdefault(tuple(map(sum, zip(*(KEY[g] for g in c)))), []).append(word(c))
    return BY[n][p]


def targets(w, cls):
    gs = slots(w)
    if cls == 'Q':                                       # G1 quartet class: each quartet's word shifts as one
        groups = {}
        for g in gs:
            groups.setdefault(min(g, H[g], H[H[g]], H3[g]), []).append(g)
        parts = []
        for part in groups.values():
            if len(part) in (2, 3):
                shifts = [part, [H[g] for g in part], [H[H[g]] for g in part], [H3[g] for g in part]]
                if len(part) == 2 and part[1] == H[H[part[0]]]:
                    shifts = [part, [H3[g] for g in part]]   # opposite pair: swap (free) or hold
                parts.append(shifts)
            else:
                parts.append([part])
        return [word(sum(choice, [])) for choice in itertools.product(*parts)]
    n, axis = len(gs), AXIS[gs[0]]                        # S acts inside the edge: images keep the axis
    if cls == 'B':
        return [t for t in same(n, tuple(map(sum, zip(*(KEY[g] for g in gs))))) if AXIS[next(N.slots(t))] == axis]
    every = [word(c) for c in itertools.combinations(EDGE[axis], n)]
    if cls == 'A':
        return every
    keep = {'M': lambda u: tuple(map(sum, zip(*(MOM[g] for g in N.slots(u))))),
            'C': lambda u: sum(F[g][axis] for g in N.slots(u)),
            'W': lambda u: sorted(min(g, H[g], H[H[g]], H3[g]) for g in N.slots(u))}[cls]
    return [t for t in every if keep(t) == keep(w)]


CACHE = {}


def options(w, cls):
    if (w, cls) not in CACHE:
        orbit = [N.act(k, w) for k in range(48)]
        out, seen = [], set()
        for t in targets(w, cls):
            img = {}
            for k, o in enumerate(orbit):
                v = N.act(k, t)
                if img.setdefault(o, v) != v:
                    break
            else:
                if len(set(img.values())) == len(img):
                    key = frozenset(img.items())
                    if key not in seen:
                        seen.add(key); out.append(img)
        CACHE[w, cls] = out
    return CACHE[w, cls]


def search(config, cls, want, limit=10**6):
    """first table with a result in want; (branches, found or None, finished, kinds seen)."""
    n, kinds, stack = 0, {}, [(N.Table(), set())]
    while stack:
        T, used = stack.pop()
        n += 1
        if n > limit:
            return n, None, False, kinds
        try:
            k, t, drift = classify(config, T)
        except N.Need as e:
            for img in options(e.args[0], cls):
                vals = set(img.values())
                if not vals & used:
                    new = N.Table(T); new.update(img)
                    stack.append((new, used | vals))
            continue
        moving = drift is not None and any(drift)
        tag = k + ('_moving' if moving else '')
        kinds[tag] = kinds.get(tag, 0) + 1
        if want(k, moving):
            return n, (tag, t, drift, {int(a): int(b) for a, b in T.items()}), True, kinds
    return n, None, True, kinds


WANT = {'A': lambda k, m: k == 'BOUND' and m,
        'B': lambda k, m: k in ('BOUND', 'undecided'),
        'Q': lambda k, m: k in ('BOUND', 'comoving', 'undecided') and m}


def place(w):
    return [(-LOW[g][0], -LOW[g][1], -LOW[g][2], g) for g in N.slots(w)]


def reps(n):
    seen, out = set(), []
    for c in itertools.combinations(EDGE[0], n):
        w = word(c)
        if w not in seen:
            out.append(w); seen |= {N.act(k, w) for k in range(48)}
    return out


def three():
    seen = set()
    for w in reps(2):
        pair = place(w)
        for off in itertools.product(range(-1, 2), repeat=3):
            for g in range(48):
                ps = pair + [(*off, g)]
                if (*off, g) in pair:
                    continue
                key = tuple(N.canon(ps))
                if key not in seen:
                    seen.add(key); yield ps


def check_stepper():
    sys.path.insert(0, str(Path('research/runs/edge').resolve()))
    import gates_cloud as G
    rng, bad, total = random.Random(1), 0, 0
    for gi, gate in enumerate(G.GATES):
        adj, opp, tri = gate

        class T(dict):
            def __missing__(self, w):
                out, q = [], {}
                for g in N.slots(w):
                    q.setdefault(min(g, H[g], H[H[g]], H3[g]), []).append(g)
                for part in q.values():
                    n = len(part)
                    s = 1 if n in (1, 4) else tri if n == 3 else (opp if part[1] == H[H[part[0]]] else adj)
                    for g in part:
                        for _ in range((s - 1) % 4):
                            g = H[g]
                        out.append(g)
                return word(out)

        table = T()
        for _ in range(20):
            S = set()
            while len(S) < 14:
                S.add((tuple(rng.randrange(2) for _ in range(3)), rng.randrange(48)))
            a = sorted(S); b = [(*x, g) for x, g in a]
            for _ in range(12):
                a, _acted = G.step(a, gate, set(a)); b, _ = update(b, table)
            total += 1
            bad += sorted((*x, g) for x, g in a) != sorted(b)
    print(f'control stepper_mismatch={bad}/{total}', flush=True)
    return bad


def work(job):
    cls, c = job
    return (c, *search(c, cls, WANT[cls]))


if __name__ == '__main__':
    t0 = time.time()
    out = Path('research/runs/edge'); part = sys.argv[1]
    if part == 'control':
        check_stepper()
        r = [search(place(w), 'Q', WANT['Q']) for w in reps(2)]
        print(f'control quartet_class moving_hits={sum(x[1] is not None for x in r)} unfinished={sum(not x[2] for x in r)} '
              f'kinds={sorted({k for x in r for k in x[3]})}', flush=True)
        ident = type('I', (dict,), {'__missing__': lambda self, w: w})()
        print(f'control identity_bound={sum(classify(place(w), ident)[0] in ("BOUND", "comoving") for w in reps(2))} '
              f's={time.time() - t0:.0f}', flush=True)
    else:
        cls, size = part[0], part[1]
        cs = [place(w) for w in reps(2)] if size == '2' else list(three())
        with Pool(11) as pool:
            if size == '3':
                sample = cs[::max(1, len(cs) // 33)][:33]
                pool.map(work, [(cls, c) for c in sample], chunksize=1)
                est = (time.time() - t0) / len(sample) * len(cs)
                print(f'{part} starts={len(cs)} est_s={est:.0f}', flush=True)
                if est > 1800:
                    sys.exit()
            hits = unfinished = branches = 0
            with (out / f'{part}.jsonl').open('w') as f:
                for c, n, found, done, kinds in pool.imap_unordered(work, [(cls, c) for c in cs], chunksize=1):
                    branches += n; unfinished += not done; hits += found is not None
                    if found or not done:
                        f.write(json.dumps(dict(c=c, found=found, done=done)) + '\n'); f.flush()
                    if time.time() - t0 > 3600:
                        print(f'{part} stopped at time cap', flush=True)
                        break
        print(f'{part} starts={len(cs)} branches={branches} hits={hits} unfinished={unfinished} s={time.time() - t0:.0f}', flush=True)
