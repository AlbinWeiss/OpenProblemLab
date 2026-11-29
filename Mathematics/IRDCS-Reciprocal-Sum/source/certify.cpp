// Rigorous upper bound for  g(x,d) = d * sum_{j in Z} w(x + j d)  over all progressions with at
// least two points in [0,1], for a continuous piecewise linear w on [0,1] (nodes k/N, values read
// from a file), w = 0 outside [0,1].
//
// Claim checked:  g(x,d) <= T  for all 0 < d <= 1, 0 <= x <= d with x + d <= 1.
// (Every progression meeting [0,1] in >= 2 points has a first point x in [0,d) and x + d <= 1.)
//
//  * d <= d0 := (T - I) / V :  |d * sum_j w(x+jd) - I| <= d * V, where I = integral of w and
//    V = total variation of w on R (including the jumps w(0), w(1) at the ends).
//    [For each j, |d w(x_j) - int_{x_j}^{x_j+d} w| <= d * Var(w; [x_j, x_j+d]); sum over j.]
//  * d >= d0 : branch and bound on boxes [x1,x2] x [d1,d2].  For every (x,d) in the box, the
//    j-th point lies in [x1 + j d1, x2 + j d2]; w there is at most the exact maximum of w on that
//    interval clipped to [0,1].  So g <= d2 * sum_j max.  Boxes failing the test are split.
//
// Floating point: IEEE doubles; the test uses T - 1e-9 so that rounding (errors ~1e-13) cannot
// turn a failing box into a passing one.
//
// Build: clang++ -O3 -march=native -std=c++17 -pthread certify.cpp -o certify
// Usage: ./certify w.txt T [threads]

#include <algorithm>
#include <atomic>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <thread>
#include <vector>

static int N;
static std::vector<double> W;
static double T, Tsafe;
static std::atomic<long long> boxes{0};
static std::atomic<bool> failed{false};
static std::atomic<int> nextStrip{0};
static double worst = 0;
static double worstx = 0, worstd = 0;
static std::atomic_flag lock = ATOMIC_FLAG_INIT;

static inline double weval(double y) {           // y in [0,1]
    double t = y * N;
    int k = (int)t;
    if (k >= N) return W[N];
    return W[k] + (W[k + 1] - W[k]) * (t - k);
}

// exact maximum of w on [lo,hi] intersected with [0,1]; 0 if empty
static inline double wmax(double lo, double hi) {
    if (hi < 0 || lo > 1) return 0;
    if (lo < 0) lo = 0;
    if (hi > 1) hi = 1;
    double m = std::max(weval(lo), weval(hi));
    int k1 = (int)std::floor(lo * N) + 1, k2 = (int)std::ceil(hi * N) - 1;
    for (int k = k1; k <= k2; ++k) m = std::max(m, W[k]);
    // guard against rounding in the node index computation
    int a = std::max(0, (int)std::floor(lo * N)), b = std::min(N, (int)std::ceil(hi * N));
    if (b - a <= 2) for (int k = a; k <= b; ++k)
        if (k / (double)N >= lo - 1e-15 && k / (double)N <= hi + 1e-15) m = std::max(m, W[k]);
    return m;
}

static double gval(double x, double d) {
    double s = 0;
    for (double y = x; y <= 1; y += d) s += weval(y);
    return d * s;
}

static void rec(double x1, double x2, double d1, double d2, int depth) {
    if (failed.load(std::memory_order_relaxed)) return;
    if (x1 > d2 || x1 + d1 > 1) return;          // no admissible (x,d) in the box
    boxes.fetch_add(1, std::memory_order_relaxed);
    double s = 0;
    int j = 0;
    for (;; ++j) {
        double lo = x1 + j * d1;
        if (lo > 1) break;
        s += wmax(lo, x2 + j * d2);
    }
    if (d2 * s <= Tsafe) return;
    if (depth > 60 || (x2 - x1 < 1e-9 && d2 - d1 < 1e-11)) {
        double xc = 0.5 * (x1 + x2), dc = 0.5 * (d1 + d2), g = gval(xc, dc);
        while (lock.test_and_set()) {}
        if (g > worst) { worst = g; worstx = xc; worstd = dc; }
        lock.clear();
        failed = true;
        return;
    }
    // split the direction that moves the points most
    if ((d2 - d1) * (j - 1) > (x2 - x1)) {
        double dm = 0.5 * (d1 + d2);
        rec(x1, x2, d1, dm, depth + 1); rec(x1, x2, dm, d2, depth + 1);
    } else {
        double xm = 0.5 * (x1 + x2);
        rec(x1, xm, d1, d2, depth + 1); rec(xm, x2, d1, d2, depth + 1);
    }
}

int main(int argc, char** argv) {
    if (argc < 3) { fprintf(stderr, "usage: certify w.txt T [threads]\n"); return 1; }
    FILE* f = fopen(argv[1], "r");
    if (!f || fscanf(f, "%d", &N) != 1) return 1;
    W.resize(N + 1);
    for (int i = 0; i <= N; ++i) if (fscanf(f, "%lf", &W[i]) != 1) return 1;
    for (int i = 0; i <= N; ++i) if (!(W[i] >= 0)) { fprintf(stderr, "w must be non-negative\n"); return 1; }
    fclose(f);
    T = atof(argv[2]); Tsafe = T - 1e-9;
    int threads = argc > 3 ? atoi(argv[3]) : 10;
    double I = 0, V = W[0] + W[N];
    for (int i = 0; i < N; ++i) { I += 0.5 * (W[i] + W[i + 1]) / N; V += std::fabs(W[i + 1] - W[i]); }
    double d0 = (T - I) / V * (1 - 1e-9);
    // sampled lower estimate of sup g (not part of the proof; shows how tight T is)
    double gs = 0;
    for (int s = 1; s <= 4000; ++s) { double d = s / 4000.0;
        for (int i = 0; i < 400; ++i) { double x = d * i / 400.0; if (x + d <= 1) gs = std::max(gs, gval(x, d)); } }
    printf("N=%d integral I=%.10f variation V=%.6f T=%.8f d0=%.8f sampled sup g>=%.8f\n", N, I, V, T, d0, gs);
    if (d0 <= 0) { printf("T too small\n"); return 1; }
    // strips in d, geometric
    std::vector<double> edges;
    for (double d = d0; d < 1; d *= 1.002) edges.push_back(d);
    edges.push_back(1.0);
    int S = (int)edges.size() - 1;
    auto work = [&]() {
        for (;;) {
            int i = nextStrip.fetch_add(1);
            if (i >= S || failed.load()) break;
            rec(0.0, edges[i + 1], edges[i], edges[i + 1], 0);
        }
    };
    std::vector<std::thread> th;
    for (int t = 0; t < threads; ++t) th.emplace_back(work);
    for (auto& t : th) t.join();
    if (failed) {
        printf("NOT CERTIFIED: g=%.9f at x=%.9f d=%.9f (boxes so far %lld)\n", worst, worstx, worstd, (long long)boxes);
        return 2;
    }
    printf("CERTIFIED: g(x,d) <= %.8f for all admissible (x,d).  boxes=%lld\n", T, (long long)boxes);
    printf("=> w/T is a valid weight function; lower bound H >= I/T = %.9f\n", I / T);
    return 0;
}
