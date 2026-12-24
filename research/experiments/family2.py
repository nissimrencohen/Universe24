"""PREREG_LOCAL_family.md amendment. Usage: control | time | run. Summary lines only."""
import itertools, json, sys, time
from multiprocessing import Pool
from pathlib import Path
import p1w_search  # noqa: F401
import mindeg as M
import bound as B

REP = [int(M.act[:, w].min()) for w in range(256)]


def options(momentum):
    if momentum:
        choice = M.CHOICE
    else:
        choice = [(r, t) for r in M.reps for t in range(256)
                  if M.inv[t][0] == M.inv[r][0] and M.stab[r] <= M.stab[t]]
    out = {}
    for r, t in choice:
        img = {int(M.act[a, r]): int(M.act[a, t]) for a in range(8)}
        if len(set(img.values())) == len(img):
            out.setdefault(r, []).append(img)
    return out


OPT = {True: options(True), False: options(False)}


class Need(Exception):
    pass


class Table(dict):
    def __missing__(self, w):
        raise Need(w)


ONE_BIT = next(r for r in M.reps if bin(r).count('1') == 1)


def search(config, momentum=True, limit=20000):
    """-> (branches, found: None | (kind, period, partial table), finished)"""
    n = 0
    for one in OPT[momentum][ONE_BIT]:
        T0 = Table({0: 0, 255: 255}); T0.update(one)
        B.set_single(T0)
        stack = [(T0, {0, 255} | set(one.values()))]
        while stack:
            T, used = stack.pop()
            n += 1
            if n > limit:
                return n, None, False
            try:
                k, t = B.classify(config, T)
            except Need as e:
                r = REP[e.args[0]]
                for img in OPT[momentum][r]:
                    vals = set(img.values())
                    if not vals & used:
                        new = Table(T); new.update(img)
                        stack.append((new, used | vals))
                continue
            if k in ('BOUND', 'undecided'):
                return n, (k, t, dict(T)), True
    return n, None, True


def words(n):
    return [w for w in M.reps if bin(w).count('1') == n]


def pair_off(r, second):
    for w in words(2):
        first = B.particles(0, w)
        for off in itertools.product(range(-r, r + 1), repeat=3):
            for extra in second(off):
                if not set(first) & set(extra):
                    yield first + extra


DOMAINS = {
    'N2': lambda: (B.particles(0, w) for w in words(2)),
    'N3same': lambda: (B.particles(0, w) for w in words(3)),
    'N3wide': lambda: pair_off(2, lambda o: ([(*o, g)] for g in range(48))),
    'N4same': lambda: (B.particles(0, w) for w in words(4)),
    'N4pairs': lambda: pair_off(1, lambda o: (B.particles(e, w, o) for e in range(6) for w in B.words(2))),
}


def work(c):
    return (c, *search(c))


if __name__ == '__main__':
    t0 = time.time()
    if sys.argv[1] == 'control':
        hits = sum(search(B.particles(0, w), momentum=False)[1] is not None for w in words(1) + words(2))
        print(f'no_momentum_control hits={hits} of {len(words(1) + words(2))} s={time.time() - t0:.0f}')
    elif sys.argv[1] == 'time':
        for name, gen in DOMAINS.items():
            cs = list(gen()); sample = cs[::max(1, len(cs) // 40)]; t = time.time()
            res = [search(c) for c in sample]
            print(f'{name} configs={len(cs)} sample={len(sample)} mean_branches={sum(r[0] for r in res) / len(res):.0f} '
                  f'est_cpu_s={(time.time() - t) / len(sample) * len(cs):.0f} hits={sum(r[1] is not None for r in res)}')
    else:
        out = Path(__file__).resolve().parents[1] / 'runs' / 'bound'
        with Pool(11) as pool:
            for name, gen in DOMAINS.items():
                cs = list(gen())
                hits = unfinished = branches = 0
                with (out / f'family2_{name}.jsonl').open('w') as f:
                    for c, n, found, done in pool.imap_unordered(work, cs, chunksize=4):
                        branches += n; unfinished += not done; hits += found is not None
                        if found or not done:
                            f.write(json.dumps(dict(c=c, found=found, done=done)) + '\n'); f.flush()
                print(f'{name} configs={len(cs)} branches={branches} hits={hits} unfinished={unfinished} '
                      f's={time.time() - t0:.0f}', flush=True)
