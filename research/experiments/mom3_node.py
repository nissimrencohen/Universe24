"""PREREG_LOCAL_mom3.md, whole node: random 10-channel input sets for a degree-3 momentum exchange.
usage: PROCS SECONDS NEW_OUTDIR   (or: test N)"""
import sys, os, itertools, collections, time, json, subprocess
import numpy as np
from scipy.linalg import null_space
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import csr_matrix
from universe24.algebra.group_2o import group
import p1w_search  # noqa: F401
G = group(); TAB = np.array(G.multiplication)
def rot(k, v): return tuple(sum(G.rotations[k][i][j]*v[j] for j in range(3)) for i in range(3))
E = next(e for e in range(48) if (TAB[e] == np.arange(48)).all())
INV = [int(np.flatnonzero(TAB[g] == E)[0]) for g in range(48)]
MOM = [rot(g, (1, 1, 1)) for g in range(48)]
W = np.array([(1, *MOM[g]) for g in range(48)])
KP = [k for k in range(48) if MOM[k] == MOM[E]]              # where a lone carrier may go
assert len(KP) == 6 and len(set(MOM)) == 8
def mul(g, T): return tuple(sorted(int(TAB[g][t]) for t in T))
WORDS = [c for k in (2, 3) for c in itertools.combinations(range(48), k)]
BITS = np.zeros((len(WORDS), 48), bool)
for i, c in enumerate(WORDS): BITS[i, list(c)] = True
CLASSES = [[g for g in range(48) if MOM[g] == p] for p in sorted(set(MOM))]
EMPTY = np.stack([~BITS[:, c].any(1) for c in CLASSES], 1)    # words x 8
CLS = np.array([next(i for i, c in enumerate(CLASSES) if g in c) for g in range(48)])
def orbits(J):
    """nonlinear monomials on J grouped by orbit, with the weight column of each: [(members, W matrix)]."""
    out = []; seen = set()
    for k in (2, 3):
        for T in itertools.combinations(J, k):
            if T in seen: continue
            mem = {}
            for g in range(48):
                U = mul(g, T)
                if set(U) <= set(J): mem.setdefault(U, INV[g])            # U = g T, so weight of U is W[g^-1]
            seen |= set(mem); out.append((list(mem), np.array([W[h] for h in mem.values()], float).T))
    return out
def dim(J):
    return sum(M.shape[1]-np.linalg.matrix_rank(M) for _, M in orbits(J) if M.shape[1] > 1)
def solve(J, k, cap=60):
    """max number of (word, output) pairs filling an empty class; lone carrier goes g -> g k. None if only zero."""
    J = list(J); pos = {j: p for p, j in enumerate(J)}; N = 1 << len(J); x = np.arange(N)
    cols, basis = [], []
    for mem, M in orbits(J):
        if M.shape[1] < 2: continue
        Z = null_space(M)
        if Z.shape[1]: cols.append(mem); basis.append(Z)
    if not cols: return None
    Phi = np.hstack([np.stack([(x & sum(1 << pos[t] for t in U)) == sum(1 << pos[t] for t in U) for U in mem], 1) @ Z
                     for mem, Z in zip(cols, basis)])          # N x d : f = lone + Phi a
    lone = ((x >> pos[k]) & 1).astype(float); d = Phi.shape[1]
    idx = np.zeros((len(WORDS), 48), np.int64)
    for g in range(48):
        for p, j in enumerate(J): idx[:, g] |= BITS[:, TAB[g][j]].astype(np.int64) << p     # (g^-1 w)_j = w_{g j}
    cnt = np.zeros(N); np.add.at(cnt, idx[EMPTY[:, CLS]], 1)
    obj = np.r_[np.zeros(d), -cnt]
    cons = LinearConstraint(csr_matrix(np.hstack([Phi, -np.eye(N)])), -lone, -lone)
    r = milp(obj, constraints=cons, integrality=np.r_[np.zeros(d), np.ones(N)],
             bounds=Bounds(np.r_[np.full(d, -64.0), np.zeros(N)], np.r_[np.full(d, 64.0), np.ones(N)]),
             options={'time_limit': cap})
    if r.x is None: return ('nopoint', r.status)
    return (float(-r.fun), r.status, np.rint(r.x[d:]).astype(int).tolist())
