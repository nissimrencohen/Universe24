"""Build research/LEDGER.md: curated rows below plus rows extracted from FINDINGS.md (F) and PREREG_D6_step8.md (N)."""
import re, subprocess, pathlib
R = pathlib.Path(__file__).resolve().parents[1]
AUD, PC = 'research/audit', 'research/local-census'
git = lambda *a: subprocess.run(['git', *a], cwd=R.parent, capture_output=True, text=True, check=True).stdout
def last(path, ref='origin/research/audit'):
    return git('log', '-1', '--format=%h', ref, '--', path).strip() or '?'
subjects = [l.split(' ', 1) for l in git('log', '--reverse', '--format=%h %s', 'origin/research/audit', 'origin/research/local-census').splitlines()]
def bymsg(tag):
    hit = [h for h, s in subjects if re.search(r'\b%s\b' % tag, s)]
    if hit: return hit[-1]
    f = 'FINDINGS.md' if tag[0] == 'F' else 'qca/PREREG_D6_step8.md'   # else: commit that first wrote the id
    first = git('log', '--reverse', '--format=%h', '-G', r'\b%s\b' % tag, 'origin/research/audit', '--', 'research/' + f).split()
    return first[0] + ' (first written)' if first else '-'
def clean(s, n=230):
    s = re.sub(r'\s+', ' ', s.replace('|', '/').replace('**', '')).strip()
    return s if len(s) <= n else s[:n].rsplit(' ', 1)[0] + ' ...'
def verdict(t):
    u = t.lower()
    if re.search(r'unscored|uncertified|inconclusive|stopped|not certified|marginal', u): return 'partial'
    if re.search(r'fail|rejected|not met|not found|null\b|no hit|not reached|refuted', u): return 'ruled out'
    if re.search(r'pass|verified|proved|confirmed|holds|certified|met\b', u): return 'holds'
    return 'open (read source)'
HEAD = '| id | question / file | method | result | verdict | commit | branch | PHYSICS row |\n|---|---|---|---|---|---|---|---|\n'
def table(rows): return HEAD + ''.join('| ' + ' | '.join(r) + ' |\n' for r in rows)
# PHYSICS rows: M momentum/Maxwell, G geometry, B bodies/species, C clocks, E Einstein, BB cosmology, Q quantum, - none
def P(i, q, f, meth, res, v, row):   # PC rows
    return [i, clean(q) + ' (`qca/%s`)' % f, meth, clean(res, 300), v, last('research/qca/' + f, 'origin/research/local-census'), PC, row]
def A(i, q, f, meth, res, v, row, c=None):
    return [i, clean(q) + ' (`%s`)' % f, meth, clean(res, 300), v, c or last('research/' + f), AUD, row]
