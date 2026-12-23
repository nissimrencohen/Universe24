"""Sanity for 'none' at d <= 4: same constraints must be feasible without the demand, and max fill must be 0."""
import numpy as np
from scipy.optimize import milp, linprog, LinearConstraint, Bounds
import mindeg as M
for d in (3, 4):
    high = [s for s in M.W if bin(s).count('1') > d]
    rhs = M.MOB[high] @ M.bit[:, 0]
    A = np.vstack([M.ONE, M.HIT, M.MOB[high] @ M.Y0])
    b = np.r_[np.ones(len(M.ONE) + len(M.HIT)), rhs]
    fill = M.Y0[M.empty].sum(0)
    res = milp(-fill, integrality=np.ones(len(M.CHOICE)), bounds=Bounds(0, 1), constraints=[LinearConstraint(A, b, b)],
               options={'time_limit': 100})
    lp = linprog(-fill, A_eq=A, b_eq=b, bounds=(0, 1))
    print(f'd<={d} milp status={res.status} max_fill={None if res.x is None else round(-res.fun, 6)} lp_max={round(-lp.fun, 6)}')
