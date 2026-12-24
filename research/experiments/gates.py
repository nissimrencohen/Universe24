"""Bound finite sets for the 32 covariant quartet gates (qca/PREREG_gates.md). usage: gates.py N [radius]"""
import itertools, sys, time, collections
import clock4 as Q, clock_cycles as C
M = C.M; TAB = M.TAB; F = C.F; add = C.add
POW = list(M.EDGE_POWERS)                                                    # 1, h, h^2, h^3
QI = M.G.inverses[M.ONSITE]
OUT = [[TAB[TAB[c][POW[s]]][QI] for s in range(4)] for c in range(48)]       # channel after shift s and onsite turn
def step(S, gate, occ):
    """one tick; returns new list and whether any carrier moved differently from free."""
    adj, opp, tri = gate; out = []; acted = False
    for x, c in S:
        y = add(x, F[c])
        others = [k for k in (1, 2, 3) if (y if k % 2 else x, TAB[c][POW[k]]) in occ]
        n = len(others)
        if n == 0 or n == 3: s = 1
        elif n == 1: s = opp if others[0] == 2 else adj
        else: s = tri
        if n == 1 and others[0] == 2:
            if s != 1: acted = True                                          # opposite pair held instead of swapped
        elif s != 1 and n in (1, 2): acted = True
        out.append((y if s % 2 else x, OUT[c][s]))
    return out, acted
H2 = TAB[M.EDGE_ROOT][M.EDGE_ROOT]
def objects(S):
    """opposite pairs are permanent under all 32 gates: one object each."""
    occ = set(S); pairs_, singles = [], []
    for x, c in S:
        if (x, TAB[c][H2]) in occ:
            if c < TAB[c][H2]: pairs_.append((x, c))
        else: singles.append((x, c))
    return pairs_, singles
def will_meet(S, gate):
    """can two different objects still share a quartet, each following its own motion?"""
    pairs_, singles = objects(S)
    objs = [(p, gate[1] == 0) for p in pairs_] + [(p, False) for p in singles]
    for (a, ra), (b, rb) in itertools.combinations(objs, 2):
        if not ra and not rb:
            if Q.meet(a, b) is not None: return True
            continue
        span = sum(abs(a[0][i]-b[0][i]) for i in range(3))*3+30
        for t in range(span):
            if C.key(a) == C.key(b): return True
            a = (a[0], OUT[a[1]][0]) if ra else (add(a[0], F[a[1]]), OUT[a[1]][1])
            b = (b[0], OUT[b[1]][0]) if rb else (add(b[0], F[b[1]]), OUT[b[1]][1])
    return False
def run(S0, gate, tmax=2000):
    s0, m0 = C.norm(S0); S = list(S0); acted = 0
    for t in range(1, tmax+1):
        S, a = step(S, gate, set(S)); acted += a
        s, m = C.norm(S)
        if s == s0: return ('bound', t, tuple(i-j for i, j in zip(m, m0))) if acted else ('free',)
        if len(objects(S)[0])+len(objects(S)[1]) > 1 and not will_meet(S, gate): return ('escape',)
    return ('open',)
def pairs():
    for g in (0,):
        ch = [TAB[g][p] for p in POW]
        sl = [((0, 0, 0) if j % 2 == 0 else F[g], ch[j]) for j in range(4)]
        for w in itertools.combinations(sl, 2): yield list(w)
        for w in itertools.combinations(sl, 3): yield list(w)
GATES = [(a, o, t) for a in range(4) for o in (0, 1) for t in range(4)]
if __name__ == '__main__':
    N = int(sys.argv[1]); R = int(sys.argv[2]) if len(sys.argv) > 2 else 1; t0 = time.time()
    starts = list({C.norm(p)[0]: p for p in pairs()}.values())
    if N == 2: starts = [p for p in starts if len(p) == 2]
    elif N == 3:
        box = [((a, b, c), g) for a in range(-R, R+1) for b in range(-R, R+1) for c in range(-R, R+1) for g in range(48)]
        two = [p for p in starts if len(p) == 2]; three = [p for p in starts if len(p) == 3]
        starts = three + list({C.norm(p+[e])[0]: p+[e] for p in two for e in box if e not in p}.values())
    if N >= 4:                                   # random: interacting word plus N-len extra carriers in the box
        import random; rng = random.Random(N); words = list({C.norm(p)[0]: p for p in pairs()}.values()); starts = []
        box = [((a, b, c), g) for a in range(-R, R+1) for b in range(-R, R+1) for c in range(-R, R+1) for g in range(48)]
        while len(starts) < 40000:
            p = rng.choice(words); S = p+rng.sample(box, N-len(p))
            if len(set(S)) == N: starts.append(S)
    print('N', N, 'starts', len(starts), flush=True)
    gates = GATES if N == 2 else [tuple(map(int, a.split(','))) for a in sys.argv[3:]] or GATES
    for gate in gates:
        tally = collections.Counter(); ex = {}
        for S in starts:
            r = run(S, gate); tally[r[0]] += 1
            if r[0] == 'bound':
                key = 'moving' if any(r[2]) else 'rest'; tally[key] += 1
                ex.setdefault(key, (r[1], r[2], S))
        print(gate, dict(tally), ex.get('moving', ''), f'{time.time()-t0:.0f}s', flush=True)
