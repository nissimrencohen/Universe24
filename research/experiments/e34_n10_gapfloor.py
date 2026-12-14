"""N10 (PREREG_D6_step8, as amended): N8 descent with gap floor E17.GAP set to <floor>.
Run (repo venv): python e34_n10_gapfloor.py <floor> <end|start>  -> runs/E26_tnodes/n8_g<floor>_<end|start>_14.json
end = from the common N8 endpoint n8_14.json; start = from T-node 14 (lm_tensor_14)."""
import sys
import e17_universal_cone as E17
import e32_n8_family as N8

floor, which = float(sys.argv[1]), sys.argv[2]
cmin = float(sys.argv[3]) if len(sys.argv) > 3 else None
maxit = int(sys.argv[4]) if len(sys.argv) > 4 else 60
E17.GAP = floor
tag = f'_g{floor:g}_{which}'
if cmin is not None:
    N8.CMIN = cmin; tag = f'_g{floor:g}_c{cmin:g}_{which}'
N8.run(14, maxit, 'n8_14.json' if which == 'end' else None, tag)
