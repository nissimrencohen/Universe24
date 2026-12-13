"""T4 (PREREG_TOP5_cloud.md): HaPPY holographic code on the {5,4} tiling, stabilizer (GF(2), sign-free) simulation.

Usage: python t4_happy.py [layers]   -> runs/T4_happy/result_L{layers}.json
"""
import json
import sys
import time
from pathlib import Path

import numpy as np

OUT = Path(__file__).resolve().parents[1] / 'runs' / 'T4_happy'


def log(*a):
    print(time.strftime('%H:%M:%S'), *a, flush=True)


# ---------------- {5,4} tiling in the Poincare disk ----------------
def central_pentagon():
    R = np.arccosh(1 / np.tan(np.pi / 5) / np.tan(np.pi / 4))
    r = np.tanh(R / 2)
    return [r * np.exp(2j * np.pi * k / 5) for k in range(5)]


def reflect(z, a, b):
    """reflection of z in the hyperbolic line through a, b (circle orthogonal to the unit circle)."""
    a2 = a / abs(a) ** 2
    # circumcentre of a, b, a2
    ax, ay, bx, by, cx, cy = a.real, a.imag, b.real, b.imag, a2.real, a2.imag
    d = 2 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
    if abs(d) < 1e-14:                                   # line through the origin: Euclidean reflection
        u = (b - a) / abs(b - a)
        return a + u * u * np.conj(z - a)
    ux = ((ax * ax + ay * ay) * (by - cy) + (bx * bx + by * by) * (cy - ay) + (cx * cx + cy * cy) * (ay - by)) / d
    uy = ((ax * ax + ay * ay) * (cx - bx) + (bx * bx + by * by) * (ax - cx) + (cx * cx + cy * cy) * (bx - ax)) / d
    c = ux + 1j * uy
    rho2 = abs(a - c) ** 2
    return c + rho2 / np.conj(z - c)


def key(z):
    return (round(z.real, 7), round(z.imag, 7))


def tiling(layers):
    t0 = central_pentagon()
    tiles = {frozenset(map(key, t0)): t0}
    frontier = [t0]
    for _ in range(2 * layers + 1):                      # edge-reflection BFS, deep enough to contain vertex layers
        nf = []
        for t in frontier:
            for i in range(5):
                a, b = t[i], t[(i + 1) % 5]
                tn = [reflect(z, a, b) for z in t][::-1]
                k = frozenset(map(key, tn))
                if k not in tiles and max(abs(z) for z in tn) < 0.999999:
                    tiles[k] = tn; nf.append(tn)
        frontier = nf
    sel = [t0]; selk = {frozenset(map(key, t0))}
    verts = set(map(key, t0))
    for _ in range(layers):
        add = [(k, t) for k, t in tiles.items() if k not in selk and (k & verts)]
        for k, t in add:
            sel.append(t); selk.add(k)
        verts = set().union(*selk)
    return sel


# ---------------- stabilizer tableau (sign-free) ----------------
FIVE = ['XZZXI', 'IXZZX', 'XIXZZ', 'ZXIXZ']


def pauli_row(s, n, qubits):
    r = np.zeros(2 * n, np.uint8)
    for ch, q in zip(s, qubits):
        if ch in 'XY':
            r[q] = 1
        if ch in 'ZY':
            r[n + q] = 1
    return r


def sym(G, P, n):
    return (G[:, :n] @ P[n:] + G[:, n:] @ P[:n]) % 2


def measure(G, P, n):
    anti = np.where(sym(G, P, n) == 1)[0]
    if len(anti) == 0:
        return G, None
    r0 = anti[0]
    for r in anti[1:]:
        G[r] ^= G[r0]
    G[r0] = P
    return G, r0


def remove(G, n, qs, rows):
    """rows: the measured generators supported only on qs; clear qs from every other row with them, then drop."""
    assert all(r is not None for r in rows)
    cols = list(qs) + [n + q for q in qs]
    keep = [r for r in range(G.shape[0]) if r not in rows]
    for r in keep:
        for d in rows:                                   # pattern (x,x,z,z) or (z): XOR the matching generator
            for _ in range(2):
                cand = G[r] ^ G[d]
                if cand[cols].sum() < G[r, cols].sum():
                    G[r] = cand
        assert not G[r, cols].any(), 'cleaning failed'
    G = G[keep]
    m = [q for q in range(n) if q not in qs]
    return G[:, m + [n + q for q in m]], n - len(qs)


def rank2(M):
    M = M.copy(); r = 0
    rows, cols = M.shape
    for c in range(cols):
        p = np.where(M[r:, c])[0]
        if len(p) == 0:
            continue
        p = p[0] + r
        M[[r, p]] = M[[p, r]]
        nz = np.where(M[:, c])[0]
        nz = nz[nz != r]
        M[nz] ^= M[r]
        r += 1
        if r == rows:
            break
    return r


def entropy(G, n, A):
    A = list(A)
    return rank2(G[:, A + [n + q for q in A]]) - len(A)


