"""E-check: long random histories for repeated queries, the exact 24-state chain, and a direct simulation."""
import random, numpy as np, gates as G, sys
src = open('tag_recollision.py').read(); exec(src[:src.index('D = int(sys.argv[1])')])
idx = {r: i for i, r in enumerate(reps)}
B = [[((0, 0, 0), r)] for r in reps]
for r in reps:
    c = ((0, 0, 0), r)
    for k in range(3): c = back(c); B[idx[r]].append(c)
def lab(c, t):                                         # free^-t, using free^-3 = translation
    x, r = c; row = B[idx[r]]; n, m = divmod(t, 3); (o, rr), (p, _) = row[m], row[3]
    assert p is not None
    return (tuple(a+b+n*v for a, b, v in zip(x, o, B[idx[r]][3][0])), rr)
assert all(B[i][3][1] == r for i, r in enumerate(reps))
assert all(lab(((1, 2, 3), r), t) == label(((1, 2, 3), r), t) for r in reps for t in range(12))
rng = random.Random(0); T = 600
for q in (0.1, 0.36, 0.75, 0.96, 0.99):
    repeats = 0; msd = 0.0; N = 1500
    for n in range(N):
        r = rng.choice(reps); c = ((0, 0, 0), r); env = {lab(c, 0): True}; again = 0
        for t in range(T):
            mu = lab(partner(c), t)
            if mu in env: again += 1
            else: env[mu] = rng.random() < q
            c = turn(c) if env[mu] else free(c)
        repeats += again > 0; msd += sum(v*v for v in c[0])
    P = np.zeros((24, 24)); n_ = np.array([G.F[r] for r in reps], float)
    fr = [idx[free(((0, 0, 0), r))[1]] for r in reps]
    for i, r in enumerate(reps):
        P[i, idx[turn(((0, 0, 0), r))[1]]] += q; P[i, fr[i]] += 1-q
    v = (1-q)*n_
    Z = np.linalg.pinv(np.eye(24)-P) @ v                                # two closed classes of 12
    X = sum((1-q)*np.outer(n_[i], Z[fr[i]]) for i in range(24))/24
    C_ = (1-q)*np.eye(3)/3 + X + X.T
    print(f'q={q:<5} histories with a repeat {repeats}/{N}  D_chain={np.trace(C_)/6:.6g}  D_sim(t={T})={msd/N/6/T:.4g}  C diag {np.diag(C_).round(6)} max offdiag {np.abs(C_-np.diag(np.diag(C_))).max():.1e}')
