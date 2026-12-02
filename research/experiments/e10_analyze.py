"""Apply the pre-registered D6 step-3 criteria (qca/PREREG_D6_step3.md) to E10/E11 outputs."""
import json
import numpy as np
from pathlib import Path

RUNS = Path(__file__).resolve().parents[1] / 'runs'
TOL = 0.10


def verdicts(r):
    N, T, Imax = r['L'] ** 3, r['T'], r['Imax']
    big, small = N // 2 + 1, N // 3
    haar = {k: v['I'] / Imax for k, v in r['haar']['at_T'].items()}
    out = {'config': r['config'], 'L': r['L'], 'Np': r['Np'], 'dim': r['dim']}
    times = sorted(int(t) for t in r['law']['series'])
    prev = times[-2]
    for var in ('law', 'shadow', 'free'):
        at = {k: v['I'] / Imax for k, v in r[var]['at_T'].items()}
        sizes = {k: v['size'] for k, v in r[var]['at_T'].items()}
        absok = all(at[k] >= 0.9 for k in at if sizes[k] >= big) and all(at[k] <= 0.1 for k in at if sizes[k] <= small)
        dev_T = max(abs(at[k] - haar[k]) for k in at)
        ser_prev = {k: v['I'] / Imax for k, v in r[var]['series'][str(prev)].items()}
        dev_prev = max(abs(ser_prev[k] - haar[k]) for k in ser_prev)
        out[var] = {'H_collective_abs': absok, 'max_dev_from_haar_T': round(dev_T, 4),
                    f'max_dev_from_haar_t{prev}_ball': round(dev_prev, 4),
                    'H_collective_cal': dev_T <= TOL and dev_prev <= TOL,
                    'N_total_err_max': max(r[var]['N_total_err']),
                    'ball_I_over_Imax_T': {k: round(v, 3) for k, v in at.items() if k.startswith('ball')},
                    'uniformity_L1_T': float(np.abs(np.array(r[var]['density'][-1]) - r['Np'] / N).sum())}
    out['haar_ball_I_over_Imax'] = {k: round(v, 3) for k, v in haar.items() if k.startswith('ball')}
    out['haar_H_collective_abs'] = (all(haar[k] >= 0.9 for k in haar if r['haar']['at_T'][k]['size'] >= big) and
                                    all(haar[k] <= 0.1 for k in haar if r['haar']['at_T'][k]['size'] <= small))
    out['SURVIVES'] = out['law']['H_collective_cal'] and not out['shadow']['H_collective_cal']
    return out


if __name__ == '__main__':
    rows = []
    for cid in ('A3', 'A4', 'B6'):
        f = RUNS / 'E10_qca_conserved' / f'{cid}.json'
        rows.append(verdicts(json.loads(f.read_text())) if f.exists() else {'config': cid, 'status': 'NOT RUN'})
    rob = {}
    f = RUNS / 'E10_qca_conserved' / 'robust.json'
    if f.exists():
        r = json.loads(f.read_text())
        Imax = 2 * np.log2(6)
        haar = {k: v['I'] / Imax for k, v in r['haar']['at_T'].items()}
        for s, v in r.items():
            if s in ('haar', 'provenance'):
                continue
            dev = max(abs(v['at_T'][k]['I'] / Imax - haar[k]) for k in haar)
            rob[s] = {'params': v['params'], 'max_dev_from_haar_T': round(dev, 4), 'H_collective_cal_T': dev <= TOL,
                      'N_total_err_max': max(v['N_total_err'])}
    tr = {}
    f = RUNS / 'E11_qca_transport' / 'result.json'
    if f.exists():
        r = json.loads(f.read_text())
        for n in ('N1', 'N2'):
            tr[n] = {v: {'alpha': round(r[n][v]['alpha'], 3), 'class': r[n][v]['class'],
                         'N_total_err': r[n][v]['N_total_err']} for v in r[n]}
        cons = max(max(x['law']['N_total_err_max'] for x in rows if 'law' in x) if any('law' in x for x in rows) else 0,
                   tr['N1']['law']['N_total_err'], tr['N2']['law']['N_total_err'])
        tr['H_conserved'] = (cons <= 1e-10 and tr['N1']['law']['class'] in ('ballistic', 'diffusive')
                             and tr['N2']['law']['class'] in ('ballistic', 'diffusive'))
        tr['max_particle_number_error'] = cons
    summary = {'configs': rows, 'robust': rob, 'transport': tr}
    (RUNS / 'E10_qca_conserved' / 'analysis.json').write_text(json.dumps(summary, indent=1, default=str) + '\n')
    print(json.dumps(summary, indent=1, default=str))