# ---------------- network ----------------
def build(layers, project_bulk):
    tiles = tiling(layers)
    T = len(tiles)
    n = 6 * T
    G = np.zeros((n, 2 * n), np.uint8)
    edges = {}
    for t, P in enumerate(tiles):
        q = list(range(6 * t, 6 * t + 6))
        rows = [pauli_row(x + 'I', n, q) for x in FIVE] + [pauli_row('XXXXXX', n, q), pauli_row('ZZZZZZ', n, q)]
        G[6 * t:6 * t + 6] = rows
        for i in range(5):
            k = frozenset([key(P[i]), key(P[(i + 1) % 5])])
            edges.setdefault(k, []).append((t, 6 * t + i, (P[i] + P[(i + 1) % 5]) / 2))
    internal = [v for v in edges.values() if len(v) == 2]
    dangling = [v[0] for v in edges.values() if len(v) == 1]
    label = list(range(n))                                   # current column -> original leg
    tile_adj = [(a[0], b[0]) for a, b in internal]
    for a, b in internal:
        qa, qb = label.index(a[1]), label.index(b[1])
        G, ra = measure(G, pauli_row('XX', n, [qa, qb]), n)
        G, rb = measure(G, pauli_row('ZZ', n, [qa, qb]), n)
        G, n = remove(G, n, [qa, qb], [ra, rb])
        label = [l for l in label if l not in (a[1], b[1])]
    bulk = [6 * t + 5 for t in range(T)]
    if project_bulk:
        for bq in bulk:
            q = label.index(bq)
            G, r = measure(G, pauli_row('Z', n, [q]), n)
            G, n = remove(G, n, [q], [r])
            label = [l for l in label if l != bq]
    dangling.sort(key=lambda v: np.angle(v[2]))
    bnd = [label.index(v[1]) for v in dangling]
    btile = [v[0] for v in dangling]
    bulkcols = [label.index(bq) for bq in bulk] if not project_bulk else []
    assert G.shape[0] == n and rank2(G) == n
    return G, n, bnd, btile, tile_adj, T, bulkcols


# ---------------- min cut ----------------
def mincut(T, tile_adj, btile, inA):
    S, K = T, T + 1
    cap = {}
    def add(u, v, c):
        cap[(u, v)] = cap.get((u, v), 0) + c
        cap.setdefault((v, u), 0)
    for a, b in tile_adj:
        add(a, b, 1); add(b, a, 1)
    for i, t in enumerate(btile):
        if inA[i]:
            add(S, t, 1)
        else:
            add(t, K, 1)
    adj = {}
    for (u, v) in cap:
        adj.setdefault(u, []).append(v)
    flow = 0
    while True:
        par = {S: None}; q = [S]
        while q and K not in par:
            u = q.pop(0)
            for v in adj.get(u, []):
                if v not in par and cap[(u, v)] > 0:
                    par[v] = u; q.append(v)
        if K not in par:
            return flow
        v = K
        while par[v] is not None:
            u = par[v]; cap[(u, v)] -= 1; cap[(v, u)] += 1; v = u
        flow += 1


def main(layers):
    OUT.mkdir(parents=True, exist_ok=True)
    G, n, bnd, btile, adj, T, _ = build(layers, True)
    nb = len(bnd)
    log('tiles', T, 'boundary qubits', nb, 'internal edges', len(adj))
    # perfect-tensor check (single tile, Choi 6-leg): every 3|3 cut has S = 3
    import itertools
    Gt = np.array([pauli_row(x + 'I', 6, range(6)) for x in FIVE] + [pauli_row('XXXXXX', 6, range(6)), pauli_row('ZZZZZZ', 6, range(6))])
    perfect = all(entropy(Gt, 6, list(c)) == 3 for c in itertools.combinations(range(6), 3))
    viol = 0; impure = 0
    ok = tot = 0; worst = []
    for L in range(1, nb):
        for s in range(nb):
            A = [(s + j) % nb for j in range(L)]
            inA = np.zeros(nb, bool); inA[A] = True
            SA = entropy(G, n, [bnd[i] for i in A]); mc = mincut(T, adj, btile, inA)
            tot += 1; ok += SA == mc; viol += SA > mc
            impure += SA != entropy(G, n, [bnd[i] for i in range(nb) if not inA[i]])
            if SA != mc and len(worst) < 10:
                worst.append((L, s, int(SA), int(mc)))
    rng = np.random.default_rng(0); okd = totd = 0
    for _ in range(2000):
        L1, L2 = rng.integers(1, nb // 3, 2); s1 = rng.integers(nb); g = rng.integers(1, nb - L1 - L2)
        A = sorted({(s1 + j) % nb for j in range(L1)} | {(s1 + L1 + g + j) % nb for j in range(L2)})
        inA = np.zeros(nb, bool); inA[A] = True
        SA = entropy(G, n, [bnd[i] for i in A]); mc = mincut(T, adj, btile, inA)
        totd += 1; okd += SA == mc; viol += SA > mc
    log('perfect', perfect, 'S>mincut violations', viol, 'impure', impure, 'connected RT', ok, '/', tot, 'disconnected', okd, '/', totd)
    # erasure map (Choi: bulk kept)
    G2, n2, bnd2, _, _, _, bulk2 = build(layers, False)
    erase = []
    for t, bq in enumerate(bulk2):
        found = None
        for L in range(1, nb + 1):
            for s in range(nb):
                A = [bnd2[(s + j) % nb] for j in range(L)]
                I = 1 + entropy(G2, n2, A) - entropy(G2, n2, A + [bq])
                if I == 2:
                    found = L; break
            if found:
                break
        erase.append(found)
    log('erasure min interval per bulk qubit (tile 0 = centre)', erase[:12], '... n =', nb)
    res = {'perfect_tensor': perfect, 'S_gt_mincut': int(viol), 'impure': int(impure), 'layers': layers, 'tiles': T, 'boundary': nb, 'connected_ok': int(ok), 'connected_total': tot,
           'connected_mismatch_examples': worst, 'disconnected_ok': int(okd), 'disconnected_total': totd,
           'erasure_min_interval': erase}
    (OUT / f'result_L{layers}.json').write_text(json.dumps(res, indent=1) + '\n')


if __name__ == '__main__':
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 2)
