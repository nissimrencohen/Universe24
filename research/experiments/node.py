"""PREREG_LOCAL_node.md. Usage: run. Summary lines only; details in research/runs/node/."""
import itertools, json, os, sys, time
from multiprocessing import Pool
from pathlib import Path
import p1w_search  # noqa: F401
import numpy as np
import mindeg as M
from d4_delay import TAB, DISP
import bound as B

FREE = B.FREE
ACT = [[int(TAB[k][g]) for g in range(48)] for k in range(48)]
MOM = [tuple(int(v) for v in np.rint(DISP[g])) for g in range(48)]
assert all(tuple(M.m.rot(k, MOM[g])) == MOM[ACT[k][g]] for k in range(48) for g in range(48))
assert all(FREE[ACT[k][g]][0] == ACT[k][FREE[g][0]] and FREE[ACT[k][g]][1] == tuple(M.m.rot(k, FREE[g][1]))
           for k in range(48) for g in range(48))


def slots(w):
    while w:
        b = w & -w
        yield b.bit_length() - 1
        w ^= b


def act(k, w):
    return sum(1 << ACT[k][g] for g in slots(w))


def hops(g):
    out = ()
    for _ in range(3):
        g, o = FREE[g][0], FREE[g][1]
        out += o
    return out


PHASE = bool(os.environ.get('PHASE'))                       # conserve each phase's hop sum, not only the 3-step sum
KEY = [hops(g) for g in range(48)] if PHASE else MOM


def mom(w):
    return tuple(map(sum, zip(*(KEY[g] for g in slots(w)))))


BY = {}                                                    # (n, momentum) -> words


def same(n, p):
    if n not in BY:
        d = BY[n] = {}
        for c in itertools.combinations(range(48), n):
            w = sum(1 << g for g in c)
            d.setdefault(mom(w), []).append(w)
    return BY[n][p]


CACHE = {}


def options(w, momentum):
    """orbit of w and every admissible orbit image."""
    key = (w, momentum)
    if key not in CACHE:
        orbit = [act(k, w) for k in range(48)]
        n = bin(w).count('1')
        targets = same(n, mom(w)) if momentum else \
            [sum(1 << g for g in c) for c in itertools.combinations(range(48), n)]
        out = []
        for t in targets:
            img = {}
            for k, o in enumerate(orbit):
                v = act(k, t)
                if img.setdefault(o, v) != v:
                    break
            else:
                if len(set(img.values())) == len(img):
                    out.append(img)
        CACHE[key] = (min(orbit), out)
    return CACHE[key]


class Need(Exception):
    pass


class Table(dict):
    def __missing__(self, w):
        raise Need(w)


SINGLE = {}                                                # lone-slot motion of the current table
PATH, DRIFT = [], []


def set_single(T):
    nxt = [FREE[next(slots(T[1 << g]))] for g in range(48)]
    PATH.clear(); DRIFT.clear()
    for g in range(48):
        h, r, path, t = g, (0, 0, 0), [], 0
        while True:
            path.append(r)
            o = nxt[h][1]; r = (r[0] + o[0], r[1] + o[1], r[2] + o[2]); h = nxt[h][0]; t += 1
            if h == g and t % 6 == 0:
                break
        PATH.append(path); DRIFT.append(r)


