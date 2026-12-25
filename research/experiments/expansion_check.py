"""Item B (qca/PREREG_rows.md): second moment of a finite state under model.sector_map, at multiples of 6 updates."""
import sys
import numpy as np
from universe24 import model as M
TAB = M.TAB; z = TAB[M.EDGE_ROOT][M.EDGE_ROOT]; other = [TAB[g][z] for g in range(48)]
L, T = (int(a) for a in (sys.argv[1], sys.argv[2])) if len(sys.argv) > 2 else (31, 36)
xyz = np.array(np.unravel_index(np.arange(L**3), (L,)*3)).T - L//2
r2 = (xyz**2).sum(1)
bad = 0; worst = [0.0, 0.0]; downs = 0
for trial in (int(a) for a in (sys.argv[3:] or "012345")):
    rng = np.random.default_rng(trial)
    bits = np.zeros((48, L**3), int)
    near = np.flatnonzero(np.abs(xyz).max(1) <= 2)
    bits[:, near] = rng.random((48, len(near))) < (0.05, 0.2, 0.5, 0.8, 0.9, 0.98)[trial]
    v = bits+1; S = []; SQ = []; N = []
    for t in range(T+1):
        x = v-1; u = (x | x[other])[[g for g in range(48) if g < other[g]]]
        if t % 6 == 0: S.append(int(u.sum(0) @ r2)); SQ.append(int(x.sum(0) @ r2)); N.append(int(u.sum()))
        if t < T: v = M.sector_map(v, L)
    assert len(set(N)) == 1
    second = np.diff(S, 2)
    bad += not (second == 2*N[0]*12).all()                 # N t^2/3 sampled every 6 updates: second difference 24 N
    assert all(a <= b <= 2*a for a, b in zip(S, SQ))
    print(f'trial {trial}: pairs N={N[0]} second differences {sorted(set(second.tolist()))} expected {24*N[0]}; S_Q/S from {SQ[0]/S[0]:.2f} to {SQ[-1]/S[-1]:.2f}')
print('mismatches', bad)
