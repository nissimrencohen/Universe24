"""PREREG_LOCAL_mindegree.md. One line per degree."""
import itertools, json, sys, time
from pathlib import Path
import p1w_search  # noqa: F401
HERE = Path(__file__).resolve().parents[1] / 'runs' / 'momentum_local'
sys.path.insert(0, str(HERE))
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
import momentum_gate as m

V = [i for i, l in enumerate(m.labels) if l[0] == 0]
assert len(V) == 8
K = [a for a in range(16) if m.PERM[a][V[0]] in V]
G8 = [[V.index(int(m.PERM[a][v])) for v in V] for a in K]                 # bit i -> bit g[i]
assert len(G8) == 8
W = range(256)
bit = np.array([[(w >> i) & 1 for i in range(8)] for w in W])
act = np.array([[sum(int(bit[w, i]) << g[i] for i in range(8)) for w in W] for g in G8])
P = [tuple(int(v) for v in m.P[v]) for v in V]
inv = [(int(bit[w].sum()), tuple(sum(bit[w, i] * P[i][j] for i in range(8)) for j in range(3))) for w in W]
assert all(inv[act[a, w]] == (inv[w][0], tuple(m.rot(m.STAB[K[a]], inv[w][1]))) for a in range(8) for w in W)
reps = sorted({int(act[:, w].min()) for w in W})
stab = {w: {a for a in range(8) if act[a, w] == w} for w in W}
CHOICE = [(r, t) for r in reps for t in W if inv[t] == inv[r] and stab[r] <= stab[t]]
IMG = np.zeros((256, 256, len(CHOICE)))                                  # IMG[w, t, c] = 1 if choice c sends w to t
for c, (r, t) in enumerate(CHOICE):
    for a in range(8):
        IMG[act[a, r], act[a, t], c] = 1
IMG = (IMG > 0).astype(float)
ONE = np.stack([IMG[act[0, r]].sum(0) for r in reps])                     # each orbit gets one image
HIT = IMG.sum(0)                                                          # each word is hit once
Y0 = (bit[:, 0][None, :, None] * IMG).sum(1)                              # output bit 0 of word w
MOB = np.array([[(-1) ** bin(s ^ u).count('1') if u | s == s else 0 for u in W] for s in W], float)
pair = [i for i in range(8) if P[i] == P[0]]
assert len(pair) == 2
empty = bit[:, pair].sum(1) == 0
occ = (bit[:, pair].max(1) * 0)


def degree(table):
    """integer multilinear degree of a function on 8 bits."""
    co = MOB @ table
    return max([bin(s).count('1') for s in W if abs(co[s]) > 1e-9], default=0)


def solve(d, limit):
    high = [s for s in W if bin(s).count('1') > d]
    cons = [LinearConstraint(ONE, 1, 1), LinearConstraint(HIT, 1, 1)]
    if high:
        rhs = MOB[high] @ bit[:, 0]
        cons.append(LinearConstraint(MOB[high] @ Y0, rhs, rhs))
    fill = Y0[empty].sum(0)
    cons.append(LinearConstraint(fill[None], 1, np.inf))                  # demand that b moves
    res = milp(np.zeros(len(CHOICE)), integrality=np.ones(len(CHOICE)), bounds=Bounds(0, 1), constraints=cons,
               options={'time_limit': limit})
    if res.status == 2:
        return 'none', None
    if res.x is None:
        return 'undecided', None
    x = np.rint(res.x)
    T = (IMG @ x).argmax(1)
    return 'found', T


def verify(T):
    ok = sorted(T) == list(W)
    ok &= all(T[act[a, w]] == act[a, T[w]] for a in range(8) for w in W)
    ok &= all(inv[T[w]] == inv[w] for w in W)
    inverse = np.argsort(T)
    deg = max(degree((bit[T, i] - bit[:, i]).astype(float)) for i in range(8))
    ideg = max(degree((bit[inverse, i] - bit[:, i]).astype(float)) for i in range(8))
    classes = {p: [i for i in range(8) if P[i] == p] for p in set(P)}
    moved = sum(any(bit[w, c].max() != bit[T[w], c].max() for c in classes.values()) for w in W)
    return dict(ok=bool(ok), degree=deg, inverse_degree=ideg, words_changing_b=moved,
                words_changed=int((T != np.arange(256)).sum()))


if __name__ == '__main__':
    t0 = time.time()
    print(f'choices={len(CHOICE)} orbits={len(reps)}', flush=True)
    for d in range(3, 9):
        t = time.time()
        key, T = solve(d, 200)
        rep = verify(T) if T is not None else {}
        print(f'd<={d} {key} {rep} s={time.time() - t:.0f}', flush=True)
        if key == 'found':
            (HERE / 'mindeg.json').write_text(json.dumps(dict(d=d, T=[int(v) for v in T], **rep)))
            break
        if time.time() - t0 > 900:
            break
