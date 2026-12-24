"""Full background, no empty pair: hole count per site never changes (checked on model.sector_map)."""
import random
import numpy as np
from universe24 import model as M
import holecycles as H

rng, bad, moved_bits = random.Random(7), 0, 0
for trial in range(200):
    L = rng.choice((3, 4, 5)); S = set()
    for _ in range(rng.choice((2, 8, 40, 200))):
        h = (tuple(rng.randrange(L) for _ in range(3)), rng.randrange(48))
        if (h[0], H.MATE[h[1]]) not in S:
            S.add(h)
    bits = np.ones((48, L**3), int)
    for x, g in S:
        bits[g, np.ravel_multi_index(x, (L, L, L))] = 0
    count, start = (bits == 0).sum(axis=0), bits.copy()
    for _ in range(36):
        bits = M.sector_map(bits + 1, L) - 1
        bad += not np.array_equal((bits == 0).sum(axis=0), count)
        moved_bits += not np.array_equal(bits, start)
print(f'site_count_changes={bad}/{200 * 36} states_that_differ_from_start={moved_bits}')
