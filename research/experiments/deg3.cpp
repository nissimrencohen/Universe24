// Deg-3 (qca/PREREG_deg3.md): all number-conserving, left-equivariant bijections S of {0,1}^n with S(lone)=lone and
// degree <= 3. usage: deg3 < table   (table: n, |H|, the n x n left action of H on slots) [first w2 choice, stride, seconds]
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <vector>
#include <algorithm>
#include <chrono>
static int N, H, ACT[16][16];
static std::vector<uint32_t> moved[16];
static uint32_t act(int k, uint32_t w) { uint32_t r = 0; for (int i = 0; i < N; i++) if (w >> i & 1) r |= 1u << ACT[k][i]; return r; }
static int F[1 << 16];                       // image word, -1 unassigned
static int64_t found = 0, nodes = 0;
struct Orbit { uint32_t rep; std::vector<int> stab; };
static std::vector<Orbit> orb[17];
static std::vector<std::vector<uint32_t>> check_at;                 // heavy reps that become determined after orbit i of weight 3
static bool heavy(uint32_t w, int& out) {   // degree-3 extrapolation; false if not a 0/1 word
    int k = __builtin_popcount(w), v[16] = {0};
    long c3 = 1, c2 = -(k - 3), c1 = (long)(k - 2) * (k - 3) / 2;
    for (uint32_t t = w; t; t = (t - 1) & w) {
        int j = __builtin_popcount(t); if (j > 3) continue;
        long c = j == 3 ? c3 : j == 2 ? c2 : c1; uint32_t im = F[t];
        while (im) { v[__builtin_ctz(im)] += c; im &= im - 1; }
    }
    out = 0; for (int i = 0; i < N; i++) { if (v[i] == 1) out |= 1 << i; else if (v[i] != 0) return false; }
    return true;
}
static void leaf() {
    static std::vector<char> used; used.assign(1 << N, 0); std::vector<int> G(1 << N);
    for (uint32_t w = 0; w < (1u << N); w++) { int o; if (__builtin_popcount(w) <= 3) o = F[w]; else if (!heavy(w, o)) return; if (used[o]) return; used[o] = 1; G[w] = o; }
    // degree of the inverse
    std::vector<int> inv(1 << N); for (uint32_t w = 0; w < (1u << N); w++) inv[G[w]] = w;
    for (int i = 0; i < N; i++) {
        std::vector<int> c(1 << N); for (uint32_t w = 0; w < (1u << N); w++) c[w] = inv[w] >> i & 1;
        for (int b = 0; b < N; b++) for (uint32_t m = 0; m < (1u << N); m++) if (m >> b & 1) c[m] -= c[m ^ (1u << b)];
        for (uint32_t m = 0; m < (1u << N); m++) if (c[m] && __builtin_popcount(m) > 3) return;
    }
    found++; printf("GATE"); for (uint32_t w = 0; w < (1u << N); w++) if (__builtin_popcount(w) == 2 || __builtin_popcount(w) == 3) printf(" %u:%d", w, F[w]); printf("\n"); fflush(stdout);
}
static std::chrono::steady_clock::time_point T0; static double LIMIT = 1e18; static bool out_of_time = false;
static std::vector<char> taken;
// weight-3 level with propagation (8 slots: 56 words, so domains are 64-bit masks)
static std::vector<uint32_t> W3; static int PRE[16][16];                   // PRE[g][j] = slot i with g i = j
struct Con { int orbit[4], g[4]; uint32_t t[4]; uint32_t w; };
static std::vector<Con> cons; static std::vector<std::vector<int>> of_orbit; static std::vector<uint64_t> orbit_mask;
static int assigned[64];
static int64_t NODECAP = 0, GATECAP = 0, n0 = 0, f0 = 0;               // sampling mode: per weight-2 choice
static uint64_t seed = 12345;
static int rnd(int n) { seed = seed * 6364136223846793005ull + 1442695040888963407ull; return (seed >> 33) % n; }
static uint64_t SPREAD[1 << 16]; static std::vector<uint64_t> TERM; static int64_t w2count = 0;
static const uint64_t BIAS = 0x0404040404040404ull, HIGH = 0xfefefefefefefefeull;       // 8 slots, one byte each
static bool filter(int ci, uint64_t* dom) {
    const Con& c = cons[ci]; uint64_t v = BIAS;
    for (uint32_t t = c.w; t; t = (t - 1) & c.w) { int j = __builtin_popcount(t); if (j == 1) v += SPREAD[F[t]]; else if (j == 2) v -= SPREAD[F[t]]; }
    int open = -1, mult = 0, ks[4];
    for (int k = 0; k < 4; k++) { if (assigned[c.orbit[k]] < 0) { if (open >= 0 && open != c.orbit[k]) return true; open = c.orbit[k]; ks[mult++] = k; } else v += SPREAD[F[c.t[k]]]; }
    if (open < 0) return ((v - BIAS) & HIGH) == 0;
    uint64_t keep = 0; const uint64_t* T = &TERM[(size_t)ci * 4 * 64];
    for (uint64_t m = dom[open]; m; m &= m - 1) {
        int x = __builtin_ctzll(m); uint64_t u = v; for (int n = 0; n < mult; n++) u += T[ks[n] * 64 + x];
        if (((u - BIAS) & HIGH) == 0) keep |= 1ull << x;
    }
    dom[open] = keep; return keep != 0;
}
static void solve3(const uint64_t* dom, int left) {
    if (out_of_time || (NODECAP && (nodes - n0 > NODECAP || found - f0 >= GATECAP))) return;
    if ((++nodes & 1023) == 0 && std::chrono::duration<double>(std::chrono::steady_clock::now() - T0).count() > LIMIT) { out_of_time = true; return; }
    if (!left) { leaf(); return; }
    int best = -1, bc = 99; for (size_t i = 0; i < orb[3].size(); i++) if (assigned[i] < 0) { int c = __builtin_popcountll(dom[i]); if (c < bc) { bc = c; best = i; } }
    const Orbit& o = orb[3][best];
    int xs[64], nx = 0; for (uint64_t m = dom[best]; m; m &= m - 1) xs[nx++] = __builtin_ctzll(m);
    if (NODECAP) for (int i = nx - 1; i > 0; i--) std::swap(xs[i], xs[rnd(i + 1)]);
    for (int ix = 0; ix < nx; ix++) {
        int x = xs[ix]; uint32_t im = W3[x]; assigned[best] = x;
        for (int k = 0; k < H; k++) F[act(k, o.rep)] = act(k, im);
        uint64_t d2[64]; uint64_t used = 0; for (int k = 0; k < H; k++) { uint32_t v = act(k, im); used |= 1ull << (std::lower_bound(W3.begin(), W3.end(), v) - W3.begin()); }
        bool ok = true; for (size_t i = 0; i < orb[3].size(); i++) { d2[i] = assigned[i] < 0 ? dom[i] & ~used : dom[i]; if (assigned[i] < 0 && !d2[i]) ok = false; }
        for (int c : of_orbit[best]) { if (!ok) break; ok = filter(c, d2); }
        if (ok) solve3(d2, left - 1);
        assigned[best] = -1;
    }
}
static void setup3() {
    for (uint32_t w = 0; w < (1u << N); w++) if (__builtin_popcount(w) == 3) W3.push_back(w);
    for (int g = 0; g < H; g++) for (int i = 0; i < N; i++) PRE[g][ACT[g][i]] = i;
    of_orbit.assign(orb[3].size(), {});
    auto find = [&](uint32_t t, int& o, int& g) { for (size_t i = 0; i < orb[3].size(); i++) for (int k = 0; k < H; k++) if (act(k, orb[3][i].rep) == t) { o = i; g = k; return; } };
    for (auto& q : orb[4]) { Con c; c.w = q.rep; int n = 0; for (uint32_t t = q.rep; t; t = (t - 1) & q.rep) if (__builtin_popcount(t) == 3) { c.t[n] = t; find(t, c.orbit[n], c.g[n]); n++; }
        for (size_t i = 0; i < orb[3].size(); i++) for (int k = 0; k < 4; k++) if (c.orbit[k] == (int)i) { of_orbit[i].push_back(cons.size()); break; }
        cons.push_back(c); }
    for (int i = 0; i < 64; i++) assigned[i] = -1;
    for (uint32_t w = 0; w < (1u << N); w++) { uint64_t r = 0; for (int i = 0; i < N; i++) if (w >> i & 1) r |= 1ull << (8 * i); SPREAD[w] = r; }
    TERM.assign(cons.size() * 4 * 64, 0);
    for (size_t c = 0; c < cons.size(); c++) for (int k = 0; k < 4; k++) for (size_t x = 0; x < W3.size(); x++) TERM[c * 256 + k * 64 + x] = SPREAD[act(cons[c].g[k], W3[x])];
}
static void level3() {
    uint64_t dom[64]; for (size_t i = 0; i < orb[3].size(); i++) dom[i] = (1ull << W3.size()) - 1;
    if ((++w2count & 15) == 0) fprintf(stderr, "w2 %lld nodes %lld found %lld t %.0f\n", (long long)w2count, (long long)nodes, (long long)found, std::chrono::duration<double>(std::chrono::steady_clock::now() - T0).count());
    for (size_t c = 0; c < cons.size(); c++) if (!filter(c, dom)) return;
    n0 = nodes; f0 = found; solve3(dom, orb[3].size());
}
static void rec(int level, int i) {
    if (out_of_time) return;
    if (i == (int)orb[level].size()) { level3(); return; }
    const Orbit& o = orb[level][i];
    for (uint32_t im = 0; im < (1u << N); im++) {
        if (__builtin_popcount(im) != level || taken[im]) continue;
        bool ok = true; for (int k : o.stab) if (act(k, im) != im) { ok = false; break; }
        if (!ok) continue;
        std::vector<uint32_t> set;
        for (int k = 0; k < H && ok; k++) { uint32_t w = act(k, o.rep), v = act(k, im); if (F[w] < 0) { if (taken[v]) ok = false; else { F[w] = v; taken[v] = 1; set.push_back(w); } } else if (F[w] != (int)v) ok = false; }
        if (ok) rec(level, i + 1);
        for (uint32_t w : set) { taken[F[w]] = 0; F[w] = -1; }
    }
}
int main(int argc, char** argv) {
    if (scanf("%d %d", &N, &H) != 2) return 1;
    for (int k = 0; k < H; k++) for (int i = 0; i < N; i++) if (scanf("%d", &ACT[k][i]) != 1) return 1;
    if (argc > 5) { NODECAP = atoll(argv[4]); GATECAP = atoll(argv[5]); }
    int first = argc > 1 ? atoi(argv[1]) : 0, stride = argc > 2 ? atoi(argv[2]) : 1; if (argc > 3) LIMIT = atof(argv[3]);
    for (uint32_t w = 0; w < (1u << N); w++) F[w] = -1;
    taken.assign(1 << N, 0); F[0] = 0; taken[0] = 1; for (int i = 0; i < N; i++) { F[1u << i] = 1 << i; taken[1 << i] = 1; }
    std::vector<char> seen(1 << N, 0);
    for (uint32_t w = 0; w < (1u << N); w++) { int k = __builtin_popcount(w); if (k < 2 || seen[w]) continue; Orbit o; o.rep = w; for (int g = 0; g < H; g++) { uint32_t u = act(g, w); seen[u] = 1; if (u == w) o.stab.push_back(g); } orb[k].push_back(o); }
    // order weight-3 orbits greedily so that weight-4 words become checkable early
    std::vector<char> have(1 << N, 0); std::vector<Orbit> order; std::vector<char> done4(1 << N, 0), used(orb[3].size(), 0);
    auto ready = [&](uint32_t w) { for (uint32_t t = w; t; t = (t - 1) & w) if (__builtin_popcount(t) == 3 && !have[t]) return false; return true; };
    for (size_t n = 0; n < orb[3].size(); n++) {
        int best = -1, score = -1;
        for (size_t c = 0; c < orb[3].size(); c++) if (!used[c]) {
            for (int g = 0; g < H; g++) have[act(g, orb[3][c].rep)] ^= 1;
            int s = 0; for (auto& q : orb[4]) if (!done4[q.rep] && ready(q.rep)) s += 1000; 
            for (auto& q : orb[4]) if (!done4[q.rep]) for (uint32_t t = q.rep; t; t = (t - 1) & q.rep) if (__builtin_popcount(t) == 3 && have[t]) s++;
            for (int g = 0; g < H; g++) have[act(g, orb[3][c].rep)] ^= 1;
            if (s > score) { score = s; best = c; }
        }
        used[best] = 1; order.push_back(orb[3][best]); for (int g = 0; g < H; g++) have[act(g, orb[3][best].rep)] = 1;
        check_at.push_back({}); for (auto& q : orb[4]) if (!done4[q.rep] && ready(q.rep)) { done4[q.rep] = 1; check_at.back().push_back(q.rep); }
    }
    orb[3] = order;
    fprintf(stderr, "orbits w2 %zu w3 %zu w4 %zu\n", orb[2].size(), orb[3].size(), orb[4].size());
    setup3();
    // split the work over the images of the first weight-2 orbit
    T0 = std::chrono::steady_clock::now();
    { const Orbit& o = orb[2][0]; int idx = -1;
      for (uint32_t im = 0; im < (1u << N); im++) {
        if (__builtin_popcount(im) != 2) continue; bool ok = true; for (int k : o.stab) if (act(k, im) != im) ok = false; if (!ok) continue;
        if (++idx % stride != first) continue;
        std::vector<uint32_t> set; for (int k = 0; k < H && ok; k++) { uint32_t w = act(k, o.rep), v = act(k, im); if (F[w] < 0) { if (taken[v]) ok = false; else { F[w] = v; taken[v] = 1; set.push_back(w); } } else if (F[w] != (int)v) ok = false; }
        if (ok) rec(2, 1);
        for (uint32_t w : set) { taken[F[w]] = 0; F[w] = -1; }
        fprintf(stderr, "done first image %d found %lld nodes %lld\n", idx, (long long)found, (long long)nodes);
      } }
    printf("END found %lld nodes %lld %s\n", (long long)found, (long long)nodes, out_of_time ? "TIMEOUT" : "complete");
}
