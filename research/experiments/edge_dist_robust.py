"""PREREG_LOCAL_distance.md: families among the D=3 two-way hits; replay, perturbations, collisions.
usage: [D]. One line per family; details in research/runs/dist/robust_D*.json."""
import itertools, json, random, sys
from multiprocessing import Pool
import numpy as np
import edge as E, node as N, edge_dist as D
import edge_verify as V
from edge_robust import back, span


class Rule(dict):
    """S = U o tau, open chains closed directly."""
    def __init__(self, tau):
        super().__init__()
        self.tau = tau
        self.inv = {b: a for a, b in tau.items()}

    def __missing__(self, w):
        s = self.tau.get(w)
        if s is None:
            s = w
            while s in self.inv:
                s = self.inv[s]
        v = self[w] = D.U(s)
        return v


def load(line):
    r = json.loads(line)
    return [tuple(p) for p in r['c']], r['period'], r['drift'], {int(a): b for a, b in r['tau'].items()}


def run(ps, S, n):
    for _ in range(n):
        ps, _a = E.update(ps, S)
    return ps


def orbit(ps, S, per):
    seen, cur = set(), ps
    for _ in range(per):
        for k in range(48):
            seen.add(tuple(N.canon([(*N.M.m.rot(k, p[:3]), N.ACT[k][p[3]]) for p in cur])))
        cur = run(cur, S, 1)
    return frozenset(seen)


def lo(ps):
    return [min(p[j] for p in ps) for j in range(3)]


def keeps(S, tau):
    """what every changed word keeps (C number per side, W per quartet, M velocity-label sum)."""
    out = dict(C=True, W=True, M=True)
    for w, b in tau.items():
        if w == b:
            continue
        a, v = list(N.slots(w)), list(N.slots(S[w]))
        out['C'] &= sum(E.F[g][E.AXIS[g]] for g in a) == sum(E.F[g][E.AXIS[g]] for g in v)
        q = lambda s: sorted(min(g, E.H[g], E.H[E.H[g]], E.H3[g]) for g in s)
        out['W'] &= q(a) == q(v)
        out['M'] &= [sum(N.MOM[g][i] for g in a) for i in range(3)] == [sum(N.MOM[g][i] for g in v) for i in range(3)]
    return out


def bijective(S):
    for axis in range(3):
        for n in (2, 3, 4, 5):
            words = [E.word(c) for c in itertools.combinations(E.EDGE[axis], n)]
            if sorted(S[w] for w in words) != sorted(words):
                return False
    return all(S[N.act(k, w)] == N.act(k, S[w]) for w in (E.word(c) for c in itertools.combinations(E.EDGE[0], 3))
               for k in range(48))


def replay(ps, S, per):
    x, cur, bad = V.array(ps), ps, 0
    for _ in range(2 * per):
        x, cur = V.dense_step(x, S), run(cur, S, 1)
        bad += not np.array_equal(x, V.array(cur))
    return bad


def perturb(ps, S, orb):
    near = []
    for j in range(len(ps)):
        x, y, z, g = ps[j]
        for d in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)):
            near.append(ps[:j] + [(x + d[0], y + d[1], z + d[2], g)] + ps[j + 1:])
        near += [ps[:j] + [(x, y, z, h)] + ps[j + 1:] for h in range(48) if h != g]
    near = [q for q in near if len(set(q)) == len(ps)]
    same = sum(tuple(N.canon(q)) in orb for q in near)
    other = 0
    for q in near:
        if tuple(N.canon(q)) not in orb:
            k, _t, _d = E.classify(q, S, tmax=10000)
            other += k in ('BOUND', 'comoving')
    return len(near), same, other


def mover_left(end, S, per, drift, size):
    for trio in itertools.combinations(end, size):
        ps = list(trio)
        if span(ps) <= 4:
            q = run(ps, S, per)
            if N.canon(q) == N.canon(ps) and sum(abs(a - b) for a, b in zip(lo(q), lo(ps))) == sum(map(abs, drift)) \
                    and E.linked(ps, S, per):
                return True
    return False


def collide(ps, S, per, drift, k, trials=200):
    rng, tried, stay, attempts = random.Random(5 + k), 0, 0, 0
    while tried < trials and attempts < 100 * trials:
        attempts += 1
        extra = []
        for _ in range(k):
            t = rng.randrange(20, 40); at = run(ps, S, t)[rng.randrange(len(ps))]
            extra.append(back((*at[:3], rng.randrange(48)), t))
        all_ps = ps + extra
        if len(set(all_ps)) != len(ps) + k:
            continue
        cur = run(all_ps, S, 600)
        if sorted(cur) == sorted(run(ps, S, 600) + [run([e], S, 600)[0] for e in extra]):
            continue                                    # they never really interacted
        tried += 1
        stay += mover_left(cur, S, per, drift, len(ps))
    return stay, tried


def family(job):
    i, line, count = job
    ps, per, drift, tau = load(line)
    S = Rule(tau)
    orb = orbit(ps, S, per)
    total, same, other = perturb(ps, S, orb)
    end = run(ps, S, per * (100000 // per))
    return dict(family=i, hits=count, period=per, drift=drift, speed=round(sum(map(abs, drift)) / per, 3),
                changed_orbits=len({D.rep(a) for a, b in tau.items() if a != b}), cost=D.cost(tau), keeps=keeps(S, tau),
                bijective=bijective(S), replay_mismatch=replay(ps, S, per), two_way=D.two_way(ps, S, per),
                long_1e5=N.canon(end) == N.canon(ps), perturbed=total, same_orbit=same, other_stay=other,
                collide1=collide(ps, S, per, drift, 1), collide2=collide(ps, S, per, drift, 2))


if __name__ == '__main__':
    d = sys.argv[1] if len(sys.argv) > 1 else '3'
    fams = [(line, json.loads(line)['hits']) for line in open(f'research/runs/dist/fam_D{d}.jsonl')]
    print(f'families={len(fams)} hits={sum(n for _, n in fams)}', flush=True)
    with Pool(11) as pool:
        rows = pool.map(family, [(i, line, n) for i, (line, n) in enumerate(fams)], chunksize=1)
    json.dump(rows, open(f'research/runs/dist/robust_D{d}.json', 'w'), indent=1)
    for r in rows:
        print(' '.join(f'{k}={v}' for k, v in r.items()), flush=True)
