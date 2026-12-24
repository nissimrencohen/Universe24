"""PREREG_LOCAL_shear.md. Usage: p identity(0/1). One line."""
import json, os, sys, time
from pathlib import Path
import p1w_search  # noqa: F401
import numpy as np
from d4_delay import step, DISP
import mindeg as M
from mindeg_lattice import S, T

L, MODES = int(os.environ.get("SHEAR_L", 64)), ((1, 0, 1), (2, 1, 2), (0, 2, 4))      # (momentum axis, space axis, m)
COS = [np.cos(2 * np.pi * m * np.arange(L) / L) for _, _, m in MODES]
V = np.sign(DISP).astype(int)


def init(p, rng):
    x = np.empty((48, L, L, L), np.uint8)
    for g in range(48):
        q = np.ones((L, L, L))
        for (a, b, _), c in zip(MODES, COS):
            shape = [1, 1, 1]; shape[b] = L
            q = q + 0.3 * V[g, a] * c.reshape(shape)
        x[g] = rng.random((L, L, L)) < p * q
    return x


def modes(x):
    out = []
    for (a, b, _), c in zip(MODES, COS):
        axes = tuple(i + 1 for i in range(3) if i != b)
        line = x.sum(axes, dtype=np.int64)              # (48, L)
        out.append(float(V[:, a] @ (line @ c)))
    return out


if __name__ == '__main__':
    p, identity = float(sys.argv[1]), bool(int(sys.argv[2]))
    table = np.arange(256) if identity else T
    x = init(p, np.random.default_rng(int(sys.argv[3]) if len(sys.argv) > 3 else 11))
    hist, tau, t0 = [modes(x)], [None] * 3, time.time()
    for t in range(1, int(os.environ.get("SHEAR_T", 3000)) + 1):
        x = step(S(x, table), free=True)
        hist.append(modes(x))
        for i in range(3):
            r, prev = hist[-1][i] / hist[0][i], hist[-2][i] / hist[0][i]
            if tau[i] is None and r < 0.5:
                tau[i] = t - 1 + (prev - 0.5) / (prev - r)
        if all(tau) and t >= 2 * max(tau):
            break
    z = float(np.polyfit(np.log([L / (2 * np.pi * m) for _, _, m in MODES]), np.log(tau), 1)[0]) if all(tau) else None
    out = Path(__file__).resolve().parents[1] / 'runs' / 'shear'
    out.mkdir(parents=True, exist_ok=True)
    (out / f'L{L}_p{p}_i{int(identity)}{"_s" + sys.argv[3] if len(sys.argv) > 3 else ""}.json').write_text(json.dumps(dict(tau=tau, z=z, hist=hist)))
    print(f'L={L} p={p} identity={int(identity)} tau={[round(v, 1) if v else None for v in tau]} z={z and round(z, 3)} steps={len(hist) - 1} s={time.time() - t0:.0f}')
