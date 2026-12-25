"""PREREG_LOCAL_distance.md: a linked two-way MOVER in the 8 distance-1 cage gates? usage: soup | exact CAP_S.
One summary line; movers in research/runs/dist/mover_*.jsonl."""
import collections, itertools, json, sys, time
from multiprocessing import Pool
import numpy as np
import edge as E, node as N, edge_dist as D
import edge_soup as S
import edge_dist_robust as R


def gate_list(source):
    out = {}
    for line in open(f'research/runs/dist/{source}'):
        r = json.loads(line)
        tau = {int(a): b for a, b in r['tau'].items()}
        out[json.dumps(sorted(tau.items()))] = tau
    return list(out.values())


def is_mover(ps, rule):
    k, t, drift = E.classify(ps, rule, tmax=1200)
    return (t, drift) if k == 'BOUND' and any(drift) and D.two_way(ps, rule, t) else None


def soup_job(job):
    i, tau, count = job
    T = S.table_of(S.BASE, tau)
    found = np.zeros((200, 1 + 4 * S.NMAX), np.int64)
    kept, groups = S.soups(T, 1000 + i, count, found, True)
    hits = []
    for row in found[:kept]:
        ps = [tuple(int(v) for v in row[1 + 4 * j:5 + 4 * j]) for j in range(row[0])]
        rule = R.Rule(tau)
        got = is_mover(ps, rule)
        if got:
            hits.append(dict(c=ps, period=got[0], drift=got[1], tau=tau))
            break
    return i % 1000, kept, groups, hits


def states():
    """4 carriers within one step of a site, two of them on one edge."""
    for w in E.reps(2):
        pair = E.place(w)
        rest = [(*off, g) for off in itertools.product(range(-1, 2), repeat=3) for g in range(48)]
        rest = [c for c in rest if c not in pair]
        for a, b in itertools.combinations(rest, 2):
            yield pair + [a, b]


GATES = None


def init(source):
    global GATES
    GATES = [R.Rule(tau) for tau in gate_list(source)]
    S.init()


def exact_job(chunk):
    hits, kinds = [], collections.Counter()
    for ps in chunk:
        for i, rule in enumerate(GATES):
            k, t, drift = E.classify(ps, rule, tmax=300)
            kinds[k] += 1
            if k == 'BOUND' and any(drift) and D.two_way(ps, rule, t):
                hits.append(dict(c=ps, period=t, drift=drift, tau=rule.tau))
    return len(chunk), hits, kinds


def chunks(it, n):
    while True:
        c = list(itertools.islice(it, n))
        if not c:
            return
        yield c


if __name__ == '__main__':
    mode, t0 = sys.argv[1], time.time()
    source = 'full_Dcage.jsonl'
    taus = gate_list(source)
    if mode == 'soup':
        # positive control: the moving-only soups find movers under the known distance-3 gates
        ctl = [(int(any(json.loads(l)['drift'])), {int(a): b for a, b in json.loads(l)['tau'].items()})
               for l in open('research/runs/dist/fam_D3.jsonl')]
        jobs = [(i, tau, 100000) for i, tau in enumerate(taus) for _ in range(1)]
        jobs = [(1000 * r + i, tau, 100000) for r in range(int(sys.argv[2])) for i, tau in enumerate(taus)]
        with Pool(11, initializer=init, initargs=(source,)) as pool:
            res = pool.map(soup_job, [(i, tau, 5000) for i, (m, tau) in enumerate(ctl) if m], chunksize=1)
            print(f'control moving_gates={len(res)} with_mover={sum(bool(r[3]) for r in res)}', flush=True)
            kept = groups = 0
            found = {}
            for i, k, g, hits in pool.imap_unordered(soup_job, jobs, chunksize=1):
                kept += k; groups += g
                for h in hits:
                    found[i] = h
        with open('research/runs/dist/mover_soup.jsonl', 'w') as f:
            f.writelines(json.dumps(h) + '\n' for h in found.values())
        print(f'mover_soup gates={len(taus)} soups_each={100000 * int(sys.argv[2])} groups={groups} candidates={kept} '
              f'gates_with_mover={len(found)} s={time.time() - t0:.0f}', flush=True)
    else:
        done = 0
        tot, hits = collections.Counter(), 0
        with Pool(11, initializer=init, initargs=(source,)) as pool, open('research/runs/dist/mover_exact.jsonl', 'w') as f:
            for n, found, kinds in pool.imap_unordered(exact_job, chunks(states(), 500), chunksize=1):
                done += n; tot.update(kinds)
                for h in found:
                    hits += 1; f.write(json.dumps(h) + '\n'); f.flush()
                if done % 500000 == 0:
                    print(f'progress states={done} movers={hits} s={time.time() - t0:.0f}', flush=True)
                if time.time() - t0 > float(sys.argv[2]):
                    print('stopped at time cap', flush=True)
                    break
        print(f'mover_exact gates={len(taus)} states={done} movers={hits} kinds={dict(tot)} s={time.time() - t0:.0f}', flush=True)