installed = [
 A('clocks', '3- and 4-carrier material cycles (clocks)', 'qca/PREREG_clocks.md', 'exhaustive + proof', 'No material cycle for N<=4; N=5,6 none in 1.9M bounded starts. Occupied-class counts conserved (reviewed, narrow limits)', 'ruled out (N<=4)', 'C, B'),
 A('H1', 'holes in the filled state', 'qca/PREREG_holes.md', 'exhaustive', 'Rediscovery of the PC hole result; nothing new', 'ruled out (duplicate)', 'B'),
 A('S1', 'periodic orbits on general integer states', 'qca/PREREG_states.md', '64,152 starts', '0 periodic; 63,028 grow (cap), 1,124 spread; values -1..1 on one quartet only', 'partial', 'B, C'),
 A('rows-B/A/L', 'PHYSICS row items from the PC ranking', 'qca/PREREG_rows.md', 'proof + simulation', 'd field has no propagating long-wave mode at fixed b; load ratios in [0.5,2]; B and A narrowed after review', 'holds (narrow)', 'M, G'),
 P('D1', 'conserved momentum vector, range 1', 'PREREG_LOCAL_census.md', 'linear census', 'A conserved vector exists, counted per diagonal: kinematic only', 'holds (kinematic)', 'M'),
 P('D1b', 'momentum at range 2, degree 2', 'PREREG_LOCAL_census2.md', 'linear census', '10 invariants as at range 1: no interacting momentum', 'ruled out (range<=2, deg<=2)', 'M'),
 P('D3', 'static hole as a body', 'PREREG_LOCAL_hole.md', 'exhaustive second hole', 'No second hole moves the static hole', 'ruled out', 'B'),
 P('D4', 'probe delay as a metric', 'THEOREM_LOCAL_blocking.md', 'simulation + theorem', 'Probe-dependent delay; pair occupancy is free', 'ruled out', 'G'),
 P('blocking', 'what never interacts', 'THEOREM_LOCAL_blocking.md', 'proof, reviewed', 'Pair occupancy u is free flight; no bound interacting finite set in empty space', 'holds (theorem)', 'B, C'),
 P('d-linear', 'do extra bits interact', 'THEOREM_LOCAL_dlinear.md', 'proof, reviewed', 'd moves by a permutation set by u alone', 'holds (theorem)', 'B'),
 P('G1b', 'transport of the doubly occupied charge', 'PREREG_LOCAL_dtransport.md', 'simulation', 'z = 2.00, 1.95, 1.81: diffusive at p=0.2, 0.5; p=0.8 not established', 'partial', 'M'),
 P('tracer', 'long-time motion of d', 'PREREG_LOCAL_tracer.md', 'exact Markov + simulator', 'Solved exactly by the cloud; simulator agrees; two registration errors noted', 'holds', 'M'),
 P('background', 'excitations on a partly filled background', 'PREREG_LOCAL_background.md', 'N=2 sets, N=3-6 random', 'No bound interacting set with a new velocity', 'ruled out (N=2; random beyond)', 'B'),
 P('holecycles', 'interacting hole cycles on a full background', 'PREREG_LOCAL_holecycles.md', 'exhaustive + proof', 'Interacting period-12 pair, static by a short proof; no mover', 'holds (static only)', 'B, C'),
]
variant = [
 A('G1', 'quartet gates that allow bound sets', 'qca/PREREG_gates.md', 'exhaustive N=2, sampled N=3-6', 'Resting pairs only, none moves (32 gates)', 'ruled out (moving)', 'B'),
 A('G2', 'deep soups in the 32-gate class', 'qca/PREREG_gates.md', '1.43e9 groups', 'No hit', 'partial (sampled)', 'B'),
 A('G3', 'onsite turn x gate (1,536 laws)', 'qca/PREREG_gates.md', 'soups', '0 moving; resting interacting sets on at-rest turns', 'partial', 'B'),
 A('G4', '512 at-rest laws', 'qca/PREREG_gates.md', 'soups + exhaustive reach', '0 moving; 12 onsite turns confine every carrier to radius 2 (exact)', 'ruled out (12 turns)', 'B'),
 A('G5', '13 most plausible laws, deeper', 'qca/PREREG_gates.md', 'soups', '25 resting, 0 moving', 'ruled out (sampled)', 'B'),
 A('momentum-fix', 'smallest degree-3 step change with momentum exchange', 'qca/PREREG_momentum.md', 'Boolean search, cap', 'Not found within cap; not a proof', 'open', 'M'),
 A('Q8-1', 'three carriers under an 8-slot block', 'qca/PREREG_q8.md', 'exhaustive', 'Resting 3-carrier sets, none at the installed turn, no motion (reviewed, narrowed)', 'partial', 'B'),
 A('Deg-3', 'degree-3 gates on 8 slots', 'qca/PREREG_deg3.md', 'exhaustive, reviewed', 'No two-way positional binding in 136 gates', 'ruled out', 'B, C'),
 A('Deg-3b..e', '16 slots, 9 symmetric subclasses', 'qca/PREREG_deg3.md', 'solver', 'All closed: no binding', 'ruled out', 'B, C'),
 A('Deg-4', 'whole 16-slot class, degree <= 3 both ways', 'qca/PREREG_deg3.md', 'CP-SAT complete (209 classes), reviewed', '288 gates, no two-way positional binding', 'ruled out', 'B, C'),
 A('Deg-4b', '56 gates whose inverse exceeds degree 3', 'qca/PREREG_deg3.md', '1,277,952 starts', 'No hold', 'ruled out', 'B, C'),
 A('Deg-4-check', 'second solver (SAT) for Deg-4', 'qca/PREREG_deg3.md', 'CaDiCaL per class', '140 of 209 classes confirmed at 2026-12-26, none missed; job still running', 'partial (running)', '-'),
 A('Deg-5', 'two-stage clocked laws, 3 carriers', 'qca/PREREG_deg5.md', 'exhaustive over pairs, reviewed', '25,280 gate pairs: no two-way hit in registered starts. Second-partition bug found and fixed', 'ruled out (those starts)', 'B, C'),
 A('Deg-5b', 'two-stage, 4 carriers', 'qca/PREREG_deg5.md', '4,853,760 laws, not reviewed', 'No hit', 'ruled out (those starts)', 'B, C'),
 A('Deg-5c', 'three-stage laws', 'qca/PREREG_deg5.md', 'random sample', 'No hit in 64,931,498 laws; a sample only', 'open', 'B, C'),
 P('D5-degree', 'smallest degree of a one-end momentum fix', 'PREREG_LOCAL_mindegree.md', 'MILP (not exact)', 'None at degree <=4; found at degree 5', 'holds (degree 5)', 'M'),
 P('minfix', 'degree-3 momentum fix, 12-16 bits', 'PREREG_LOCAL_minfix.md', 'MILP', '12 and 14 bits none; 16 bits undecided', 'partial', 'M'),
 P('shear', 'viscous momentum transport in the degree-5 law', 'PREREG_LOCAL_shear.md', 'simulation', 'z about 2.0-2.1 at L=48,64,96 (one seed)', 'holds (viscous, not reviewed)', 'M'),
 P('sound', 'sound wave in the degree-5 law', 'PREREG_LOCAL_sound.md', 'simulation L=128, reviewed', 'Speed about 0.333 in (100),(011),(111); registered bar met, narrowed. Not Lorentz invariance', 'holds (narrow)', 'M'),
 P('bound-d5', 'bound sets in the degree-5 law', 'PREREG_LOCAL_bound.md', 'exhaustive N<=4', 'None bound', 'ruled out (N<=4)', 'B'),
 P('family', 'any one-end map with bound sets', 'PREREG_LOCAL_family.md', 'on-demand exact search', 'None from stated starts; first run void (lone-slot flaw)', 'ruled out (those starts)', 'B'),
 P('node', 'bound sets among whole-node collision rules', 'PREREG_LOCAL_node.md', 'search', 'Pairs exist only if the rule also moves the pair off free motion; none when centre of mass stays free', 'ruled out (that class)', 'B'),
 P('edgegate', 'gates on a whole edge (16 slots)', 'PREREG_LOCAL_edgegate.md', 'exhaustive N=2,3', 'One fragile mover (reviewed), fails sturdiness; one retraction and one bug run', 'partial', 'B'),
 P('distance', 'smallest gate change with two-way interaction', 'PREREG_LOCAL_distance.md', 'exhaustive + soups', 'Distance 1: resting fragile cages; smallest moving set found at distance 3, not sturdy', 'partial', 'B'),
 P('oneway', 'can a quartet gate bind mutually', 'THEOREM_LOCAL_oneway.md', 'proof, reviewed', 'No: pair counts evolve triangularly', 'holds (theorem)', 'B'),
 P('delay', 'pair-signal delay under the rank-1 change', 'PREREG_LOCAL_delay.md', '1.25e8 periodic media', 'Signals can be delayed but no medium acts on all alike (best 0.266)', 'ruled out as metric (search)', 'G, E'),
 P('mom3-edge', 'degree-3 momentum exchange on one edge', 'PREREG_LOCAL_mom3.md', 'MILP + exact integer proof, reviewed', 'No exchange (16-slot edge and order-12 block)', 'ruled out', 'M'),
 P('mom3-node', 'degree-3 momentum exchange on the whole node (48)', 'PREREG_LOCAL_mom3.md', 'sampled slot sets, HiGHS', 'First run failed at 35 min (HiGHS crash): about 19,500 sets, no hit. Supervisor added (04dca69, 3b009d9); registered search open', 'partial', 'M'),
]
quantum = [
 A('D6-step1', 'covariant unitary single-particle walk', 'FINDINGS.md', 'construction', 'Exists (F21); front much less anisotropic than classical (F22, preliminary)', 'holds', 'Q'),
 A('D6-step2', 'many-body scrambling', 'qca/PREREG_D6_step2.md', 'exact statevector', 'Primary hypothesis fails in all five configurations', 'ruled out', 'Q'),
 A('D6-step3', 'conserved charge fermions', 'qca/PREREG_D6_step3.md', 'exact statevector', 'Collective encoding does not survive; H-conserved and H-slowdown fail', 'ruled out', 'Q'),
 A('D6-step4', 'emergent isotropy and geometry', 'qca/PREREG_D6_step4.md', 'dispersion', 'Weyl and spin-1 cones isotropic; spin-3/2 anisotropic; no common speed', 'ruled out', 'M, G'),
 A('D6-step5', 'universal light cone', 'qca/PREREG_D6_step5.md', 'optimisation + proof', 'Sum rule proved: 14 species cannot share one speed; codim-12 cone only for k < 1e-3; NULL', 'ruled out', 'M'),
 A('D6-step6', 'reverse engineering by derivation', 'qca/PREREG_D6_step6.md', 'derivation + numerics', 'See F findings R1-R5 and F47-F59', 'partial', 'M'),
 A('D6-step7', 'A1, C2, I1', 'qca/PREREG_D6_step7.md', 'numerics', 'Gap-rule test inconclusive; inverse Weyl search null', 'partial', 'M'),
 A('top5', 'known-theory checks (causal sets, holography, CDT)', 'PREREG_TOP5_cloud.md', 'simulation', 'Bars pass where checked; reproduces known theory only', 'holds (no novelty)', 'G, Q'),
 P('C3', 'long-time internal entanglement across coins', 'PREREG_LOCAL_coin_entropy.md', 'numerics', '351 of 500 coins, 5.43-5.55 bits; stability check missing', 'partial', 'Q'),
 P('C2b', 'inverse Anderson at flat coins', 'NOTE_C2b_flatcoins.md', 'premise check', 'Tested flat coins have finite hopping blocks', 'partial', 'Q'),
 P('P1', 'coin with two-particle gap and fast cone', 'PREREG_LOCAL_composite.md', 'search, reviewed', 'PASS: 17/11/10 coins', 'holds', 'B'),
 P('P1b', 'mobile composites', 'PREREG_LOCAL_composite_P1b.md', 'closed before running', 'Bandwidth bounded by the fixed gap window', 'ruled out (by argument)', 'B'),
 P('H-W', 'wide window and fast constituents', 'PREREG_LOCAL_composite_W.md', 'search', 'Best 1.0434 vs bar 1.0472: not found', 'ruled out (search)', 'B'),
 P('H-W2', 'finer certificate of H-W coins', 'PREREG_LOCAL_composite_W2.md', 'certificate, reviewed', 'PASS, window 1.1073 (near-certain verification)', 'holds', 'B'),
 P('P1b2', 'tight and mobile pairs', 'PREREG_LOCAL_composite_P1b2.md', 'numerics', 'Tight pairs slower than a free pair', 'ruled out', 'B'),
 P('P1b3', 'any interaction strength', 'PREREG_LOCAL_composite_P1b3.md', 'numerics', 'FAIL on 6 kept phi; 5 stopped for futility', 'ruled out', 'B'),
 P('P1b4', 'every certified coin', 'PREREG_LOCAL_composite_P1b4.md', 'numerics', 'FAIL on all 12 cells', 'ruled out', 'B'),
 P('P1c', 'velocity-matched contact interaction', 'PREREG_LOCAL_composite_P1c.md', 'numerics', 'same/opp FAIL; perp jobs hung and were never measured', 'partial (perp lost)', 'B'),
]
# F rows
ft = (R / 'FINDINGS.md').read_text(); seen = {}
for m in re.finditer(r'^\*\*(F\d+)\.\s*(.+?)\*\*(.*)$', ft, re.M):
    seen.setdefault(m[1], (m[2], m[2] + ' ' + m[3]))
