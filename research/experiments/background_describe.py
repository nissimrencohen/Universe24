"""Descriptive (not the bar): bound pairs whose two members have different lone velocities."""
import collections, itertools, random
from multiprocessing import Pool
import background as G


def work(B):
    Bs = G.phases(B)
    vel = {r: (lambda d, t: tuple(c / t for c in d))(*G.lone(r, Bs)) for r in B}
    out = collections.Counter(); ex = None
    for r in B:
        if G.PARTNER[r] in B:
            res = G.pair(r, Bs)
            if res[0] == 'bound' and res[3] and vel[r] != vel[G.PARTNER[r]]:
                v = tuple(c / res[1] for c in res[2])
                out['moving' if any(res[2]) else 'static', 'equals_one_member' if v in (vel[r], vel[G.PARTNER[r]]) else 'new'] += 1
                ex = ex or (sorted(B), r, res[1], res[2], vel[r], vel[G.PARTNER[r]])
    return out, ex


if __name__ == '__main__':
    rng = random.Random(11)
    sets = [frozenset(c) for k in (1, 2, 3) for c in itertools.combinations(G.PAIRS, k)]
    for i in range(20000):
        p = (0.25, 0.5, 0.75)[i % 3]
        sets.append(frozenset(r for r in G.PAIRS if rng.random() < p) or frozenset(G.PAIRS[:1]))
    tally, ex = collections.Counter(), None
    with Pool(11) as pool:
        for t, e in pool.imap_unordered(work, sets, chunksize=20):
            tally.update(t); ex = ex or e
    print(f'bound_pairs_with_unequal_lone_velocities={dict(tally)} example={ex}')
