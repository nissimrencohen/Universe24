"""e56 with a pin-release fix for e32.trial (implementation-error fix after N116; e32 itself stays frozen).

e32.trial pins every gap that the unconstrained step pushes below floor + 1e-4 and never releases a pin, so a
near-floor gap that the unconstrained step lowers stays frozen even when the constrained optimum would raise it
(N116: T2[J3]|E held at the floor with a wrong-sign multiplier). Here, after e32's pin loop, each pinned gap is
tentatively dropped; the drop is kept if the step without it (a) leaves that gap's linearized value >= its current
value, (b) does not push any other unpinned gap below floor + 1e-4 while lowering it, and (c) predicts at least the
same decrease. Repeats until no pin can be dropped. Everything else is e56.
Usage: N56_GAP=<g> N36_SUFFIX=_G.. python e57_floor_release.py <j> <+|->
"""
import os, sys
import numpy as np
import e17_universal_cone as E17
import e32_n8_family as N8
import e48_n36_37 as M

_orig_trial = N8.trial
RELEASES = []


def trial_release(p, K, J, r, g, G, delta):
    z, pred, act = _orig_trial(p, K, J, r, g, G, delta)
    act = set(act)
    changed = True
    while changed and act:
        changed = False
        for a in sorted(act):
            rest = sorted(act - {a})
            E = G[rest] @ K if rest else None
            z2, pred2 = N8.tr_step(J, r, delta, E)
            lin = g + G @ (K @ z2)
            bad = [b for b in np.where(lin < E17.GAP + 1e-4)[0] if b not in act and lin[b] < g[b]]
            if lin[a] >= g[a] and not bad and pred2 >= pred - 1e-15:
                act.discard(a); z, pred = z2, pred2; changed = True
                RELEASES.append(int(a))
                break
    return z, pred, sorted(int(a) for a in act)


if __name__ == '__main__':
    g = float(os.environ['N56_GAP']); suf = os.environ.get('N36_SUFFIX', '')
    assert 0.0 < g < 0.10 and suf.startswith('_G'), (g, suf)
    for f in (f'n36_{sys.argv[1]}{sys.argv[2]}{suf}.json', f'n8_n36_{sys.argv[1]}{sys.argv[2]}{suf}_14.json'):
        assert not (N8.OUT / f).exists(), f'refusing to overwrite {f}'
    os.environ['N36_FLOOR'] = 'A'
    E17.GAP, N8.CMIN = g, 0.06
    N8.trial = trial_release
    M.n36(sys.argv[1], sys.argv[2])
    print('E57 releases', len(RELEASES), sorted(set(RELEASES)), flush=True)
