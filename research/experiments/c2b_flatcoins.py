"""C2b premise check: flat covariant coins of U24-Q and whether their hopping graph is finite.
A finite component means every on-site phase disorder keeps states inside it (no inverse Anderson)."""
import json
from pathlib import Path
import numpy as np
from qca.u24q import coin_from_function, G
from qca.dispersion import U_of_k, PT, NVEC

I = np.eye(48)
rng = np.random.default_rng(1)
ks = rng.uniform(-3, 3, (3, 3))


def flat(C):
    out = []
    for k in ks:
        U = U_of_k(k, C); P = np.eye(48); t = []
        for _ in range(48):
            P = P @ U; t.append(np.trace(P))
        out.append(t)
    out = np.array(out)
    return float(np.abs(out - out[0]).max()) < 1e-6


def component(C, cap=2000):
    """size of the set reachable from (g, 0) in the real-space hopping graph, max over g."""
    nxt = []
    for b in range(48):
        hs = np.nonzero(np.abs(C[:, b]) > 1e-10)[0]
        nxt.append([(int(np.argmax(np.abs(PT[:, h]))), tuple(int(v) for v in NVEC[h])) for h in hs])
    worst = 0
    for g in range(48):
        seen, todo = {(g, 0, 0, 0)}, [(g, 0, 0, 0)]
        while todo and len(seen) <= cap:
            b, x, y, z = todo.pop()
            for a, (dx, dy, dz) in nxt[b]:
                v = (a, x + dx, y + dy, z + dz)
                if v not in seen:
                    seen.add(v); todo.append(v)
        worst = max(worst, len(seen))
        if worst > cap:
            break
    return worst


def phase_coin(r, seed):
    R = coin_from_function(I[r]); h = np.random.default_rng([seed, r])
    H = h.normal() * (R + R.conj().T) + h.normal() * 1j * (R - R.conj().T)
    w, V = np.linalg.eigh(H)
    return (V * np.exp(1j * w)) @ V.conj().T


F = [s for s in range(48) if flat(coin_from_function(I[s]))]
rows = []
for r in range(48):
    if r in (0, G.central):
        continue
    U_r = phase_coin(r, 0)
    for s in F:
        C = coin_from_function(I[s]) @ U_r
        if flat(C):
            rows.append(dict(s=s, r=r, terms=int((np.abs(C[0]) > 1e-10).sum()), component=component(C)))
out = Path(__file__).resolve().parents[1] / 'runs' / 'C2b'
out.mkdir(parents=True, exist_ok=True)
(out / 'flatcoins.json').write_text(json.dumps(dict(flat_delta=F, combos=rows)))
sizes = sorted({r['component'] for r in rows})
print(f'flat delta coins={len(F)} flat interfering coins={sum(r["terms"] > 1 for r in rows)} component sizes={sizes[:12]} max={max(sizes)}')
