"""P1b3 amendment A1 analysis (review of A1, MUST-FIX 1): replaces p1b3.analyze for the cut run. Kept cells
(phi in {1,2,3,9,10,11} pi/6) must be complete (8 K coin 46, 4 K coin 17) and the 11 flat jobs present; dropped cells
are labelled "stopped for futility" with their partial numbers, never judged. Separate file so that p1b3r.py (main
module of the running pool) is not edited during its run.
Usage: python p1b3r_analyze.py
"""
import p1b3 as R
import json
import numpy as np

Q, S = R.Q, R.S
OUT = R.OUT
KEEP_K = (1, 2, 3, 9, 10, 11)


def main():
    res = json.loads((OUT / 'p1b3_runs.json').read_text())
    keys = [(r['kind'], str(r['idx']), tuple(np.round(r['K'], 9)), round(r['phi'], 9)) for r in res]
    assert len(keys) == len(set(keys)), 'duplicate jobs'
    flat = [r for r in res if r['kind'] == 'flat']
    assert len(flat) == 11, f'flat control incomplete: {len(flat)}'
    aud = json.loads((OUT / 'audit.json').read_text())
    out = {'per': {}, 'flat': {}, 'speed_vs_p0_kept_phi': {}, 'audit': aud}
    passed, incomplete = [], []
    for idx, nk in R.COINS.items():
        vr, vm = Q.constituent_speed(idx)
        rows_kept = []
        for k in range(1, 12):
            phi = np.pi * k / 6
            rs = [r for r in res if r['kind'] == 'main' and r['idx'] == idx and abs(r['phi'] - phi) < 1e-9]
            kept = k in KEEP_K
            if kept and len(rs) != nk:
                incomplete.append(f'{idx}_{k}/6')
            perK, m, sw = R.stats(rs, Q.P0_TIGHT)
            perK6, m6, _ = R.stats(rs, R.P0_STRICT)
            row = {'phi_over_pi': k / 6, 'status': 'judged' if kept else 'stopped for futility (A1), not judged',
                   'n_K': len(rs), 'tight_perK': [x['n_tight'] for x in perK], 'mean_perK_rms': m if rs else None,
                   'mean_perK_rms_p0ge06': m6 if rs else None, 'free_pair': vr / np.sqrt(2), 'constituent_vrms': vr,
                   'ratio_to_constituent': (m / vr) if rs else None,
                   'vmax': max([x['vmax'] for x in perK], default=0.0) if rs else None,
                   'swap_tight_hist': np.histogram(sw, bins=[-1.0001, -0.5, 0.5, 1.0001])[0].tolist(),
                   'n_excluded': sum(not Q.good(x) for r in rs for x in r['res']['refined'])}
            if kept:
                ok1 = len(rs) == nk and min(x['n_tight'] for x in perK) >= 1
                ok1s = len(rs) == nk and min(x['n_tight'] for x in perK6) >= 1
                row.update(bar1=ok1, bar2=ok1 and m >= vr / np.sqrt(2), bar1_p0ge06=ok1s,
                           bar2_p0ge06=ok1s and m6 >= vr / np.sqrt(2))
                if row['bar2'] and row['bar2_p0ge06']:
                    passed.append(f'{idx}_{k}/6')
                rows_kept += [x for r in rs for x in r['res']['refined'] if Q.good(x)]
            out['per'][f'{idx}_{k}/6'] = row
        bins = np.arange(0.0, 1.05, 0.1)
        p0s = np.array([x['p0'] for x in rows_kept]); sp = np.array([x['speed'] for x in rows_kept])
        out['speed_vs_p0_kept_phi'][str(idx)] = [
            {'p0_bin': [float(a), float(b)], 'n': int(((p0s >= a) & (p0s < b)).sum()),
             'rms': Q.rms(sp[(p0s >= a) & (p0s < b)])} for a, b in zip(bins[:-1], bins[1:])]
    for r in sorted(flat, key=lambda r: r['phi']):
        tt = Q.tight(r['res']['refined'])
        out['flat'][f"{r['phi'] / np.pi:.3f}"] = {'n_roots': r['res']['n_roots'], 'n_refined': len(r['res']['refined']),
                                                   'n_good': sum(Q.good(x) for x in r['res']['refined']),
                                                   'n_tight': len(tt), 'sec': r['sec']}
    if incomplete:
        verdict = 'INCOMPLETE: ' + ', '.join(incomplete)
    elif aud.get('n_tight_among_skipped', 1) != 0:
        verdict = 'VOID: audit found tight roots among skipped ones'
    elif passed:
        verdict = 'bars met by ' + ', '.join(passed) + ' -> fresh K (seed 2), n = 12, break-it'
    else:
        verdict = 'FAIL on the 6 kept phi (both coins); 5 phi stopped for futility (A1)'
    out['H_P1b3'] = verdict
    (OUT / 'analysis_A1.json').write_text(Q.jdump(out, indent=1))
    S.log('H-P1b3', verdict)
    for key, v in out['per'].items():
        S.log(key, v['status'][:7], 'nK', v['n_K'], 'tight/K', v['tight_perK'], 'rms', v['mean_perK_rms'] and round(v['mean_perK_rms'], 4),
              'rms06', v['mean_perK_rms_p0ge06'] and round(v['mean_perK_rms_p0ge06'], 4), 'bar', round(v['free_pair'], 4),
              'vmax', v['vmax'] and round(v['vmax'], 3))
    S.log('flat', out['flat'])
    S.log('audit', aud)


if __name__ == '__main__':
    main()
