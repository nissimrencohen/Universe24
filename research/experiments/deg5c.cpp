// Deg-5c: random sample of THREE-stage laws; MODE 0 = sample with seed=shard, 1 = same-type control. stride unused.
// Deg-5b: deg5.cpp with 4 carriers (two full pairs; a full pair plus two singles on one node).
// Deg-5: two-gate laws. usage: deg5 gates.bin types.txt tables.txt MODE shard nshards seconds [stride]
// MODE 0: pairs with no common type; 1: control, same-type pairs (every stride-th).
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <vector>
#include <string>
#include <algorithm>
#include <chrono>
#include <fstream>
#include <iostream>
struct C3 { int x[4], y[4], z[4], c[4]; int n; };
static int SLOT[48], REP[48], PRES[48], FR[48][3], FC[48][3], OUT[48][16], NEXT[48][48], ZC[48], ONS, E;
static std::vector<uint16_t> G; static std::vector<std::string> TY;
struct Law { const uint16_t* s1; const uint16_t* s2; int both, part, q; const uint16_t* s3; int part3; };
static void gate(C3& s, const uint16_t* S, int part) {
    int bx[4], by[4], bz[4], r[4], k[4], done[4] = {0, 0, 0, 0};
    for (int i = 0; i < s.n; i++) {
        int c = s.c[i]; r[i] = REP[c]; k[i] = SLOT[c]; int off = part ? (PRES[c] ? -1 : 0) : (PRES[c] ? 0 : 1);
        bx[i] = s.x[i] + off * FC[c][0]; by[i] = s.y[i] + off * FC[c][1]; bz[i] = s.z[i] + off * FC[c][2];
    }
    for (int i = 0; i < s.n; i++) if (!done[i]) {
        int mem[4], nm = 0; unsigned w = 0;
        for (int j = i; j < s.n; j++) if (!done[j] && r[j] == r[i] && bx[j] == bx[i] && by[j] == by[i] && bz[j] == bz[i]) { mem[nm++] = j; w |= 1u << k[j]; done[j] = 1; }
        unsigned v = S[w]; if (v == w) continue;
        for (int m = 0; m < nm; m++) {
            int j = mem[m], nk = __builtin_ctz(v); v &= v - 1; int c = OUT[r[i]][nk]; int off = part ? (PRES[c] ? -1 : 0) : (PRES[c] ? 0 : 1);
            s.c[j] = c; s.x[j] = bx[i] - off * FC[c][0]; s.y[j] = by[i] - off * FC[c][1]; s.z[j] = bz[i] - off * FC[c][2];
        }
    }
}
static void step(C3& s, const Law& L, int t) {
    if (L.both) { gate(s, L.s1, 0); gate(s, L.s2, L.part); gate(s, L.s3, L.part3); }
    else if (t % 3 == 0) gate(s, L.s1, 0); else if (t % 3 == 1) gate(s, L.s2, L.part); else gate(s, L.s3, L.part3);
    for (int i = 0; i < s.n; i++) { int c = s.c[i]; s.x[i] += FC[c][0]; s.y[i] += FC[c][1]; s.z[i] += FC[c][2]; s.c[i] = NEXT[L.q][c]; }
}
static int spread(const C3& s) { int m = 0; for (int i = 0; i < s.n; i++) for (int j = i + 1; j < s.n; j++) m = std::max(m, abs(s.x[i] - s.x[j]) + abs(s.y[i] - s.y[j]) + abs(s.z[i] - s.z[j])); return m; }
static uint64_t key(int x, int y, int z, int c) { return ((uint64_t)(x + 20000) << 40) | ((uint64_t)(y + 20000) << 24) | ((uint64_t)(z + 20000) << 8) | c; }
struct Canon { uint64_t k[4]; int mx, my, mz; };
static Canon canon(const C3& s) {
    Canon o; o.mx = o.my = o.mz = 1 << 28;
    for (int i = 0; i < s.n; i++) { o.mx = std::min(o.mx, s.x[i]); o.my = std::min(o.my, s.y[i]); o.mz = std::min(o.mz, s.z[i]); }
    for (int i = 0; i < 4; i++) o.k[i] = i < s.n ? key(s.x[i] - o.mx, s.y[i] - o.my, s.z[i] - o.mz, s.c[i]) : 0;
    std::sort(o.k, o.k + 4); return o;
}
static bool same(const Canon& a, const Canon& b) { return a.k[0] == b.k[0] && a.k[1] == b.k[1] && a.k[2] == b.k[2] && a.k[3] == b.k[3]; }
// 0 nothing, 1 held but split, 2 resting hit, 3 moving hit
static int judge(const C3& start, const Law& L, int* period, int* drift) {
    C3 s = start; Canon c0 = canon(s); int T = 0; Canon c;
    for (int t = 0; t < 600; t++) {
        step(s, L, t); if (spread(s) > 12) return 0;
        if (t % 3 == 2 || L.both) { c = canon(s); if (same(c, c0)) { T = t + 1; break; } }
    }
    if (!T) return 0;
    int d[3] = {c.mx - c0.mx, c.my - c0.my, c.mz - c0.mz};
    static std::vector<uint64_t> hist; hist.assign(4 * T, 0); s = start;
    for (int t = 0; t < T; t++) {
        for (int i = 0; i < 4; i++) hist[4 * t + i] = key(s.x[i], s.y[i], s.z[i], std::min(s.c[i], ZC[s.c[i]]));
        step(s, L, t);
    }
    for (int mask = 1; mask < 15; mask++) {
        C3 a; a.n = 0;
        for (int i = 0; i < 4; i++) if (mask >> i & 1) { a.x[a.n] = start.x[i]; a.y[a.n] = start.y[i]; a.z[a.n] = start.z[i]; a.c[a.n] = start.c[i]; a.n++; }
        bool inside = true;
        for (int t = 0; t <= 8 * T && inside; t++) {
            int p = t % T, m = t / T; bool used[4] = {false, false, false, false};
            for (int i = 0; i < a.n; i++) {
                uint64_t want = key(a.x[i] - m * d[0], a.y[i] - m * d[1], a.z[i] - m * d[2], std::min(a.c[i], ZC[a.c[i]])); bool f = false;
                for (int j = 0; j < 4; j++) if (!used[j] && hist[4 * p + j] == want) { used[j] = f = true; break; }
                if (!f) { inside = false; break; }
            }
            if (inside) step(a, L, t);
        }
        if (inside) return 1;
    }
    *period = T; for (int i = 0; i < 3; i++) drift[i] = d[i];
    return (d[0] || d[1] || d[2]) ? 3 : 2;
}
int main(int argc, char** argv) {
    FILE* f = fopen(argv[1], "rb"); fseek(f, 0, SEEK_END); long sz = ftell(f); rewind(f); G.resize(sz / 2); if (fread(G.data(), 2, sz / 2, f) != (size_t)sz / 2) return 1; fclose(f);
    std::ifstream ty(argv[2]); std::string line; while (std::getline(ty, line)) TY.push_back(line);
    std::ifstream tb(argv[3]);
    for (int c = 0; c < 48; c++) tb >> SLOT[c] >> REP[c] >> PRES[c] >> FR[c][0] >> FR[c][1] >> FR[c][2] >> FC[c][0] >> FC[c][1] >> FC[c][2];
    for (int r = 0; r < 48; r++) for (int k = 0; k < 16; k++) tb >> OUT[r][k];
    for (int q = 0; q < 48; q++) for (int c = 0; c < 48; c++) tb >> NEXT[q][c];
    for (int c = 0; c < 48; c++) tb >> ZC[c]; tb >> ONS >> E;
    int mode = atoi(argv[4]), shard = atoi(argv[5]), ns = atoi(argv[6]); double limit = atof(argv[7]); long stride = argc > 8 ? atol(argv[8]) : 1;
    if (mode == 2) {                                    // step checker: "i j both part q t  (x y z c)*3" per line
        int i, j, both, part, q, t;
        while (std::cin >> i >> j >> both >> part >> q >> t) { C3 s{}; s.n = 4; for (int a = 0; a < 4; a++) std::cin >> s.x[a] >> s.y[a] >> s.z[a] >> s.c[a];
            Law L{&G[(size_t)i << 16], &G[(size_t)j << 16], both, part, q, &G[(size_t)i << 16], 0}; step(s, L, t);
            for (int a = 0; a < 4; a++) printf("%d %d %d %d ", s.x[a], s.y[a], s.z[a], s.c[a]); printf("\n"); }
        return 0;
    }
    std::vector<C3> starts; int ze = ZC[E];
    for (int c = 0; c < 48; c++) if (c < ZC[c]) for (int p = 0; p < 7; p++) {   // full pair + full pair, radius <= 1
        int off[3] = {0, 0, 0}; if (p) off[(p - 1) / 2] = (p & 1) ? 1 : -1;
        if (p == 0 && (c == E || c == ze)) continue;
        C3 s{}; s.n = 4; s.c[0] = E; s.c[1] = ze; s.c[2] = c; s.c[3] = ZC[c];
        for (int i = 2; i < 4; i++) { s.x[i] = off[0]; s.y[i] = off[1]; s.z[i] = off[2]; }
        starts.push_back(s);
    }
    for (int a = 0; a < 48; a++) for (int b = a + 1; b < 48; b++) if (a != E && b != E && a != ze && b != ze && ZC[a] != b) { C3 s{}; s.n = 4; s.c[0] = E; s.c[1] = ze; s.c[2] = a; s.c[3] = b; starts.push_back(s); }
    // which starts separate under free motion, per turn
    static uint16_t none[65536]; for (int w = 0; w < 65536; w++) none[w] = w;
    std::vector<int> sep[48];
    for (int q = 0; q < 48; q++) { Law L{none, none, 1, 0, q, none, 0}; for (size_t i = 0; i < starts.size(); i++) { C3 s = starts[i]; for (int t = 0; t < 96; t++) { step(s, L, t); if (spread(s) > 8) { sep[q].push_back(i); break; } } } }
    int ng = TY.size(); auto T0 = std::chrono::steady_clock::now();
    long laws = 0, idx = 0, cnt[4] = {0, 0, 0, 0}, printed = 0; std::vector<int> qs{ONS}; for (int q = 0; q < 48; q++) if (q != ONS) qs.push_back(q);
    fprintf(stderr, "gates %d starts %zu separating at installed turn %zu\n", ng, starts.size(), sep[ONS].size());
    uint64_t rs = 0x9E3779B97F4A7C15ULL * (shard + 1);
    auto rnd = [&](int n) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return (int)(rs % n); };
    auto common2 = [&](int i, int j, int k) { for (char ch : TY[i]) if (ch != '-' && TY[j].find(ch) != std::string::npos && TY[k].find(ch) != std::string::npos) return true; return false; };
    for (;;) {
        double el = std::chrono::duration<double>(std::chrono::steady_clock::now() - T0).count();
        if (el > limit) { printf("END cap: laws %ld split %ld rest %ld move %ld %.0fs\n", laws, cnt[1], cnt[2], cnt[3], el); return 0; }
        int i = rnd(ng), j = rnd(ng), k = rnd(ng), q = rnd(3) ? rnd(48) : ONS, v = rnd(2), p2 = rnd(2), p3 = rnd(2);
        if (common2(i, j, k) != (mode == 1)) continue;
        {
            Law L{&G[(size_t)i << 16], &G[(size_t)j << 16], v, p2, q, &G[(size_t)k << 16], p3}; laws++; bool told[4] = {false, false, false, false};
            for (int si : sep[q]) {
                int per = 0, dr[3] = {0, 0, 0}; int r = judge(starts[si], L, &per, dr); if (!r) continue; cnt[r]++;
                if (r >= 2 && !told[r] && (printed < 2000 || r == 3)) { told[r] = true; printed++; const C3& s = starts[si];
                    printf("HIT %s q %d g %d %d k %d p3 %d both %d part %d period %d drift %d %d %d start", r == 3 ? "moving" : "resting", q, i, j, k, L.part3, L.both, L.part, per, dr[0], dr[1], dr[2]);
                    for (int a = 0; a < 4; a++) printf(" %d,%d,%d,%d", s.x[a], s.y[a], s.z[a], s.c[a]); printf("\n"); fflush(stdout); }
            }
            if (laws % 20000 == 0) { fprintf(stderr, "laws %ld split %ld rest %ld move %ld t %.0f\n", laws, cnt[1], cnt[2], cnt[3], el); }
        }
    }
}
