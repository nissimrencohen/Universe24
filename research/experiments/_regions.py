"""Region families for D6 step 3 (pre-registered in qca/PREREG_D6_step3.md)."""
import numpy as np


def neighbours(L):
    N = L ** 3
    coords = [np.array(np.unravel_index(n, (L,) * 3)) for n in range(N)]
    nb = []
    for x in coords:
        s = set()
        for i in range(3):
            for d in (1, -1):
                y = x.copy(); y[i] = (y[i] + d) % L
                s.add(int(np.ravel_multi_index(tuple(y), (L,) * 3)))
        nb.append(sorted(s))
    return coords, nb


def ball_order(L, centre):
    coords, _ = neighbours(L)
    c = coords[centre]
    dist = [int(sum(min((v - w) % L, (w - v) % L) for v, w in zip(x, c))) for x in coords]
    return sorted(range(L ** 3), key=lambda y: (dist[y], y))


def random_connected(L, size, rng):
    """Grow from a uniformly random cell, adding a uniformly random boundary cell each time."""
    _, nb = neighbours(L)
    region = [int(rng.integers(L ** 3))]
    while len(region) < size:
        bd = sorted({y for x in region for y in nb[x]} - set(region))
        region.append(int(bd[rng.integers(len(bd))]))
    return sorted(region)


def is_connected(L, region):
    _, nb = neighbours(L)
    region = set(region)
    seen, stack = set(), [next(iter(region))]
    while stack:
        x = stack.pop()
        if x in seen:
            continue
        seen.add(x)
        stack.extend(y for y in nb[x] if y in region)
    return seen == region
