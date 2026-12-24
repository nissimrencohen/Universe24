"""soup_q.cpp must match gates.step with the onsite turn replaced, random laws. usage: soup_q_check.py <binary>"""
import random, subprocess, sys, gates as G
M = G.M; rng = random.Random(0); cases = []; lines = []
def out_for(q): return [[G.TAB[G.TAB[c][G.POW[s]]][M.G.inverses[q]] for s in range(4)] for c in range(48)]
assert out_for(M.ONSITE) == G.OUT
for i in range(1536):
    q, gi = i % 48, (i*7) % 32; G.OUT = out_for(q); gate = (gi//8, (gi//4) % 2, gi % 4); S = set()
    while len(S) < 16: S.add((tuple(rng.randrange(2) for _ in range(3)), rng.randrange(48)))
    S = sorted(S); lines.append(f'{q*32+gi} {len(S)} 30 ' + ' '.join(f'{x[0]} {x[1]} {x[2]} {c}' for x, c in S))
    for t in range(30): S, _ = G.step(S, gate, set(S))
    cases.append(sorted(S))
out = subprocess.run([sys.argv[1], '0', '1', '0', 'check'], input='\n'.join(lines), capture_output=True, text=True).stdout.split('\n')
for i, exp in enumerate(cases):
    v = list(map(int, out[i].split())); got = sorted(((v[j], v[j+1], v[j+2]), v[j+3]) for j in range(0, len(v), 4))
    assert got == exp, i
print('soup_q matches gates.step on', len(cases), 'runs, all 48 q')
