"""N42 (PREREG_D6_step8): independent verification of the N40b refuting endpoints.
At each endpoint: U1 and tensor residuals, gaps, cone slopes, and the tracked cluster's axial c3/s from a direct eigenphase
polynomial fit of U(k z) (no perturbation theory), compared with the e38/closed-form value.
usage: e49_n42_verify.py <endpoint json in OUT> <j> ...   -> runs/E26_tnodes/n42.json"""
import json, sys
import numpy as np
import e17_universal_cone as E17
import e19_second_order as E19
import e32_n8_family as N8
from e33_n9_sumrule import matched
from qca.dispersion import U_of_k, H1
import e46_n33_axial as A

Z = A.AX[0]


def eig_fit(C, k, kmax=0.01, n=21):
    """+ band axial dispersion from eigenphases; returns (c1, c2, c3) by odd/even least squares, degree 6."""
    e = np.linalg.eigvalsh(H1(k['B'], Z)); s = e[2]; w0 = k['omega']
    ks = np.concatenate([-np.linspace(kmax, kmax / n, n), np.linspace(kmax / n, kmax, n)]); ws = []
    for q in ks:
        lam = np.linalg.eigvals(U_of_k(q * Z, C)); w = -np.angle(lam)
        pred = w0 + s * q
        ws.append(w[np.argmin(np.abs(np.angle(np.exp(1j * (w - pred)))))])
    d = np.angle(np.exp(1j * (np.array(ws) - w0)))
    V = np.stack([ks ** m for m in range(1, 7)], 1); co, *_ = np.linalg.lstsq(V, d, rcond=None)
    return co[0], co[1], co[2], s


def verify(f, j, gap_floor):
    p = np.array(json.loads((N8.OUT / f).read_text())['p']); C = E17.coin(p[:48]); tc = matched(C); k = tc[j]
    q, u1, t2 = N8.retract(p)
    r = A.decomp(C, k, Z)
    out = {'file': f, 'j': j, 'retract_move': float(np.linalg.norm(q - p)), 'U1': u1, 't2': t2,
           'min_gap': float(N8.gaps(p).min()), 'gap_floor': gap_floor, 'c': float(N8.cval(p)), 'slopes': N8.slopes(p),
           'dev_closed': r['dev'], 'c3_e38': r['c3_e38'], 's': r['c']}
    for kmax in (0.01, 0.005):
        c1, c2, c3, s = eig_fit(C, k, kmax=kmax)
        out[f'eig_{kmax}'] = {'c1': float(c1), 'c2': float(c2), 'c3': float(c3), 'dev': float(c3 / s + 1 / 6)}
    out['eig_vs_e38_c3'] = float(abs(out['eig_0.005']['c3'] - r['c3_e38']))
    sl = out['slopes']
    out['checks_ok'] = bool(u1 <= 1e-10 and t2 <= 1e-10 and out['min_gap'] >= gap_floor - 1e-9 and len(sl) == 6
                            and min(sl[-4:]) >= out['c'] / 2 and sl[-5] < 0.03)
    out['refutes'] = bool(out['checks_ok'] and abs(out['eig_0.005']['dev']) >= 0.10 and out['eig_vs_e38_c3'] <= 1e-4)
    return out


if __name__ == '__main__':
    E17.GAP, N8.CMIN = 0.15, 0.06
    args = sys.argv[1:]; res = [verify(args[i], int(args[i + 1]), 0.15) for i in range(0, len(args), 2)]
    for r in res:
        print(json.dumps({q: v for q, v in r.items() if q != 'slopes'}, default=str), flush=True)
    (N8.OUT / 'n42.json').write_text(json.dumps(res, indent=1, default=lambda o: o.item() if hasattr(o, 'item') else str(o)) + '\n')
    print('N42 DONE refutes', [r['refutes'] for r in res], flush=True)
