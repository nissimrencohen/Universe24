"""Checks the three exact facts used in qca/SUMRULE_PROOF.md (coin-independent, no sampling):
(1) sum_h N'_h = 0; (2) N' is a vector operator for the left action with the rotation rep ROT, and ROT has the T1 character;
(3) multiplicity of T1 in rho x rho* for every irrep of 2O.  Usage: python e17_sumrule_check.py"""
import sys
import numpy as np
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[1]))
from qca.dispersion import NPRIME, LEFT, ROT, irreps

s1 = np.abs(NPRIME.sum(0)).max(); print('(1) max |sum_h N\'_h| =', s1); assert s1 < 1e-12
d = 0.0
for q in range(48):
    for i in range(3):
        lhs = LEFT[q] @ np.diag(NPRIME[:, i]) @ LEFT[q].T
        rhs = sum(ROT[q][j, i] * np.diag(NPRIME[:, j]) for j in range(3))
        d = max(d, np.abs(lhs - rhs).max())
ch = {n: np.asarray(c) for n, _, c in irreps()}
dt = np.abs(np.trace(ROT, axis1=1, axis2=2) - ch['T1']).max(); print('(2) vector-operator defect =', d, '; |tr ROT - chi_T1| =', dt)
assert d < 1e-12 and dt < 1e-12
EXPECT = {'A1': 0, 'A2': 0, 'E': 0, 'E1/2': 1, 'E5/2': 1, 'T1': 1, 'T2': 1, 'G3/2': 2}
for n, dim, c in irreps():
    m = float(np.dot(ch['T1'].conj(), np.abs(c) ** 2).real / 48)
    print('(3)', n, 'dim', dim, 'mult(T1 in rho x rho*) =', round(m, 12)); assert abs(m - EXPECT[n]) < 1e-12
print('ALL ASSERTIONS PASS')
