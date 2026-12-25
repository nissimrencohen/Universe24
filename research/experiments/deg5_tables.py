"""Geometry tables for deg5.cpp."""
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import deg3_bind16 as T, deg4_full as D
M, mul, F, INV = T.M, T.mul, T.F, T.INV
assert T.els == sorted(D.S.N)
for c in range(48):
    r = T.rep[c]; k = mul(INV[r], c); print(T.els.index(k), r, int(k in T.N0), *F[r], *F[c])
for r in range(48): print(*[mul(r, T.els[k]) for k in range(16)])
for q in range(48): print(*[mul(mul(c, T.h), INV[q]) for c in range(48)])
z = mul(T.h, T.h); print(*[mul(c, z) for c in range(48)]); print(M.ONSITE, next(c for c in range(48) if mul(c, c) == c))
