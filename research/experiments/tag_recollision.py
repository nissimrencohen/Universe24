"""E-check (qca/PREREG_rows.md): does the tagged d ever query the same carrier twice? Exact, all histories."""
import sys, gates as G, clock_cycles as C
M, TAB, F, add = G.M, G.TAB, G.F, C.add
h = M.EDGE_ROOT; z = TAB[h][h]; qi = M.G.inverses[M.ONSITE]
pair = lambda g: min(g, TAB[g][z])
def partner(c): x, r = c; return (add(x, F[r]), pair(TAB[r][h]))
def turn(c): x, r = c; return (x, pair(TAB[r][qi]))
free = lambda c: turn(partner(c))
def back(c):                                                   # free^-1
    x, r = c; r0 = pair(TAB[r][M.ONSITE]); y, p = x, r0        # undo turn, then partner is an involution
    r_prev = pair(TAB[p][M.G.inverses[h]]); return ((y[0]-F[r_prev][0], y[1]-F[r_prev][1], y[2]-F[r_prev][2]), r_prev)
def label(c, t):
    for _ in range(t): c = back(c)
    return c
reps = sorted({pair(g) for g in range(48)}); assert len(reps) == 24
for r in reps:
    for x in ((0, 0, 0), (1, -2, 3)):
        assert back(free((x, r))) == (x, r) and partner(partner((x, r))) == (x, r)
D = int(sys.argv[1]); first = None; nodes = 0
def go(c, t, asked, hist):
    global first, nodes
    if first or t == D: return
    nodes += 1
    mu = label(partner(c), t)
    if mu in asked: first = (t, hist, asked[mu]); return
    asked[mu] = t
    go(turn(c), t+1, asked, hist+'H'); go(free(c), t+1, asked, hist+'M')
    del asked[mu]
for r in reps:
    c = ((0, 0, 0), r); go(c, 0, {label(c, 0): -1}, '')
print('depth', D, 'nodes', nodes, 'first repeat', first)
