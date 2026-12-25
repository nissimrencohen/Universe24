"""PREREG_LOCAL_distance.md. Every edge gate within distance D of the installed one, on demand, from each 3-carrier start.
usage: control | sample D | run D CAP_S. One summary line; details in research/runs/dist/."""
import collections, itertools, json, os, random, sys, time
from multiprocessing import Pool
from pathlib import Path
import edge as E, node as N

H3, H = E.H3, E.H
OUT = Path('research/runs/dist')
TMAX = int(os.environ.get('TMAX', 300))                  # loops longer than this stay open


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


REP = {}


def rep(w):
    if w not in REP:
        o = [N.act(k, w) for k in range(48)]
        m = min(o)
        for v in o:
            REP[v] = m
    return REP[w]


def cost(tau):
    """fewest orbits where any completion of the partial permutation tau differs from the identity."""
    ends = set(tau.values()) - tau.keys()
    return len({rep(a) for a, b in tau.items() if a != b} | {rep(b) for b in ends})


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


def search(config, D, limit=10**7):
    """S = U o tau; tau is chosen on demand, injective and covariant. Open chains close on words that are never met."""
    n, kinds, hits, stack = 0, collections.Counter(), [], [(Table(), {})]
    while stack:
        T, tau = stack.pop()
        n += 1
        if n > limit:
            return n, hits, False, kinds
        try:
            k, t, drift = E.classify(config, T, tmax=TMAX)
            if k == 'BOUND':                     # parts alone may meet new words: they branch like any other
                k = 'twoway' if two_way(config, T, t) else 'oneway'
        except N.Need as e:
            used = set(tau.values())
            for img in E.options(e.args[0], 'A'):
                if not used.isdisjoint(img.values()):
                    continue
                new = {**tau, **img}
                if cost(new) <= D:
                    table = Table(T); table.update({a: U(b) for a, b in img.items()})
                    stack.append((table, new))
            continue
        moving = drift is not None and any(drift)
        kinds[k + ('_moving' if moving else '')] += 1
        if k == 'twoway':
            hits.append(dict(period=t, drift=drift, cost=cost(tau), tau=tau, T=dict(T)))
    return n, hits, True, kinds


def three(r):
    """as edge.three, but the third carrier within r steps of the pair's site."""
    seen = set()
    for w in E.reps(2):
        pair = E.place(w)
        for off in itertools.product(range(-r, r + 1), repeat=3):
            for g in range(48):
                if (*off, g) in pair:
                    continue
                ps = pair + [(*off, g)]
                key = tuple(N.canon(ps))
                if key not in seen:
                    seen.add(key); yield ps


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
    words = {N.act(k, w) for w in list(T) + list(T.values()) for k in range(48)}
    changed = len({rep(w) for w in words if S[w] != U(w)})
    print(f'control sector_map_bits_differ={bad} known_mover_linked={E.linked(ps, S, r["period"])} '
          f'twoway={two_way(ps, S, r["period"])} orbits_off_installed={changed}', flush=True)
    n, hits, done, kinds = search(ps, 3)
    print(f'control search_from_known_start D=3 branches={n} done={done} twoway_hits={len(hits)} '
          f'moving={sum(any(h["drift"]) for h in hits)}', flush=True)


if __name__ == '__main__':
    OUT.mkdir(parents=True, exist_ok=True)
    mode, t0 = sys.argv[1], time.time()
    if mode == 'control':
        control()
        sys.exit()
    D = int(sys.argv[2])
    R = int(sys.argv[4]) if len(sys.argv) > 4 else 1
    cs = list(E.three() if R == 1 else three(R))
    if mode == 'sample':
        cs = cs[::len(cs) // 33][:33]
    cap = float(sys.argv[3]) if len(sys.argv) > 3 else 3600
    tot, done_n, hits, moving, unfinished, branches = collections.Counter(), 0, 0, 0, 0, 0
    with Pool(11) as pool, open(OUT / f'{mode}_D{D}_R{R}.jsonl', 'w') as f:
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
    print(f'{mode} D={D} R={R} starts={done_n}/{len(cs)} branches={branches} twoway_hits={hits} moving={moving} '
          f'unfinished={unfinished} kinds={dict(tot)} s={el:.0f}' +
          (f' full_est_s={el / done_n * len(cs):.0f}' if mode == 'sample' else ''), flush=True)
