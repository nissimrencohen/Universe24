"""What are the non-escaping N = 5, 6 starts under the resting-pair gates?"""
import collections, random, gates as G, clock_cycles as C
for N in (5, 6):
    rng = random.Random(N); words = list({C.norm(p)[0]: p for p in G.pairs()}.values()); n = 0; kinds = collections.Counter()
    box = [((a, b, c), g) for a in range(-2, 3) for b in range(-2, 3) for c in range(-2, 3) for g in range(48)]
    for gate in [(a, 0, t) for a in range(4) for t in range(4)]:
        rng = random.Random(N); starts = []
        while len(starts) < 40000:
            p = rng.choice(words); S = p+rng.sample(box, N-len(p))
            if len(set(S)) == N: starts.append(S)
        for S in starts:
            if G.run(S, gate, 30)[0] != 'open': continue
            T = list(S)
            for t in range(2000): T, a = G.step(T, gate, set(T))
            P, s = G.objects(T)
            far = all(sum(abs(x[i]-y[i]) for i in range(3)) > 200 for x, _ in s for y, _ in P)
            kinds[(len(P), len(s), 'singles gone' if far else 'near')] += 1
    print(N, dict(kinds))
