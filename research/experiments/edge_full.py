"""PREREG_LOCAL_edgegate.md prereg 2. usage: CLASS  (N=3 full domain). One summary line; hits in research/runs/edge/."""
import collections, json, sys, time
from multiprocessing import Pool
import edge as E

CAP = 27000


def work(job):
    cls, c = job
    return (c, *E.search(c, cls, lambda k, m: k == 'BOUND', limit=200000))


if __name__ == '__main__':
    cls, t0 = sys.argv[1], time.time()
    cs = list(E.three())
    tot, done_n, hits, moving, unfinished, branches, slow = collections.Counter(), 0, 0, 0, 0, 0, 0
    with Pool(11) as pool, open(f'research/runs/edge/full_{cls}.jsonl', 'w') as f:
        for c, n, found, done, kinds in pool.imap_unordered(work, [(cls, c) for c in cs], chunksize=1):
            done_n += 1; branches += n; unfinished += not done; tot.update(kinds)
            open_leaf = bool(kinds.get('undecided') or kinds.get('spread') or kinds.get('spread_moving'))
            slow += open_leaf
            if found:
                tag, per, drift, T = found
                hits += 1; moving += any(drift)
                f.write(json.dumps(dict(c=c, period=per, drift=drift, T=T)) + '\n'); f.flush()
            if time.time() - t0 > CAP:
                print(f'stopped at time cap', flush=True)
                break
    print(f'full_{cls} starts={done_n}/{len(cs)} branches={branches} genuine_hits={hits} moving={moving} '
          f'unfinished={unfinished} open_leaf_starts={slow} kinds={dict(tot)} s={time.time() - t0:.0f}', flush=True)
