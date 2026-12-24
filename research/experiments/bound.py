"""PREREG_LOCAL_bound.md. Usage: control | 2 | 3 | 4 [sample_every]. One line per run."""
import itertools, json, sys, time
from multiprocessing import Pool
from pathlib import Path
import p1w_search  # noqa: F401
import numpy as np
from universe24 import model as U
from d4_delay import step, TAB
import mindeg as M

T = [int(v) for v in json.loads((M.HERE / 'mindeg.json').read_text())['T']]
base = [M.m.labels[v][1] for v in M.V]
ENDS = []
for d in sorted(set(U.FRAMES)):
    k = next(k for k in range(48) if M.m.rot(k, (1, 0, 0)) == d)
    ENDS.append([TAB[k][g] for g in base])
WHERE = {g: (e, i) for e, ch in enumerate(ENDS) for i, g in enumerate(ch)}

FREE = []                                              # channel -> (new channel, offset), read off step()
for g in range(48):
    x = np.zeros((48, 5, 5, 5), np.uint8); x[g, 2, 2, 2] = 1
    (h, a, b, c), = np.argwhere(step(x, free=True))
    FREE.append((int(h), (int(a) - 2, int(b) - 2, int(c) - 2)))

PERIOD, DRIFT, PATH = 1, [], []


def set_single(table):
    """free motion of a lone slot = its own one-bit action, then the free step."""
    global PERIOD
    nxt = []
    for g in range(48):
        e, i = WHERE[g]
        nxt.append(FREE[ENDS[e][table[1 << i].bit_length() - 1]])
    PERIOD, DRIFT[:], PATH[:] = 1, [], []
    for g in range(48):
        h, n = nxt[g][0], 1
        while h != g:
            h, n = nxt[h][0], n + 1
        PERIOD = int(np.lcm(PERIOD, n))
    for g in range(48):
        h, r, path = g, (0, 0, 0), []
        for _ in range(PERIOD):
            path.append((WHERE[h][0], r))
            o = nxt[h][1]; r = (r[0] + o[0], r[1] + o[1], r[2] + o[2]); h = nxt[h][0]
        PATH.append(path); DRIFT.append(r)


set_single(range(256))


def update(ps, table):
    """ps: list of (x, y, z, g). Returns (new list, did S change a word)."""
    cells, acted = {}, False
    for x, y, z, g in ps:
        e, i = WHERE[g]
        cells[x, y, z, e] = cells.get((x, y, z, e), 0) | 1 << i
    out = []
    for (x, y, z, e), w in cells.items():
        v = table[w]
        acted |= v != w and w & (w - 1) != 0
        for i in range(8):
            if v >> i & 1:
                h, o = FREE[ENDS[e][i]]
                out.append((x + o[0], y + o[1], z + o[2], h))
    return out, acted


def can_meet(p, q):
    a, b = p[3], q[3]
    D = [DRIFT[a][i] - DRIFT[b][i] for i in range(3)]
    for (ea, ra), (eb, rb) in zip(PATH[a], PATH[b]):
        if ea != eb:
            continue
        r = [p[i] + ra[i] - q[i] - rb[i] for i in range(3)]
        n = None
        for ri, di in zip(r, D):
            if di == 0:
                if ri:
                    break
            elif ri % di or -ri // di < 0 or (n is not None and n != -ri // di):
                break
            else:
                n = -ri // di
        else:
            return True
    return False


def canon(ps):
    m = min(p[:3] for p in ps)
    return sorted((x - m[0], y - m[1], z - m[2], g) for x, y, z, g in ps)


def free_forever(ps, table):
    """S never acts again: meeting groups are each periodic without action, and groups can never meet each other."""
    groups = []
    for p in ps:
        hit = [g for g in groups if any(can_meet(p, q) for q in g)]
        groups = [g for g in groups if g not in hit] + [[p] + [q for g in hit for q in g]]
    return len(groups) > 1 and all(len(g) == 1 or classify(g, table)[0] == 'periodic_free' for g in groups)


