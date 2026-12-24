"""PREREG_LOCAL_background.md, N=3. One summary line."""
import collections, itertools, json, random, time
from multiprocessing import Pool
import background as G


def run(ds0, Bs, tmax=1500):
    """('bound', ticks, drift, linked) | ('apart',) | ('open',)."""
    def state(ds):
        m = min(x for x, _ in ds)
        return tuple(sorted((tuple(x[i] - m[i] for i in range(3)), r) for x, r in ds)), m
    s0, m0 = state(ds0); ds = list(ds0); lab = [0, 1, 2]
    for t in range(1, tmax + 1):
        B = Bs[(t - 1) % len(Bs)]
        for i, j in itertools.combinations(range(3), 2):
            (x, r), (y, p) = ds[i], ds[j]
            if p == G.PARTNER[r] and y == G.add(x, G.F[r]) and lab[i] != lab[j]:
                a, b = lab[i], lab[j]
                lab = [a if v == b else v for v in lab]
        ds = G.step(ds, B)[0]
        if t % len(Bs) == 0:
            s, m = state(ds)
            if s == s0:
                return 'bound', t, tuple(m[i] - m0[i] for i in range(3)), len(set(lab)) == 1
            if max(max(x[i] for x, _ in ds) - min(x[i] for x, _ in ds) for i in range(3)) > 40:
                return ('apart',)
    return ('open',)


def work(job):
    k, B = job
    rng = random.Random(k); Bs = G.phases(B); vel = {}
    for r in B:
        d, t = G.lone(r, Bs); vel[r] = tuple(c / t for c in d)
    tally, hits = collections.Counter(), []
    heads = [r for r in B if G.PARTNER[r] in B]
    if not heads:
        return tally, hits
    for _ in range(100):
        r = rng.choice(heads)
        ds = [((0, 0, 0), r), (G.F[r], G.PARTNER[r])]
        third = (tuple(rng.randrange(-1, 2) for _ in range(3)), rng.choice(sorted(B)))
        if third in ds:
            continue
        res = run(ds + [third], Bs)
        tally[res[0] + ('_linked' if res[0] == 'bound' and res[3] else '')] += 1
        if res[0] == 'bound' and res[3] and any(res[2]):
            v = tuple(c / res[1] for c in res[2])
            mine = [vel[r], vel[G.PARTNER[r]], vel[third[1]]]
            if all(max(abs(v[i] - o[i]) for i in range(3)) > 1e-9 for o in mine):
                hits.append(dict(B=sorted(B), start=ds + [third], ticks=res[1], drift=res[2], lone=mine))
            elif len(set(mine)) > 1:
                tally['moving_linked_unequal_members'] += 1
    return tally, hits


if __name__ == '__main__':
    t0, rng = time.time(), random.Random(11)
    sets = [frozenset(c) for k in (1, 2, 3) for c in itertools.combinations(G.PAIRS, k)]
    for i in range(20000):
        p = (0.25, 0.5, 0.75)[i % 3]
        sets.append(frozenset(r for r in G.PAIRS if rng.random() < p) or frozenset(G.PAIRS[:1]))
    tally, hits, done = collections.Counter(), 0, 0
    with Pool(11) as pool, open('research/runs/background/hits3.jsonl', 'w') as f:
        for t, h in pool.imap_unordered(work, list(enumerate(sets)), chunksize=5):
            done += 1; tally.update(t); hits += len(h)
            for row in h:
                f.write(json.dumps(row) + '\n')
            if time.time() - t0 > 1800:
                print('stopped at time cap'); break
    print(f'N3 sets={done}/{len(sets)} runs={dict(tally)} composite_hits={hits} s={time.time() - t0:.0f}', flush=True)
