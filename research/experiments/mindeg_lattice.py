"""F_S = free step after S (S = the degree-5 one-end map on every (site, frame) end). Prints one line."""
import json
from pathlib import Path
import p1w_search  # noqa: F401
import numpy as np
from universe24 import model as U
from d4_delay import step, pair_or, DISP, TAB
import mindeg as M

T = np.array(json.loads((M.HERE / 'mindeg.json').read_text())['T'])
base = [M.m.labels[v][1] for v in M.V]                    # the 8 channels of the +x end, in bit order
ENDS = []
for d in sorted(set(U.FRAMES)):
    k = next(k for k in range(48) if M.m.rot(k, (1, 0, 0)) == d)
    ENDS.append([TAB[k][g] for g in base])
assert sorted(sum(ENDS, [])) == list(range(48))


def S(x, table):
    y = np.empty_like(x)
    for ch in ENDS:
        w = sum(x[g].astype(int) << i for i, g in enumerate(ch))
        v = table[w]
        for i, g in enumerate(ch):
            y[g] = (v >> i) & 1
    return y


def P(x):
    return (x.reshape(48, -1).sum(1)[:, None] * DISP).sum(0)


rng = np.random.default_rng(2)
n = bad_P = bad_N = bad_rev = b_not_free = 0
inv_free = None
for L in (3, 4, 5):
    for _ in range(10):
        x = (rng.random((48, L, L, L)) < rng.random()).astype(np.uint8)
        b = pair_or(x)
        for t in range(3 * L):
            y = step(S(x, T), free=True)
            b = step(b, free=True)
            n += 1
            bad_P += not np.allclose(P(y), P(x))
            bad_N += y.sum() != x.sum()
            b_not_free += not np.array_equal(pair_or(y), b)
            x = y
        # reversibility of one update: undo free step, then S^-1
        z = step(S(x, T), free=True)
        back = z
        for _ in range(1):
            u = back
            for _ in range(10 ** 6):
                v = step(u, free=True)
                if np.array_equal(v, back):
                    break
                u = v
            bad_rev += not np.array_equal(S(u, np.argsort(T)), x)
print(f'updates={n} P_not_conserved={bad_P} N_not_conserved={bad_N} b_not_free={b_not_free} reversal_failures={bad_rev}')
