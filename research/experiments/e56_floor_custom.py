"""N103: run the frozen e48 N36 driver at a custom gap floor (CMIN 0.06) without editing e48.
usage: N56_GAP=<gap> N36_SUFFIX=_G<..> [N36_* as e48] e56_floor_custom.py <j> <+|->
Sets E17.GAP, N8.CMIN before calling e48.n36 with N36_FLOOR=A (the branch that sets nothing), so the custom values
stand. The output's 'floor' field reads 'A' and its GAP/CMIN fields carry the custom values; the suffix must name the
floor so no floor-A file is touched."""
import os, sys
import e17_universal_cone as E17
import e32_n8_family as N8
import e48_n36_37 as M

if __name__ == '__main__':
    g = float(os.environ['N56_GAP']); suf = os.environ.get('N36_SUFFIX', '')
    assert 0.0 < g < 0.10 and suf.startswith('_G'), (g, suf)
    for f in (f'n36_{sys.argv[1]}{sys.argv[2]}{suf}.json', f'n8_n36_{sys.argv[1]}{sys.argv[2]}{suf}_14.json'):
        assert not (N8.OUT / f).exists(), f'refusing to overwrite {f}'
    os.environ['N36_FLOOR'] = 'A'
    E17.GAP, N8.CMIN = g, 0.06
    M.n36(sys.argv[1], sys.argv[2])
