"""Check a moving hit of deg3_bind16: lone drift, free-gate run of the same start, strictness, disturbance."""
import sys, ast, itertools, random, collections
import deg3_bind16 as D, deg3_bind as B, clock_cycles as C
M = D.M
gates = []
for f in ['../runs/deg3/right_2.log', '../runs/deg3/right_5.log']:
    for l in open(f):
        if l.startswith('GATE'): gates.append({int(a): int(b) for a, b in (x.split(':') for x in l.split()[4:])})
word = lambda w: frozenset(D.els[i] for i in range(16) if w >> i & 1)
sws = [{word(a): word(b) for a, b in g.items()} for g in gates]
def run(st, sw, q, n):
    h = [list(st)]
    for _ in range(n): st = D.step(st, sw, q)[0]; h.append(st)
    return h
lone = collections.Counter()
for g in range(48):
    h = run([((0, 0, 0), g)], {}, 6, 12)
    assert h[12][0][1] == g or True
    lone[tuple(h[12][0][0])] += 1
print('lone carrier displacement after 12 ticks at q=6 (count of 48 channels):', dict(lone))
hits = []
for i in range(4):
    for l in open(f'../runs/deg3/bind16_{i}.log'):
        if l.startswith('HIT moving'):
            p = l.split(); hits.append((int(p[3]), int(p[5]), ast.literal_eval(l.split('start ')[1])))
print('moving hits', len(hits), 'gates', sorted({h[1] for h in hits}))
stats = collections.Counter(); rng = random.Random(1)
for q, gi, st in hits[::17]:
    sw = sws[gi]; T = 3
    full, free = run(st, sw, q, 30), run(st, {}, q, 30)
    stats['differs from free motion' if sorted(full[30]) != sorted(free[30]) else 'same as free motion'] += 1
    d = [tuple(a-b for a, b in zip(full[30][0][0], full[0][0][0]))]
    fired = sum(1 for t in range(3) if sorted(D.step(full[t], sw, q)[0]) != sorted(D.step(full[t], {}, q)[0]))
    stats[f'gate fires in {fired} of 3 ticks'] += 1
    # disturbance: one extra carrier nearby; do the original three channels stay together (bounded spread)?
    e = rng.choice(D.box)
    if e in st: continue
    h = run(st+[e], sw, q, 90)[-1]
    spread = max(sum(abs(a-b) for a, b in zip(x, y)) for x, _ in h for y, _ in h)
    stats['4th carrier: all four within 6' if spread <= 6 else '4th carrier: spread apart'] += 1
print(dict(stats))
q, gi, st = hits[0]
for t, s in enumerate(run(st, sws[gi], q, 4)): print(' t', t, sorted(s))
print(' free:'); [print(' t', t, sorted(s)) for t, s in enumerate(run(st, {}, q, 4))]
