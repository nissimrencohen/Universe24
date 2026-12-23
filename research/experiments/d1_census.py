"""D1 (research/qca/PREREG_LOCAL_census.md): conserved linear and range-1 quadratic functionals of capacity-scatter48."""
import sys, itertools, time
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from qca.dispersion import irreps
from universe24.model import TAB, FRAMES, ONSITE, EDGE_POWERS, edge_quartets, edge_gate, sector_map, G, TURN

PRIME = 2**31 - 1
N = FRAMES


def add(a, b): return (a[0] + b[0], a[1] + b[1], a[2] + b[2])
def sub(a, b): return (a[0] - b[0], a[1] - b[1], a[2] - b[2])


def quartet_of():
    """For each g: (slot, [(channel, offset) of slots 0..3]) relative to the site of g."""
    out = {}
    for r in range(48):                              # same order as edge_quartets: first uncovered channel is slot 0
        if r in out:
            continue
        q = [(TAB[r][p], (0, 0, 0) if j % 2 == 0 else tuple(N[r])) for j, p in enumerate(EDGE_POWERS)]
        for j, (c, o) in enumerate(q):
            assert c not in out
            out[c] = (j, [(cc, sub(oo, o)) for cc, oo in q])
    assert len(out) == 48
    return out


Q = quartet_of()


def anf(free):
    """Multilinear coefficients of each output slot and of each product of two output slots of one quartet."""
    words = [tuple((m >> i) & 1 for i in range(4)) for m in range(16)]
    out = [tuple(w[-1:] + w[:-1]) if free else edge_gate(w) for w in words]
    def mobius(tab):
        c = list(tab)
        for i in range(4):
            for m in range(16):
                if m >> i & 1: c[m] -= c[m ^ (1 << i)]
        return [(m, v) for m, v in enumerate(c) if v]
    one = [mobius([o[i] for o in out]) for i in range(4)]
    two = {(i, j): mobius([o[i] * o[j] for o in out]) for i in range(4) for j in range(4)}
    return one, two


def output_poly(one, a):
    """x'_a as {monomial: coeff}; a = (g, site); monomial = frozenset of input (channel, site)."""
    g, s = a
    slot, q = Q[TAB[g][ONSITE]]
    q = [(c, add(o, s)) for c, o in q]
    return slot, q, {frozenset(q[i] for i in range(4) if m >> i & 1): v for m, v in one[slot]}


def product(one, two, a, b):
    sa, qa, pa = output_poly(one, a)
    sb, qb, pb = output_poly(one, b)
    if frozenset(qa) == frozenset(qb):
        return {frozenset(qa[i] for i in range(4) if m >> i & 1): v for m, v in two[(sa, sb)]}
    assert not set(qa) & set(qb)
    return {m | n: v * w for m, v in pa.items() for n, w in pb.items()}


E = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
UNK = [((g, (0, 0, 0)),) for g in range(48)]
UNK += [((a, (0, 0, 0)), (b, (0, 0, 0))) for a in range(48) for b in range(a + 1, 48)]
UNK += [((a, (0, 0, 0)), (b, d)) for d in E for a in range(48) for b in range(48)]


def canon(m):
    t = min(s for _, s in m)
    return frozenset((c, sub(s, t)) for c, s in m), t


def columns(free):
    one, two = anf(free)
    cols = []
    for u in UNK:
        poly = output_poly(one, u[0])[2] if len(u) == 1 else product(one, two, *u)
        cols.append([(canon(m), v) for m, v in poly.items()])
    own = [canon(frozenset(u)) for u in UNK]
    return cols, own


