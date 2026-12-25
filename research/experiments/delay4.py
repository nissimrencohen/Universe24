"""Stage 2c of qca/PREREG_LOCAL_delay.md: hill climb over periodic static matter. usage: delay4.py SECONDS PROCS
Score = fraction of probe starts slowed along their own free direction with one common factor."""
import sys, time, json, numpy as np
from multiprocessing import Pool
from numba import njit
import p1w_search                                    # noqa: opts out of EcoQoS
from delay import M, T, h, HD, MV, F, free
from delay2 import qpow, cls
K = sorted({cls(c) for c in range(48)}); NK = len(K); idx = {k: i for i, k in enumerate(K)}
Fa = np.array(F, np.int64); MVa = np.array(MV, np.int64); HDa = np.array(HD, np.int64)
HK = np.array([[idx[cls(qpow(T[c][h[1]], t))] for t in range(6)] for c in range(48)], np.int64)
SK = np.array([[idx[cls(qpow(c, t))] for t in range(6)] for c in range(48)], np.int64)
FD = np.array([free(c)[1] for c in range(48)], np.int64)
def neighbours(P):
    """bit list: pair (node,k) conflicts with (node2,k2) if they share a quartet at some time."""
    N = P**3; nb = [set() for _ in range(N*NK)]
    for n in range(N):
        x = (n // (P*P), n // P % P, n % P)
        for i, k in enumerate(K):
            for t in range(6):
                c = qpow(k, -t)
                y = tuple((x[a]+F[c][a]) % P for a in range(3))
                j = (y[0]*P+y[1])*P+y[2]; m = idx[cls(qpow(T[c][h[1]], t))]
                nb[n*NK+i].add(j*NK+m); nb[j*NK+m].add(n*NK+i)
    return [np.array(sorted(s), np.int64) for s in nb]
@njit
def score(occ, P, HK, SK, MVa, HDa, Fa, FD, lam_count):
    """occ[node*24+class]; lam_count[72] receives starts per lambda = a/b index; returns number of valid starts."""
    N = P*P*P; size = 48*N*6
    state = np.zeros(size, np.int64)                 # 0 unseen, 1 on current path, 2 done
    pos = np.zeros((size, 3), np.int64); at = np.zeros(size, np.int64); res = np.zeros(size, np.int64)
    path = np.zeros(size+1, np.int64); valid = 0
    lam_count[:] = 0
    for s0 in range(size):
        c = s0 // (N*6); node = s0 // 6 % N; t = s0 % 6
        if occ[node*24+SK[c, t]]: continue
        if state[s0] == 2:
            if t == 0: pass
            lam_count[res[s0]] += 1; valid += 1; continue
        s = s0; n = 0; x0 = 0; x1 = 0; x2 = 0
        a = node // (P*P); b = node // P % P; d = node % P
        while state[s] == 0:
            state[s] = 1; pos[s, 0] = x0; pos[s, 1] = x1; pos[s, 2] = x2; at[s] = n; path[n] = s
            cc = s // (N*6); tt = s % 6
            na = (a+Fa[cc, 0]) % P; nbb = (b+Fa[cc, 1]) % P; nd = (d+Fa[cc, 2]) % P
            if occ[((na*P+nbb)*P+nd)*24+HK[cc, tt]]:
                c2 = HDa[cc]
            else:
                c2 = MVa[cc]; x0 += Fa[cc, 0]; x1 += Fa[cc, 1]; x2 += Fa[cc, 2]; a = na; b = nbb; d = nd
            s = (c2*N+(a*P+b)*P+d)*6+(tt+1) % 6; n += 1
        if state[s] == 1:                            # new cycle
            L = n-at[s]; v0 = x0-pos[s, 0]; v1 = x1-pos[s, 1]; v2 = x2-pos[s, 2]
            for i in range(at[s], n):
                u = path[i]; cu = u // (N*6)
                # drift v/L per tick = lam * FD/6  ->  lam = 6 v / (L FD), same on all axes
                m = 0
                if 6*v0*FD[cu, 1] == 6*v1*FD[cu, 0] and 6*v0*FD[cu, 2] == 6*v2*FD[cu, 0] and 6*v1*FD[cu, 2] == 6*v2*FD[cu, 1]:
                    lam = 6.0*v0/(L*FD[cu, 0])
                    if lam > 1e-9 and lam < 1-1e-9:
                        m = 1+int(lam*70.0)          # bins of 1/70
                res[u] = m
            r = -1
        for i in range(n):
            u = path[i]
            if state[s] == 1 and i >= at[s]: continue
            res[u] = res[s]
        for i in range(n):
            state[path[i]] = 2
        lam_count[res[s0]] += 1; valid += 1
    return valid
def evaluate(occ, P, buf):
    valid = score(occ, P, HK, SK, MVa, HDa, Fa, FD, buf)
    best = int(buf[1:].max())
    return (best/valid if valid else 0.0), (int(buf[1:].argmax())+1 if best else 0), int(buf[1:].sum())/max(valid, 1)
def worker(a):
    seed, seconds = a; rng = np.random.default_rng(seed); t0 = time.time(); buf = np.zeros(72, np.int64)
    top = {2: (0.0, 0, 0.0, None), 4: (0.0, 0, 0.0, None)}; evals = 0
    nbs = {P: neighbours(P) for P in (2, 4)}
    while time.time()-t0 < seconds:
        P = 2 if rng.random() < 0.5 else 4; nb = nbs[P]; occ = np.zeros(P**3*NK, np.int64)
        for v in rng.permutation(len(occ))[:int(rng.random()*len(occ))]:
            if not occ[nb[v]].any() and v not in nb[v]: occ[v] = 1
        cur = evaluate(occ, P, buf); key = cur[0]+1e-3*cur[2]; stall = 0
        while stall < 1500 and time.time()-t0 < seconds:
            new = occ.copy(); v = rng.integers(len(occ))
            if new[v]: new[v] = 0
            else:
                if v in nb[v]: stall += 1; continue
                new[nb[v]] = 0; new[v] = 1
            r = evaluate(new, P, buf); evals += 1; k = r[0]+1e-3*r[2]
            if k >= key:
                stall = stall+1 if k == key else 0; occ, key, cur = new, k, r
            else: stall += 1
            if cur[0] > top[P][0]:
                top[P] = (cur[0], cur[1], cur[2], np.nonzero(occ)[0].tolist())
                json.dump({'evals': evals, 'best': top}, open(f'research/runs/delay4_w{seed}.json', 'w'))
                if cur[0] == 1.0: print(f'SCORE 1 P{P} seed {seed}', flush=True)
    return seed, evals, top
if __name__ == '__main__':
    seconds, procs = float(sys.argv[1]), int(sys.argv[2])
    with Pool(procs) as pool:
        out = pool.map(worker, [(s, seconds) for s in range(procs)])
    evals = sum(o[1] for o in out)
    best = {P: max((o[2][P] for o in out), key=lambda r: r[0]) for P in (2, 4)}
    json.dump({'evals': evals, 'best': best}, open(f'research/runs/delay4_{int(seconds)}.json', 'w'))
    print(f'evals {evals}; best score P2 {best[2][0]:.4f} (lambda bin {best[2][1]}), P4 {best[4][0]:.4f} (lambda bin {best[4][1]}); any-slowed P2 {best[2][2]:.3f} P4 {best[4][2]:.3f}')
