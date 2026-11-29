// Heuristic (NOT exhaustive) search for upper bounds on g_3(n), n <= 9.
//
// Looks for valid n-sets with max = N whose k-th largest element is at least
// N - cap[k].  A "no" from this program proves nothing; a set it prints is a
// certificate that can be checked independently (verify.py check ...).
//
// Build: clang++ -O3 -march=native -std=c++17 -pthread upper8.cpp -o build/upper8
// Usage: ./build/upper8 n Nlo Nhi threads cap2 cap3 ... capn

#include <atomic>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <mutex>
#include <thread>
#include <vector>

typedef uint64_t u64;
static const int NW = 1024;          // 65536 bits
static const int OFF = 32768;

struct BS { u64 w[NW]; };

static inline bool tst(const BS& b, int v) {
    int i = v + OFF;
    return (b.w[i >> 6] >> (i & 63)) & 1;
}

static int wlo_, whi_;               // word range that can ever be non-zero

static inline void or_shift(BS& dst, const BS& src, int s) {
    if (s >= 0) {
        int ws = s >> 6, bs = s & 63;
        if (bs == 0) {
            for (int i = whi_; i >= wlo_ + ws; --i) dst.w[i] |= src.w[i - ws];
        } else {
            for (int i = whi_; i > wlo_ + ws; --i)
                dst.w[i] |= (src.w[i - ws] << bs) | (src.w[i - ws - 1] >> (64 - bs));
            dst.w[wlo_ + ws] |= src.w[wlo_] << bs;
        }
    } else {
        s = -s;
        int ws = s >> 6, bs = s & 63;
        if (bs == 0) {
            for (int i = wlo_; i + ws <= whi_; ++i) dst.w[i] |= src.w[i + ws];
        } else {
            for (int i = wlo_; i + ws + 1 <= whi_; ++i)
                dst.w[i] |= (src.w[i + ws] >> bs) | (src.w[i + ws + 1] << (64 - bs));
            dst.w[whi_ - ws] |= src.w[whi_] >> bs;
        }
    }
}

static inline void expand(BS& out, const BS& in, int x) {
    memcpy(&out.w[wlo_], &in.w[wlo_], (whi_ - wlo_ + 1) * sizeof(u64));
    or_shift(out, in, x);
    or_shift(out, in, -x);
    or_shift(out, in, 2 * x);
    or_shift(out, in, -2 * x);
}

static int n_, N_, cap_[16];
static std::atomic<bool> found_{false};
static std::mutex mu_;
static int best_[16];

static void rec(int* a, int k, const BS* D, int m, BS* stack) {
    if (found_.load(std::memory_order_relaxed)) return;
    int lo = N_ - cap_[k]; if (lo < n_ - k) lo = n_ - k;
    for (int x = m - 1; x >= lo; --x) {
        if (tst(*D, x) || tst(*D, 2 * x)) continue;
        a[k] = x;
        if (k == n_ - 1) {
            std::lock_guard<std::mutex> g(mu_);
            if (!found_.exchange(true)) memcpy(best_, a, sizeof(int) * n_);
            return;
        }
        expand(stack[k], *D, x);
        rec(a, k + 1, &stack[k], x, stack);
        if (found_.load(std::memory_order_relaxed)) return;
    }
}

int main(int argc, char** argv) {
    if (argc < 6) { fprintf(stderr, "usage: n Nlo Nhi threads cap2..capn\n"); return 1; }
    n_ = atoi(argv[1]);
    int lo = atoi(argv[2]), hi = atoi(argv[3]), threads = atoi(argv[4]);
    if (argc != 5 + n_ - 1 || n_ > 9 || 2LL * n_ * hi >= OFF - 64) { fprintf(stderr, "bad args\n"); return 1; }
    for (int k = 1; k < n_; ++k) cap_[k] = atoi(argv[4 + k]);
    for (N_ = lo; N_ <= hi; ++N_) {
        found_ = false;
        int R = 2 * n_ * N_ + 64;
        wlo_ = (OFF - R) >> 6; whi_ = (OFF + R) >> 6;
        BS* Z = new BS; memset(Z, 0, sizeof(BS)); Z->w[OFF >> 6] |= 1ULL << (OFF & 63);
        BS* D1 = new BS; memset(D1, 0, sizeof(BS)); expand(*D1, *Z, N_);
        std::atomic<int> next{N_ - 1};
        int lo2 = N_ - cap_[1];
        auto work = [&]() {
            BS* stack = new BS[n_ + 1];
            for (int i = 0; i <= n_; ++i) memset(&stack[i], 0, sizeof(BS));
            int a[16]; a[0] = N_;
            for (;;) {
                int x = next.fetch_sub(1);
                if (x < lo2 || x < n_ - 1 || found_.load()) break;
                if (tst(*D1, x) || tst(*D1, 2 * x)) continue;
                a[1] = x;
                expand(stack[1], *D1, x);
                rec(a, 2, &stack[1], x, stack);
            }
            delete[] stack;
        };
        std::vector<std::thread> th;
        for (int t = 0; t < threads; ++t) th.emplace_back(work);
        for (auto& t : th) t.join();
        delete Z; delete D1;
        printf("n=%d N=%d %s", n_, N_, found_ ? "FOUND" : "none-in-family");
        if (found_) { printf("  set:"); for (int i = n_ - 1; i >= 0; --i) printf(" %d", best_[i]); }
        printf("\n"); fflush(stdout);
        if (found_) break;
    }
    return 0;
}
