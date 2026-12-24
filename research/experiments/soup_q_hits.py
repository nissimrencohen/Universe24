"""Re-run every printed resting HIT of soup_q with gates.step. usage: soup_q_hits.py LOG..."""
import re, sys, gates as G, clock_cycles as C
M = G.M; ok = n = 0; sizes = {}
for f in sys.argv[1:]:
    for l in open(f):
        m = re.match(r'HIT law \d+ q (\d+) gate (\d+),(\d+),(\d+) (rest|moving) period (\d+) drift (-?\d+) (-?\d+) (-?\d+) state (.*)', l)
        if not m: continue
        q = int(m[1]); gate = tuple(map(int, m.group(2, 3, 4)))
        G.OUT = [[G.TAB[G.TAB[c][G.POW[s]]][M.G.inverses[q]] for s in range(4)] for c in range(48)]
        S = [((a, b, c), g) for a, b, c, g in (map(int, w.split(':')) for w in m[10].split())]
        s0, m0 = C.norm(S); acted = 0
        for t in range(int(m[6])): S, a = G.step(S, gate, set(S)); acted += a
        s, m1 = C.norm(S); n += 1
        ok += s == s0 and acted > 0 and [i-j for i, j in zip(m1, m0)] == [int(m[k]) for k in (7, 8, 9)]
        sizes[len(S)] = sizes.get(len(S), 0)+1
print(f'{ok}/{n} hits confirmed; carriers per hit {dict(sorted(sizes.items()))}')
