"""PREREG_LOCAL_distance.md, soup stage: 4-12 carriers over every distance-1 gate (weights 2-4) and the weight-2
distance-2 gates. usage: control | run SOUPS_PER_GATE CAP_S. One summary line; candidates in research/runs/dist/soup.jsonl."""
import itertools, json, sys, time
from multiprocessing import Pool
from pathlib import Path
import numpy as np
from numba import njit
import edge as E, node as N, edge_dist as D

OUT = Path('research/runs/dist')
AXIS = np.array(E.AXIS, np.int64)
LOW = np.array(E.LOW, np.int64)
NXT = np.array([N.FREE[g][0] for g in range(48)], np.int64)
OFF = np.array([N.FREE[g][1] for g in range(48)], np.int64)
SLOT = np.array([E.EDGE[E.AXIS[g]].index(g) for g in range(48)], np.int64)
CHAN = np.array(E.EDGE, np.int64)                                   # [axis, slot] -> g
_vel = sorted({N.MOM[g] for g in range(48)})
VEL = np.array([_vel.index(N.MOM[g]) for g in range(48)], np.int64)
NMAX = 12


def to16(w):
    a = E.AXIS[next(N.slots(w))]
    return a, sum(1 << int(SLOT[g]) for g in N.slots(w))


def base_table():
    T = np.zeros((3, 65536), np.uint16)
    for a in range(3):
        for m in range(65536):
            if bin(m).count('1') < 2:
                T[a, m] = m
                continue
            T[a, m] = to16(D.U(sum(1 << int(CHAN[a, s]) for s in range(16) if m >> s & 1)))[1]
    return T


@njit(cache=False)
def step(p, n, T):
    """p[:n] rows x, y, z, g; one tick in place."""
    done = np.zeros(NMAX, np.bool_)
    out = np.empty((NMAX, 4), np.int64)
    k = 0
    for i in range(n):
        if done[i]:
            continue
        g = p[i, 3]
        a = AXIS[g]
        ex, ey, ez = p[i, 0] + LOW[g, 0], p[i, 1] + LOW[g, 1], p[i, 2] + LOW[g, 2]
        m = 0
        for j in range(i, n):
            h = p[j, 3]
            if not done[j] and AXIS[h] == a and p[j, 0] + LOW[h, 0] == ex and p[j, 1] + LOW[h, 1] == ey \
                    and p[j, 2] + LOW[h, 2] == ez:
                done[j] = True
                m |= 1 << SLOT[h]
        v = T[a, m]
        for s in range(16):
            if v >> s & 1:
                h = CHAN[a, s]
                out[k, 0] = ex - LOW[h, 0] + OFF[h, 0]
                out[k, 1] = ey - LOW[h, 1] + OFF[h, 1]
                out[k, 2] = ez - LOW[h, 2] + OFF[h, 2]
                out[k, 3] = NXT[h]
                k += 1
    p[:n] = out[:n]


@njit(cache=False)
def canon(p, n, c):
    mx, my, mz = p[0, 0], p[0, 1], p[0, 2]
    for i in range(1, n):
        mx, my, mz = min(mx, p[i, 0]), min(my, p[i, 1]), min(mz, p[i, 2])
    for i in range(n):
        c[i] = ((((p[i, 0] - mx) * 4096 + p[i, 1] - my) * 4096 + p[i, 2] - mz) * 48) + p[i, 3]
    c[:n].sort()


@njit(cache=False)
def recurs(p, n, T, moving):
    """period if the group returns up to translation within 1200 ticks, stays within 40, and ever has unequal
    velocity labels; else 0."""
    q = p.copy()
    start, cur = np.empty(NMAX, np.int64), np.empty(NMAX, np.int64)
    canon(q, n, start)
    unequal = False
    for t in range(1, 1201):
        step(q, n, T)
        for i in range(1, n):
            if VEL[q[i, 3]] != VEL[q[0, 3]]:
                unequal = True
            for k in range(3):
                if abs(q[i, k] - q[0, k]) > 40:
                    return 0
        canon(q, n, cur)
        same = True
        for i in range(n):
            if cur[i] != start[i]:
                same = False
                break
        if same:
            still = True
            for i in range(n):
                if q[i, 0] + q[i, 1] * 4096 + q[i, 2] * 16777216 != p[i, 0] + p[i, 1] * 4096 + p[i, 2] * 16777216:
                    still = False
            return t if unequal and not (moving and still) else 0
    return 0


@njit(cache=False)
def soups(T, seed, count, found, moving=False):
    """found rows: n, then NMAX x (x, y, z, g). Returns (candidates kept, groups evolved)."""
    np.random.seed(seed)
    kept, groups = 0, 0
    p, sub = np.empty((NMAX, 4), np.int64), np.empty((NMAX, 4), np.int64)
    lab = np.empty(NMAX, np.int64)
    for _ in range(count):
        n = np.random.randint(4, NMAX + 1)
        side = np.random.randint(2, 4)
        i = 0
        while i < n:
            p[i, 0], p[i, 1], p[i, 2] = np.random.randint(side), np.random.randint(side), np.random.randint(side)
            p[i, 3] = np.random.randint(48)
            new = True
            for j in range(i):
                if p[j, 0] == p[i, 0] and p[j, 1] == p[i, 1] and p[j, 2] == p[i, 2] and p[j, 3] == p[i, 3]:
                    new = False
            if new:
                i += 1
        for t in range(600):
            step(p, n, T)
        for i in range(n):
            lab[i] = i
        for i in range(n):
            for j in range(i):
                if lab[i] != lab[j] and max(abs(p[i, 0] - p[j, 0]), abs(p[i, 1] - p[j, 1]), abs(p[i, 2] - p[j, 2])) <= 12:
                    old, new_ = lab[i], lab[j]
                    for k in range(n):
                        if lab[k] == old:
                            lab[k] = new_
        for a in range(n):
            m = 0
            for i in range(n):
                if lab[i] == a:
                    sub[m] = p[i]
                    m += 1
            if m < 3:                                  # a linked pair always has equal labels
                continue
            groups += 1
            if recurs(sub, m, T, moving) and kept < found.shape[0]:
                found[kept, 0] = m
                found[kept, 1:1 + 4 * m] = sub[:m].ravel()
                kept += 1
    return kept, groups


