"""Independent replay of the N=2 hits of node.py: complete S to all 1- and 2-slot words, check its properties by
enumeration, run it on an array lattice with d4_delay.step, and compare with the same start without the pair action."""
import itertools, json
from pathlib import Path
import numpy as np
from universe24 import model as U
from d4_delay import step, TAB, DISP

G = [[int(TAB[k][g]) for g in range(48)] for k in range(48)]
MOM = np.rint(DISP).astype(int)
act = lambda k, w: frozenset(G[k][g] for g in w)
mom = lambda w: tuple(MOM[list(w)].sum(0))
PAIRS = [frozenset(c) for c in itertools.combinations(range(48), 2)]
ONES = [frozenset([g]) for g in range(48)]


def complete(S):
    """extend the partial equivariant map to every pair."""
    S = dict(S)
    used = set(S.values())
    stab = lambda w: tuple(k for k in range(48) if act(k, w) == w)
    for w in PAIRS:
        if w in S:
            continue
        s, p = stab(w), mom(w)
        t = next(t for t in [w] + PAIRS if t not in used and mom(t) == p and stab(t) == s)
        for k in range(48):
            S[act(k, w)] = act(k, t)
            used.add(act(k, t))
    return S


def checks(S):
    words = ONES + PAIRS
    return dict(bijective=len({S[w] for w in words}) == len(words),
                covariant=all(S[act(k, w)] == act(k, S[w]) for w in words for k in range(48)),
                N=all(len(S[w]) == len(w) for w in words), P=all(mom(S[w]) == mom(w) for w in words))


def apply(x, S):
    cells = {}
    for g, a, b, c in np.argwhere(x):
        cells.setdefault((a, b, c), set()).add(int(g))
    y = np.zeros_like(x)
    for (a, b, c), w in cells.items():
        for g in S[frozenset(w)]:
            y[g, a, b, c] = 1
    return y


def run(start, S, steps=240, L=31):
    x = np.zeros((48, L, L, L), np.uint8)
    for a, b, c, g in start:
        x[g, a % L, b % L, c % L] = 1
    gaps, P = [], []
    for _ in range(steps):
        x = step(apply(x, S), free=True)
        idx = np.argwhere(x)
        assert len(idx) == 2
        d = (idx[0, 1:] - idx[1, 1:] + L // 2) % L - L // 2
        gaps.append(int(np.abs(d).sum()))
        P.append(tuple(MOM[idx[:, 0]].sum(0)))
    return gaps, len(set(P))


if __name__ == '__main__':
    root = Path(__file__).resolve().parents[1] / 'runs' / 'node'
    rows = [json.loads(l) for l in (root / 'N2.jsonl').read_text().splitlines()]
    out = []
    for r in rows:
        if not r['found'] or r['found'][0] != 'BOUND':
            continue
        part = {}
        for k, v in r['found'][2].items():
            w = frozenset(g for g in range(48) if int(k) >> g & 1)
            if len(w) in (1, 2):
                part[w] = frozenset(g for g in range(48) if v >> g & 1)
        S = complete(part)
        alone = dict(S)
        for w in PAIRS:
            alone[w] = frozenset().union(*(S[frozenset([g])] for g in w))
        gaps, nP = run(r['c'], S)
        free_gaps, _ = run(r['c'], alone)
        out.append(dict(period=r['found'][1], **checks(S), max_gap=max(gaps), max_gap_without=max(free_gaps),
                        P_values=nP, pairs_acted=sum(S[w] != alone[w] for w in PAIRS), start=r['c']))
    (root / 'verify_N2.json').write_text(json.dumps(out))
    for o in out:
        print({k: v for k, v in o.items() if k != 'start'})
