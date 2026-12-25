"""Every logged Deg-3c hit: would free motion separate the carriers (so the gate is what holds them)?"""
import io, contextlib, ast, collections
with contextlib.redirect_stdout(io.StringIO()):
    import deg3_hitcheck as H
D = H.D
def spread(s): return max(sum(abs(a-b) for a, b in zip(x, y)) for x, _ in s for y, _ in s)
tally = collections.Counter(); ex = []
for i in range(4):
    for l in open(f'../runs/deg3/bind16_{i}.log'):
        if not l.startswith('HIT'): continue
        p = l.split(); kind, q, gi, T = p[1], int(p[3]), int(p[5]), int(p[7].rstrip(',')); st = ast.literal_eval(l.split('start ')[1])
        n = max(24, 4*T); full, free = H.run(st, H.sws[gi], q, n), H.run(st, {}, q, n)
        same = all(sorted(x for x, _ in a) == sorted(x for x, _ in b) for a, b in zip(full, free))
        sep = spread(free[-1]) > spread(free[0]) + 4 and spread(free[-1]) > 6
        k = 'positions as free motion' if same else ('gate holds what free motion separates' if sep else 'positions differ, free also stays close')
        tally[kind, k] += 1
        if k.startswith('gate holds') and len(ex) < 4: ex.append((kind, q, gi, T, st))
print(dict(tally)); print(ex)
