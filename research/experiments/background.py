"""PREREG_LOCAL_background.md. Usage: control | run. Summary lines only; details in research/runs/background/."""
import collections, itertools, json, random, sys, time
from multiprocessing import Pool
from pathlib import Path
import numpy as np
import p1w_search  # noqa: F401
from universe24 import model as M
from holecycles import TAB, F, EVEN, HELD, MATE

REP = [min(g, MATE[g]) for g in range(48)]
PAIRS = sorted(set(REP))
assert len(PAIRS) == 24 and all(F[g] == F[MATE[g]] for g in range(48))
FREE = {r: REP[EVEN[r]] for r in PAIRS}
KEEP = {r: REP[HELD[r]] for r in PAIRS}
PARTNER = {r: REP[TAB[r][M.EDGE_ROOT]] for r in PAIRS}


def add(x, d):
    return (x[0] + d[0], x[1] + d[1], x[2] + d[2])


def phases(B):
    out = [frozenset(B)]
    while True:
        nxt = frozenset(FREE[r] for r in out[-1])
        if nxt == out[0]:
            return out
        out.append(nxt)


def step(ds, B, L=None):
    """ds: list of (site, pair). One update on background phase B."""
    occ = set(ds); out, met = [], False
    for x, r in ds:
        y = add(x, F[r])
        if L:
            y = tuple(v % L for v in y)
        p = PARTNER[r]
        if p in B and (y, p) not in occ:
            out.append((x, KEEP[r]))
        else:
            met |= (y, p) in occ
            out.append((y, FREE[r]))
    return out, met


def lone(r, Bs):
    """(drift, ticks) per cycle of a single excitation starting in pair r at phase 0."""
    x, s, t = (0, 0, 0), r, 0
    while True:
        (x, s), = step([(x, s)], Bs[t % len(Bs)])[0]
        t += 1
        if s == r and t % len(Bs) == 0:
            return x, t


def pair(r, Bs, tmax=3000):
    """two excitations sharing a quartet at phase 0. ('bound', ticks, drift) | ('apart',) | ('open',)."""
    ds = [((0, 0, 0), r), (F[r], PARTNER[r])]
    start = (F[r], r, PARTNER[r]); met = 0
    for t in range(1, tmax + 1):
        ds, m = step(ds, Bs[(t - 1) % len(Bs)])
        met += m
        a, b = sorted(ds, key=lambda d: d[1])
        if t % len(Bs) == 0:
            x, s = ds[0]; y, q = ds[1]
            rel = tuple(y[i] - x[i] for i in range(3))
            for i0, key in ((0, (rel, s, q)), (1, (tuple(-v for v in rel), q, s))):
                if key == start:
                    return ('bound', t, ds[i0][0], met)
        if max(abs(ds[0][0][i] - ds[1][0][i]) for i in range(3)) > 40:
            return ('apart',)
    return ('open',)


def work(B):
    Bs = phases(B)
    speeds, hits, tally = collections.Counter(), [], collections.Counter()
    vel = {r: lone(r, Bs) for r in B}
    for d, t in vel.values():
        speeds[round(sum(map(abs, d)) / t, 3)] += 1
    for r in B:
        if PARTNER[r] not in B:
            continue
        res = pair(r, Bs)
        tally[res[0]] += 1
        if res[0] == 'bound':
            _, t, drift, met = res
            v = tuple(c / t for c in drift)
            others = [tuple(c / vel[s][1] for c in vel[s][0]) for s in (r, PARTNER[r])]
            moving = any(drift)
            new = moving and met and all(max(abs(v[i] - o[i]) for i in range(3)) > 1e-9 for o in others)
            tally['moving' if moving else 'static'] += 1
            if new:
                hits.append(dict(B=sorted(B), r=r, ticks=t, drift=drift, met=met, v=v, lone=others))
    return speeds, tally, hits


def control():
    rng, bad = random.Random(2), 0
    for _ in range(80):
        L = rng.choice((3, 4, 5)); B = frozenset(rng.sample(PAIRS, rng.randrange(1, 25)))
        ds = list({(tuple(rng.randrange(L) for _ in range(3)), rng.choice(sorted(B))) for _ in range(10)})
        Bs = phases(B)

        def bits_of(ds, Bt):
            u = np.zeros((48, L**3), int)
            for r in Bt:
                u[r] = 1
            for x, r in ds:
                u[MATE[r], np.ravel_multi_index(x, (L, L, L))] = 1
            return u

        bits, cur = bits_of(ds, B), ds
        for t in range(14):
            bits = M.sector_map(bits + 1, L) - 1
            cur = step(cur, Bs[t % len(Bs)], L)[0]
            exp = bits_of(cur, Bs[(t + 1) % len(Bs)])
            u1 = np.array([bits[r] | bits[MATE[r]] for r in PAIRS]); u2 = np.array([exp[r] | exp[MATE[r]] for r in PAIRS])
            d1 = np.array([bits[r] & bits[MATE[r]] for r in PAIRS]); d2 = np.array([exp[r] & exp[MATE[r]] for r in PAIRS])
            if not (np.array_equal(u1, u2) and np.array_equal(d1, d2)):
                bad += 1
                break
    full = sum(any(lone(r, phases(PAIRS))[0]) for r in PAIRS)
    one = {(sum(map(abs, lone(r, phases([r]))[0])) / lone(r, phases([r]))[1]) for r in PAIRS}
    print(f'control engine_mismatch={bad}/80 full_background_lone_moving={full} single_pair_lone_speed={one}')


if __name__ == '__main__':
    if sys.argv[1] == 'control':
        control(); sys.exit()
    t0, rng = time.time(), random.Random(11)
    sets = [frozenset(c) for k in (1, 2, 3) for c in itertools.combinations(PAIRS, k)]
    for i in range(20000):
        p = (0.25, 0.5, 0.75)[i % 3]
        sets.append(frozenset(r for r in PAIRS if rng.random() < p) or frozenset(PAIRS[:1]))
    out = Path('research/runs/background'); out.mkdir(parents=True, exist_ok=True)
    speeds, tally, hits = collections.Counter(), collections.Counter(), 0
    with Pool(11) as pool, (out / 'hits.jsonl').open('w') as f:
        for s, t, h in pool.imap_unordered(work, sets, chunksize=20):
            speeds.update(s); tally.update(t); hits += len(h)
            for row in h:
                f.write(json.dumps(row) + '\n')
            if time.time() - t0 > 1800:
                print('stopped at time cap'); break
    print(f'sets={len(sets)} lone_speeds={dict(sorted(speeds.items()))} pairs={dict(tally)} composite_hits={hits} s={time.time() - t0:.0f}', flush=True)
