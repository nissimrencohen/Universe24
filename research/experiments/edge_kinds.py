import collections, sys, edge as E
from multiprocessing import Pool
def k(j): return E.search(j[1], j[0], lambda a, m: False)
if __name__ == '__main__':
    with Pool(11) as pool:
        for cls, cs in (('A', [E.place(w) for w in E.reps(2)]), ('B', [E.place(w) for w in E.reps(2)]), ('B', list(E.three()))):
            tot, br, unf = collections.Counter(), 0, 0
            for n, _, done, kinds in pool.map(k, [(cls, c) for c in cs], chunksize=20):
                tot.update(kinds); br += n; unf += not done
            print(f'{cls} N={len(cs[0])} branches={br} unfinished={unf} {dict(tot)}', flush=True)
