"""h(n) of Erdős problem #160 (OEIS A402186) by SAT.

h(n) = least k such that {1..n} has a k-colouring in which every 4-term arithmetic progression
receives at least three distinct colours.  Equivalently: in every 4-AP at most one of its six
pairs is monochromatic (two monochromatic pairs, sharing an element or not, leave <= 2 colours).

  python hsat.py colourable n k [solver]   # SAT/UNSAT; prints a colouring if SAT
  python hsat.py check n c1 c2 ... cn      # verify a colouring directly
  python hsat.py sweep n1 n2 k             # decide k-colourability for n = n1..n2
"""
import sys
import time
from itertools import combinations

from pysat.solvers import Solver


def aps(n):
    return [(a, a + d, a + 2 * d, a + 3 * d) for d in range(1, n) for a in range(1, n - 3 * d + 1)]


def encode(n, k):
    v = lambda i, c: (i - 1) * k + c + 1                      # i in 1..n, c in 0..k-1
    top = n * k
    cls = []
    for i in range(1, n + 1):
        cls.append([v(i, c) for c in range(min(k, i))])       # colour of i <= i-1 (symmetry)
        for c1, c2 in combinations(range(k), 2):
            cls.append([-v(i, c1), -v(i, c2)])
        for c in range(min(k, i), k):
            cls.append([-v(i, c)])
    eq = {}
    def e(p, q):
        nonlocal top
        if (p, q) not in eq:
            top += 1
            eq[(p, q)] = top
            for c in range(k):
                cls.append([-v(p, c), -v(q, c), top])
        return eq[(p, q)]
    for ap in aps(n):
        prs = [e(p, q) for p, q in combinations(ap, 2)]
        for x, y in combinations(prs, 2):
            cls.append([-x, -y])
    return cls, v


def check(n, col):
    assert len(col) == n
    for ap in aps(n):
        assert len({col[i - 1] for i in ap}) >= 3, ap
    return len(set(col))


def colourable(n, k, solver="cadical195"):
    cls, v = encode(n, k)
    t = time.time()
    with Solver(name=solver, bootstrap_with=cls) as s:
        ok = s.solve()
        col = None
        if ok:
            m = set(x for x in s.get_model() if x > 0)
            col = [next(c for c in range(k) if v(i, c) in m) for i in range(1, n + 1)]
            check(n, col)
    return ok, col, time.time() - t


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "check":
        n = int(sys.argv[2]); col = [int(x) for x in sys.argv[3:]]
        print(f"n={n} valid, colours used={check(n, col)}")
    elif cmd == "colourable":
        n, k = int(sys.argv[2]), int(sys.argv[3])
        ok, col, dt = colourable(n, k, *(sys.argv[4:5]))
        print(f"n={n} k={k} {'SAT' if ok else 'UNSAT'} {dt:.1f}s" + (" " + " ".join(map(str, col)) if ok else ""), flush=True)
    elif cmd == "sweep":
        n1, n2, k = map(int, sys.argv[2:5])
        for n in range(n1, n2 + 1):
            ok, col, dt = colourable(n, k)
            print(f"n={n} k={k} {'SAT' if ok else 'UNSAT'} {dt:.1f}s" + (" " + " ".join(map(str, col)) if ok else ""), flush=True)
            if not ok:
                break
