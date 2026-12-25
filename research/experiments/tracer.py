"""PREREG_LOCAL_tracer.md: one tagged d in the free b gas, infinite lattice. usage: control | run TAGS T CAP_S."""
import json, sys, time
from multiprocessing import Pool
import numpy as np
from numba import njit
import p1w_search  # noqa: F401  (opts out of EcoQoS)
import background as G

PAIRS = G.PAIRS
AT = {r: i for i, r in enumerate(PAIRS)}
FV = np.array([[int(v) for v in G.F[r]] for r in PAIRS], np.int64)
FREE = np.array([AT[G.FREE[r]] for r in PAIRS], np.int64)
KEEP = np.array([AT[G.KEEP[r]] for r in PAIRS], np.int64)
PARTNER = np.array([AT[G.PARTNER[r]] for r in PAIRS], np.int64)
INV = np.argsort(FREE)


def back_tables():
    K = 1
    while True:                                     # common period of the free permutation on pairs
        x = np.arange(24)
        for _ in range(K):
            x = FREE[x]
        if (x == np.arange(24)).all():
            break
        K += 1
    BR, BX = np.zeros((24, K), np.int64), np.zeros((24, K + 1, 3), np.int64)
    for r in range(24):
        cur, off = r, np.zeros(3, np.int64)
        for m in range(K):
            BR[r, m], BX[r, m] = cur, off
            cur = INV[cur]; off = off - FV[cur]
        assert cur == r
        BX[r, K] = off
    return K, BR, BX


K, BR, BX = back_tables()


@njit(cache=False)
def mix(z):
    z = (z ^ (z >> np.uint64(30))) * np.uint64(0xbf58476d1ce4e5b9)
    z = (z ^ (z >> np.uint64(27))) * np.uint64(0x94d049bb133111eb)
    return z ^ (z >> np.uint64(31))


@njit(cache=False)
def present(r, x, y, z, t, seed, q, env, BR, BX):
    """is carrier (r, x) occupied at time t: look up its place at time 0."""
    m, n = t % K, t // K
    r0 = BR[r, m]
    x0 = x + BX[r, m, 0] + n * BX[r, K, 0]
    y0 = y + BX[r, m, 1] + n * BX[r, K, 1]
    z0 = z + BX[r, m, 2] + n * BX[r, K, 2]
    L = env.shape[1]
    if L:                                           # control: an explicit torus
        return env[r0, x0 % L, y0 % L, z0 % L]
    h = mix(np.uint64(seed) + np.uint64(r0) * np.uint64(0x9e3779b97f4a7c15))
    h = mix(h ^ np.uint64(x0)); h = mix(h ^ np.uint64(y0)); h = mix(h ^ np.uint64(z0))
    return (h >> np.uint64(11)) * (1.0 / 9007199254740992.0) < q


@njit(cache=False)
def follow(r, x, y, z, t0, t1, seed, q, env, FV, FREE, KEEP, PARTNER, BR, BX):
    for t in range(t0, t1):
        a, b, c = x + FV[r, 0], y + FV[r, 1], z + FV[r, 2]
        if present(PARTNER[r], a, b, c, t, seed, q, env, BR, BX):
            r = KEEP[r]
        else:
            r, x, y, z = FREE[r], a, b, c
    return r, x, y, z


NOENV = np.zeros((24, 0, 0, 0), np.bool_)


@njit(cache=False)
def batch(first, count, q, marks, env, FV, FREE, KEEP, PARTNER, BR, BX):
    """sums over tags, per mark: r2, r4, x4+y4+z4, near."""
    S = np.zeros((marks.size, 4))
    for i in range(first, first + count):
        seed = mix(np.uint64(i) + np.uint64(12345))
        r, x, y, z, t = np.int64(seed % np.uint64(24)), 0, 0, 0, 0
        for j in range(marks.size):
            r, x, y, z = follow(r, x, y, z, t, marks[j], seed, q, env, FV, FREE, KEEP, PARTNER, BR, BX)
            t = marks[j]
            fx, fy, fz = float(x), float(y), float(z)
            r2 = fx * fx + fy * fy + fz * fz
            S[j, 0] += r2
            S[j, 1] += r2 * r2
            S[j, 2] += fx ** 4 + fy ** 4 + fz ** 4
            S[j, 3] += r2 <= 9
    return S


