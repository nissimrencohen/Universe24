"""qca/PREREG_LOCAL_sound.md. usage: sound.py L p identity(0/1) T [seed]. One line; history in runs/sound/."""
import json, sys, time
from pathlib import Path
import p1w_search  # noqa: F401
import numpy as np
from d4_delay import step
from mindeg_lattice import S, T

KS = ((1, 0, 0), (0, 1, 1), (1, 1, 1))


def waves(L):
    g = np.indices((L, L, L))
    return [np.cos(2 * np.pi * sum(k[i] * g[i] for i in range(3)) / L).astype(np.float32) for k in KS]


if __name__ == '__main__':
    L, p, identity, steps = int(sys.argv[1]), float(sys.argv[2]), bool(int(sys.argv[3])), int(sys.argv[4])
    seed = int(sys.argv[5]) if len(sys.argv) > 5 else 1
    table = np.arange(256) if identity else T
    rng = np.random.default_rng(seed)
    W = waves(L)
    prob = p * (1 + 0.2 * sum(W))
    x = np.empty((48, L, L, L), np.uint8)
    for g in range(48):
        x[g] = rng.random((L, L, L)) < prob

    def modes():
        rho = x.sum(0, dtype=np.uint8).ravel()
        return [float(np.dot(w.ravel(), rho.astype(np.float32))) for w in W]

    out = Path(__file__).resolve().parents[1] / 'runs' / 'sound'
    out.mkdir(parents=True, exist_ok=True)
    f = out / f'L{L}_p{p}_i{int(identity)}_s{seed}.json'
    hist, t0, n0 = [modes()], time.time(), int(x.sum())
    for t in range(1, steps + 1):
        x = step(S(x, table), free=True)
        hist.append(modes())
        if t % 50 == 0 or t == steps:
            f.write_text(json.dumps(dict(L=L, p=p, identity=identity, seed=seed, hist=hist)))
    print(f'L={L} p={p} identity={int(identity)} steps={steps} number_conserved={int(x.sum()) == n0} s={time.time() - t0:.0f}')
