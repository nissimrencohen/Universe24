"""PREREG_LOCAL_minfix amendment. Usage: open14.py i (0..2): the i-th open 14-bit set, limit 3600 s. One line."""
import itertools, json, sys, time
import p1w_search  # noqa: F401
import mf_milp as F

first = [p for p in F.PAIRS if 0 in p][0]
rest = [p for p in F.PAIRS if p != first]
done = {tuple(r['V']): r['key'] for r in map(json.loads, (F.HERE / 'milp_int_14.jsonl').read_text().splitlines())}
todo = [V for V in (tuple(sorted(sum(c, first))) for c in itertools.combinations(rest, 6)) if done.get(V) != 'proven_no']
assert len(todo) == 3, len(todo)
V = todo[int(sys.argv[1])]
t = time.time()
r = F.solve(V, 3600)
key = 'MOVES_B' if (r['best'] or 0) > 0.5 else 'proven_no' if r['status'] == 0 else 'undecided'
(F.HERE / f'open14_{sys.argv[1]}.json').write_text(json.dumps(dict(V=V, key=key, **r)))
print(f'set14 {sys.argv[1]} {key} s={time.time() - t:.0f}')