for m in re.finditer(r'^## (F\d+)\s*(?:—|-|:)?\s*(.+)$', ft, re.M):
    seen.setdefault(m[1], (m[2], m[2]))
frows = [[k, clean(t, 200), 'see FINDINGS.md', '-', verdict(full), bymsg(k), AUD, '-' if int(k[1:]) < 20 else 'Q/M (separate law)'] for k, (t, full) in sorted(seen.items(), key=lambda x: int(x[0][1:]))]
# N rows
st = (R / 'qca/PREREG_D6_step8.md').read_text()
parts = re.split(r'^(#{2,4} .*)$', st, flags=re.M); secs = list(zip(parts[1::2], parts[2::2]))
ids = {}
for h, body in secs:
    for tag in re.findall(r'\bN\d+[a-z]?\b', h.split('(')[0]):
        d = ids.setdefault(tag, {'q': None, 'r': None})
        if re.search(r'result|score', h, re.I): d['r'] = d['r'] or h.lstrip('# ') + ' :: ' + body.strip()[:400]
        elif not re.search(r'amendment|review|note', h, re.I): d['q'] = d['q'] or h.lstrip('# ')
nrows = []
for k, d in sorted(ids.items(), key=lambda x: (int(re.search(r'\d+', x[0])[0]), x[0])):
    res = d['r']
    nrows.append([k, clean(d['q'] or '(no separate registration heading)', 170), 'Universe24-Q numerics', clean(res, 260) if res else 'no result heading found', verdict(res[:450]) if res else 'open (read source)', bymsg(k), AUD, '- (separate law)'])
