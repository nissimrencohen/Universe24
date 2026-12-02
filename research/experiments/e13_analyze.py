"""Addendum analysis (qca/PREREG_D6_step3_ADDENDUM.md): t90_rec, t90_otoc, H-slowdown verdicts
(primary: E13 matched qubit pair), secondary slab (E14), port-law context (E10 series + E12),
and the POST-HOC / EXPLORATORY step-2 re-analysis (E08). Writes runs/E13_qubit_pair/analysis.json."""
import json
import numpy as np
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from qca.manybody import page_entropy

RUNS = Path(__file__).resolve().parents[1] / 'runs'
GT = 'gt_T'


def t90_rec(series, ideal, n_cells, imax):
    """series: {t: {region: {'I', 'size'}}}; ideal: {region: {'I'}}. First t meeting both conditions."""
    big, small = n_cells // 2 + 1, n_cells // 3
    for t in sorted(series, key=int):
        reg = series[t]
        ok_big = all(v['I'] >= 0.9 * ideal[k]['I'] for k, v in reg.items() if v['size'] >= big)
        ok_small = all(v['I'] <= ideal[k]['I'] + 0.1 * imax for k, v in reg.items() if v['size'] <= small)
        if ok_big and ok_small:
            return int(t)
    return GT


def t90_otoc(C, C_ideal):
    for t in sorted(C, key=int):
        if C[t] >= 0.9 * C_ideal:
            return int(t)
    return GT


def slower(a, b):
    """True iff a > b; gt_T > any number; gt_T vs gt_T is 'not distinguishable' (False)."""
    if a == GT and b == GT:
        return False
    if a == GT:
        return True
    if b == GT:
        return False
    return a > b


def load(p):
    return json.loads(p.read_text()) if p.exists() else None


def pair(prefix, folder, n_cells, imax_fn, members=('cons', 'brok')):
    out = {}
    for m in members:
        r = load(RUNS / folder / f'{prefix}_{m}.json')
        if r is None:
            out[m] = 'NOT RUN'
            continue
        imax = imax_fn(r)
        out[m] = {'t90_rec': t90_rec(r['traj']['I'], r['ideal'], n_cells, imax),
                  't90_otoc': t90_otoc(r['otoc']['C'], r['otoc']['C_ideal']),
                  'C_over_ideal': {t: round(c / r['otoc']['C_ideal'], 3) for t, c in r['otoc']['C'].items()},
                  'I_over_Imax_last': {k: round(v['I'] / imax, 3) for k, v in r['traj']['I'][str(max(r['times']))].items()},
                  'ideal_over_Imax': {k: round(v['I'] / imax, 3) for k, v in r['ideal'].items()},
                  'number_weight_spread_last': r['traj']['number_weights'][str(max(r['times']))]}
    if all(isinstance(out[m], dict) for m in members):
        c, b = out['cons'], out['brok']
        out['slower_rec'] = slower(c['t90_rec'], b['t90_rec'])
        out['slower_otoc'] = slower(c['t90_otoc'], b['t90_otoc'])
        out['H_slowdown'] = out['slower_rec'] and out['slower_otoc']
    return out


def posthoc_step2():
    """POST-HOC / EXPLORATORY: step-3 MI metric on step-2 E08 outputs (Page-formula ideal)."""
    rows = {}
    for cid in 'ABCDE':
        r = load(RUNS / 'E08_qca_measure' / f'{cid}.json')
        if r is None:
            continue
        d, N, T = 2 ** r['log2d'], len(r['dist']), r['T']
        d = int(round(d)); imax = 2 * np.log2(d)
        reg = {int(k): v for k, v in r['recover_law']['I_R_region_at_T'].items()}
        ideal = {k: np.log2(d) + page_entropy(d ** k, d ** (N - k) * d) - page_entropy(d ** (k + 1), d ** (N - k))
                 for k in reg}
        big, small = N // 2 + 1, N // 3
        absok = all(reg[k] / imax >= 0.9 for k in reg if k >= big) and all(reg[k] / imax <= 0.1 for k in reg if k <= small)
        dev = max(abs(reg[k] - ideal[k]) / imax for k in reg)
        single = {int(t): v for t, v in r['recover_law']['I_R_single_over_time'].items()}
        t_small = next((t for t in sorted(single) if single[t][0] <= ideal.get(1, 0) + 0.1 * imax), GT)
        rows[cid] = {'LABEL': 'POST-HOC / EXPLORATORY', 'H_collective_abs_at_T': absok,
                     'max_dev_from_page_ideal_T': round(dev, 4), 'H_collective_cal_at_T': dev <= 0.10,
                     'I_over_Imax_T': {k: round(v / imax, 3) for k, v in sorted(reg.items())},
                     'page_ideal_over_Imax': {k: round(v / imax, 3) for k, v in sorted(ideal.items())},
                     'first_t_cell0_at_ideal_plus_0.1': t_small,
                     'note': 'regions only at T in step 2; t90_rec evaluable only for its single-cell part'}
    return rows


def port_context():
    """Port-law t90 (E10 ball series vs sector-Haar at T; E12 OTOC). Context only (different law)."""
    rows = {}
    for cid, n_cells in (('A3', 27), ('A4', 27), ('B6', 8)):
        r = load(RUNS / 'E10_qca_conserved' / f'{cid}.json')
        o = load(RUNS / 'E12_qca_conserved_otoc' / f'{cid}.json')
        if r is None:
            continue
        ideal = {k: v for k, v in r['haar']['at_T'].items() if k.startswith('ball')}
        rows[cid] = {'t90_rec': t90_rec(r['law']['series'], ideal, n_cells, r['Imax']),
                     't90_otoc': t90_otoc(o['C'], o['C_ideal']) if o else 'NOT RUN',
                     'C_over_ideal': {t: round(c / o['C_ideal'], 3) for t, c in o['C'].items()} if o else None}
    return rows


if __name__ == '__main__':
    summary = {
        'PRIMARY_qubit_pair': {f: pair(f, 'E13_qubit_pair', 27, lambda r: 2.0) for f in ('dil', 'half')},
        'SECONDARY_slab_same_law': {f: pair(f, 'E14_slab_pair', 4, lambda r: 2 * np.log2(6)) for f in ('3', '12')},
        'context_port_law': port_context(),
        'POSTHOC_step2': posthoc_step2()}
    p = summary['PRIMARY_qubit_pair']
    if all('H_slowdown' in p[f] for f in p):
        summary['H_slowdown_PRIMARY'] = all(p[f]['H_slowdown'] for f in p)
    (RUNS / 'E13_qubit_pair').mkdir(parents=True, exist_ok=True)
    (RUNS / 'E13_qubit_pair' / 'analysis.json').write_text(json.dumps(summary, indent=1, default=str) + '\n')
    print(json.dumps(summary, indent=1, default=str))
