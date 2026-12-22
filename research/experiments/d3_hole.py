"""D3 (research/qca/PREREG_LOCAL_hole.md): two holes on the full background."""
import sys, time, itertools, collections
import numpy as np
from d4_delay import step

L = 9
C = (L // 2,) * 3


def run(g2, s2):
    x = np.ones((48, L, L, L), np.uint8)
    x[(0,) + C] = 0
    x[(g2,) + s2] = 0
    pos = {}
    for t in range(1, 49):
        x = step(x)
        if t in (36, 42, 48):
            h = np.argwhere(x == 0)
            assert len(h) == 2
            pos[t] = sorted(tuple(int(v) for v in r[1:]) for r in h)
    a, b, c = pos[36], pos[42], pos[48]
    if a == b == c:
        kind = 'both rest, first at centre' if C in c else 'both rest, centre empty'
    else:
        kind = 'moving, one at centre' if all(C in p for p in (a, b, c)) else 'moving'
    return kind


if __name__ == '__main__':
    t0 = time.time()
    jobs = [(g, s) for s in itertools.product(*[range(c - 1, c + 2) for c in C]) if sum(abs(v - c) for v, c in zip(s, C)) <= 1
            for g in range(48) if (g, s) != (0, C)]
    if sys.argv[1] == 'one':
        print(run(*jobs[0]), time.time() - t0, len(jobs)); sys.exit()
    res = collections.Counter(); ex = {}
    for j in jobs:
        k = run(*j); res[k] += 1; ex.setdefault(k, j)
        if sum(res.values()) % 50 == 0: print(sum(res.values()), dict(res), round(time.time() - t0), flush=True)
    print(dict(res)); print('examples', ex); print('seconds', round(time.time() - t0))
