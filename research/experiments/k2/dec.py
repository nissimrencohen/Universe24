"""per-cluster decomposition of dev = T0... for cluster J0, axial z, + band (read-only)."""
import os, sys, json, numpy as np
sys.path.insert(0, '/home/user/Universe24/research/experiments'); sys.path.insert(0, '/home/user/Universe24/research')
import e17_universal_cone as E17, e32_n8_family as N8, e46_n33_axial as A
from e33_n9_sumrule import matched
from qca.dispersion import U_of_k, NPRIME, H1, clusters
import e19_second_order as E19

def lab_of(C):
    cl = sorted(clusters(C), key=lambda k: np.mod(k['omega'], 2*np.pi)); tc = matched(C); labs = []
    for k in cl:
        l = list(k['irreps'])[0]
        for j, t in enumerate(tc):
            if abs(np.angle(np.exp(1j*(t['omega']-k['omega'])))) < 1e-9 and list(t['irreps'])[0] == l: l += f'[J{j}]'
        labs.append((l, k))
    return labs

def percluster(C, J=0, d=A.AX[0], band=2):
    tc = matched(C); k = tc[J]; U0 = U_of_k(np.zeros(3), C); Kd = NPRIME @ d
    l0 = np.exp(-1j*k['omega'])
    e, W = np.linalg.eigh(H1(k['B'], d)); Bc = k['B'] @ W; b = Bc[:, band]; s = e[band]
    Db = Kd*b; mb = float(np.real(b.conj() @ (Kd**2*b)))
    rows = []; Ku = np.zeros(48, complex); comps = []
    for l, kk in lab_of(C):
        if kk is k or abs(np.angle(np.exp(1j*(kk['omega']-k['omega'])))) < 1e-9: continue
        B = kk['B']; v = B @ (B.conj().T @ Db)              # P_c D b
        dw = np.angle(np.exp(1j*(k['omega']-kk['omega'])))   # signed Delta = w0 - w_c ... check sign via c2
        kap = 0.5/np.tan(dw/2)
        w = float(np.real(v.conj() @ v)); hv = float(np.real(v.conj() @ (Kd*v)))
        comps.append((l, kap, v, dw, w, hv, E19.is_spinor(B)))
        Ku += kap*v
    c2 = sum(kap*w for (_, kap, v, _, w, _, _) in comps)
    T2 = float(np.real(Ku.conj() @ (Kd*Ku) - s*(Ku.conj() @ Ku)))/s
    # diagonal & cross pieces
    out = []
    for (l, kap, v, dw, w, hv, sp) in comps:
        diag = kap**2*(hv - s*w)/s
        cross = sum(2*kap*k2*float(np.real(v.conj() @ (Kd*v2)))/s for (l2, k2, v2, *_ ) in comps if l2 != l)
        out.append(dict(l=l, dw=dw, kap=kap, w=w, hv_over_w=hv/w if w > 1e-14 else None, c2part=kap*w, diag=diag, cross_half=cross/2, sp=sp))
    r = A.decomp(C, k, d)
    return dict(s=s, mb=mb, c2=c2, T2=T2, T2_e46=r['T2_K'], T1=r['T1_P0weight'], T0=r['T0_c2over6'], dev=r['dev'], Rin=r['R_in'], c2_e38=r['c2_e38'], rows=out)

if __name__ == '__main__':
    for f in sys.argv[1:]:
        p = np.array(json.loads((N8.OUT/f).read_text())['p']); C = E17.coin(p[:48]); R = percluster(C, J=int(os.environ.get("JJ", "0")))
        print(f, {q: round(v, 6) for q, v in R.items() if q != 'rows'})
        for x in sorted(R['rows'], key=lambda x: -abs(x['diag'])-abs(x['cross_half'])):
            if x['w'] > 1e-12: print('   %-14s dw %+.4f kap %+8.3f w %.3e h/w %+.4f c2p %+.5f diag %+.5f crossH %+.5f' % (x['l'], x['dw'], x['kap'], x['w'], x['hv_over_w'], x['c2part'], x['diag'], x['cross_half']))
