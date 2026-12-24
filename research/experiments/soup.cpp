// Soup search for self-holding structures (qca/PREREG_gates.md, G2). usage: soup first_gate step seconds [control]
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
#include <random>
#include <chrono>
#include "soup_tab.h"
struct P { int x, y, z, c; bool operator<(const P& o) const { return x != o.x ? x < o.x : y != o.y ? y < o.y : z != o.z ? z < o.z : c < o.c; }
           bool operator==(const P& o) const { return x == o.x && y == o.y && z == o.z && c == o.c; } };
typedef std::vector<P> S;
static int ADJ, OPP, TRI;
// returns flags: 1 = some carrier moved unlike free motion, 2 = by an interaction other than a resting pair
static int step(const S& a, S& b) {
    int flags = 0, n = a.size(); b.resize(n);
    for (int i = 0; i < n; i++) {
        const P& p = a[i]; int nx = p.x + FR[p.c][0], ny = p.y + FR[p.c][1], nz = p.z + FR[p.c][2], cnt = 0, opp = 0;
        for (int k = 1; k < 4; k++) {
            int c = POW[p.c][k]; int X = k & 1 ? nx : p.x, Y = k & 1 ? ny : p.y, Z = k & 1 ? nz : p.z;
            for (int j = 0; j < n; j++) if (a[j].c == c && a[j].x == X && a[j].y == Y && a[j].z == Z) { cnt++; if (k == 2) opp = 1; break; }
        }
        int s = (cnt == 0 || cnt == 3) ? 1 : cnt == 1 ? (opp ? OPP : ADJ) : TRI;
        if (s != 1) { flags |= 1; if (!(cnt == 1 && opp)) flags |= 2; }
        b[i] = (s & 1) ? P{nx, ny, nz, OUT[p.c][s]} : P{p.x, p.y, p.z, OUT[p.c][s]};
    }
    return flags;
}
static void norm(const S& a, S& out, int m[3]) {
    m[0] = m[1] = m[2] = 1 << 30;
    for (auto& p : a) { m[0] = std::min(m[0], p.x); m[1] = std::min(m[1], p.y); m[2] = std::min(m[2], p.z); }
    out = a; for (auto& p : out) { p.x -= m[0]; p.y -= m[1]; p.z -= m[2]; }
    std::sort(out.begin(), out.end());
}
int main(int argc, char** argv) {
    int first = atoi(argv[1]), stride = atoi(argv[2]); double secs = atof(argv[3]); bool control = argc > 4 && argv[4][1] == 'o';
    if (argc > 4 && argv[4][1] == 'h') {   // check: gate, N, carriers on stdin, T -> final state
        int gi, n, T; while (scanf("%d %d %d", &gi, &n, &T) == 3) { ADJ = gi / 8; OPP = (gi / 4) % 2; TRI = gi % 4; S a(n), b; for (auto& p : a) if (scanf("%d %d %d %d", &p.x, &p.y, &p.z, &p.c) != 4) return 1;
            for (int t = 0; t < T; t++) { step(a, b); a.swap(b); } std::sort(a.begin(), a.end()); for (auto& p : a) printf("%d %d %d %d ", p.x, p.y, p.z, p.c); printf("\n"); }
        return 0; }
    std::vector<int> gates; for (int g = 0; g < 32; g++) gates.push_back(g);
    std::mt19937_64 rng(1234 + first);
    static long soups[32], groups[32], rest[32], moving[32];
    auto t0 = std::chrono::steady_clock::now(), last = t0;
    S a, b, s0, s1, g0, cur, nxt; int m0[3], m1[3];
    for (long it = 0;; it++) {
        int gi = gates[(first + it * stride) % 32]; ADJ = gi / 8; OPP = (gi / 4) % 2; TRI = gi % 4;
        int N = 4 + rng() % 21, L = 2 + rng() % 2; a.clear();
        while ((int)a.size() < N) { P p{int(rng() % L), int(rng() % L), int(rng() % L), int(rng() % 48)}; if (std::find(a.begin(), a.end(), p) == a.end()) a.push_back(p); }
        for (int t = 0; t < 600; t++) { step(a, b); a.swap(b); }
        soups[gi]++;
        std::vector<int> lab(a.size(), -1); int nl = 0;
        for (size_t i = 0; i < a.size(); i++) if (lab[i] < 0) {
            std::vector<int> st{(int)i}; lab[i] = nl;
            while (!st.empty()) { int u = st.back(); st.pop_back();
                for (size_t v = 0; v < a.size(); v++) if (lab[v] < 0 && std::abs(a[u].x-a[v].x)+std::abs(a[u].y-a[v].y)+std::abs(a[u].z-a[v].z) <= 12) { lab[v] = nl; st.push_back(v); } }
            nl++;
        }
        for (int l = 0; l < nl; l++) {
            g0.clear(); for (size_t i = 0; i < a.size(); i++) if (lab[i] == l) g0.push_back(a[i]);
            if (g0.size() < 2 || g0.size() > 12) continue;
            groups[gi]++; norm(g0, s0, m0); cur = g0; int acted = 0;
            for (int t = 1; t <= 1200; t++) {
                acted |= step(cur, nxt); cur.swap(nxt); norm(cur, s1, m1);
                if (s1 == s0) {
                    if (acted & (control ? 1 : 2)) {
                        bool mv = m1[0] != m0[0] || m1[1] != m0[1] || m1[2] != m0[2];
                        long& k = mv ? moving[gi] : rest[gi]; k++;
                        if (k <= 3 && !control) { printf("HIT gate %d,%d,%d %s period %d drift %d %d %d state", ADJ, OPP, TRI, mv ? "moving" : "rest", t, m1[0]-m0[0], m1[1]-m0[1], m1[2]-m0[2]);
                            for (auto& p : s0) printf(" %d:%d:%d:%d", p.x, p.y, p.z, p.c); printf("\n"); fflush(stdout); }
                    }
                    break;
                }
                if (t % 100 == 0) { int far = 0; for (auto& p : cur) far = std::max(far, std::abs(p.x-cur[0].x)+std::abs(p.y-cur[0].y)+std::abs(p.z-cur[0].z)); if (far > 60) break; }
            }
        }
        auto now = std::chrono::steady_clock::now();
        bool end = std::chrono::duration<double>(now - t0).count() > secs;
        if (end || std::chrono::duration<double>(now - last).count() > 600) {
            last = now;
            for (int g = 0; g < 32; g++) if (soups[g]) printf("STAT gate %d,%d,%d soups %ld groups %ld rest %ld moving %ld\n", g/8, (g/4)%2, g%4, soups[g], groups[g], rest[g], moving[g]);
            fflush(stdout); if (end) return 0;
        }
    }
}
