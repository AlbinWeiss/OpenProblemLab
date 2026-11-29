// Exhaustive search for g_3(n) (OEIS A399720, Erdos problem #817).
//
// A set A = {a_1..a_n} of positive integers is "3-dissociated" if the 3^n sums
// sum c_i a_i, c_i in {0,1,2}, are pairwise distinct; equivalently no non-zero
// e in {-2..2}^n has sum e_i a_i = 0.  g_3(n) = least possible max(A).
//
// exists(n, N): is there such a set with max(A) = N exactly?  Elements are
// chosen in decreasing order.  D = set of all values sum e_i a_i over chosen
// elements (symmetric, contains 0).  A new x is admissible iff x, 2x not in D.
//
// Pruning (rigorous): 3^n distinct integers have variance >= (9^n - 1)/12 and
// the sum with independent uniform c_i has variance (2/3) sum a_i^2, hence
// sum a_i^2 >= (9^n - 1)/8.
//
// Build: clang++ -O3 -march=native -std=c++17 -pthread search.cpp -o search
// Usage: ./search n Nlo Nhi [threads] [all]
//   "all" = do not stop at the first solution for a given N; count all sets.

#include <atomic>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <mutex>
#include <thread>
#include <vector>

typedef uint64_t u64;
static const int NW = 256;           // 16384 bits
static const int OFF = 8192;         // bit index of value 0

struct BS { u64 w[NW]; };

static inline bool tst(const BS& b, int v) {
    int i = v + OFF;
    return (b.w[i >> 6] >> (i & 63)) & 1;
}

// dst |= src shifted by s (value v -> v + s)
static inline void or_shift(BS& dst, const BS& src, int s) {
    if (s >= 0) {
        int ws = s >> 6, bs = s & 63;
        if (bs == 0) {
            for (int i = NW - 1; i >= ws; --i) dst.w[i] |= src.w[i - ws];
        } else {
            for (int i = NW - 1; i > ws; --i)
                dst.w[i] |= (src.w[i - ws] << bs) | (src.w[i - ws - 1] >> (64 - bs));
            dst.w[ws] |= src.w[0] << bs;
        }
    } else {
        s = -s;
        int ws = s >> 6, bs = s & 63;
        if (bs == 0) {
            for (int i = 0; i + ws < NW; ++i) dst.w[i] |= src.w[i + ws];
        } else {
            for (int i = 0; i + ws + 1 < NW; ++i)
                dst.w[i] |= (src.w[i + ws] >> bs) | (src.w[i + ws + 1] << (64 - bs));
            dst.w[NW - 1 - ws] |= src.w[NW - 1] >> bs;
        }
    }
}

static inline void expand(BS& out, const BS& in, int x) {
    out = in;
    or_shift(out, in, x);
    or_shift(out, in, -x);
    or_shift(out, in, 2 * x);
    or_shift(out, in, -2 * x);
}

// 64 bits of b starting at bit position p
static inline u64 get64(const BS& b, int p) {
    int wi = p >> 6, bi = p & 63;
    return bi ? (b.w[wi] >> bi) | (b.w[wi + 1] << (64 - bi)) : b.w[wi];
}

static int n_;
static long long need_;
static bool all_;
static std::atomic<bool> found_{false};
static std::atomic<long long> count_{0}, nodes_{0};
static std::mutex mu_;
static int best_[16];

struct Ctx { int a[16]; long long nodes = 0, cnt = 0; };

static void report(Ctx& c, int x, int y) {
    c.cnt++;
    std::lock_guard<std::mutex> g(mu_);
    if (!found_.exchange(true)) {
        for (int i = 0; i < n_ - 2; ++i) best_[i] = c.a[i];
        best_[n_ - 2] = y; best_[n_ - 1] = x;
    }
}

// k = n-2 elements chosen; find y > x, both < m.
static void pairs(Ctx& c, const BS& D, int m, long long sq) {
    c.nodes++;
    const int CW = 9;                 // candidates below 576
    u64 C[CW] = {0};
    for (int y = 1; y < m; ++y)
        if (!tst(D, y) && !tst(D, 2 * y)) C[y >> 6] |= 1ULL << (y & 63);
    for (int y = m - 1; y >= 2; --y) {
        if (!((C[y >> 6] >> (y & 63)) & 1)) continue;
        if (sq + (long long)y * y + (long long)(y - 1) * (y - 1) < need_) break;
        // W = D6 restricted to [0, 2y)
        int len = 2 * y, nw = (len + 63) >> 6;
        u64 W[20];
        for (int i = 0; i < nw; ++i) {
            u64 v = 0;
            for (int e = -2; e <= 2; ++e) v |= get64(D, OFF - e * y + 64 * i);
            W[i] = v;
        }
        int yw = y >> 6;
        for (int i = 0; i <= yw; ++i) {
            u64 cand = C[i] & ~W[i];
            if (i == yw) cand &= (1ULL << (y & 63)) - 1;
            while (cand) {
                int x = (i << 6) + __builtin_ctzll(cand);
                cand &= cand - 1;
                int t = 2 * x;
                if (!((W[t >> 6] >> (t & 63)) & 1)) {
                    report(c, x, y);
                    if (!all_) return;
                }
            }
        }
    }
}

