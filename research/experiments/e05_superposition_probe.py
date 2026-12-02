"""E05 (discussion probe): how close does the existing engine come to superposition?

(a) The capacity law, restricted to its Boolean sector, is a permutation of basis
    states. Lifted to a Hilbert space it is a permutation unitary: a 'classical
    shadow' that never creates a superposition from a basis state.
(b) The linear sector: tensor 3*L0 reference coupling (u = 3*sum w b). With r=0,
    2u+r is divisible by 6, so Rule3 gives exactly b' = M b - a: the update is
    exactly linear over the integers (superposition principle with signed
    amplitudes, hence interference/cancellation). Check (i) exact linearity,
    (ii) exact cancellation, (iii) integer bit growth.
"""
from _common import save
import numpy as np
from universe24.core import Engine, State, Tensor, compose, reference_block
from universe24.core.symmetry import require_equivariant

L = 5
ref = compose(reference_block((1, -1, 1)))
lin = Tensor(ref.gears, [(m.target, 3 * m.coeff, m.factors) for m in ref.monomials], strict_support=True)
require_equivariant(lin)
eng = Engine(lin)
rng = np.random.default_rng(5)
def st(a, b): return State(L, a, b, np.zeros((48, L**3), dtype=int))
a1, b1, a2, b2 = (rng.integers(-3, 4, (48, L**3)).astype(object) for _ in range(4))
s1, s2, s12 = st(a1, b1), st(a2, b2), st(a1 + a2, b1 + b2)
lin_ok, bits = True, []
for t in range(40):
    s1, s2, s12 = eng.step(s1), eng.step(s2), eng.step(s12)
    lin_ok &= bool(np.array_equal(s12.b, s1.b + s2.b) and np.array_equal(s12.a, s1.a + s2.a))
    bits.append(max(abs(int(v)).bit_length() for v in s12.b.flat))
# cancellation: a state plus its negative evolves to exactly zero (destructive interference)
p = st(a1, b1); m = st(-a1, -b1); z = st(a1 - a1, b1 - b1)
for _ in range(10):
    p, m, z = eng.step(p), eng.step(m), eng.step(z)
res = {'exactly_linear_40_steps': lin_ok, 'cancellation_exact': bool(np.all(z.b == 0)) and bool(np.array_equal(p.b, -m.b)),
       'max_bits_by_step': bits, 'equivariant_2O': True,
       'rewind_exact': eng.rewind(s12, 40).same_as(st(a1 + a2, b1 + b2))}
print(save('E05_superposition_probe', res))
print({k: v for k, v in res.items() if k != 'max_bits_by_step'}, 'bits at steps 1,10,20,40:', bits[0], bits[9], bits[19], bits[39])
