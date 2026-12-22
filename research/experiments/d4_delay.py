"""D4 (research/qca/PREREG_LOCAL_delay.md). Usage: one | run"""
import sys, time, json
from pathlib import Path
import numpy as np
from d1_census import Q, TAB, ONSITE, N, G, sector_map

L, T = 27, 12
ROOTS, seen = [], set()
for g in range(48):
    if g not in seen:
        q = Q[g][1]                       # [(channel, offset)] with g in slot 0
        assert Q[g][0] == 0
        ROOTS.append(q); seen |= {c for c, _ in q}
assert len(ROOTS) == 12
RELABEL = [TAB[g][ONSITE] for g in range(48)]
Z = G.central
DISP = np.array([np.array(r) @ np.ones(3) for r in G.rotations])


def step(x, free=False):
    out = np.empty_like(x)
    for q in ROOTS:
        w = [np.roll(x[c], tuple(-v for v in o), (0, 1, 2)) if any(o) else x[c] for c, o in q]
        held = (w[0] + w[1] + w[2] + w[3]) == 3
        for j, (c, o) in enumerate(q):
            y = w[j - 1] if free else np.where(held, w[j], w[j - 1])
            out[c] = np.roll(y, o, (0, 1, 2)) if any(o) else y
    return out[RELABEL]


def pair_or(x):
    return x | x[[TAB[Z][g] for g in range(48)]]


def check(trials=20):
    rng = np.random.default_rng(3)
    for l in (3, 4, 5):
        for _ in range(trials):
            x = (rng.random((48, l, l, l)) < rng.random()).astype(np.uint8)
            y = step(x)
            assert np.array_equal(y.reshape(48, -1), np.asarray(sector_map(x.reshape(48, -1).astype(int) + 1, l), int) - 1)
            assert np.array_equal(pair_or(y), step(pair_or(x), free=True)), 'b is not free'
    return True


def centroid(d):
    """signed-weight mean offset from the centre site; net weight must be nonzero."""
    idx = np.nonzero(d)
    w = d[idx].astype(float)
    pos = np.stack(idx[1:], 1) - L // 2
    return (w[:, None] * pos).sum(0) / w.sum(), w.sum(), len(w)


def sample(p, seed):
    rng = np.random.default_rng([seed, int(p * 10)])
    x = (rng.random((48, L, L, L)) < p).astype(np.uint8)
    g = int(rng.integers(48)); zg = TAB[Z][g]; c = (L // 2,) * 3
    free = DISP[g] * T / 3
    out = {}
    for kind in 'AB':
        a = x.copy(); a[(g,) + c] = 0; a[(zg,) + c] = 0
        if kind == 'B':
            a[(zg,) + c] = 1
        b = a.copy(); b[(g,) + c] = 1
        for _ in range(T):
            a, b = step(a), step(b)
        if kind == 'A':               # b field: one pair, counted once
            d = pair_or(b).astype(np.int8) - pair_or(a).astype(np.int8)
        else:
            d = b.astype(np.int8) - a.astype(np.int8)
        pos, net, size = centroid(d)
        prog = float(pos @ free / (free @ free))
        out[kind] = dict(delay=T * (1 - prog), net=float(net), size=size)
    return out


if __name__ == '__main__':
    t0 = time.time()
    if sys.argv[1] == 'one':
        print('check', check(), round(time.time() - t0, 1)); t0 = time.time()
        print(sample(0.3, 0), 's per sample', round(time.time() - t0, 1))
        sys.exit()
    res = {}
    for p in (0.1, 0.3, 0.5, 0.7):
        rs = [sample(p, s) for s in range(100)]
        res[p] = rs
        for k in 'AB':
            d = np.array([r[k]['delay'] for r in rs])
            print(f'p={p} probe {k}: delay {d.mean():.4f} +- {d.std()/10:.4f} max|{np.abs(d).max():.3f}| '
                  f'net {sorted({r[k]["net"] for r in rs})[:4]} median size {int(np.median([r[k]["size"] for r in rs]))}', flush=True)
    out = Path(__file__).resolve().parents[1] / 'runs' / 'D4'
    out.mkdir(parents=True, exist_ok=True)
    (out / 'delay.json').write_text(json.dumps(res))
    print('seconds', round(time.time() - t0))