def nullspace(cols, own, kappa, lam, cap=50):
    chi = lambda t: -1 if (kappa[0] * t[0] + kappa[1] * t[1] + kappa[2] * t[2]) & 1 else 1
    rows = {}
    for u, col in enumerate(cols):
        for (m, t), v in col:
            r = rows.setdefault(m, {}); r[u] = (r.get(u, 0) + v * chi(t)) % PRIME
        m, t = own[u]
        r = rows.setdefault(m, {}); r[u] = (r.get(u, 0) - lam * chi(t)) % PRIME
    piv = {}                                          # pivot column -> reduced row (pivot = largest column)
    for r in sorted((r for r in rows.values()), key=len):
        r = {k: v for k, v in r.items() if v}
        while r:
            p = max(r)
            if p not in piv:
                inv = pow(r[p], PRIME - 2, PRIME)
                piv[p] = {k: v * inv % PRIME for k, v in r.items()}
                break
            f = r[p]
            for k, v in piv[p].items():
                x = (r.get(k, 0) - f * v) % PRIME
                if x: r[k] = x
                else: r.pop(k, None)
    free_cols = [u for u in range(len(UNK)) if u not in piv]
    basis = []
    for f in free_cols[:cap]:
        x = {f: 1}
        for p in sorted(piv):
            s = -sum(v * x.get(k, 0) for k, v in piv[p].items() if k != p) % PRIME
            if s: x[p] = s
        basis.append({k: (v if v < PRIME // 2 else v - PRIME) for k, v in x.items()})
    return len(free_cols), basis, free_cols[:cap]


def linear(L):
    """Classes of channels forced to share a weight at all times; returns (classes, permutation on classes order)."""
    n = 48 * L**3
    par = np.arange(n)
    def find(a):
        while par[a] != a:
            par[a] = par[par[a]]; a = par[a]
        return a
    idx = lambda g, s: g * L**3 + s
    # P: the content of edge-stage output channel (TAB[g][ONSITE], s) moves to channel (g, s)
    P = np.empty(n, int)
    for g in range(48):
        for s in range(L**3):
            P[idx(TAB[g][ONSITE], s)] = idx(g, s)
    quart = [[idx(g, s) for g, s in q] for q in edge_quartets(L)]
    images = np.array(quart)
    seen = set()
    while images.tobytes() not in seen:
        seen.add(images.tobytes())
        for q in images:
            for b in q[1:]:
                ra, rb = find(q[0]), find(b)
                if ra != rb: par[ra] = rb
        images = P[images]
    return len({find(a) for a in range(n)}), len(seen)


def check(basis, kappa, lam, L=4, trials=20):
    """F(Ux) == lambda F(x) with the repo's sector_map on random states (even L, so (-1)^(kappa.s) is periodic)."""
    rng = np.random.default_rng(1)
    xyz = np.indices((L, L, L))
    sign = (-1) ** np.einsum('i,i...->...', np.array(kappa), xyz)
    def F(x, b):
        x = x.reshape(48, L, L, L)
        tot = 0
        for u, w in b.items():
            term = np.ones((L, L, L), int)
            for c, d in UNK[u]:
                term = term * np.roll(x[c], shift=[-v for v in d], axis=(0, 1, 2))
            tot += w * int((sign * term).sum())
        return tot % PRIME
    for _ in range(trials):
        x = (rng.random((48, L**3)) < rng.random()).astype(int)
        y = np.asarray(sector_map(x + 1, L), int) - 1
        for b in basis:
            assert (F(y, b) - lam * F(x, b)) % PRIME == 0, 'sector_map check failed'
    return True


def characters_of(results, kappas, lam):
    """2O character on the direct sum of the sectors in one rotation orbit of kappa; returns multiplicities."""
    INDEX = {frozenset(u): i for i, u in enumerate(UNK)}
    chi = np.zeros(48)
    for q in range(48):
        R = np.array(G.rotations[q])
        for kap in kappas:
            n, basis, free_cols = results[(kap, lam)]      # x_f = 1 on its own free column, 0 on the others
            kap2 = tuple(int(v) % 2 for v in np.abs(R @ np.array(kap)))
            if kap2 != kap:
                continue
            for i, b in enumerate(basis):
                img = 0
                for u, w in b.items():
                    m = [(TAB[q][c], tuple(int(v) for v in R @ np.array(d))) for c, d in UNK[u]]
                    cm, t = canon(frozenset(m))
                    if INDEX[cm] == free_cols[i]:
                        img += w * (-1) ** (sum(k * v for k, v in zip(kap, t)) & 1)
                chi[q] += img
    chars = {name: c for name, d, c in irreps()}
    out = {name: float(chi @ c) / 48 for name, c in chars.items()}
    assert all(abs(v - round(v)) < 1e-9 and v > -1e-9 for v in out.values()), out
    dim = sum(round(v) * d for v, (_, d, _) in zip(out.values(), irreps()))
    assert dim == sum(results[(k, lam)][0] for k in kappas), (dim, out)
    return {name: round(v) for name, v in out.items() if round(v)}


def check_equivariance(L=4):
    rng = np.random.default_rng(2)
    for q in (1, TURN, 7, 30):
        x = (rng.random((48, L**3)) < 0.5).astype(int)
        R = np.array(G.rotations[q]); xyz = np.indices((L, L, L)).reshape(3, -1)
        dest = np.ravel_multi_index(tuple((R @ xyz) % L), (L, L, L))
        def act(v):
            out = np.empty_like(v)
            for g in range(48):
                out[TAB[q][g], dest] = v[g]
            return out
        f = lambda v: np.asarray(sector_map(v + 1, L), int) - 1
        assert np.array_equal(f(act(x)), act(f(x)))
    return True


if __name__ == '__main__':
    t0 = time.time()
    if sys.argv[1:] == ['one']:
        cols, own = columns(False)
        print('columns', round(time.time() - t0, 1), flush=True)
        n, basis, _ = nullspace(cols, own, (0, 0, 0), 1)
        print('one sector: nullity', n, 'total s', round(time.time() - t0, 1), check(basis, (0, 0, 0), 1))
        sys.exit()
    print('equivariance check', check_equivariance(), flush=True)
    for L in range(3, 9):
        cls, period = linear(L)
        print(f'linear L={L}: classes={cls} (dimension of time-dependent linear invariants), free period {period}', flush=True)
    for free in (False, True):
        cols, own = columns(free)
        print('law', 'free control' if free else 'capacity', 'unknowns', len(UNK), 'columns built', round(time.time() - t0, 1), flush=True)
        total = 0
        results = {}
        sectors = [((0, 0, 0), 1)] if free else [(k, l) for k in itertools.product((0, 1), repeat=3) for l in (1, -1)]
        for kappa, lam in sectors:
            n, basis, fc = nullspace(cols, own, kappa, lam)
            total += n
            assert free or n <= 50
            results[(kappa, lam)] = (n, basis, fc)
            if not free and kappa == (0, 0, 0) and lam == 1:
                for b in basis:
                    print('    vec', [(''.join(f'{c}{"" if d == (0,0,0) else d} ' for c, d in UNK[u]).strip(), w) for u, w in sorted(b.items())])
            if basis and not free:
                print('    sector_map check', check(basis, kappa, lam), flush=True)
            sup = [sorted({len(UNK[u]) for u in b}) for b in basis[:8]]
            print(f'  kappa={kappa} lambda={lam}: nullity {n} degrees {sup} sizes {[len(b) for b in basis[:8]]} '
                  f't={time.time()-t0:.1f}', flush=True)
            if not free and kappa == (0, 0, 0) and lam == 1:
                q = {u: 1 for u in range(48)}
                assert any(all(b.get(u, 0) == b.get(0, 0) for u in range(48)) for b in basis) or n > 1, 'Q missing'
        print('  total nullity', total, flush=True)
        if free:
            continue
        orbits = [[(0, 0, 0)]] if free else [[(0, 0, 0)], [(1, 1, 1)], [(1, 0, 0), (0, 1, 0), (0, 0, 1)],
                                             [(1, 1, 0), (1, 0, 1), (0, 1, 1)]]
        for orb in orbits:
            for lam in ([1] if free else [1, -1]):
                print(f'  irreps kappa~{orb[0]} lambda={lam}:', characters_of(results, orb, lam), flush=True)
