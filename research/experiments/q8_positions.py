"""Do the strict resting two-way cases of q8_modpair differ in positions from free motion?"""
import io, contextlib, collections
with contextlib.redirect_stdout(io.StringIO()):
    import q8_modpair as P
Q = P.Q; tally = collections.Counter()
def spread(s): return max(sum(abs(a-b) for a, b in zip(x, y)) for x, _ in s for y, _ in s)
for start, step, q in P.q8_cases():
    r = P.recur(start, step)
    if not (r and P.independent(start, step, r[0])): continue
    a, b = list(start), list(start); same = True; wide = 0
    for t in range(max(96, 8*r[0])):
        a = step(a); b = Q.step(b, {}, q)[0]
        same &= sorted(x for x, _ in a) == sorted(x for x, _ in b); wide = max(wide, spread(b))
    tally['positions as free motion' if same else ('gate holds what free motion separates' if wide > 8 else 'positions differ, free also stays close')] += 1
print(dict(tally))
