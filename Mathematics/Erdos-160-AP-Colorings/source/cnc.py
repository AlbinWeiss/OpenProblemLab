"""Cube-and-conquer decision of k-colourability for Erdős problem #160 (OEIS A402186).

Question: can {1..n} be coloured with k colours so that every 4-term arithmetic progression
receives at least three distinct colours?

Cubes: the colours of the central elements, in centre-out order, enumerated as restricted growth
strings (a new colour is always the smallest unused one; this removes the colour symmetry), and at
the first level only one of each mirror pair (the reflection i -> n+1-i is a symmetry).  Each cube
is given to a SAT solver with a conflict budget; a cube that runs out of budget is split by
assigning the next two elements.  Every finished cube is appended to a log file at once.

A SAT answer is checked directly on the colouring.  UNSAT for n needs every cube refuted.

  python cnc.py n k [depth=8] [budget=200000] [procs=10] [logfile]
"""
import sys
import time
from itertools import combinations
from multiprocessing import Pool

from pysat.solvers import Solver

SOLVER = "glucose4"


def aps(n):
    return [(a, a + d, a + 2 * d, a + 3 * d) for d in range(1, n) for a in range(1, n - 3 * d + 1)]


def order(n):
    """Elements sorted by distance from the centre; mirror partners adjacent."""
    c2 = n + 1                                    # twice the centre
    return sorted(range(1, n + 1), key=lambda i: (abs(2 * i - c2), i))


def base_clauses(n, k):
    v = lambda i, c: (i - 1) * k + c + 1
    top = n * k
    cls = []
    for i in range(1, n + 1):
        cls.append([v(i, c) for c in range(k)])
        for c1, c2 in combinations(range(k), 2):
            cls.append([-v(i, c1), -v(i, c2)])
    eq = {}
    for ap in aps(n):
        prs = []
        for p, q in combinations(ap, 2):
            if (p, q) not in eq:
                top += 1
                eq[(p, q)] = top
                for c in range(k):
                    cls.append([-v(p, c), -v(q, c), top])
            prs.append(eq[(p, q)])
        for x, y in combinations(prs, 2):
            cls.append([-x, -y])
    return cls


def ok_partial(n, col):
    """col: dict element -> colour.  Reject if some 4-AP is already violated."""
    for ap in APS:
        cs = [col[i] for i in ap if i in col]
        if len(cs) >= 3 and len(cs) - len(set(cs)) >= 2:
            return False
    return True


def check_full(n, col):
    for ap in aps(n):
        assert len({col[i] for i in ap}) >= 3, ap


def rgs(seq):
    m, out = {}, []
    for c in seq:
        out.append(m.setdefault(c, len(m)))
    return tuple(out)


def extend(n, k, cube, ORD, upto):
    """All restricted-growth extensions of cube (tuple of colours along ORD) to length upto."""
    out = [tuple(cube)]
    for pos in range(len(cube), upto):
        nxt = []
        for cu in out:
            used = max(cu) + 1 if cu else 0
            for c in range(min(used + 1, k)):
                cand = cu + (c,)
                if ok_partial(n, {ORD[j]: cand[j] for j in range(len(cand))}):
                    nxt.append(cand)
        out = nxt
    return out


def mirror_canonical(n, cube, ORD):
    col = {ORD[j]: cube[j] for j in range(len(cube))}
    if any((n + 1 - i) not in col for i in col):
        return True                               # window not symmetric: keep
    mir = rgs([col[n + 1 - ORD[j]] for j in range(len(cube))])
    return tuple(cube) <= mir


_S = None


def _init(n, k):
    global _S, _N, _K, APS
    _N, _K = n, k
    APS = aps(n)
    _S = Solver(name=SOLVER, bootstrap_with=base_clauses(n, k))


def _solve(task):
    cube, budget = task
    ORD = order(_N)
    v = lambda i, c: (i - 1) * _K + c + 1
    assum = [v(ORD[j], cube[j]) for j in range(len(cube))]
    used = max(cube) + 1
    # colours not used in the cube are interchangeable: forbid colour c for the next free
    # element unless c <= used (first new colour must be the smallest unused one)
    if len(cube) < _N:
        for c in range(used + 1, _K):
            assum.append(-v(ORD[len(cube)], c))
    t = time.time()
    _S.conf_budget(budget)
    r = _S.solve_limited(assumptions=assum)
    col = None
    if r:
        m = set(x for x in _S.get_model() if 0 < x <= _N * _K)
        col = [next(c for c in range(_K) if v(i, c) in m) for i in range(1, _N + 1)]
    return cube, r, col, time.time() - t


def run(n, k, depth=8, budget=200000, procs=10, logfile=None):
    global APS
    APS = aps(n)
    ORD = order(n)
    cubes = [c for c in extend(n, k, (), ORD, depth) if mirror_canonical(n, c, ORD)]
    log = open(logfile, "a") if logfile else None
    t0 = time.time()
    refuted = split = 0
    print(f"n={n} k={k} depth={depth} budget={budget} initial cubes={len(cubes)}", flush=True)
    with Pool(procs, initializer=_init, initargs=(n, k)) as pool:
        level = 0
        while cubes:
            nxt = []
            for cube, r, col, dt in pool.imap_unordered(_solve, [(c, budget) for c in cubes], chunksize=1):
                if r is True:
                    check_full(n, dict(zip(range(1, n + 1), col)))
                    print(f"SAT n={n} k={k} after {time.time() - t0:.0f}s: " + " ".join(map(str, col)), flush=True)
                    if log:
                        log.write(f"SAT {' '.join(map(str, col))}\n"); log.flush()
                    pool.terminate()
                    return col
                if r is False:
                    refuted += 1
                    if log:
                        log.write(f"UNSAT {''.join(map(str, cube))} {dt:.1f}\n"); log.flush()
                else:
                    split += 1
                    nxt.extend(extend(n, k, cube, ORD, min(len(cube) + 2, n)))
            level += 1
            print(f"  level {level}: refuted={refuted} split={split} next={len(nxt)} "
                  f"elapsed={time.time() - t0:.0f}s", flush=True)
            cubes = nxt
    print(f"UNSAT n={n} k={k}: all cubes refuted ({refuted} leaves, {split} splits) "
          f"in {time.time() - t0:.0f}s", flush=True)
    return None


if __name__ == "__main__":
    a = sys.argv[1:]
    n, k = int(a[0]), int(a[1])
    depth = int(a[2]) if len(a) > 2 else 8
    budget = int(a[3]) if len(a) > 3 else 200000
    procs = int(a[4]) if len(a) > 4 else 10
    run(n, k, depth, budget, procs, a[5] if len(a) > 5 else None)
