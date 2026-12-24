"""PREREG_LOCAL_distance.md. Every edge gate within distance D of the installed one, on demand, from each 3-carrier start.
usage: control | sample D | run D CAP_S. One summary line; details in research/runs/dist/."""
import collections, itertools, json, random, sys, time
from multiprocessing import Pool
from pathlib import Path
import edge as E, node as N

H3, H = E.H3, E.H
OUT = Path('research/runs/dist')


def U(w):
    """installed law as an edge word map (before the free step): a quartet holding 3 is turned back one place."""
    q = {}
    for g in N.slots(w):
        q.setdefault(min(g, H[g], H[H[g]], H3[g]), []).append(g)
    return E.word([H3[g] if len(part) == 3 else g for part in q.values() for g in part])


class Table(dict):
    def __missing__(self, w):
        raise N.Need(w)


INSTALLED = type('I', (dict,), {'__missing__': lambda self, w: U(w)})()


def options(w, budget):
    """(cost, {word: image}): keep (0), change this orbit only (1), swap with another orbit (2). S = U o tau."""
    orbit = {N.act(k, w) for k in range(48) if E.AXIS[next(N.slots(N.act(k, w)))] is not None}
    keep = {o: U(o) for o in orbit}
    yield 0, keep
    if not budget:
        return
    for tau in E.options(w, 'A'):
        v = tau[w]
        if v == w and all(tau[o] == o for o in orbit):
            continue
        if v in orbit:
            yield 1, {o: U(tau[o]) for o in orbit}
        elif budget >= 2 and len(set(tau.values())) == len(orbit):
            back = {b: a for a, b in tau.items()}
            yield 2, {**{o: U(tau[o]) for o in orbit}, **{b: U(a) for b, a in back.items()}}


def two_way(ps, T, period):
    """no proper part evolves inside the whole as it does alone."""
    ids = range(len(ps))
    for r in range(1, len(ps)):
        for part in itertools.combinations(ids, r):
            a, whole = [ps[i] for i in part], ps
            for _ in range(2 * period):
                a, _x = E.update(a, T)
                whole, _x = E.update(whole, T)
                if not set(a) <= set(whole):
                    break
            else:
                return False
    return True


def search(config, D, limit=10**6):
    n, kinds, hits, stack = 0, collections.Counter(), [], [(Table(), D)]
    while stack:
        T, budget = stack.pop()
        n += 1
        if n > limit:
            return n, hits, False, kinds
        try:
            k, t, drift = E.classify(config, T)
        except N.Need as e:
            for cost, img in options(e.args[0], budget):
                if not any(o in T for o in img):
                    new = Table(T); new.update(img)
                    stack.append((new, budget - cost))
            continue
        moving = drift is not None and any(drift)
        if k == 'BOUND':
            k = 'twoway' if two_way(config, T, t) else 'oneway'
        kinds[k + ('_moving' if moving else '')] += 1
        if k == 'twoway':
            changed = {w: v for w, v in T.items() if v != U(w)}
            hits.append(dict(period=t, drift=drift, cost=D - budget, T=dict(T), changed=len(changed)))
    return n, hits, True, kinds


def work(job):
    D, c = job
    return (c, *search(c, D))


def control():
    """stepper with the installed table = sector_map; the known edge-gate mover passes the two-way test."""
    import numpy as np
    from universe24.model import sector_map
    rng, bad, L = random.Random(0), 0, 4
    for _ in range(20):
        ps = list({(rng.randrange(L), rng.randrange(L), rng.randrange(L), rng.randrange(48)) for _ in range(1200)})
        bits = np.zeros((48, L**3), dtype=int)
        for x, y, z, g in ps:
            bits[g, np.ravel_multi_index((x, y, z), (L, L, L))] = 1
        # torus stepper: words are collected modulo L
        cells = {}
        for x, y, z, g in ps:
            low = E.LOW[g]
            k = ((x + low[0]) % L, (y + low[1]) % L, (z + low[2]) % L, E.AXIS[g])
            cells[k] = cells.get(k, 0) | 1 << g
        out = np.zeros_like(bits)
        for (x, y, z, _), w in cells.items():
            for g in N.slots(U(w)):
                low = E.LOW[g]
                h, o = N.FREE[g]
                p = ((x - low[0] + o[0]) % L, (y - low[1] + o[1]) % L, (z - low[2] + o[2]) % L)
                out[h, np.ravel_multi_index(p, (L, L, L))] = 1
        bad += int((out != sector_map(bits + 1, L) - 1).sum())
    line = next(open('research/runs/edge/full_A.jsonl'))
    r = json.loads(line)
    T = {int(a): b for a, b in r['T'].items()}
    back = {v: w for w, v in T.items()}

    class Rule(dict):
        def __missing__(self, w):
            while w in back:
                w = back[w]
            return w

    S, ps = Rule(T), [tuple(p) for p in r['c']]
    changed = len({min(N.act(k, w) for k in range(48)) for w in set(T) | {N.act(k, w) for w in T for k in range(48)} if S[w] != U(w)})
    print(f'control sector_map_bits_differ={bad} known_mover_linked={E.linked(ps, S, r["period"])} '
          f'twoway={two_way(ps, S, r["period"])} orbits_off_installed={changed}', flush=True)


if __name__ == '__main__':
    OUT.mkdir(parents=True, exist_ok=True)
    mode, t0 = sys.argv[1], time.time()
    if mode == 'control':
        control()
        sys.exit()
    D = int(sys.argv[2])
    cs = list(E.three())
    if mode == 'sample':
        cs = cs[::len(cs) // 33][:33]
    cap = float(sys.argv[3]) if len(sys.argv) > 3 else 3600
    tot, done_n, hits, moving, unfinished, branches = collections.Counter(), 0, 0, 0, 0, 0
    with Pool(11) as pool, open(OUT / f'{mode}_D{D}.jsonl', 'w') as f:
        for c, n, found, done, kinds in pool.imap_unordered(work, [(D, c) for c in cs], chunksize=1):
            done_n += 1; branches += n; unfinished += not done; tot.update(kinds)
            for h in found:
                hits += 1; moving += any(h['drift'])
                f.write(json.dumps(dict(c=c, **h)) + '\n'); f.flush()
            if done_n % 200 == 0:
                print(f'progress {done_n}/{len(cs)} hits={hits} moving={moving} s={time.time() - t0:.0f}', flush=True)
            if time.time() - t0 > cap:
                print('stopped at time cap', flush=True)
                break
    el = time.time() - t0
    print(f'{mode} D={D} starts={done_n}/{len(cs)} branches={branches} twoway_hits={hits} moving={moving} '
          f'unfinished={unfinished} kinds={dict(tot)} s={el:.0f}' +
          (f' full_est_s={el / done_n * 10324:.0f}' if mode == 'sample' else ''), flush=True)
