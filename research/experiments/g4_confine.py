"""At-rest laws: how far can a carrier get from its start under interaction? usage: g4_confine.py [ticks] [starts] [q ...]"""
import random, sys, collections, gates as G
M = G.M; T = int(sys.argv[1]) if len(sys.argv) > 1 else 600; K = int(sys.argv[2]) if len(sys.argv) > 2 else 4
def out_for(q): return [[G.TAB[G.TAB[c][G.POW[s]]][M.G.inverses[q]] for s in range(4)] for c in range(48)]
def rest(q):
    t = out_for(q)[0][1] ; T_ = t; c = 0; v = [0, 0, 0]
    while True:
        v = [a+b for a, b in zip(v, G.F[c])]; c = out_for(q)[c][1]
        if c == 0: return v == [0, 0, 0]
Q = [int(a) for a in sys.argv[3:]] or [q for q in range(48) if rest(q)]; rng = random.Random(1); res = {}
for q in Q:
    G.OUT = out_for(q); worst = 0
    for gate in G.GATES:
        for _ in range(K):
            S = set()
            while len(S) < 16: S.add((tuple(rng.randrange(2) for _ in range(3)), rng.randrange(48)))
            S = sorted(S); start = [x for x, c in S]          # step keeps list order: carrier identity
            for t in range(T):
                S, _ = G.step(S, gate, set(S))
                if t % 7 == 0: worst = max(worst, max(sum(abs(a-b) for a, b in zip(x, y)) for (x, c), y in zip(S, start)))
    res[q] = worst; print('q', q, 'max displacement', worst, flush=True)
