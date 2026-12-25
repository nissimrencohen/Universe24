"""PREREG_LOCAL_distance.md: exhaustive scan, all 4-carrier states on one node x all distance-1 gates.
One summary line; hits in research/runs/dist/full_Dcage.jsonl."""
import itertools, json, time
from multiprocessing import Pool
import edge as E, node as N, edge_dist as D
import edge_soup as S
import edge_dist_robust as R


def states():
    seen, out = set(), []
    for c in itertools.combinations(range(48), 4):
        w = E.word(c)
        if w not in seen:
            seen |= {N.act(k, w) for k in range(48)}
            out.append([(0, 0, 0, g) for g in c])
    return out


STATES = states()


def work(job):
    name, tau = job
    S_ = R.Rule(tau)
    hits = []
    for ps in STATES:
        k, t, drift = E.classify(ps, S_, tmax=300)
        if k == 'BOUND' and D.two_way(ps, S_, t):
            hits.append(dict(c=ps, period=t, drift=drift, tau=tau, gate=name))
    return name, hits


if __name__ == '__main__':
    t0 = time.time()
    jobs = [(n, tau) for n, tau in S.gates() if n.startswith('d1:')] + [('installed', {})]
    gates_hit, hits, moving, neg = 0, 0, 0, None
    with Pool(11) as pool, open('research/runs/dist/full_Dcage.jsonl', 'w') as f:
        for name, found in pool.imap_unordered(work, jobs, chunksize=1):
            if name == 'installed':
                neg = len(found)
                continue
            gates_hit += bool(found); hits += len(found); moving += sum(any(h['drift']) for h in found)
            for h in found:
                f.write(json.dumps(h) + '\n')
    print(f'cage d1_gates={len(jobs) - 1} states={len(STATES)} gates_with_hit={gates_hit} hits={hits} moving={moving} '
          f'installed_hits={neg} s={time.time() - t0:.0f}', flush=True)
