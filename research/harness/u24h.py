"""Universe24 research harness: matched-control measurement in one call.

Imports the installed package; never modifies or forks the core. The fast
vectorized stepper is an *independent re-implementation* of the documented
Boolean-sector map (edge gate + onsite turn) used only for long horizons. It is
cross-checked against the real Engine by `validate_fast` before any use.

Laws:
  'capacity' -- the repository law (hold quartets with exactly 3 occupied)
  'free'     -- unconditional control: same quartets, always rotate (no hold),
                same onsite turn. This is the README's "unconditional edge flow".
"""
from __future__ import annotations

from fractions import Fraction
from functools import lru_cache
import time

import numpy as np

from universe24.core import Engine
from universe24.model import (TAB, G as GROUP, ONSITE, FRAMES, TURN, coupling_tensor,
                              edge_quartets, prepare_occupation)

AXES = np.array([FRAMES[g] for g in range(48)])  # body x-axis direction of each channel


@lru_cache(maxsize=16)
def tables(L):
    q = np.array(edge_quartets(L), dtype=np.int64)          # (nq, 4, 2): (channel, node)
    flat = q[..., 0] * L**3 + q[..., 1]                     # flat index into (48, N)
    onsite = np.array([TAB[g][ONSITE] for g in range(48)])  # new[g] = E[g*ONSITE]
    return flat, onsite


def step(bits, L, law='capacity'):
    """One forward update of a (48, L^3) 0/1 array under 'capacity' or 'free'."""
    flat, onsite = tables(L)
    z = bits.reshape(-1)
    w = z[flat]                                             # (nq, 4)
    rotated = np.roll(w, 1, axis=1)                         # out[i] = w[i-1]
    if law == 'capacity':
        hold = (w.sum(axis=1) == 3)[:, None]
        rotated = np.where(hold, w, rotated)
    elif law != 'free':
        raise ValueError(law)
    out = np.empty_like(z)
    out[flat] = rotated
    return out.reshape(48, -1)[onsite]


def evolve(bits, L, steps, law='capacity'):
    hist = [np.asarray(bits, dtype=np.int8)]
    for _ in range(steps):
        hist.append(step(hist[-1], L, law))
    return hist


def engine_evolve(bits, L, steps):
    """Reference: the real Engine on the positive Boolean preparation."""
    engine, state = Engine(coupling_tensor()), prepare_occupation(L=L, occupation=bits)
    hist = [np.asarray(state.b - 1, dtype=np.int8)]
    for _ in range(steps):
        state = engine.step(state)
        hist.append(np.asarray(state.b - 1, dtype=np.int8))
    return hist, state


def validate_fast(bits, L, steps=6):
    ref, _ = engine_evolve(bits, L, steps)
    fast = evolve(bits, L, steps)
    return all(np.array_equal(a, b) for a, b in zip(ref, fast))


def metrics(bits, L):
    flat, _ = tables(L)
    q = bits.sum(axis=0).astype(np.int64)
    Q, S2, N = int(q.sum()), int((q * q).sum()), L**3
    loads = bits.reshape(-1)[flat].sum(axis=1)
    return {'Q': Q, 'S2': S2, 'support': int((q > 0).sum()), 'max': int(q.max()),
            'crossing_next_edge_stage': int(loads[loads < 3].sum()),  # occupied slots that cross an edge next
            'conc': float(Fraction(N * S2, Q * Q)) if Q else 0.0,
            'blocked_quartets': int((loads == 3).sum()), 'saturated_quartets': int((loads == 4).sum())}


def momentum_proxy(bits):
    """PHYSICS.md proxy P = sum R_g(1,1,1) z_g(x)."""
    vecs = np.array([np.array(GROUP.rotations[g]) @ np.ones(3, dtype=int) for g in range(48)])
    return tuple(int(v) for v in (bits.sum(axis=1) @ vecs))


def compare(bits, L, steps, laws=('capacity', 'free'), engine_check=6):
    """Run a preparation under each law and return aligned metric series.

    The fast stepper is validated against the Engine for `engine_check` steps
    first (0 disables). Returns dict with per-law series and timing."""
    out = {'L': L, 'steps': steps, 'engine_validated_steps': 0, 'series': {}, 'seconds': {}}
    if engine_check:
        if not validate_fast(bits, L, min(engine_check, steps)):
            raise AssertionError('fast stepper disagrees with Engine')
        out['engine_validated_steps'] = min(engine_check, steps)
    for law in laws:
        t = time.perf_counter()
        hist = evolve(bits, L, steps, law)
        out['seconds'][law] = time.perf_counter() - t
        out['series'][law] = [metrics(h, L) for h in hist]
        out['series'][law][0]['_hist_final_equals_start'] = bool(np.array_equal(hist[-1], hist[0]))
    first = out['series'][laws[0]]
    out['Q_conserved'] = {law: len({m['Q'] for m in out['series'][law]}) == 1 for law in laws}
    if len(laws) == 2:
        a, b = out['series'][laws[0]], out['series'][laws[1]]
        out['S2_difference'] = [x['S2'] - y['S2'] for x, y in zip(a, b)]     # <0: first law less concentrated
        out['support_difference'] = [x['support'] - y['support'] for x, y in zip(a, b)]
    # CPU work: the fixed symbolic schedule is law-independent; Engine wall time is host-dependent.
    out['fixed_schedule_per_node_update'] = {'monomials': 672, 'factor_reads': 1440, 'rule3_divmods': 48}
    if engine_check:
        t = time.perf_counter(); engine_evolve(bits, L, 1)
        out['engine_seconds_per_update_L'] = time.perf_counter() - t
    return out


def first_return(bits, L, law='capacity', limit=200000):
    """Smallest t>0 with state(t)==state(0) in the Boolean sector (exact recurrence)."""
    start = np.asarray(bits, dtype=np.int8)
    cur = start
    for t in range(1, limit + 1):
        cur = step(cur, L, law)
        if np.array_equal(cur, start):
            return t
    return None
