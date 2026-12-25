"""PREREG_LOCAL_edgegate.md recheck: moving two-way sets in a gate class, fixed test.
usage: CLASS N CAP_S [sample|control]. One summary line; hits in research/runs/dist/mom_{CLASS}{N}.jsonl."""
import collections, json, os, sys, time
from multiprocessing import Pool
import edge as E, node as N, edge_dist as D
from edge_dist4 import states

LIMIT = 200000


def search(job):
    cls, c = job
    n, stack = 0, [(N.Table(), set())]
    while stack:
        T, used = stack.pop()
        n += 1
        if n > LIMIT:
            return c, n, None, False
        try:
            k, t, drift = E.classify(c, T, tmax=int(os.environ.get("TMAX", 300)))
            if k == 'BOUND' and any(drift) and D.two_way(c, T, t):
                return c, n, dict(period=t, drift=drift, T=dict(T)), True
        except N.Need as e:
            for img in E.options(e.args[0], cls):
                vals = set(img.values())
                if not vals & used:
                    new = N.Table(T); new.update(img)
                    stack.append((new, used | vals))
    return c, n, None, True


if __name__ == '__main__':
    cls, size, cap = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
    mode, t0 = (sys.argv[4] if len(sys.argv) > 4 else 'run'), time.time()
    cs = list(E.three()) if size == 3 else list(states(size))
    total = len(cs)
    if mode == 'control':                                   # starts where a mover is known to exist
        cs = [[tuple(x) for x in json.loads(l)['c']] for l in open('research/runs/dist/full_Dn4d1.jsonl')]
    elif mode != 'run':
        cs = cs[::max(1, total // 55)]
    ident = type('I', (dict,), {'__missing__': lambda self, w: w})()
    neg = 0
    if mode == 'control':
        for c in cs:
            k, t, _d = E.classify(c, ident)
            neg += k == 'BOUND' and D.two_way(c, ident, t)
    done_n = hits = unfinished = branches = 0
    name = f'research/runs/dist/mom_{cls}{size}{"" if mode == "run" else "_" + mode}.jsonl'
    with Pool(11) as pool, open(name, 'w') as f:
        for c, n, found, done in pool.imap_unordered(search, [(cls, c) for c in cs], chunksize=1):
            done_n += 1; branches += n; unfinished += not done; hits += found is not None
            if found:
                f.write(json.dumps(dict(c=c, **found)) + '\n'); f.flush()
            if done_n % 200 == 0:
                print(f'progress {done_n}/{len(cs)} hits={hits} unfinished={unfinished} s={time.time() - t0:.0f}', flush=True)
            if time.time() - t0 > cap:
                print('stopped at time cap', flush=True)
                break
    el = time.time() - t0
    print(f'{cls}{size} {mode} starts={done_n}/{total} branches={branches} hit_starts={hits} unfinished={unfinished} '
          f'identity_hits={neg} s={el:.0f}' + (f' full_est_s={el / done_n * total:.0f}' if mode == 'sample' else ''), flush=True)