kab = '''## Kabbalah track (background; NOT in this repository)
Relayed on 2026-12-26 by another of the user's sessions from the user's notes. **Not verified here**; no code or commit
for it was seen in this repository. Rounds 1-6 live in a channel document and its file folder.

| item | relayed result | verdict (as relayed) |
|---|---|---|
| Ari tree quantum walk, Keter to Malkhut | 0.82, p=0.0003; explained by near-cospectral Keter/Malkhut | explained |
| Gra tree | 0.88, p=0.003 | open |
| Kircher tree | no effect | ruled out |
| 231 gates | p=0.22, nothing | ruled out |
| Sefer Yetzirah cube, cone anisotropy | 0.037; mixed faces/edges/corners 73/20/7% gives 0.0003 in momentum space | open |
| Cube inside the repository step rule | failed: 0.27 vs best coin 0.12 | ruled out |
| Triad coin on cube (queued 23 Dec) | result unknown | lost |
'''
nxt = '''## Next steps, ranked by score = P(meaningful) x value / cost (estimates by judgment, not measured)
| rank | step | P | value | cost | score |
|---|---|---|---|---|---|
| 1 | Grant write-up from the reviewed results (scope statements, this ledger, PHYSICS_proposed wording) | 0.9 | 4 | low | high |
| 2 | Finish the second-solver check of Deg-4 (running) | 0.99 | 2 | 4 cores, hours | medium |
| 3 | Review the unreviewed rows the grant would cite (Deg-5b, shear, mom3 other blocks) | 0.8 | 2 | low | medium |
| 4 | Whole-node degree-3 momentum search (PC, registered, open) | 0.05 | 5 | 6 h, 10 processes | low |
| 5 | Degree-5 momentum law: can sound and particles share a speed (needs a new lone-carrier law) | 0.1 | 4 | days | low |
| 6 | More random samples of multi-stage block laws | 0.02 | 4 | cores | very low |
'''
out = '''# Experiment ledger (built 2026-12-26 by `experiments/ledger.py`; rerun it to refresh)
Read this before registering anything. Verdicts: **ruled out** (within the stated scope only), **holds**, **partial**,
**open**, **lost**. Sections A-C are hand-written from the result blocks. Sections D-E are **extracted by script**: their
verdicts come from keywords and can be wrong, so read the source before citing one. PHYSICS rows: M momentum/Maxwell,
G geometry, B bodies/species, C clocks, E Einstein, Q quantum. No Unestablished row has been closed; two were narrowed.
`commit` is the last commit that touched the file (or named the id); `-` means no commit message names it.
CPU/OOM losses known: one cloud run lost to a container restart (N60, rerun; relayed), P1c perp jobs never measured.

## A. Installed law (capacity-scatter48)
''' + table(installed) + '\n## B. Changed gates and step laws (not Universe24)\n' + table(variant) + '\n## C. Quantum research laws (Universe24-Q) and local composites\n' + table(quantum) + '\n' + kab + '\n' + nxt + '\n## D. Numbered findings (extracted)\n' + table(frows) + '\n## E. Numbered Universe24-Q runs, N series (extracted from PREREG_D6_step8.md and headings)\n' + table(nrows)
(R / 'LEDGER.md').write_text(out)
print(len(installed), len(variant), len(quantum), len(frows), len(nrows), len(out))
from collections import Counter
print(Counter(r[4] for r in frows), Counter(r[4] for r in nrows), sum(r[3].startswith('no result') for r in nrows), sum(r[5] == '-' for r in nrows))
