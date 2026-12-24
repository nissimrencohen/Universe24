// G3 soup search: law = q*32+gate (qca/PREREG_gates.md). usage: soup_q first stride seconds_per_law [pass [small]] | 0 1 0 check
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
#include <random>
#include <chrono>
#include "soup_q_tab.h"
static int OUT[48][4];
struct P { int x, y, z, c; bool operator<(const P& o) const { return x != o.x ? x < o.x : y != o.y ? y < o.y : z != o.z ? z < o.z : c < o.c; }
           bool operator==(const P& o) const { return x == o.x && y == o.y && z == o.z && c == o.c; } };
typedef std::vector<P> S;
static int ADJ, OPP, TRI, Q;
static void set_law(int law) { Q = law / 32; int gi = law % 32; ADJ = gi / 8; OPP = (gi / 4) % 2; TRI = gi % 4;
    for (int c = 0; c < 48; c++) for (int s = 0; s < 4; s++) OUT[c][s] = MUL[POW[c][s]][INV[Q]]; }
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
    int first = atoi(argv[1]), stride = atoi(argv[2]); double secs = atof(argv[3]);
    if (argc > 4 && argv[4][1] == 'h') {   // check: law, N, T, carriers on stdin -> final state
        int law, n, T; while (scanf("%d %d %d", &law, &n, &T) == 3) { set_law(law); S a(n), b; for (auto& p : a) if (scanf("%d %d %d %d", &p.x, &p.y, &p.z, &p.c) != 4) return 1;
            for (int t = 0; t < T; t++) { step(a, b); a.swap(b); } std::sort(a.begin(), a.end()); for (auto& p : a) printf("%d %d %d %d ", p.x, p.y, p.z, p.c); printf("\n"); }
        return 0; }
    int pass = argc > 4 ? atoi(argv[4]) : 0; bool small = argc > 5 && argv[5][0] == 's';   // G4
    S a, b, s0, s1, g0, cur, nxt; int m0[3], m1[3];
    for (int law = first; law < 48 * 32; law += stride) {
        set_law(law); std::mt19937_64 rng(1000003ull * law + pass);
        long soups = 0, groups = 0, rest = 0, moving = 0;
        int t1 = MUL[POW[0][1]][INV[Q]], v[3] = {0, 0, 0}, c = 0, order = 0;   // lone carrier: drift over one channel period
        do { for (int k = 0; k < 3; k++) v[k] += FR[c][k]; c = MUL[c][t1]; order++; } while (c != 0);
        int at_rest = !v[0] && !v[1] && !v[2];
        if (small && !at_rest && argv[5][1] != 'a') continue;
        auto t0 = std::chrono::steady_clock::now();
        while (std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count() < secs) {
            int N = small ? 3 + rng() % 6 : 4 + rng() % 21, L = 2 + rng() % 2; a.clear();
            while ((int)a.size() < N) { P p{int(rng() % L), int(rng() % L), int(rng() % L), int(rng() % 48)}; if (std::find(a.begin(), a.end(), p) == a.end()) a.push_back(p); }
            for (int t = 0, pre = small ? 40 * (rng() % 2) : 600; t < pre; t++) { step(a, b); a.swap(b); }
            soups++;
            std::vector<int> lab(a.size(), -1); int nl = 0;
            for (size_t i = 0; i < a.size(); i++) if (lab[i] < 0) {
                std::vector<int> st{(int)i}; lab[i] = nl;
                while (!st.empty()) { int u = st.back(); st.pop_back();
                    for (size_t w = 0; w < a.size(); w++) if (lab[w] < 0 && std::abs(a[u].x-a[w].x)+std::abs(a[u].y-a[w].y)+std::abs(a[u].z-a[w].z) <= 12) { lab[w] = nl; st.push_back(w); } }
                nl++;
            }
            for (int l = 0; l < nl; l++) {
                g0.clear(); for (size_t i = 0; i < a.size(); i++) if (lab[i] == l) g0.push_back(a[i]);
                if (g0.size() < 2 || g0.size() > (small ? 24u : 12u)) continue;
                groups++; norm(g0, s0, m0); cur = g0; int acted = 0;
                for (int t = 1; t <= 1200; t++) {
                    acted |= step(cur, nxt); cur.swap(nxt); norm(cur, s1, m1);
                    if (s1 == s0) {
                        if (acted & 2) {
                            bool mv = m1[0] != m0[0] || m1[1] != m0[1] || m1[2] != m0[2];
                            long& k = mv ? moving : rest; k++;
                            if (k <= 2) { printf("HIT law %d q %d gate %d,%d,%d %s period %d drift %d %d %d state", law, Q, ADJ, OPP, TRI, mv ? "moving" : "rest", t, m1[0]-m0[0], m1[1]-m0[1], m1[2]-m0[2]);
                                for (auto& p : s0) printf(" %d:%d:%d:%d", p.x, p.y, p.z, p.c); printf("\n"); fflush(stdout); }
                        }
                        break;
                    }
                    if (t % 100 == 0) { int far = 0; for (auto& p : cur) far = std::max(far, std::abs(p.x-cur[0].x)+std::abs(p.y-cur[0].y)+std::abs(p.z-cur[0].z)); if (far > 60) break; }
                }
            }
        }
        printf("STAT law %d q %d gate %d,%d,%d order %d lone_rest %d soups %ld groups %ld rest %ld moving %ld\n", law, Q, ADJ, OPP, TRI, order, at_rest, soups, groups, rest, moving); fflush(stdout);
    }
}