def gates():
    """(name, {word: image}) over the covariant orbits; S = U o tau."""
    ident = []
    for weight in (2, 3, 4):
        for w in E.reps(weight):
            orbit = {N.act(k, w) for k in range(48)}
            for img in E.options(w, 'A'):
                v = img[w]
                if v in orbit and any(a != b for a, b in img.items()):
                    ident.append((weight, w, v, img))
    for weight, w, v, img in ident:
        yield f'd1:{w}:{v}', img
    two = [x for x in ident if x[0] == 2]
    for (_, w, v, a), (_, w2, v2, b) in itertools.combinations(two, 2):
        if not a.keys() & b.keys():
            yield f'd2self:{w}:{v}:{w2}:{v2}', {**a, **b}
    seen = set()
    for w in E.reps(2):
        orbit = {N.act(k, w) for k in range(48)}
        for img in E.options(w, 'A'):
            v = img[w]
            if v not in orbit and len(set(img.values())) == len(img):
                back = {y: x for x, y in img.items()}
                both = {**img, **back}
                key = frozenset(both.items())
                if key not in seen:
                    seen.add(key)
                    yield f'd2swap:{w}:{v}', both


def table_of(base, tau):
    T = base.copy()
    for a, b in tau.items():
        ax, m = to16(a)
        T[ax, m] = to16(D.U(b))[1]
    return T


def verify(ps, S, period):
    """the first linked, two-way subset (3 or more carriers) that recurs with unequal labels."""
    for r in range(len(ps), 2, -1):
        for part in itertools.combinations(ps, r):
            part = list(part)
            k, t, drift = E.classify(part, S, tmax=min(period, 1200))
            if k == 'BOUND' and D.two_way(part, S, t):
                return part, t, drift
        if len(ps) > 7:
            break
    return None


BASE = None


def init():
    global BASE
    BASE = base_table()


def work(job):
    i, name, tau, count = job
    T = table_of(BASE, tau)
    found = np.zeros((40, 1 + 4 * NMAX), np.int64)
    kept, groups = soups(T, i, count, found)
    hit = None
    if kept:
        S = D.Table()
        S = type('S', (dict,), {'__missing__': lambda self, w, tau=tau: D.U(tau.get(w, w))})()
        for row in found[:kept]:
            m = row[0]
            ps = [tuple(int(v) for v in row[1 + 4 * j:5 + 4 * j]) for j in range(m)]
            got = verify(ps, S, 1200)
            if got:
                hit = dict(gate=name, carriers=got[0], period=got[1], drift=got[2], tau=tau)
                break
    return name, kept, groups, hit


if __name__ == '__main__':
    mode, t0 = sys.argv[1], time.time()
    if mode == 'control':
        init()
        # the compiled stepper equals the Python one, and soups under a known distance-3 mover gate find it
        rng = np.random.default_rng(0)
        fams = [json.loads(line) for line in open(OUT / 'fam_D3.jsonl')]
        bad = 0
        for f in fams:
            tau = {int(a): b for a, b in f['tau'].items()}
            S = type('S', (dict,), {'__missing__': lambda self, w, tau=tau: D.U(tau.get(w, w))})()
            T = table_of(BASE, tau)
            for _ in range(20):
                ps = list({(*[int(v) for v in rng.integers(0, 2, 3)], int(rng.integers(48))) for _ in range(12)})
                p = np.zeros((NMAX, 4), np.int64); p[:len(ps)] = ps
                for _t in range(10):
                    step(p, len(ps), T); ps, _a = E.update(ps, S)
                    bad += sorted(map(tuple, p[:len(ps)].tolist())) != sorted(ps)
        res = [work((i, f'control{i}', {int(a): b for a, b in f["tau"].items()}, 5000)) for i, f in enumerate(fams)]
        print(f'control stepper_mismatch={bad} known_gates={len(res)} with_hit={sum(r[3] is not None for r in res)} '
              f'candidates={sum(r[1] for r in res)} s={time.time() - t0:.0f}', flush=True)
        sys.exit()
    count, cap = int(sys.argv[2]), float(sys.argv[3])
    jobs = [(i, name, tau, count) for i, (name, tau) in enumerate(gates())]
    print(f'gates={len(jobs)} soups_each={count}', flush=True)
    order = np.random.default_rng(1).permutation(len(jobs))       # a capped run is then a fair sample of the gates
    done = hits = cand = groups = 0
    with Pool(11, initializer=init) as pool, open(OUT / 'soup.jsonl', 'w') as f:
        for name, kept, g, hit in pool.imap_unordered(work, [jobs[i] for i in order], chunksize=1):
            done += 1; cand += kept; groups += g
            if hit:
                hits += 1
                f.write(json.dumps(hit) + '\n'); f.flush()
            if done % 500 == 0:
                print(f'progress {done}/{len(jobs)} hits={hits} candidates={cand} s={time.time() - t0:.0f}', flush=True)
            if time.time() - t0 > cap:
                print('stopped at time cap', flush=True)
                break
    print(f'soup gates={done}/{len(jobs)} soups_each={count} groups={groups} candidates={cand} gates_with_hit={hits} '
          f's={time.time() - t0:.0f}', flush=True)
