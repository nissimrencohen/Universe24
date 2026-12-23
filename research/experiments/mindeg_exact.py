"""Exhaustive check of 'no map of degree <= 4': enumerate every covariant conserving bijection, fibre by fibre."""
import itertools, math, collections
import numpy as np
import mindeg as M

fib = collections.defaultdict(list)
for r in M.reps:
    fib[frozenset(M.inv[M.act[a, r]] for a in range(8))].append(r)
per = []                                  # for each fibre: all equivariant bijections as dict word -> word
for key, reps in fib.items():
    words = [w for w in M.W if M.inv[w] in key]
    opts = [[t for t in words if M.inv[t] == M.inv[r] and M.stab[r] <= M.stab[t]] for r in reps]
    maps = []
    for imgs in itertools.product(*opts):
        T = {int(M.act[a, r]): int(M.act[a, t]) for r, t in zip(reps, imgs) for a in range(8)}
        if len(set(T.values())) == len(words):
            maps.append(T)
    per.append((words, maps))
sizes = [len(mp) for _, mp in per]
total = math.prod(sizes)
nt = [(w, mp) for w, mp in per if len(mp) > 1]
# linear test: delta = sum over fibres of one vector each; high-degree coefficients must cancel
high = [s for s in M.W if bin(s).count('1') > 4]
H = M.MOB[high]
vecs = []
for words, maps in nt:
    V = []
    for T in maps:
        D = np.zeros((256, 8))
        for w in words:
            D[w] = M.bit[T[w]] - M.bit[w]
        V.append(np.rint(H @ D).astype(np.int32).ravel())
    vecs.append(np.array(V))
print(f'fibres={len(per)} nontrivial={len(nt)} sizes={sorted(len(m) for _, m in nt)} total={total:.3g}')
# meet in the middle
def sums(group):
    out = np.zeros((1, vecs[0].shape[1]), np.int32)
    for V in group:
        out = (out[:, None, :] + V[None, :, :]).reshape(-1, V.shape[1])
    return out
order = sorted(range(len(vecs)), key=lambda i: -len(vecs[i]))
A, B, sa, sb = [], [], 1, 1
for i in order:
    if sa <= sb: A.append(vecs[i]); sa *= len(vecs[i])
    else: B.append(vecs[i]); sb *= len(vecs[i])
if max(sa, sb) > 2_000_000:
    print('too large', sa, sb)
else:
    keys = collections.Counter(r.tobytes() for r in sums(A))
    hits = sum(keys.get((-r).tobytes(), 0) for r in sums(B))
    print(f'maps with degree<=4: {hits} of {total:.0f} (identity is one)')
