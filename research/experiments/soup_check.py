"""The C++ soup stepper must match gates.step on random clusters, all 32 gates. usage: soup_check.py <binary>"""
import random, subprocess, sys, gates as G
rng = random.Random(0); cases = []; lines = []
for i in range(640):
    gi = i % 32; gate = (gi//8, (gi//4) % 2, gi % 4); S = set()
    while len(S) < 16: S.add((tuple(rng.randrange(2) for _ in range(3)), rng.randrange(48)))
    S = sorted(S); T = 30; lines.append(f'{gi} {len(S)} {T} ' + ' '.join(f'{x[0]} {x[1]} {x[2]} {c}' for x, c in S))
    for t in range(T): S, _ = G.step(S, gate, set(S))
    cases.append(sorted(S))
out = subprocess.run([sys.argv[1], '0', '1', '0', 'check'], input='\n'.join(lines), capture_output=True, text=True).stdout.split('\n')
for i, exp in enumerate(cases):
    v = list(map(int, out[i].split())); got = sorted(((v[j], v[j+1], v[j+2]), v[j+3]) for j in range(0, len(v), 4))
    assert got == exp, i
print('C++ stepper matches gates.step on', len(cases), 'runs')
