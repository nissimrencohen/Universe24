"""List the subgroups K of the edge stabilizer not inside {1,z}, as RIGHT= index lists (with the resulting group order)."""
import support_check as S
els = sorted(S.N); mul = S.mul; z = mul(S.h, S.h); e = next(x for x in els if all(mul(x, y) == y for y in els))
def close(gen):
    H = {e} | set(gen)
    while True:
        new = {mul(a, b) for a in H for b in H} - H
        if not new: return frozenset(H)
        H |= new
subs = {close([a, b]) for a in els for b in els}
for H in sorted(subs, key=lambda H: (-len(H), sorted(els.index(x) for x in H))):
    if H <= {e, z}: continue
    Rg = {tuple(els.index(mul(mul(l, x), r)) for x in els) for l in els for r in H}
    print('K', ','.join(str(els.index(x)) for x in sorted(H)), len(H), len(Rg))
