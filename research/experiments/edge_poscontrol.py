"""Positive control for the detector: a hand-built (not covariant) pair rule that meets again after a free flight."""
import itertools, collections, edge as E

I = type('I', (dict,), {'__missing__': lambda s, w: w})()


def key(p):
    x, y, z, g = p
    return (x + E.LOW[g][0], y + E.LOW[g][1], z + E.LOW[g][2], E.AXIS[g])


words = {E.word(c): a for a in range(3) for c in itertools.combinations(E.EDGE[a], 2)}
after = {}                                                 # u -> the edge word at the next meeting within 24 free ticks
for u in words:
    nxt = E.place(u)
    for t in range(24):
        nxt, _ = E.update(nxt, I)
        if key(nxt[0]) == key(nxt[1]):
            break
    if key(nxt[0]) == key(nxt[1]):
        after[u] = E.word([p[3] for p in nxt])
reach = collections.defaultdict(dict)                      # w -> {next word: u}
for w, a in words.items():
    for u, v in after.items():
        if words[u] == a:
            reach[w].setdefault(v, u)

made = found = 0
for w0 in words:
    g, k = E.slots(w0)
    if E.MOM[g] == E.MOM[k]:
        continue
    seen, queue = {}, collections.deque([w0])
    while queue and w0 not in seen:
        w = queue.popleft()
        for v in reach[w]:
            if v not in seen:
                seen[v] = w; queue.append(v)
    if w0 not in seen:
        continue
    T, v = type(I)(), w0
    while True:
        w = seen[v]; T[w] = reach[w][v]; v = w
        if w == w0:
            break
    made, found = 1, int(E.classify(E.place(w0), T)[0] == 'BOUND')
    break
print(f'positive_control meet_again={len(after)} rules={made} detected_BOUND={found}')
