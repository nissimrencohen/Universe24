"""PREREG_LOCAL_background.md, N=4,5,6. One summary line per N."""
import collections, itertools, json, random, time
from multiprocessing import Pool
import background as G


def run(ds0, Bs, tmax=600):
    n = len(ds0)

    def state(ds):
        m = min(x for x, _ in ds)
        return tuple(sorted((tuple(x[i] - m[i] for i in range(3)), r) for x, r in ds)), m
    s0, m0 = state(ds0); ds = list(ds0); lab = list(range(n))
    for t in range(1, tmax + 1):
        B = Bs[(t - 1) % len(Bs)]
        where = {d: i for i, d in enumerate(ds)}
        for i, (x, r) in enumerate(ds):
            j = where.get((G.add(x, G.F[r]), G.PARTNER[r]))
            if j is not None and lab[i] != lab[j]:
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
    k, B, n = job
    rng = random.Random(k * 10 + n); Bs = G.phases(B); vel = {}
    for r in B:
        d, t = G.lone(r, Bs); vel[r] = tuple(c / t for c in d)
    tally, hits = collections.Counter(), []
    heads = [r for r in B if G.PARTNER[r] in B]
    if not heads:
        return tally, hits
    order = sorted(B)
    for _ in range(40):
        r = rng.choice(heads)
        ds = [((0, 0, 0), r), (G.F[r], G.PARTNER[r])]
        for _ in range(100):
            d = (tuple(rng.randrange(-1, 2) for _ in range(3)), rng.choice(order))
            if d not in ds:
                ds.append(d)
            if len(ds) == n:
                break
        if len(ds) < n:
            continue
        res = run(ds, Bs)
        tally[res[0] + ('_linked' if res[0] == 'bound' and res[3] else '')] += 1
        if res[0] == 'bound' and res[3] and any(res[2]):
            v = tuple(c / res[1] for c in res[2])
            mine = [vel[p] for _, p in ds]
            if all(max(abs(v[i] - o[i]) for i in range(3)) > 1e-9 for o in mine):
                hits.append(dict(B=order, start=ds, ticks=res[1], drift=res[2], lone=mine))
    return tally, hits


if __name__ == '__main__':
    rng = random.Random(11)
    sets = [frozenset(c) for k in (1, 2, 3) for c in itertools.combinations(G.PAIRS, k)]
    for i in range(20000):
        p = (0.25, 0.5, 0.75)[i % 3]
        sets.append(frozenset(r for r in G.PAIRS if rng.random() < p) or frozenset(G.PAIRS[:1]))
    t0 = time.time()
    with Pool(11) as pool:
        for n in (4, 5, 6):
            tally, hits, done = collections.Counter(), 0, 0
            with open(f'research/runs/background/hits{n}.jsonl', 'w') as f:
                for t, h in pool.imap_unordered(work, [(k, B, n) for k, B in enumerate(sets)], chunksize=5):
                    done += 1; tally.update(t); hits += len(h)
                    for row in h:
                        f.write(json.dumps(row) + '\n')
                    if time.time() - t0 > 1800:
                        break
            print(f'N{n} sets={done}/{len(sets)} runs={dict(tally)} composite_hits={hits} s={time.time() - t0:.0f}', flush=True)
            if time.time() - t0 > 1800:
                print('stopped at time cap'); break
