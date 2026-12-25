"""Exact version of mom3_block12 at degree 3: branch and bound with integer dual bounds (mom3_exact/bb2.node)."""
import sys, itertools
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent / 'mom3_exact'))
import numpy as np
from scipy.linalg import qr
import p1w_search  # noqa: F401
import mom3_block12 as B
from bb2 import node
def prep(deg, conserve):
    T = [c for k in range(1, deg+1) for c in itertools.combinations(range(12), k)]
    masks = np.array([sum(1 << p for p in c) for c in T])
    L = ((masks[None, :] & B.words[:, None]) == masks[None, :]).astype(np.int64); l0 = B.words & 1    # f = x_0 + L c
    A = np.vstack([sum(B.W[a][r]*L[B.PULL[:, a]] for a in range(12)) for r in conserve])
    want = np.concatenate([sum(B.W[a][r]*(((B.words >> a) & 1) - l0[B.PULL[:, a]]) for a in range(12)) for r in conserve])
    assert not want.any()                                                  # identity conserves
    A = np.unique(A, axis=0)
    _, R, piv = qr(A.T.astype(float), mode='economic', pivoting=True)
    d = np.abs(np.diag(R)); A = A[piv[:int((d > 1e-8*d[0]).sum())]]
    cnt = np.zeros(1 << 12, np.int64)
    classes = {}
    for a in range(12): classes.setdefault(B.mom[a], []).append(a)
    for w in range(1 << 12):
        if bin(w).count('1') <= deg:
            for outs in classes.values():
                if not any(w >> a & 1 for a in outs):
                    for a in outs: cnt[B.PULL[w, a]] += 1
    cmax = np.array([2**(len(c)-1) for c in T]); cmax[[i for i, c in enumerate(T) if c == (0,)]] = 2
    return A, cnt@L, L, l0, cmax, int(cnt@l0)
def bb(deg=3, conserve=(0, 1, 2, 3), maxnodes=20000):
    A, g, L, l0, cmax, const = prep(deg, conserve); assert const == 0
    N = len(l0); stack = [(np.zeros(N, np.int64), np.ones(N, np.int64))]; nn = 0
    act0 = np.array([bin(v).count('1') <= 2 for v in range(N)])
    while stack:
        lo, hi = stack.pop(); nn += 1
        if nn > maxnodes: return 'cap', nn
        k, v = node((A, g, L, l0, cmax), lo, hi, act0)
        if k == 'fail': return 'certificate failed', nn
        if k == 'branch':
            y, val = v; frac = np.minimum(y, 1-y); frac[lo == hi] = -1
            j = int(np.argmax(frac))
            if frac[j] < 1e-6: return f'exchange found, value {val:.0f}', nn
            for b in (0, 1):
                l = lo.copy(); h = hi.copy(); l[j] = h[j] = b; stack.append((l, h))
    return 'proved: no exchange', nn
if __name__ == '__main__':
    print('momentum conserved, degree <= 3:', *bb())