def sample(rng):
    """10 channels: e, a lone target k, and translates of random 2/3-sets that share momentum relations."""
    k = int(KP[rng.integers(6)]); J = {E, k}
    while len(J) < 10:
        size = 2+int(rng.integers(2))
        base = list(rng.choice(sorted(J), size=min(len(J), 1+int(rng.integers(size))), replace=False))
        T = {int(t) for t in base}
        while len(T) < size: T.add(int(rng.integers(48)))
        T = tuple(sorted(T))
        p = TAB[E][T[0]]
        cand = [g for g in range(48) if g != E and len(J | set(T) | set(mul(g, T))) <= 10]
        if not cand: J.add(int(rng.integers(48))); continue
        score = np.array([len(J | set(T)) + 0.0 - len(J | set(T) | set(mul(g, T))) for g in cand])
        pr = np.exp(1.5*score); pr /= pr.sum()
        J |= set(T)
        for g in rng.choice(cand, size=min(len(cand), 1+int(rng.integers(3))), replace=False, p=pr):
            U = set(mul(int(g), T))
            if len(J | U) <= 10: J |= U
    return tuple(sorted(J)), k
def child(out, seed, seconds, skip):
    """one seed. prints 'T n' before a solve and 'R n result' after it; sets 1..skip are sampled, not solved."""
    rng = np.random.default_rng(seed); t0 = time.time(); seen = set(); n = 0
    while time.time()-t0 < seconds:
        J, k = sample(rng)
        if (J, k) in seen: continue
        seen.add((J, k)); n += 1
        if n <= skip: continue
        print('T', n, json.dumps([J, k]), flush=True); r = solve(J, k)
        if r is None: tag = 'no_solution_space'
        elif r[0] == 'nopoint': tag = 'no_point'
        elif r[0] > 0.5:
            tag = 'HIT'
            with open(f'{out}/hits_{seed}.jsonl', 'a') as f: f.write(json.dumps([J, k, r[0], r[2]])+'\n')
        else: tag = 'zero' if r[1] == 0 else 'zero_unproved'
        print('R', n, tag, flush=True)

def supervise(out, procs, seconds, stall=300):
    """the parent owns the wall limit: a native crash in HiGHS or a solve that never returns cannot stop it."""
    os.makedirs(out); end = time.time()+seconds; n = collections.Counter(); run = {}
    path = lambda s: f'{out}/seed_{s}.log'
    def start(s, skip):
        f = open(path(s), 'a')
        p = subprocess.Popen([sys.executable, '-u', __file__, 'child', out, str(s), str(end-time.time()), str(skip)], stdout=f, stderr=f)
        run[s] = [p, f, -1, time.time()]
    for s in range(procs): start(s, 0)
    while run and time.time() < end:
        time.sleep(2)
        for s, r in list(run.items()):
            p, f, size, when = r
            if os.path.getsize(path(s)) != size: r[2:] = os.path.getsize(path(s)), time.time()
            stalled = time.time()-r[3] > stall
            if stalled: p.kill(); p.wait()
            if p.poll() is None: continue
            f.close(); del run[s]
            if p.returncode == 0 and not stalled: continue
            done = [int(l.split()[1]) for l in open(path(s), errors='replace') if l.startswith('T ')]
            n['stall' if stalled else 'crash'] += 1
            if done and time.time() < end: start(s, done[-1])
            else: n['seed_lost'] += 1
    for p, f, *_ in run.values(): p.kill(); p.wait(); f.close()
    for s in range(procs):
        n.update(l.split()[2] for l in open(path(s), errors='replace') if l.startswith('R ') and len(l.split()) == 3)
    print(f'sets {sum(v for k, v in n.items() if k not in ("crash", "stall", "seed_lost"))}: {dict(n)}')

if __name__ == '__main__':
    if sys.argv[1] == 'test':
        rng = np.random.default_rng(0); t = time.time(); c = collections.Counter(); ds = collections.Counter()
        for _ in range(int(sys.argv[2])):
            J, k = sample(rng); ds[min(dim(J), 20)] += 1; r = solve(J, k)
            c['none' if r is None else 'hit' if isinstance(r[0], float) and r[0] > .5 else str(r[:2])] += 1
        print('results', dict(c), 'dims', dict(sorted(ds.items())), f'{time.time()-t:.1f}s')
    elif sys.argv[1] == 'child':
        child(sys.argv[2], int(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5]))
    else:
        supervise(sys.argv[3], int(sys.argv[1]), float(sys.argv[2]))
