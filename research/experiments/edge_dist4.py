"""PREREG_LOCAL_distance.md addendum: all gates within distance D, from every N-carrier one-node state.
usage: N D CAP_S [sample]. One summary line; moving hits in research/runs/dist/n{N}_D{D}.jsonl, resting states too."""
import collections, itertools, json, sys, time
from multiprocessing import Pool
import edge as E, node as N, edge_dist as D


def states(n):
    seen = set()
    for c in itertools.combinations(range(48), n):
        w = E.word(c)
        if w not in seen:
            seen.update(N.act(k, w) for k in range(48))
            yield [(0, 0, 0, g) for g in c]


def work(job):
    dist, c = job
    n, hits, done, kinds = D.search(c, dist)
    moving = [h for h in hits if any(h['drift'])]
    return c, n, len(hits), moving, done, kinds


if __name__ == '__main__':
    size, dist, cap = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
    sample, t0 = len(sys.argv) > 4, time.time()
    cs = list(states(size))
    total = len(cs)
    if sample:
        cs = cs[::max(1, total // 55)]
    name = f'research/runs/dist/n{size}_D{dist}{"_sample" if sample else ""}.jsonl'
    tot, done_n, hits, moving, unfinished, branches, rest = collections.Counter(), 0, 0, 0, 0, 0, 0
    with Pool(11) as pool, open(name, 'w') as f:
        for c, n, h, mv, done, kinds in pool.imap_unordered(work, [(dist, c) for c in cs], chunksize=1):
            done_n += 1; branches += n; hits += h; moving += len(mv); unfinished += not done; tot.update(kinds)
            if h:
                rest += 1
                f.write(json.dumps(dict(c=c, hits=h, moving=mv[:5])) + '\n'); f.flush()
            if done_n % 200 == 0:
                print(f'progress {done_n}/{len(cs)} hit_states={rest} moving={moving} s={time.time() - t0:.0f}', flush=True)
            if time.time() - t0 > cap:
                print('stopped at time cap', flush=True)
                break
    el = time.time() - t0
    print(f'n={size} D={dist} starts={done_n}/{total} branches={branches} hits={hits} hit_states={rest} moving={moving} '
          f'unfinished={unfinished} s={el:.0f}' + (f' full_est_s={el / done_n * total:.0f}' if sample else ''), flush=True)