def can_meet(p, q):
    a, b = p[3], q[3]
    pa, pb, Da, Db = PATH[a], PATH[b], DRIFT[a], DRIFT[b]
    la, lb = len(pa), len(pb)
    L = int(np.lcm(la, lb))
    D = [Da[i] * (L // la) - Db[i] * (L // lb) for i in range(3)]
    for t in range(L):
        n = None
        for i in range(3):
            r = p[i] + pa[t % la][i] + Da[i] * (t // la) - q[i] - pb[t % lb][i] - Db[i] * (t // lb)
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


def update(ps, T):
    cells, acted = {}, False
    for x, y, z, g in ps:
        cells[x, y, z] = cells.get((x, y, z), 0) | 1 << g
    out = []
    for (x, y, z), w in cells.items():
        v = T[w]
        if w & (w - 1):
            acted |= v != sum(T[1 << g] for g in slots(w))
        for g in slots(v):
            h, o = FREE[g]
            out.append((x + o[0], y + o[1], z + o[2], h))
    return out, acted


def canon(ps):
    m = min(p[:3] for p in ps)
    return sorted((x - m[0], y - m[1], z - m[2], g) for x, y, z, g in ps)


def free_forever(ps, T):
    groups = []
    for p in ps:
        hit = [g for g in groups if any(can_meet(p, q) for q in g)]
        groups = [g for g in groups if g not in hit] + [[p] + [q for g in hit for q in g]]
    return len(groups) > 1 and all(len(g) == 1 or classify(g, T)[0] == 'periodic_free' for g in groups)


def classify(ps, T, tmax=300):
    start, cur, acted, unequal = canon(ps), ps, False, False
    for t in range(1, tmax + 1):
        cur, a = update(cur, T)
        acted |= a
        unequal |= len({MOM[p[3]] for p in cur}) > 1
        if canon(cur) == start:
            return (('BOUND' if unequal else 'comoving') if acted else 'periodic_free'), t
        if len(cur) > 1 and not any(can_meet(p, q) for p, q in itertools.combinations(cur, 2)):
            return 'escape', t
    if free_forever(cur, T):
        return 'free_forever', tmax
    span = max(max(p[i] for p in cur) - min(p[i] for p in cur) for i in range(3))
    return ('spread' if span > 40 else 'undecided'), tmax



def search(config, momentum=True, limit=20000):
    n = 0
    for one in options(1, True)[1]:
        T0 = Table(one); T0[0] = 0
        set_single(T0)
        stack = [(T0, set(one.values()))]
        while stack:
            T, used = stack.pop()
            n += 1
            if n > limit:
                return n, None, False
            try:
                k, t = classify(config, T)
            except Need as e:
                for img in options(e.args[0], momentum)[1]:
                    vals = set(img.values())
                    if not vals & used:
                        new = Table(T); new.update(img)
                        stack.append((new, used | vals))
                continue
            if k in ('BOUND', 'undecided'):
                return n, (k, t, dict(T)), True
    return n, None, True


def reps(n):
    seen, out = set(), []
    for c in itertools.combinations(range(48), n):
        w = sum(1 << g for g in c)
        if w not in seen:
            out.append(w); seen |= {act(k, w) for k in range(48)}
    return out


def one_node(w, at=(0, 0, 0)):
    return [(*at, g) for g in slots(w)]


def wide():
    for w in reps(2):
        first = one_node(w)
        for off in itertools.product(range(-1, 2), repeat=3):
            for g in range(48):
                if (*off, g) not in first:
                    yield first + [(*off, g)]


def work(c):
    return (c, *search(c))


if __name__ == '__main__':
    t0 = time.time()
    out = Path(__file__).resolve().parents[1] / 'runs' / ('node_phase' if PHASE else 'node')
    out.mkdir(parents=True, exist_ok=True)
    ctrl = [search(one_node(w), momentum=False, limit=500)[1] for w in reps(2)[:6]]
    ident = Table({sum(1 << g for g in c): sum(1 << g for g in c) for n in (1, 2) for c in itertools.combinations(range(48), n)})
    set_single(ident)
    bad = sum(classify(one_node(w), ident)[0] == 'BOUND' for w in reps(2))
    print(f'control no_momentum_hits={sum(c is not None for c in ctrl)}/6 identity_BOUND={bad} '
          f'lone_choices={len(options(1, True)[1])} s={time.time() - t0:.0f}', flush=True)
    with Pool(11) as pool:
        domains = [('N2', [one_node(w) for w in reps(2)]), ('N3same', [one_node(w) for w in reps(3)]),
                   ('N3wide', list(wide()))]
        if os.environ.get('ONLY'):
            domains = [('N4same', [one_node(w) for w in reps(4)])]
        for name, cs in domains:
            sample = cs[::max(1, len(cs) // 33)][:33]
            t = time.time()
            res = pool.map(work, sample, chunksize=1)
            est = (time.time() - t) / len(sample) * len(cs)
            print(f'{name} starts={len(cs)} sample_hits={sum(r[2] is not None for r in res)} '
                  f'sample_unfinished={sum(not r[3] for r in res)} est_s={est:.0f}', flush=True)
            if est > (21000 if os.environ.get('ONLY') else 1800):
                print(f'{name} skipped: estimate over cap', flush=True)
                continue
            hits = unfinished = branches = 0
            with (out / f'{name}.jsonl').open('w') as f:
                for c, n, found, done in pool.imap_unordered(work, cs, chunksize=1):
                    branches += n; unfinished += not done; hits += found is not None
                    if found or not done:
                        f.write(json.dumps(dict(c=c, found=found, done=done)) + '\n'); f.flush()
                    if time.time() - t0 > (20800 if os.environ.get('ONLY') else 3300):
                        print(f'{name} stopped at time cap', flush=True)
                        break
            print(f'{name} branches={branches} hits={hits} unfinished={unfinished} s={time.time() - t0:.0f}', flush=True)
