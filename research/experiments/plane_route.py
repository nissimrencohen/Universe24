"""Single-carrier reachability on the extreme plane (qca/PREREG_clocks.md, next item)."""
import clock_cycles as c
F, E, H = c.F, c.EVEN, c.HELD
front = {E[g] for g in range(48) if F[g] == (1, 0, 0) and F[E[g]] != (1, 0, 0)}; seen = set(front)
while front:
    g = front.pop()
    nxt = [H[g]] + ([E[g]] if F[g][0] == 0 else [])
    for n in nxt:
        if F[n] != (1, 0, 0) and n not in seen: seen.add(n); front.add(n)
print('reachable', len(seen), 'exit states (facing -x)', sum(F[g] == (-1, 0, 0) for g in seen))
