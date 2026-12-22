"""G1b: relaxation of the d = double-occupancy Fourier modes. Usage: p free(0/1) [T]."""
import sys, time, json
from pathlib import Path
import p1w_search  # noqa: F401  (EcoQoS opt-out, 1 thread)
import numpy as np
from d4_delay import step, check, TAB, Z

L, A0, MODES = 64, 0.15, (1, 2, 4)
ZG = [TAB[Z][g] for g in range(48)]
PAIRS = [g for g in range(48) if g < ZG[g]]
assert len(PAIRS) == 24


def cosines():
    c = [np.cos(2 * np.pi * m * np.arange(L) / L) for m in MODES]
    return c[0][:, None, None], c[1][None, :, None], c[2][None, None, :]


def init(p, rng):
    pb = 1 - (1 - p) ** 2
    q0 = p * p / pb
    q = q0 * (1 + A0 * sum(cosines()))
    assert q.max() <= 1
    x = np.zeros((48, L, L, L), np.uint8)
    for g in PAIRS:
        b = rng.random((L,) * 3) < pb
        d = b & (rng.random((L,) * 3) < q)
        first = rng.random((L,) * 3) < 0.5
        x[g] = d | (b & ~d & first)
        x[ZG[g]] = d | (b & ~d & ~first)
    return x


def modes(x):
    d = sum((x[g] & x[ZG[g]]).astype(np.int32) for g in PAIRS)
    s = (d.sum((1, 2)), d.sum((0, 2)), d.sum((0, 1)))
    return [float(v @ c.ravel()) for v, c in zip(s, cosines())], int(d.sum())


if __name__ == '__main__':
    p, free, T = float(sys.argv[1]), bool(int(sys.argv[2])), int(sys.argv[3]) if len(sys.argv) > 3 else 300
    check(3)
    x = init(p, np.random.default_rng(11))
    a, total = modes(x)
    hist, t0 = [a], time.time()
    out = Path(__file__).parents[1] / 'runs' / 'G1b'
    out.mkdir(parents=True, exist_ok=True)
    tau = [None] * 3
    for t in range(1, T + 1):
        x = step(x, free)
        a, n = modes(x)
        assert n == total, 'd not conserved'
        hist.append(a)
        for i in range(3):
            r, prev = a[i] / hist[0][i], hist[-2][i] / hist[0][i]
            if tau[i] is None and r < 0.5:
                tau[i] = t - 1 + (prev - 0.5) / (prev - r)
        if all(tau) and t >= 2 * max(tau):
            break
        if t % 10 == 0 or t == T:
            (out / f'p{p}_f{int(free)}.json').write_text(json.dumps({'tau': tau, 'hist': hist}))
    z = None
    if all(tau):
        k = 2 * np.pi * np.array(MODES) / L
        z = float(np.polyfit(np.log(1 / k), np.log(tau), 1)[0])
    (out / f'p{p}_f{int(free)}.json').write_text(json.dumps({'tau': tau, 'z': z, 'hist': hist}))
    print(f'p={p} free={int(free)} tau={[round(v, 1) if v else None for v in tau]} z={z and round(z, 3)} steps={len(hist)-1} s={time.time()-t0:.0f}')
