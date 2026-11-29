"""Independent checks for g_3(n) (OEIS A399720), written separately from search.cpp.

  python verify.py check 107 145 159 162 164 168   # certificate check by full enumeration
  python verify.py small 5                         # naive recomputation of g_3(1..5)

The naive search uses a different formulation (explicit sets of ternary sums, increasing
element order, no variance pruning) so that it shares no logic with the C++ program.
"""
import sys
from itertools import product


def is_valid(a):
    """All 3^n sums sum c_i a_i, c_i in {0,1,2}, pairwise distinct (direct enumeration)."""
    seen = set()
    for c in product(range(3), repeat=len(a)):
        s = sum(ci * ai for ci, ai in zip(c, a))
        if s in seen:
            return False
        seen.add(s)
    return len(seen) == 3 ** len(a)


def exists_with_max(n, N):
    """Is there a valid n-set inside {1..N} containing N?  Plain DFS on sum sets."""
    def dfs(k, lo, sums):
        if k == n - 1:
            new = sums | {s + N for s in sums} | {s + 2 * N for s in sums}
            return len(new) == 3 * len(sums)
        for x in range(lo, N - (n - 2 - k)):
            new = sums | {s + x for s in sums} | {s + 2 * x for s in sums}
            if len(new) == 3 * len(sums) and dfs(k + 1, x + 1, new):
                return True
        return False
    return dfs(0, 1, {0})


def g3(n):
    N = n
    while not exists_with_max(n, N):
        N += 1
    return N


if __name__ == "__main__":
    if sys.argv[1] == "check":
        a = [int(x) for x in sys.argv[2:]]
        ok = len(set(a)) == len(a) and min(a) > 0 and is_valid(a)
        print(f"n={len(a)} max={max(a)} sum_sq={sum(x * x for x in a)} "
              f"bound={(9 ** len(a) - 1) // 8} valid={ok}")
        sys.exit(0 if ok else 1)
    if sys.argv[1] == "small":
        print([g3(n) for n in range(1, int(sys.argv[2]) + 1)])
