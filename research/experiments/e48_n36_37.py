"""N36 / N37 (PREREG_D6_step8).
N36: can the tensor-null family move one cone's axial c3/c away from -1/6?  Reuses e32 (N8) run() with rt patched to the
     single residual dev_j - target, dev_j = c3/s + 1/6 from the exact N33 closed form (z axis, + band, matched cluster j).
     usage: e48_n36_37.py n36 <j 0..3> <+|->      -> runs/E26_tnodes/n8_n36_<j><sgn>_14.json + n36_<j><sgn>.json
N37: symmetry lemma for the axial geometric weight m_b = <b|D^2|b>: every 2-dim (Weyl) cluster has m = 1/3; T clusters have
     m_+ = m_- and m_+ + m_0 + m_- = 1.   usage: e48_n36_37.py n37  -> runs/E26_tnodes/n37.json"""
import json, sys, time
import numpy as np
import e17_universal_cone as E17
import e19_second_order as E19
import e32_n8_family as N8
from e33_n9_sumrule import matched
from qca.dispersion import clusters, H1, NPRIME
import e46_n33_axial as A

Z = A.AX[0]; TARGET = 0.2; REF = None; J = None; SGN = None
JD = lambda o: o.item() if hasattr(o, 'item') else str(o)


def log(*a):
    print(time.strftime('%H:%M:%S'), *a, flush=True)


def dev_j(p):
    C = E17.coin(p[:48]); tc = matched(C)
    if tc is None:
        return None
    k = tc[J]
    if abs(np.angle(np.exp(1j * (k['omega'] - REF)))) > 0.05:
        return None
    return A.decomp(C, k, Z)['dev']


def rt36(p):
    d = dev_j(p)
    return None if d is None else np.array([d - SGN * TARGET])


def n36(j, sgn):
    global REF, J, SGN
    J, SGN = int(j), (1 if sgn == '+' else -1)
    p0 = np.array(json.loads((N8.OUT / 'n8_14.json').read_text())['p'])
    REF = matched(E17.coin(p0[:48]))[J]['omega']
    d0 = dev_j(p0); log('N36 start', J, sgn, 'dev0 %.5f target %+.2f c %.4f' % (d0, SGN * TARGET, N8.cval(p0)))
    N8.rt = rt36
    tag = f'_n36_{J}{sgn}'
    N8.run(14, maxit=40, start='n8_14.json', tag=tag)
    d = json.loads((N8.OUT / f'n8{tag}_14.json').read_text())
    pe = np.array(d['p']) if 'p' in d else None
    hist_res = [h['norm_rt'] for h in d['hist']]
    de = dev_j(pe) if pe is not None else None
    summ = {'j': J, 'sgn': sgn, 'dev_start': d0, 'dev_final': de, 'status': d.get('status'), 'n_it': len(d['hist']),
            'path': d['hist'][-1]['path'] if d['hist'] else 0.0, 'c_final': float(N8.cval(pe)) if pe is not None else None,
            'res_hist_min': float(min(hist_res)) if hist_res else None, 'last_rejects': d['hist'][-1]['rejects'] if d['hist'] else None,
            'final_p_saved': pe is not None}
    # dev reached along the path = target - sgn*residual (residual = |dev - target| for a single row)
    if hist_res:
        summ['max_abs_dev_path'] = float(max([abs(d0)] + [abs(SGN * TARGET - SGN * r) for r in hist_res]))
    summ['H36_confined'] = bool(summ.get('max_abs_dev_path', abs(d0)) <= 0.10)
    (N8.OUT / f'n36_{J}{sgn}.json').write_text(json.dumps(summ, indent=1, default=JD) + '\n'); log('N36 DONE', summ)


def n37():
    S = sum(np.diag(NPRIME @ e) ** 2 for e in np.eye(3)); out = {'sum_D2_minus_I': float(np.abs(S - np.eye(48)).max()), 'weyl': [], 'T': [], 'other2': []}
    rng = np.random.default_rng(7)
    for _ in range(5):
        C = E17.coin(rng.normal(size=48))
        for k in clusters(C):
            for d in A.AX:
                D2 = (NPRIME @ d) ** 2
                e, W = np.linalg.eigh(H1(k['B'], d)); Bc = k['B'] @ W
                m = np.real(np.einsum('ij,i,ij->j', Bc.conj(), D2, Bc))
                if E19.is_spinor(k['B']) and k['dim'] == 2:
                    out['weyl'].append(float(np.abs(m - 1 / 3).max()))
                elif not E19.is_spinor(k['B']) and k['dim'] == 3:
                    out['T'].append({'mpm_diff': float(abs(m[0] - m[2])), 'trace_dev': float(abs(m.sum() - 1)), 'm_plus': float(m[2])})
                else:
                    out['other2'].append({'dim': k['dim'], 'spinor': bool(E19.is_spinor(k['B'])), 'trace_over_dim': float(m.sum() / k['dim'])})
    out['weyl_max'] = max(out['weyl']); out['T_mpm_max'] = max(t['mpm_diff'] for t in out['T'])
    out['T_trace_max'] = max(t['trace_dev'] for t in out['T']); out['T_mplus_range'] = [min(t['m_plus'] for t in out['T']), max(t['m_plus'] for t in out['T'])]
    out['other_trace_over_dim_maxdev'] = max(abs(t['trace_over_dim'] - 1 / 3) for t in out['other2']) if out['other2'] else None
    out['P37'] = out['weyl_max'] <= 1e-12 and out['T_mpm_max'] <= 1e-12 and out['T_trace_max'] <= 1e-12 and out['sum_D2_minus_I'] == 0
    out['T_control_spread'] = out['T_mplus_range'][1] - out['T_mplus_range'][0]
    (N8.OUT / 'n37.json').write_text(json.dumps(out, indent=1, default=JD) + '\n')
    log('N37 DONE', {q: v for q, v in out.items() if q not in ('weyl', 'T', 'other2')})


if __name__ == '__main__':
    if sys.argv[1] == 'n36':
        n36(sys.argv[2], sys.argv[3])
    else:
        n37()
