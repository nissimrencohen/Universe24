"""Positive control for deg5.cpp: random covariant reversible number-conserving gates on the 16-slot block."""
import io, contextlib, random, itertools
import numpy as np
with contextlib.redirect_stdout(io.StringIO()):
    import deg4_full as D
rng = random.Random(7)
orbits = {}
for k in (2, 3):
    seen = set()
    for c in itertools.combinations(range(16), k):
        w = sum(1 << i for i in c)
        if w not in seen:
            seen |= {D.rot(g, w) for g in range(16)}
            stab = tuple(g for g in range(16) if D.rot(g, w) == w); orbits.setdefault((k, stab), []).append(w)
G = []
for _ in range(288):
    img = np.arange(1 << 16)
    for (k, stab), reps in orbits.items():
        words = [sum(1 << i for i in c) for c in itertools.combinations(range(16), k)]
        fixed = [w for w in words if tuple(g for g in range(16) if D.rot(g, w) == w) == stab]
        tg = rng.sample(reps, len(reps))
        for r, t in zip(reps, tg):
            opts = [v for v in {D.rot(g, t) for g in range(16)} if all(D.rot(g, v) == v for g in stab)]
            v = rng.choice(sorted(opts))
            for g in range(16): img[D.rot(g, r)] = D.rot(g, v)
    assert len(set(img.tolist())) == 1 << 16
    G.append(img)
np.array(G, np.uint16).tofile('../runs/deg3/gates_rand.bin'); open('../runs/deg3/gates_rand.txt', 'w').write('-\n'*288)
print('ok', {k[0]: len(v) for k, v in orbits.items()})
