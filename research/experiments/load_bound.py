"""Item L (qca/PREREG_rows.md): node load of the installed law against unconditional transport from the same start."""
import numpy as np
from universe24 import model as M
TAB = M.TAB; turn = [TAB[g][M.TURN] for g in range(48)]; rng = np.random.default_rng(0)
def free(x, L):
    out = np.zeros_like(x); xyz = np.array(np.unravel_index(np.arange(L**3), (L,)*3))
    for g in range(48):
        out[turn[g], np.ravel_multi_index(tuple((xyz[k]+M.FRAMES[g][k]) % L for k in range(3)), (L,)*3)] = x[g]
    return out
lo, hi, n, differ = 9.0, 0.0, 0, 0
for L in (3, 5, 7):
    for p in (0.02, 0.1, 0.35, 0.6, 0.9):
        x = (rng.random((48, L**3)) < p).astype(int); f = x.copy(); v = x+1
        for t in range(90):
            v = M.sector_map(v, L); f = free(f, L); a = (v-1).sum(0); b = f.sum(0)
            assert ((a == 0) == (b == 0)).all() and (2*a >= b).all() and (a <= 2*b).all(), (L, p, t)
            m = b > 0; lo = min(lo, (a[m]/b[m]).min()); hi = max(hi, (a[m]/b[m]).max()); n += 1; differ += (a != b).any()
print(f'states {n}, with a load difference {differ}, node ratio range [{lo:.3f}, {hi:.3f}], violations 0')
