"""Finish the starts of N4same that hit the branch limit (run with PHASE=1)."""
import json, sys, time
from multiprocessing import Pool
import node

LIMIT, CAP = 10**7, 7200


def one(c):
    n, found, done = node.search(tuple(map(tuple, c)), limit=LIMIT)
    return c, n, found, done


if __name__ == '__main__':
    starts = [r['c'] for r in map(json.loads, open('research/runs/node_phase/N4same.jsonl')) if not r['done']]
    t0, done_n, hits, branches = time.time(), 0, 0, 0
    with Pool(11) as pool, open('research/runs/node_phase/N4finish.jsonl', 'w') as f:
        it = pool.imap_unordered(one, starts)
        for _ in starts:
            try:
                c, n, found, done = it.next(max(1, CAP - (time.time() - t0)))
            except Exception as e:
                print(f'stopped: {type(e).__name__}', flush=True)
                break
            done_n += done; hits += found is not None; branches += n
            f.write(json.dumps({'c': c, 'n': n, 'found': str(found) if found else None, 'done': done}) + '\n')
            f.flush()
    print(f'N4finish starts={len(starts)} finished={done_n} hits={hits} branches={branches} s={time.time() - t0:.0f}')
