"""Stage 1 of qca/PREREG_LOCAL_delay.md: hold/move words that give a pure delay of a lone probe."""
from universe24 import model as M
T = M.TAB; h = M.EDGE_POWERS; QI = M.G.inverses[M.ONSITE]
MV = [T[T[c][h[1]]][QI] for c in range(48)]
HD = [T[c][QI] for c in range(48)]
F = [tuple(int(a) for a in M.FRAMES[c]) for c in range(48)]
def add(x, v): return (x[0]+v[0], x[1]+v[1], x[2]+v[2])
def free(c0):
    """free states for times 0..5 and the displacement over one period."""
    s, c, x = [], c0, (0, 0, 0)
    for _ in range(6): s.append((c, x)); x = add(x, F[c]); c = MV[c]
    assert c == c0
    return s, x
def search(c0, bound=30, depth=60):
    s, P = free(c0)
    table = {}                                   # (channel, position mod nothing) -> free time within a period
    for m, (c, x) in enumerate(s): table.setdefault(c, []).append((m, x))
    def free_time(c, x):
        for m, x0 in table.get(c, []):
            d = tuple(a-b for a, b in zip(x, x0))
            for n in range(-bound, bound+1):
                if d == (n*P[0], n*P[1], n*P[2]): return m + 6*n
        return None
    start = (c0, (0, 0, 0)); front = [start]; seen = {}          # states reached after >= 1 hold
    for t in range(1, depth+1):
        new = []
        for st in front:
            c, x = st[0], st[1]
            held = len(st) > 2
            for hold in (0, 1):
                nxt = (HD[c], x) if hold else (MV[c], add(x, F[c]))
                if hold or held: nxt = nxt[:2] + (1,)
                if max(map(abs, nxt[1])) > bound or nxt in seen: continue
                seen[nxt] = (st, hold); new.append(nxt)
                if len(nxt) > 2:
                    m = free_time(nxt[0], nxt[1])
                    if m is not None and t - m > 0:
                        w, k = [], nxt
                        while k in seen: k, b = seen[k]; w.append('h' if b else 'm')
                        return t - m, ''.join(reversed(w))
        front = new
    return None
if __name__ == '__main__':
    import collections
    res = [search(c) for c in range(48)]
    found = [r for r in res if r]
    print(f'channels with a pure-delay word: {len(found)}/48; shortest delays {sorted(collections.Counter(r[0] for r in found).items())}; example {found[0] if found else None}')