def job(a):
    q, first, count, marks = a
    return q, count, batch(first, count, q, marks, NOENV, FV, FREE, KEEP, PARTNER, BR, BX)


def control():
    from universe24 import model as M
    rng, bad, total = np.random.default_rng(3), 0, 0
    for trial in range(6):
        L, p = 4, float(rng.uniform(0.2, 0.9))
        bits = (rng.random((48, L**3)) < p).astype(int)
        u = np.array([bits[r] | bits[G.MATE[r]] for r in PAIRS]).reshape(24, L, L, L).astype(bool)
        tags = [(i, *map(int, np.unravel_index(s, (L, L, L))))
                for i, r in enumerate(PAIRS) for s in np.flatnonzero(bits[r] & bits[G.MATE[r]])]
        for T in range(1, 25):
            bits = M.sector_map(bits + 1, L) - 1
            want = set()
            for i, r in enumerate(PAIRS):
                for s in np.flatnonzero(bits[r] & bits[G.MATE[r]]):
                    want.add((i, *map(int, np.unravel_index(s, (L, L, L)))))
            got = set()
            for tag in tags:
                i, x, y, z = follow(*tag, 0, T, 0, 0.0, u, FV, FREE, KEEP, PARTNER, BR, BX)
                got.add((int(i), int(x % L), int(y % L), int(z % L)))
            bad += got != want; total += 1
    marks = np.array([10, 100, 1000], np.int64)
    free = batch(0, 200, 0.0, marks, NOENV, FV, FREE, KEEP, PARTNER, BR, BX)[:, 0] / 200
    full = batch(0, 200, 1.0, marks, NOENV, FV, FREE, KEEP, PARTNER, BR, BX)[:, 0] / 200
    a = lambda m: float(np.log(m[2] / m[1]) / np.log(10))
    print(f'control K={K} sector_map_mismatch={bad}/{total} q0_exponent={a(free):.3f} q1_msd={full.round(2).tolist()}', flush=True)


if __name__ == '__main__':
    t0 = time.time()
    if sys.argv[1] == 'control':
        control(); sys.exit()
    tags, T, cap = int(sys.argv[2]), int(float(sys.argv[3])), float(sys.argv[4])
    marks = np.unique(np.round(10 ** np.arange(1, np.log10(T) + 0.01, 0.25)).astype(np.int64))
    QS = (0.1, 0.36, 0.75, 0.96, 0.99)
    chunk = max(1, tags // 200)
    jobs = [(q, k * chunk, chunk, marks) for k in range(tags // chunk) for q in QS]   # densities interleaved
    sums, n = {q: np.zeros((marks.size, 4)) for q in QS}, dict.fromkeys(QS, 0)

    def write():
        rows = []
        for q in QS:
            if not n[q]:
                continue
            m = sums[q] / n[q]
            last = np.flatnonzero(marks >= marks[-1] / 10)
            alpha = float(np.polyfit(np.log(marks[last]), np.log(m[last, 0]), 1)[0])
            rows.append(dict(q=q, tags=n[q], marks=marks.tolist(), msd=m[:, 0].tolist(), D=float(m[-1, 0] / 6 / marks[-1]),
                             alpha=alpha, iso=float(m[-1, 2] / m[-1, 1]) if m[-1, 1] else None, near=float(m[-1, 3])))
        json.dump(rows, open('research/runs/tracer/result.json', 'w'))
        return rows

    with Pool(11) as pool:
        for k, (q, count, S) in enumerate(pool.imap_unordered(job, jobs, chunksize=1)):
            sums[q] += S; n[q] += count
            if k % 50 == 0:
                rows = write()
                print(f'progress jobs={k}/{len(jobs)} s={time.time() - t0:.0f} ' +
                      ' '.join(f"q{r['q']}:a={r['alpha']:.3f},D={r['D']:.4g},I={r['iso'] or 0:.4f}" for r in rows), flush=True)
            if time.time() - t0 > cap:
                print('stopped at time cap', flush=True)
                break
        pool.terminate()
    rows = write()
    print(f'tracer T={marks[-1]} s={time.time() - t0:.0f} ' + ' '.join(
        f"q{r['q']}:n={r['tags']},a={r['alpha']:.3f},D={r['D']:.4g},I={r['iso'] or 0:.4f},near={r['near']:.3g}" for r in rows), flush=True)
