"""N6-KKT (PREREG_D6_step8): unconstrained stationarity of the N6 objective at the LM endpoints.
Objective rebuilt exactly as e29 lm_step2 (refs from the start node). FD h = 1e-4 central; one-sided where a side
returns None (cluster-merge edge), counted and reported.
Run (repo venv): python e31_n6_kkt.py <node> ... -> runs/E26_tnodes/n6_kkt_<node>.json"""
import json, sys, time
import numpy as np
import e17_universal_cone as E17
import e19_second_order as E19
from e29_n6_tensor3 import c3_res, OUT


def objective(i):
    p0 = np.array(json.loads((E19.OUT / f'lm_tensor_{i}.json').read_text())['p'])
    ref1 = E17.roles(p0, 'U1'); ref2 = E19.roles_full(p0)
    n1 = len(E17.smooth_residuals(p0, ref1)); n2 = n1 + int((~E19.so_residuals(p0, ref2, with_mask=True)[1]).sum())

    def f(q):
        r1 = E17.smooth_residuals(q, ref1); r2 = E19.so_residuals(q, ref2, with_mask=True)
        if r1 is None or r2 is None:
            return None
        r2, mask = r2; r3 = c3_res(q)
        return None if r3 is None else np.concatenate([r1, r2[~mask], r3])
    return f, n1, n2


def run(i, h=1e-4):
    t0 = time.time(); f, n1, n2 = objective(i)
    p = np.array(json.loads((OUT / f'n6_lm_{i}.json').read_text())['p']); r = f(p)
    if r is None:
        out = {'node': i, 'error': 'objective undefined at endpoint'}
        (OUT / f'n6_kkt_{i}.json').write_text(json.dumps(out) + '\n'); print(out); return
    J = np.empty((len(r), len(p))); none = 0; onesided = 0
    for a in range(len(p)):
        e = np.zeros_like(p); e[a] = h; rp, rm = f(p + e), f(p - e); none += (rp is None) + (rm is None)
        if rp is not None and rm is not None:
            J[:, a] = (rp - rm) / (2 * h)
        elif rp is not None:
            J[:, a] = (rp - r) / h; onesided += 1
        elif rm is not None:
            J[:, a] = (r - rm) / h; onesided += 1
        else:
            J[:, a] = 0.0
    phi = 0.5 * r @ r; g = J.T @ r
    s = float(np.linalg.norm(g) / (np.linalg.norm(J) * np.linalg.norm(r)))
    d = np.linalg.lstsq(J, -r, rcond=None)[0]
    gn_pred = float((phi - 0.5 * np.sum((r + J @ d) ** 2)) / phi)
    rn = f(p + d); gn_true = None if rn is None else float((phi - 0.5 * rn @ rn) / phi)
    # damped GN steps of decreasing length: true decrease along the GN direction
    line = []
    for t in (1.0, 0.3, 0.1, 0.03, 0.01, 1e-3):
        q = f(p + t * d); line.append([t, None if q is None else float((phi - 0.5 * q @ q) / phi)])
    rng = np.random.default_rng(0); probes = []; tries = 0
    while len(probes) < 20 and tries < 200:
        tries += 1; v = rng.normal(size=len(p)); v /= np.linalg.norm(v); q = f(p + 1e-4 * v)
        if q is not None:
            probes.append(float(0.5 * q @ q - phi))
    blocks = {'U1gap': float(0.5 * r[:n1] @ r[:n1] / phi), 'tensor2': float(0.5 * r[n1:n2] @ r[n1:n2] / phi),
              'c3': float(0.5 * r[n2:] @ r[n2:] / phi)}
    out = {'node': i, 'Phi': float(phi), 's': s, 'grad_over_r': float(np.linalg.norm(g) / np.linalg.norm(r)),
           'gn_pred_rel_decrease': gn_pred, 'gn_true_rel_decrease': gn_true, 'gn_step_norm': float(np.linalg.norm(d)),
           'gn_line': line, 'fd_none_evals': int(none), 'fd_onesided_cols': int(onesided),
           'probes_decreasing': int(sum(x < 0 for x in probes)), 'n_probes': len(probes), 'min_probe_dPhi': min(probes) if probes else None,
           'blocks_share': blocks, 'max_c3': float(np.abs(r[n2:]).max()), 'secs': time.time() - t0}
    (OUT / f'n6_kkt_{i}.json').write_text(json.dumps(out, indent=1) + '\n')
    print(time.strftime('%H:%M:%S'), 'N6KKT', out, flush=True)


if __name__ == '__main__':
    for a in sys.argv[1:]:
        run(int(a))
