"""Check every hit of full_A: rule validity, split test, array replay on the Engine-free step, speed."""
import itertools, json, sys
import numpy as np
from d4_delay import step
import edge as E, node as N

L = 12


class Rule(dict):
    """the chosen words; elsewhere identity, or close the chain so that the rule stays reversible."""
    def __init__(self, T):
        super().__init__(T); self.back = {v: w for w, v in T.items()}

    def __missing__(self, w):
        while w in self.back:
            w = self.back[w]
        return w


def load(line):
    r = json.loads(line)
    return [tuple(p) for p in r['c']], r['period'], r['drift'], Rule({int(a): b for a, b in r['T'].items()})


def run(ps, T, n):
    for _ in range(n):
        ps, _a = E.update(ps, T)
    return ps


def dense_step(x, T):
    """independent replay: S on every edge word of the array, then d4_delay.step(free=True)."""
    y = x.copy()
    for axis in range(3):
        d = [int(axis == i) for i in range(3)]
        for site in itertools.product(range(L), repeat=3):
            other = tuple((site[i] + d[i]) % L for i in range(3))
            where = {g: (site if E.F[g][axis] > 0 else other) for g in E.EDGE[axis]}
            w = sum(1 << g for g in E.EDGE[axis] if x[(g,) + where[g]])
            if w & (w - 1):
                v = T[w]
                for g in E.EDGE[axis]:
                    y[(g,) + where[g]] = v >> g & 1
    return step(y, free=True)


def array(ps):
    x = np.zeros((48, L, L, L), np.uint8)
    for a, b, c, g in ps:
        x[g, a % L, b % L, c % L] = 1
    return x


if __name__ == '__main__':
    for i, line in enumerate(open(f'research/runs/edge/full_{(sys.argv[1:] or ["A"])[0]}.jsonl')):
        ps, per, drift, T = load(line)
        assert all(bin(a).count('1') == bin(b).count('1') for a, b in T.items()) and len(set(T.values())) == len(T)
        assert all(T.get(N.act(k, a)) == N.act(k, b) for a, b in T.items() for k in range(48))
        end = run(ps, T, per)
        ok = N.canon(end) == N.canon(ps) and [min(p[j] for p in end) - min(p[j] for p in ps) for j in range(3)] == drift
        splits = 0
        for part in ((0,), (1,), (2,)):
            a, b = [ps[j] for j in part], [ps[j] for j in range(3) if j not in part]
            whole, same = ps, True
            for _ in range(2 * per):
                a, b, whole = run(a, T, 1), run(b, T, 1), run(whole, T, 1)
                same &= sorted(a + b) == sorted(whole)
            splits += same
        x, cur, mism = array(ps), ps, 0
        for t in range(2 * per):
            x, cur = dense_step(x, T), run(cur, T, 1)
            mism += not np.array_equal(x, array(cur))
        cur, span, unequal, meets = ps, 0, 0, 0
        for t in range(per):
            cells = {}
            for p in cur:
                cells.setdefault((p[0] + E.LOW[p[3]][0], p[1] + E.LOW[p[3]][1], p[2] + E.LOW[p[3]][2], E.AXIS[p[3]]), []).append(p[3])
            meets += sum(len(v) > 1 and T[E.word(v)] != E.word(v) for v in cells.values())
            unequal += len({E.MOM[p[3]] for p in cur}) > 1
            span = max(span, max(abs(p[j] - q[j]) for p in cur for q in cur for j in range(3)))
            cur = run(cur, T, 1)
        free = run(ps, Rule({}), 600)
        fgap = max(abs(p[j] - q[j]) for p in free for q in free for j in range(3))
        long = run(ps, T, per * (100000 // per))
        k = 100000 // per
        long_ok = N.canon(long) == N.canon(ps) and [min(p[j] for p in long) - min(p[j] for p in ps) for j in range(3)] == [k * v for v in drift]
        print(f'hit{i} period={per} drift={drift} speed={sum(map(abs, drift))}/{per} periodic={ok} splits={splits} '
              f'array_mismatch={mism}/{2 * per} rule_meets_per_period={meets} unequal_ticks={unequal} span={span} '
              f'free_gap_600={fgap} long_1e5={long_ok} words={len(T)}', flush=True)
