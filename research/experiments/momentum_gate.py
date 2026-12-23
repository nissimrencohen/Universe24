"""Degree-3, covariant, N- and P-conserving edge permutations (PREREG_momentum.md)."""
import itertools, sys, numpy as np
from universe24 import model as M
from universe24.algebra.group_2o import group
G = group(); TAB = G.multiplication
def rot(k, v): return tuple(sum(G.rotations[k][i][j]*v[j] for j in range(3)) for i in range(3))
EX = (1, 0, 0)
labels = [(s, g) for s in (0, 1) for g in range(48) if M.FRAMES[g] == (EX if s == 0 else (-1, 0, 0))]
idx = {l: i for i, l in enumerate(labels)}
P = np.array([rot(g, (1, 1, 1)) for _, g in labels])
STAB = [k for k in range(48) if rot(k, EX) in (EX, (-1, 0, 0))]
def act(k, lab):
    s, g = lab; h = TAB[k][g]
    return (s if rot(k, EX) == EX else 1 - s, h)
PERM = np.array([[idx[act(k, l)] for l in labels] for k in STAB])   # PERM[k][i] = image of bit i
assert len(labels) == 16 and len(STAB) == 16 and sorted(PERM[:, 0]) == list(range(16))
assert all(tuple(P[PERM[a][i]]) == rot(k, tuple(P[i])) for a, k in enumerate(STAB) for i in range(16))
assert all(tuple(rot(TAB[g][M.TURN], (1, 1, 1))) == tuple(rot(g, (1, 1, 1))) for g in range(48))

def nullspace():
    words = np.arange(1 << 16)
    bit = ((words[:, None] >> np.arange(16)) & 1).astype(np.int8)
    images = np.stack([(bit[:, PERM[a]].astype(np.int64) << np.arange(16)).sum(1) for a in range(16)])
    reps = np.unique(images.min(0))                         # one word per orbit
    monos = [m for d in range(4) for m in itertools.combinations(range(16), d)]
    # equivariance: D_{k.0}(w) = D_0(k^-1 w), and (k^-1 w)_i = w_{PERM[k][i]}
    gram = np.zeros((len(monos), len(monos)))
    cols_bits = [PERM[a][0] for a in range(16)]
    for start in range(0, len(reps), 512):
        W = bit[reps[start:start+512]]
        A = np.zeros((len(W), 4, len(monos)))
        for a in range(16):
            V = W[:, PERM[a]]
            ev = np.stack([V[:, list(m)].prod(1) if m else np.ones(len(W)) for m in monos], 1)
            weight = np.concatenate([[1], P[cols_bits[a]]])
            A += ev[:, None, :] * weight[None, :, None]
        A = A.reshape(-1, len(monos)); gram += A.T @ A
    val, vec = np.linalg.eigh(gram)
    null = vec[:, val < 1e-7 * val.max()]
    return monos, bit, null, val

if __name__ == '__main__':
    monos, bit, null, val = nullspace()
    np.savez('../runs/momentum/null.npz', null=null)
    d = null.shape[1]
    print(f'reps ok, unknowns {len(monos)}, nullspace {d}, smallest nonzero eig {val[d]:.3g}')

def block_swaps():
    """All 4-bit controlled swaps {a,b}<->{c,d} whose covariant images are bit-disjoint or identical."""
    D = [(s, rot(g, EX) if False else tuple(rot(g, (1, 1, 1)))) for s, g in labels]   # (site, direction)
    found = []
    for q in itertools.combinations(range(16), 4):
        a = q[0]
        for b in q[1:]:
            pair = frozenset((a, b)); other = frozenset(q) - pair
            if not (P[list(pair)].sum(0) == P[list(other)].sum(0)).all(): continue
            if sorted(D[i] for i in pair) == sorted(D[i] for i in other): continue   # lift-only
            orbit = {frozenset((frozenset(int(PERM[k][i]) for i in pair), frozenset(int(PERM[k][i]) for i in other))) for k in range(16)}
            blocks = [frozenset().union(*inst) for inst in orbit]
            if all(x == y or not x & y for x in blocks for y in blocks) and len(set(blocks)) == len(orbit):
                found.append(tuple(sorted(orbit, key=str)))
    return sorted(set(found), key=str)
