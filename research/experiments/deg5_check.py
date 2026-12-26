"""Cross-check of deg5.cpp's step against a from-scratch Python step on random states. usage: deg5_check.py BINARY"""
import sys, io, contextlib, random, subprocess, collections
import numpy as np
with contextlib.redirect_stdout(io.StringIO()):
    import deg3_bind16 as T, deg4_full as D
M, mul, F, INV, add, h = T.M, T.mul, T.F, T.INV, T.C.add, T.h
G = np.fromfile('../runs/deg3/gates5.bin', np.uint16).reshape(-1, 65536)
def node(c, k, part):
    """offset from the block's label node to the node of channel c, written per partition (no shared formula)."""
    keeps = k in T.N0
    if part == 0: return (0, 0, 0) if keeps else tuple(-v for v in F[c])
    return tuple(F[c]) if keeps else (0, 0, 0)
def gate(state, g, part):
    words = collections.defaultdict(set)
    for x, c in state:
        r = T.rep[c]; k = mul(INV[r], c)
        words[(tuple(a-b for a, b in zip(x, node(c, k, part))), r)].add(T.els.index(k))
    out = []
    for (base, r), W in words.items():
        v = int(G[g][sum(1 << i for i in W)])
        for i in range(16):
            if v >> i & 1:
                c = mul(r, T.els[i]); out.append((add(base, node(c, T.els[i], part)), c))
    return out
def step(s, i, j, both, part, q, t):
    if both: s = gate(gate(s, i, 0), j, part)
    else: s = gate(s, j, part) if t & 1 else gate(s, i, 0)
    return sorted((add(x, F[c]), mul(mul(c, h), INV[q])) for x, c in s)
rng = random.Random(5); cases = []
for _ in range(20000):
    base = rng.randrange(48); fam = [mul(base, k) for k in T.els]
    cs = rng.sample(fam, 3)
    st = [(rng.choice([(0, 0, 0), tuple(F[c]), tuple(-v for v in F[c])]), c) for c in cs]
    cases.append((rng.randrange(288), rng.randrange(288), rng.randrange(2), rng.randrange(2), rng.randrange(48), rng.randrange(2), st))
inp = ''.join(' '.join(map(str, c[:6]))+' '+' '.join(f'{x[0]} {x[1]} {x[2]} {g}' for x, g in c[6])+'\n' for c in cases)
R = '../runs/deg3/'
out = subprocess.run([sys.argv[1], R+'gates5.bin', R+'gates5.txt', R+'tables5.txt', '2', '0', '1', '0'], input=inp, capture_output=True, text=True, check=True).stdout.split('\n')
bad = fired = 0
for c, line in zip(cases, out):
    v = list(map(int, line.split())); got = sorted((tuple(v[k:k+3]), v[k+3]) for k in range(0, 12, 4))
    want = step(c[6], *c[:6]); bad += got != want
    fired += want != sorted((add(x, F[g]), mul(mul(g, h), INV[c[4]])) for x, g in c[6])
print('cases', len(cases), 'mismatches', bad, 'with a gate acting', fired)
diff = sum(sorted(gate(c[6], c[0], 0)) != sorted(gate(c[6], c[0], 1)) for c in cases)
print('states on which the two partitions act differently', diff); assert diff > 0 and bad == 0