def classify(ps, table, tmax=600):
    """call set_single(table) first if the table changes lone slots."""
    start, acted = canon(ps), False
    cur = ps
    for t in range(1, tmax + 1):
        cur, a = update(cur, table)
        acted |= a
        if canon(cur) == start:
            return ('BOUND' if acted else 'periodic_free'), t
        if len(cur) > 1 and not any(can_meet(p, q) for p, q in itertools.combinations(cur, 2)):
            return 'escape', t
    return ('free_forever' if free_forever(cur, table) else 'undecided'), tmax


def particles(e, w, at=(0, 0, 0)):
    return [(*at, ENDS[e][i]) for i in range(8) if w >> i & 1]


def words(n):
    return [w for w in range(256) if bin(w).count('1') == n]


def configs(n):
    for e in range(6):
        for w in words(n):
            yield particles(e, w)
    coll = [(e, w) for e in range(6) for w in words(2) if T[w] != w]
    if n == 3:
        for (e, w), off in itertools.product(coll, itertools.product(range(-4, 5), repeat=3)):
            first = particles(e, w)
            for g in range(48):
                if (*off, g) not in first:
                    yield first + [(*off, g)]
    if n == 4:
        for (e, w), off in itertools.product(coll, itertools.product(range(-3, 4), repeat=3)):
            first = particles(e, w)
            for e2, w2 in coll:
                second = particles(e2, w2, off)
                if not set(first) & set(second):
                    yield first + second


def work(args):
    n, part, parts, every = args
    tally, hits = {}, []
    for c in itertools.islice(configs(n), part * every, None, parts * every):
        k, t = classify(c, T)
        tally[k] = tally.get(k, 0) + 1
        if k in ('BOUND', 'undecided') and len(hits) < 20:
            hits.append((k, t, c))
    return tally, hits


def control():
    rng = np.random.default_rng(3)
    bad = 0
    for L in (6, 7, 8):
        x = np.zeros((48, L, L, L), np.uint8)
        x.flat[rng.choice(x.size, 60, replace=False)] = 1
        ps = [(int(a), int(b), int(c), int(g)) for g, a, b, c in np.argwhere(x)]
        for _ in range(20):
            y = np.empty_like(x)
            for ch in ENDS:
                v = np.array(T)[sum(x[g].astype(int) << i for i, g in enumerate(ch))]
                for i, g in enumerate(ch):
                    y[g] = v >> i & 1
            x = step(y, free=True)
            cells = {}
            for a, b, c, g in ps:
                e, i = WHERE[g]
                cells[a, b, c, e] = cells.get((a, b, c, e), 0) | 1 << i
            ps = [(a % L, b % L, c % L, g) for a, b, c, g in update(ps, T)[0]]
            bad += sorted(ps) != sorted((int(a), int(b), int(c), int(g)) for g, a, b, c in np.argwhere(x))
    toy = list(range(256)); toy[1], toy[2] = 2, 1
    toy_hits = sum(classify(particles(e, w), toy)[0] == 'BOUND' for e in range(6) for w in (1, 2))
    ident = sum(classify(particles(e, w), list(range(256)))[0] == 'BOUND' for e in range(6) for w in words(2))
    pair = classify([(0, 0, 0, 0), (2, 0, 0, 0)], list(range(256)))[0]
    one_bit_fixed = all(T[w] == w for w in words(1))
    print(f'period={PERIOD} stepper_mismatch={bad} toy_BOUND={toy_hits}/12 identity_BOUND={ident} '
          f'same_velocity_pair={pair} S_fixes_single={one_bit_fixed}')


if __name__ == '__main__':
    if sys.argv[1] == 'control':
        control(); sys.exit()
    n, every = int(sys.argv[1]), int(sys.argv[2]) if len(sys.argv) > 2 else 1
    procs = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    t0 = time.time()
    jobs = [(n, i, procs, every) for i in range(procs)]
    res = [work(jobs[0])] if procs == 1 else Pool(procs).map(work, jobs)
    tally, hits = {}, []
    for t, h in res:
        for k, v in t.items():
            tally[k] = tally.get(k, 0) + v
        hits += h
    out = Path(__file__).resolve().parents[1] / 'runs' / 'bound'
    out.mkdir(parents=True, exist_ok=True)
    (out / f'n{n}_e{every}.json').write_text(json.dumps(dict(tally=tally, hits=hits[:100])))
    print(f'N={n} every={every} configs={sum(tally.values())} {tally} s={time.time() - t0:.1f}')
