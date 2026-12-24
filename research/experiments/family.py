"""PREREG_LOCAL_family.md. Usage: time | run. Summary lines only."""
import itertools, json, sys, time
from multiprocessing import Pool
from pathlib import Path
import p1w_search  # noqa: F401
import numpy as np
import mindeg as M
import bound as B


def maps(k):
    """all bijective covariant N,P-conserving assignments on the words of weight k."""
    reps = [r for r in M.reps if bin(r).count('1') == k]
    out = []

    def go(i, table):
        if i == len(reps):
            out.append(table); return
        for r, t in M.CHOICE:
            if r == reps[i]:
                img = {int(M.act[a, r]): int(M.act[a, t]) for a in range(8)}
                if not set(img.values()) & set(table.values()):
                    go(i + 1, {**table, **img})
    go(0, {})
    return out


M1, M2, M3 = maps(1), maps(2), maps(3)
LOW = [{**a, **b} for a in M1 for b in M2]
W3 = [r for r in M.reps if bin(r).count('1') == 3]


def table(*parts):
    T = list(range(256))
    for p in parts:
        for w, v in p.items():
            T[w] = v
    return T


def bound_in(configs, T):
    for c in configs:
        k, t = B.classify(c, T)
        if k in ('BOUND', 'undecided'):
            return k, t, c
    return None


def two(i):
    r = bound_in((B.particles(e, w) for e in range(6) for w in B.words(2)), table(LOW[i]))
    return i, r


def three(i):
    found = []
    starts = [B.particles(0, w) for w in W3]
    for j, m3 in enumerate(M3):
        r = bound_in(starts, table(LOW[i], m3))
        if r:
            found.append((i, j, r))
            if len(found) >= 3:
                break
    return found


def wide(seed):
    rng = np.random.default_rng([5, seed])
    i, j = int(rng.integers(len(LOW))), int(rng.integers(len(M3)))
    T = table(LOW[i], M3[j])

    def configs():
        for e, w in [(0, w) for w in M.reps if bin(w).count('1') == 2 and T[w] != w]:
            first = B.particles(e, w)
            for off in itertools.product(range(-2, 3), repeat=3):
                for g in range(48):
                    if (*off, g) not in first:
                        yield first + [(*off, g)]
    r = bound_in(configs(), T)
    return (i, j, r) if r else None


def control():
    rng = np.random.default_rng(6)
    bad = 0
    for _ in range(200):
        T = table(LOW[rng.integers(len(LOW))], M3[rng.integers(len(M3))])
        a = bound_in([B.particles(0, w) for w in W3], T)
        b = bound_in((B.particles(e, w) for e in range(6) for w in B.words(3)), T)
        bad += (a is None) != (b is None)
    return bad


if __name__ == '__main__':
    t0 = time.time()
    if sys.argv[1] == 'time':
        print(f'maps={len(M1)}x{len(M2)}x{len(M3)} control_mismatch={control()} s={time.time() - t0:.0f}'); t0 = time.time()
        two(5); a = time.time() - t0; three_s = time.time()
        for j in range(500):
            bound_in([B.particles(0, w) for w in W3], table(LOW[j % 128], M3[j * 29]))
        b = (time.time() - three_s) / 500; t = time.time(); wide(0)
        print(f'two={a:.2f}s per_map3={b * 1e3:.2f}ms wide={time.time() - t:.1f}s')
        sys.exit()
    out = Path(__file__).resolve().parents[1] / 'runs' / 'bound'
    pool = Pool(11)
    for name, fn, n in (('N2', two, len(LOW)), ('N3', three, len(LOW)), ('N3wide', wide, 500)):
        res = pool.map(fn, range(n), chunksize=1)
        hits = [h for r in res if r for h in (r if name == 'N3' else [r]) if name != 'N2' or h[1]] if name != 'N2' \
            else [r for r in res if r[1]]
        (out / f'family_{name}.json').write_text(json.dumps(hits[:200]))
        kinds = sorted({(h[1] if name == 'N2' else h[2])[0] for h in hits})
        print(f'{name} jobs={n} hits={len(hits)} kinds={kinds} s={time.time() - t0:.0f}', flush=True)