static void rec(Ctx& c, int k, const BS& D, int m, long long sq) {
    if (!all_ && found_.load(std::memory_order_relaxed)) return;
    int rem = n_ - k;
    if (rem == 2) { pairs(c, D, m, sq); return; }
    c.nodes++;
    BS E;
    for (int x = m - 1; x >= rem; --x) {
        if (sq + (long long)x * x + (long long)(rem - 1) * (x - 1) * (x - 1) < need_) break;
        if (tst(D, x) || tst(D, 2 * x)) continue;
        c.a[k] = x;
        expand(E, D, x);
        rec(c, k + 1, E, x, sq + (long long)x * x);
        if (!all_ && found_.load(std::memory_order_relaxed)) return;
    }
}

static bool exists(int N, int threads) {
    found_ = false; count_ = 0; nodes_ = 0;
    BS Z; memset(&Z, 0, sizeof Z); Z.w[OFF >> 6] |= 1ULL << (OFF & 63);
    BS D1; expand(D1, Z, N);
    long long sq1 = (long long)N * N;
    if (n_ == 1) { if (sq1 >= need_) { best_[0] = N; found_ = true; count_ = 1; } return found_; }
    if (n_ == 2) {
        Ctx c; c.a[0] = N;
        for (int x = N - 1; x >= 1; --x)
            if (!tst(D1, x) && !tst(D1, 2 * x)) {
                count_++;
                if (!found_.exchange(true)) { best_[0] = N; best_[1] = x; }
            }
        return found_;
    }
    std::atomic<int> next{N - 1};
    auto work = [&]() {
        Ctx c; c.a[0] = N;
        BS E;
        for (;;) {
            int x = next.fetch_sub(1);
            if (x < n_ - 1) break;
            if (!all_ && found_.load()) break;
            if (tst(D1, x) || tst(D1, 2 * x)) continue;
            c.a[1] = x;
            if (n_ == 3) {
                // one element left
                BS F; expand(F, D1, x);
                for (int z = x - 1; z >= 1; --z)
                    if (!tst(F, z) && !tst(F, 2 * z)) {
                        c.cnt++;
                        std::lock_guard<std::mutex> g(mu_);
                        if (!found_.exchange(true)) { best_[0] = N; best_[1] = x; best_[2] = z; }
                    }
                continue;
            }
            expand(E, D1, x);
            rec(c, 2, E, x, sq1 + (long long)x * x);
        }
        count_ += c.cnt; nodes_ += c.nodes;
    };
    std::vector<std::thread> th;
    for (int t = 0; t < threads; ++t) th.emplace_back(work);
    for (auto& t : th) t.join();
    return found_;
}

int main(int argc, char** argv) {
    if (argc < 4) { fprintf(stderr, "usage: %s n Nlo Nhi [threads] [all]\n", argv[0]); return 1; }
    n_ = atoi(argv[1]);
    int lo = atoi(argv[2]), hi = atoi(argv[3]);
    int threads = argc > 4 ? atoi(argv[4]) : 10;
    all_ = argc > 5 && !strcmp(argv[5], "all");
    if (hi > 560 || n_ > 7) { fprintf(stderr, "out of supported range\n"); return 1; }
    long long p = 1; for (int i = 0; i < n_; ++i) p *= 9;
    need_ = (p - 1) / 8;
    for (int N = lo; N <= hi; ++N) {
        bool f = exists(N, threads);
        printf("n=%d N=%d %s", n_, N, f ? "YES" : "no");
        if (f) { printf("  set:"); for (int i = n_ - 1; i >= 0; --i) printf(" %d", best_[i]); }
        if (all_) printf("  count=%lld", (long long)count_);
        printf("  nodes=%lld\n", (long long)nodes_);
        fflush(stdout);
        if (f && !all_) break;
    }
    return 0;
}
