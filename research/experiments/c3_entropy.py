"""C3 (PREREG_LOCAL_coin_entropy.md): long-time internal entropy of one particle. Usage: one | run CAP_S"""
import p1b2 as Q                      # first: 1 thread per process, EcoQoS opt-out
import sys, json, time
import multiprocessing as mp
import numpy as np
from qca.dispersion import U_of_k
from qca.u24q import random_covariant_coin

OUT = Q.S.RUNS / 'C3_entropy'


def rho_inf(C, n, js, chunk=2048):
    g = (np.arange(n) + 0.5) * 2 * np.pi / n
    K = np.stack(np.meshgrid(g, g, g, indexing='ij'), -1).reshape(-1, 3)
    rho = np.zeros((len(js), 48, 48), complex)
    worst, ndeg = 0.0, 0
    for s in range(0, len(K), chunk):
        w, V = np.linalg.eig(U_of_k(K[s:s + chunk], C))
        V = V / np.linalg.norm(V, axis=1, keepdims=True)
        ph = np.angle(w)
        sp = np.sort(ph, axis=1)
        gap = np.minimum(np.diff(sp, axis=1).min(1), sp[:, 0] + 2 * np.pi - sp[:, -1])
        for i in np.nonzero(gap < 1e-8)[0]:          # degenerate: orthonormalise each cluster
            ndeg += 1
            o = np.argsort(ph[i]); cl = [[o[0]]]
            for a, b in zip(o[:-1], o[1:]):
                if ph[i, b] - ph[i, a] < 1e-8: cl[-1].append(b)
                else: cl.append([b])
            if len(cl) > 1 and ph[i, o[0]] + 2 * np.pi - ph[i, o[-1]] < 1e-8:
                cl[0] += cl.pop()
            for c in cl:
                V[i][:, c] = np.linalg.qr(V[i][:, c])[0]
            for t, j in enumerate(js):              # P|j><j|P per cluster keeps the cross terms
                x = np.stack([V[i][:, c] @ V[i][j, c].conj() for c in cl], 1)
                rho[t] += x @ x.conj().T
        worst = max(worst, float(np.abs(V.conj().transpose(0, 2, 1) @ V - np.eye(48)).max()))
        for t, j in enumerate(js):
            W = V[gap >= 1e-8]
            rho[t] += ((W * (np.abs(W[:, j, :]) ** 2)[:, None, :]) @ W.conj().transpose(0, 2, 1)).sum(0)
    return rho / len(K), worst, ndeg


def S(r):
    p = np.linalg.eigvalsh((r + r.conj().T) / 2); p = p[p > 1e-15]
    return float(-(p * np.log2(p)).sum())


def job(t):
    seed, n = t
    t0 = time.time()
    C = np.eye(48) if seed < 0 else random_covariant_coin(seed)
    js = [0, 7] if seed < 20 else [0]
    r, orth, ndeg = rho_inf(C, n, js)
    return dict(seed=seed, n=n, S=[S(x) for x in r], trace=float(np.real(np.trace(r[0]))),
                orth=orth, ndeg=ndeg, sec=time.time() - t0)


def run(cap):
    OUT.mkdir(parents=True, exist_ok=True)
    f = OUT / 'runs.jsonl'
    done = {(r['seed'], r['n']) for r in map(json.loads, f.read_text().splitlines())} if f.exists() else set()
    end = time.time() + cap
    with mp.get_context('spawn').Pool(11) as pool, open(f, 'a') as out:
        def go(jobs):
            it = pool.imap_unordered(job, [j for j in jobs if j not in done])
            while True:
                try:
                    r = it.next(timeout=max(1.0, end - time.time()))
                except StopIteration:
                    return True
                except mp.TimeoutError:
                    return False
                out.write(json.dumps(r) + '\n'); out.flush()
                if time.time() > end:
                    return False
        ok = go([(s, 24) for s in range(-1, 500)])
        if ok:
            rs = [json.loads(x) for x in f.read_text().splitlines()]
            top = sorted((r for r in rs if r['n'] == 24), key=lambda r: -r['S'][0])[:20]
            ok = go([(r['seed'], 40) for r in top])
    print('DONE' if ok else 'STOPPED AT CAP', flush=True)
    rs = [json.loads(x) for x in f.read_text().splitlines()]
    a = np.array([r['S'][0] for r in rs if r['n'] == 24 and r['seed'] >= 0])
    hi = {r['seed']: r['S'][0] for r in rs if r['n'] == 40}
    lo = {r['seed']: r['S'][0] for r in rs if r['n'] == 24}
    print('coins', len(a), 'S min/median/max', a.min(), np.median(a), a.max(), 'bar', 0.95 * np.log2(48))
    print('control C=I S', lo.get(-1), 'max|S0-S7|', max((abs(r['S'][0] - r['S'][1]) for r in rs if len(r['S']) > 1), default=None))
    if hi:
        print('n40 max', max(hi.values()), 'max|n40-n24|', max(abs(hi[s] - lo[s]) for s in hi))
    print('max orth defect', max(r['orth'] for r in rs))


if __name__ == '__main__':
    if sys.argv[1] == 'one':
        for s, n in ((-1, 24), (0, 24)):
            print(job((s, n)), flush=True)
    else:
        run(float(sys.argv[2]))
