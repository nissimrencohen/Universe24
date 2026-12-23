"""Boolean points of each junta nullspace; test bijectivity and real exchange (PREREG_momentum.md)."""
import itertools, sys, time, numpy as np
import momentum_gate as m, momentum_junta as J
D = [(s, tuple(m.rot(g, (1,1,1)))) for s, g in m.labels]
def boolean_points(V):
    cols, B = J.null(V)
    d = B.shape[1]
    if d == 0: return []
    n = len(V); pts = np.array([[(w >> i) & 1 for i in range(n)] for w in range(1 << n)])
    pos = {v: i for i, v in enumerate(V)}
    E = np.stack([pts[:, [pos[v] for v in J.monos[c]]].prod(1) if J.monos[c] else np.ones(1 << n) for c in cols], 1) @ B
    w0 = pts[:, pos[0]]
    # pick d independent rows (greedy), then depth-first over their two allowed values, pruning on determined rows
    piv, Q = [], np.zeros((0, d))
    for r in range(1 << n):
        v = E[r] - Q.T @ (Q @ E[r])
        if np.linalg.norm(v) > 1e-7:
            piv.append(r); Q = np.vstack([Q, v/np.linalg.norm(v)])
            if len(piv) == d: break
    T = E @ np.linalg.inv(E[piv])          # every row as a combination of the pivot values
    last = np.array([max((i for i in range(d) if abs(T[r, i]) > 1e-7), default=0) for r in range(1 << n)])
    rows = [np.where(last == i)[0] for i in range(d)]
    out = []; x = np.zeros(d)
    def dfs(i):
        if i == d:
            out.append(np.rint(T @ x).astype(int)); return
        for val in (-w0[piv[i]], 1 - w0[piv[i]]):
            x[i] = val
            y = T[rows[i]][:, :i+1] @ x[:i+1] + w0[rows[i]]
            if np.all((np.abs(y) < 1e-6) | (np.abs(y-1) < 1e-6)): dfs(i+1)
        x[i] = 0
    dfs(0)
    return [o for o in out if o.any()]
words = np.arange(1 << 16); bit = (words[:, None] >> np.arange(16)) & 1
def full(V, delta):
    """S on all 16 bits from D_0 supported on V."""
    S = bit.copy()
    for a in range(16):
        c = m.PERM[a][0]
        sub = sum(bit[:, m.PERM[a][v]] << i for i, v in enumerate(V))
        S[:, c] += delta[sub]
    return (S << np.arange(16)).sum(1), S
def classify(V, delta):
    img, S = full(V, delta)
    assert ((S == 0) | (S == 1)).all()
    bij = len(np.unique(img)) == 1 << 16
    classes = sorted(set(D)); occ = np.array([[D[i] == c for i in range(16)] for c in classes], int)
    return bij, bool((S @ occ.T != bit @ occ.T).any())
if __name__ == '__main__':
    seen = set(); t0 = time.time()
    for size in range(int(sys.argv[2]), int(sys.argv[1]) + 1):
        tally = dict(points=0, bijective=0, real=0)
        for V in itertools.combinations(range(16), size):
            if 0 not in V: continue
            for delta in boolean_points(V):
                key = np.packbits(full(V, delta)[1].astype(np.uint8)).tobytes()
                if key in seen: continue
                seen.add(key); tally['points'] += 1
                bij, real = classify(V, delta)
                tally['bijective'] += bij; tally['real'] += bij and real
                if bij and real: np.savez(f'../runs/momentum/hit_{size}_{tally["real"]}.npz', V=V, delta=delta)
            if time.time() - t0 > 5400: print('TIME CAP'); sys.exit()
        print(size, tally, f'{time.time()-t0:.0f}s', flush=True)
