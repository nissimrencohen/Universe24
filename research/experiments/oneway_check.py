"""THEOREM_LOCAL_oneway.md: every one of the 32 quartet gates, with every onsite turn q, has an autonomous pair variable.
opp=1: u = OR (free). opp=0, triple even: d = AND (free of s). opp=0, triple odd: s = u xor d.
Autonomy test: the variable after one step of the full state equals the step of a state that holds only the variable."""
import itertools, random
from universe24 import model as U

TAB, p = U.TAB, U.EDGE_ROOT
H = [TAB[g][p] for g in range(48)]
Z = [H[H[g]] for g in range(48)]
PAIRS = sorted({tuple(sorted((g, Z[g]))) for g in range(48)})


def step(S, gate, q, L):
    adj, opp, tri = gate
    out, seen = set(), set()
    for x, g in S:
        if (x, g) in seen:
            continue
        y = tuple((x[i] + U.FRAMES[g][i]) % L for i in range(3))
        cyc = [(x, g), (y, H[g]), (x, Z[g]), (y, H[Z[g]])]
        seen.update(cyc)
        occ = [k for k in range(4) if cyc[k] in S]
        n = len(occ)
        s = 1 if n in (1, 4) else tri if n == 3 else (opp if occ[1] - occ[0] == 2 else adj)
        for k in occ:
            x2, g2 = cyc[(k + s) % 4]
            out.add((x2, TAB[g2][q]))
    return out


def project(S, gate):
    """the autonomous variable, written back as a state."""
    _, opp, tri = gate
    out = set()
    for x, g in S:
        both = (x, Z[g]) in S
        if opp:                                  # u: one bit per occupied pair
            out.add((x, min(g, Z[g])))
        elif tri % 2 == 0:                       # d: doubled pairs only
            if both:
                out.add((x, g))
        elif not both:                           # s: singly occupied pairs only
            out.add((x, g))
    return out


def var(S, gate):
    """pair-level value of the variable (labels g / zg do not count)."""
    return {(x, min(g, Z[g])) for x, g in project(S, gate)}


rng = random.Random(0)
bad = total = moved = 0
for gate in itertools.product(range(4), range(2), range(4)):
    for q in range(48):
        for L in (3, 5):
            density = rng.uniform(.1, .9)
            S = {((a, b, c), g) for a in range(L) for b in range(L) for c in range(L) for g in range(48) if rng.random() < density}
            for _ in range(4):
                T = step(S, gate, q, L)
                bad += var(T, gate) != var(step(project(S, gate), gate, q, L), gate)
                moved += var(T, gate) != var(S, gate)
                total += 1
                S = T
# the installed law is the gate (1,1,0) with q = ONSITE
S = {((a, b, c), g) for a in range(4) for b in range(4) for c in range(4) for g in range(48) if rng.random() < .4}
import numpy as np
from universe24.model import sector_map
bits = np.zeros((48, 64), dtype=int)
for x, g in S:
    bits[g, np.ravel_multi_index(x, (4, 4, 4))] = 1
ref = sector_map(bits + 1, 4) - 1
mine = np.zeros_like(bits)
for x, g in step(S, (1, 1, 0), U.G.inverses[U.ONSITE], 4):
    mine[g, np.ravel_multi_index(x, (4, 4, 4))] = 1
print(f'oneway updates={total} autonomy_mismatch={bad} variable_changed={moved} installed_mismatch={int((mine != ref).sum())}')
