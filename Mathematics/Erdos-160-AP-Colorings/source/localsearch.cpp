// Local search for admissible k-colourings of {1..n} (Erdős problem #160): every 4-term
// arithmetic progression must receive at least three distinct colours.
//
// Tabu search on the number of violated progressions.  For n = n0, n0+1, ... it extends the
// last colouring found by one element and repairs it.  Each colouring found is verified again
// from the definition and appended to the output file at once.  Failure to find a colouring
// proves nothing.
//
// Build: clang++ -O3 -march=native -std=c++17 -pthread localsearch.cpp -o localsearch
// Usage: ./localsearch k n0 n1 seconds_per_n threads out.txt [start colouring string for n0-1]

#include <atomic>
#include <chrono>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <mutex>
#include <random>
#include <string>
#include <thread>
#include <vector>

struct AP { int e[4]; };

static bool bad4(const int* c, const AP& p) {
    int a = c[p.e[0]], b = c[p.e[1]], x = c[p.e[2]], y = c[p.e[3]];
    int same = (a == b) + (a == x) + (a == y) + (b == x) + (b == y) + (x == y);
    return same >= 2;                       // fewer than three distinct colours
}

static std::vector<AP> make_aps(int n) {
    std::vector<AP> v;
    for (int d = 1; 3 * d < n; ++d)
        for (int a = 0; a + 3 * d < n; ++a) v.push_back({{a, a + d, a + 2 * d, a + 3 * d}});
    return v;
}

static bool verify(const std::vector<int>& c, int k) {
    int n = (int)c.size();
    for (int x : c) if (x < 0 || x >= k) return false;
    for (const AP& p : make_aps(n)) if (bad4(c.data(), p)) return false;
    return true;
}

static std::atomic<bool> done_{false};
static std::mutex mu_;
static std::vector<int> result_;

static void search(int n, int k, std::vector<int> c, unsigned seed, double seconds) {
    std::mt19937 rng(seed);
    std::vector<AP> aps = make_aps(n);
    int m = (int)aps.size();
    std::vector<std::vector<int>> inc(n);
    for (int i = 0; i < m; ++i) for (int j = 0; j < 4; ++j) inc[aps[i].e[j]].push_back(i);
    std::vector<char> viol(m);
    std::vector<int> vlist, pos(m, -1);
    auto setv = [&](int i, bool b) {
        if (b == (bool)viol[i]) return;
        viol[i] = b;
        if (b) { pos[i] = (int)vlist.size(); vlist.push_back(i); }
        else { int q = pos[i], last = vlist.back(); vlist[q] = last; pos[last] = q; vlist.pop_back(); pos[i] = -1; }
    };
    for (int i = 0; i < m; ++i) setv(i, bad4(c.data(), aps[i]));
    std::vector<long long> tabu((size_t)n * k, 0);
    long long it = 0;
    auto t0 = std::chrono::steady_clock::now();
    int best = (int)vlist.size();
    long long lastimp = 0;
    while (!vlist.empty()) {
        if ((++it & 4095) == 0) {
            if (done_.load()) return;
            if (std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count() > seconds) return;
        }
        if (it - lastimp > 400000) {        // perturb
            for (int r = 0; r < n / 6; ++r) {
                int i = rng() % n, nc = rng() % k, old = c[i];
                c[i] = nc;
                for (int a : inc[i]) setv(a, bad4(c.data(), aps[a]));
                (void)old;
            }
            lastimp = it; best = (int)vlist.size();
            if (vlist.empty()) break;
        }
        const AP& p = aps[vlist[rng() % vlist.size()]];
        int bi = -1, bc = -1, bd = 1 << 30, ties = 0;
        for (int j = 0; j < 4; ++j) {
            int i = p.e[j], old = c[i];
            int cur = 0;
            for (int a : inc[i]) cur += viol[a];
            for (int nc = 0; nc < k; ++nc) {
                if (nc == old) continue;
                c[i] = nc;
                int nw = 0;
                for (int a : inc[i]) nw += bad4(c.data(), aps[a]);
                c[i] = old;
                int delta = nw - cur;
                bool istabu = tabu[(size_t)i * k + nc] > it;
                if (istabu && (int)vlist.size() + delta >= best) continue;
                if (delta < bd) { bd = delta; bi = i; bc = nc; ties = 1; }
                else if (delta == bd && (rng() % ++ties) == 0) { bi = i; bc = nc; }
            }
        }
        if (bi < 0) continue;
        int old = c[bi];
        c[bi] = bc;
        for (int a : inc[bi]) setv(a, bad4(c.data(), aps[a]));
        tabu[(size_t)bi * k + old] = it + 8 + rng() % 12;
        if ((int)vlist.size() < best) { best = (int)vlist.size(); lastimp = it; }
    }
    std::lock_guard<std::mutex> g(mu_);
    if (!done_.exchange(true)) result_ = c;
}

int main(int argc, char** argv) {
    if (argc < 7) { fprintf(stderr, "usage: k n0 n1 seconds threads out.txt [start]\n"); return 1; }
    int k = atoi(argv[1]), n0 = atoi(argv[2]), n1 = atoi(argv[3]);
    double secs = atof(argv[4]);
    int threads = atoi(argv[5]);
    const char* out = argv[6];
    std::vector<int> prev;
    if (argc > 7) for (const char* s = argv[7]; *s; ++s) prev.push_back(*s - '0');
    std::mt19937 rng(12345);
    for (int n = n0; n <= n1; ++n) {
        done_ = false; result_.clear();
        auto t0 = std::chrono::steady_clock::now();
        std::vector<std::thread> th;
        for (int t = 0; t < threads; ++t) {
            std::vector<int> c(n);
            for (int i = 0; i < n; ++i) c[i] = (t % 2 == 0 && i < (int)prev.size()) ? prev[i] : (int)(rng() % k);
            th.emplace_back(search, n, k, c, (unsigned)rng(), secs);
        }
        for (auto& x : th) x.join();
        double dt = std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();
        if (result_.empty() || !verify(result_, k)) {
            printf("n=%d: no colouring found in %.0fs (proves nothing)\n", n, dt); fflush(stdout);
            break;
        }
        std::string s; for (int x : result_) s += char('0' + x);
        FILE* f = fopen(out, "a"); fprintf(f, "%d %d %s\n", n, k, s.c_str()); fclose(f);
        printf("n=%d: found in %.1fs\n", n, dt); fflush(stdout);
        prev = result_;
    }
    return 0;
}
