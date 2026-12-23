"""PREREG_LOCAL_census2.md. Usage: free(0/1). One line."""
import sys, time, json, itertools
from pathlib import Path
import p1w_search  # noqa: F401
import numpy as np
import d1_census as D

OFF = [d for d in itertools.product(range(-2, 3), repeat=3) if 0 < sum(map(abs, d)) <= 2 and d > (0, 0, 0)]
assert len(OFF) == 12
D.UNK[:] = [((g, (0, 0, 0)),) for g in range(48)]
D.UNK += [((a, (0, 0, 0)), (b, (0, 0, 0))) for a in range(48) for b in range(a + 1, 48)]
D.UNK += [((a, (0, 0, 0)), (b, d)) for d in OFF for a in range(48) for b in range(48)]
ZG = [D.TAB[D.G.central][g] for g in range(48)]
PAIRS = [g for g in range(48) if g < ZG[g]]


def values(x, basis, L):
    x = x.reshape(48, L, L, L)
    cache = {}
    def mono(u):
        if u not in cache:
            t = 1
            for c, d in D.UNK[u]:
                t = t * np.roll(x[c], tuple(-v for v in d), (0, 1, 2))
            cache[u] = int(t.sum())
        return cache[u]
    return [sum(w * mono(u) for u, w in b.items()) % D.PRIME for b in basis]


def same_b(x, rng):
    y = x.copy()
    for g in PAIRS:
        b = x[g] | x[ZG[g]]
        choice = rng.integers(0, 3, b.shape)                 # 01, 10, 11 where occupied
        y[g] = b & (choice != 1)
        y[ZG[g]] = b & (choice != 0)
    return y


def rank(M):
    M = [list(r) for r in M]
    r = 0
    for c in range(len(M[0])):
        p = next((i for i in range(r, len(M)) if M[i][c] % D.PRIME), None)
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        inv = pow(M[r][c], D.PRIME - 2, D.PRIME)
        for i in range(r + 1, len(M)):
            f = M[i][c] * inv % D.PRIME
            if f:
                M[i] = [(a - f * b) % D.PRIME for a, b in zip(M[i], M[r])]
        r += 1
    return r


if __name__ == '__main__':
    free, t0 = bool(int(sys.argv[1])), time.time()
    cols, own = D.columns(free)
    t1 = time.time()
    n, basis, free_cols = D.nullspace(cols, own, (0, 0, 0), 1, cap=10 ** 6)
    t2 = time.time()
    if not free:
        D.check(basis, (0, 0, 0), 1, L=6, trials=3)
    rng, L = np.random.default_rng(4), 6
    diffs = []
    for _ in range(min(n, 400) + 20):
        x = (rng.random((48, L, L, L)) < rng.random()).astype(np.int64)
        a, b = values(x, basis, L), values(same_b(x, rng), basis, L)
        diffs.append([(p - q) % D.PRIME for p, q in zip(a, b)])
    r = rank([list(c) for c in zip(*diffs)])
    out = Path(__file__).resolve().parents[1] / 'runs' / 'D1b'
    out.mkdir(parents=True, exist_ok=True)
    (out / f'basis_f{int(free)}.json').write_text(json.dumps([{str(k): v for k, v in b.items()} for b in basis]))
    print(f'free={int(free)} unknowns={len(D.UNK)} invariants={n} depend_on_d_rank={r} columns={t1-t0:.0f}s solve={t2-t1:.0f}s total={time.time()-t0:.0f}s')
