"""Stage 2a of qca/PREREG_LOCAL_delay.md: static matter (finite set of full pairs) that gives a lone probe a pure delay.
Matter pair = (node, class) at time 0; at time t its class is k q^-t. usage: delay2.py DEPTH"""
import sys, collections
from delay import M, T, h, QI, MV, HD, F, add, free
Q = M.ONSITE
Z = T[h[1]][h[1]]                                   # central element
def cls(c): return min(c, T[c][Z])
def qpow(c, n):
    for _ in range(n % 6): c = T[c][Q]
    return c
def need(c, x, t):
    """the matter pair (time-0 label) that holds a probe in channel c at node x at time t."""
    return add(x, F[c]), cls(qpow(T[c][h[1]], t))
def quartet(node, k, t):
    """the quartet of a pair at time t: frozenset of (node, channel) slots."""
    c = qpow(k, -t); out = []
    for j in range(4): out.append((node if j % 2 == 0 else add(node, F[c]), T[c][h[j]] if j else c))
    return frozenset(out)
def conflict(matter):
    for t in range(6):
        seen = set()
        for node, k in matter:
            s = quartet(node, k, t)
            if s in seen: return True
            seen.add(s)
    return False
def simulate(matter, c0, pre=36, post=60):
    """probe entering on the free line of c0; returns delay if it leaves as a pure delayed copy and stays free."""
    s, P = free(c0)
    def X(t):
        n, m = divmod(t, 6); c, x = s[m]; return c, add(x, (n*P[0], n*P[1], n*P[2]))
    for t in range(-pre, 0):
        c, x = X(t)
        if need(c, x, t) in matter: return None
    c, x = c0, (0, 0, 0); word = []
    for t in range(post):
        if need(c, x, t) in matter: c = HD[c]; word.append('h')
        else: x = add(x, F[c]); c = MV[c]; word.append('m')
    last = ''.join(word).rfind('h')
    if last < 0 or last > post-20: return None
    for d in range(1, post):
        if all((c, x) == X(t-d) for t in (post,)): return d, ''.join(word[:last+1])
    return None
def dfs(c0, depth, limit=1):
    s, P = free(c0); found = []; nodes = 0
    pre = set()
    for t in range(-36, 0):
        n, m = divmod(t, 6); c, x = s[m]; pre.add(need(c, add(x, (n*P[0], n*P[1], n*P[2])), t))
    def rec(t, c, x, yes, no):
        nonlocal nodes; nodes += 1
        if len(found) >= limit: return
        if yes:
            r = simulate(yes, c0)
            if r and not conflict(yes): found.append((r, frozenset(yes))); return
        if t == depth: return
        k = need(c, x, t)
        for hold in (1, 0):
            if hold:
                if k in no: continue
                rec(t+1, HD[c], x, yes | {k}, no)
            else:
                if k in yes: continue
                rec(t+1, MV[c], add(x, F[c]), yes, no | {k})
    rec(0, c0, (0, 0, 0), set(), pre)
    return found, nodes
if __name__ == '__main__':
    depth = int(sys.argv[1]); tally = collections.Counter(); ex = None; total = 0
    for c0 in range(48):
        found, n = dfs(c0, depth); total += n
        if found: (d, w), matter = found[0]; tally[d] += 1; ex = ex or (c0, d, w, sorted(matter))
    print(f'depth {depth}: channels with a realised pure delay {sum(tally.values())}/48, delays {dict(tally)}, nodes {total}, example {ex}')
