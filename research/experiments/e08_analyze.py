"""Apply the pre-registered D6 step-2 criteria (research/qca/PREREG_D6_step2.md) to E08 outputs."""
import json, sys
import numpy as np
from pathlib import Path

RUN = Path(__file__).resolve().parents[1] / 'runs' / 'E08_qca_measure'


def late_mean(S1, T):
    return np.mean(np.array(S1[T - 3:T + 1]), axis=0)          # per cell


def first_t(S1, P1, frac=0.9):
    return next((t for t, s in enumerate(S1) if np.mean(s) >= frac * P1), None)


def analyze(r):
    T, P1, N = r['T'], r['P1'], len(r['dist'])
    mx = 2 * r['log2d']
    law_late = late_mean(r['law']['S1'], T)
    out = {'config': r['config'], 'cell': r['cell'], 'L': r['L'], 'P1': P1, 'log2d': r['log2d']}
    out['Sbar'] = float(law_late.mean()); out['Sbar_over_P1'] = out['Sbar'] / P1
    out['min_cell_late_over_P1'] = float(law_late.min() / P1)
    out['H_sat'] = out['Sbar_over_P1'] >= 0.95 and out['min_cell_late_over_P1'] >= 0.90
    D = np.array(r['law']['D'])
    out['min_y_max_t_D'] = float(D[:, 1:].max(axis=0).min())
    out['otoc_law'] = r['otoc_law']; out['otoc_max'] = max(r['otoc_law'].values())
    out['H_spread'] = out['min_y_max_t_D'] >= 0.05 and out['otoc_max'] >= 0.9
    out['PRIMARY'] = out['H_sat'] and out['H_spread']
    Ds = np.array(r['shadow']['D'])
    far_cells = [y for y in range(N) if r['dist'][y] >= 2]
    out['shadow_D_far_max'] = float(Ds[:, far_cells].max()) if far_cells else 0.0
    out['shadow_clock_otoc_max_abs'] = max(abs(v) for v in r['otoc_shadow_clock'].values())
    out['shadow_shift_otoc'] = r['otoc_shadow_shift']
    out['control_ok'] = out['shadow_D_far_max'] < 1e-12 and out['shadow_clock_otoc_max_abs'] < 1e-10
    out['shadow_Sbar_over_P1'] = float(late_mean(r['shadow']['S1'], T).mean() / P1)
    rec = r['recover_law']; IT = rec['I_R_single_over_time'][str(T)]
    out['I_R_single_at_T'] = [round(v, 4) for v in IT]; out['I_R_max'] = mx
    regions = {int(k): v for k, v in rec['I_R_region_at_T'].items()}
    out['I_R_regions_at_T'] = {k: round(v, 4) for k, v in sorted(regions.items())}
    big = [v for k, v in regions.items() if k >= N // 2 + 1]
    out['H_where_strong'] = all(v >= 0.5 * mx for v in IT)
    out['H_where_scrambling'] = all(v <= 0.1 * mx for v in IT) and all(v >= 0.9 * mx for v in big)
    out['H_where_single_cell_part'] = all(v <= 0.1 * mx for v in IT)
    out['H_where_region_part'] = all(v >= 0.9 * mx for v in big)
    out['shadow_I_R_0_at_T'] = r['recover_shadow']['I_R_single_over_time'][str(T)][0]
    out['MI_late_law'] = float(np.mean(r['law']['MI_0_far'][T - 3:]))
    out['MI_late_shadow'] = float(np.mean(r['shadow']['MI_0_far'][T - 3:]))
    out['MI_haar'] = r['haar']['MI_0_far']
    out['t90_law'] = first_t(r['law']['S1'], P1)
    if 'random_circuit' in r:
        out['t90_random_circuit'] = first_t(r['random_circuit']['S1'], P1)
        out['rc_Sbar_over_P1'] = float(late_mean(r['random_circuit']['S1'], T).mean() / P1)
        out['rc_min_y_max_t_D'] = float(np.array(r['random_circuit']['D'])[:, 1:].max(axis=0).min())
    if r['law']['S_half']:
        out['S_half_last_over_Page'] = r['law']['S_half'][-1][1] / r['P_half']
    return out


if __name__ == '__main__':
    rows = []
    for cid in 'ABCDE':
        f = RUN / f'{cid}.json'
        if f.exists():
            rows.append(analyze(json.loads(f.read_text())))
        else:
            rows.append({'config': cid, 'status': 'NOT RUN'})
    rob = RUN / 'robust.json'
    robust = {}
    if rob.exists():
        for k, v in json.loads(rob.read_text()).items():
            if k == 'provenance':
                continue
            T = len(v['S1']) - 1
            robust[k] = {'Sbar_over_P1': float(late_mean(v['S1'], T).mean() / v['P1']),
                         'min_cell_late_over_P1': float(late_mean(v['S1'], T).min() / v['P1']),
                         'min_y_max_t_D': float(np.array(v['D'])[:, 1:].max(axis=0).min())}
    summary = {'configs': rows, 'robust': robust}
    (RUN / 'analysis.json').write_text(json.dumps(summary, indent=1, default=str) + '\n')
    for r in rows:
        print(json.dumps(r, default=str))
    for k, v in robust.items():
        print(k, {a: round(b, 4) for a, b in v.items()})
