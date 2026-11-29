"""Incongruent restricted disjoint covering systems (IRDCS) of [1, n] with small reciprocal sum.

An IRDCS of [1, n] is a partition of {1..n} into sets C(m, a) = {x in [1, n] : x = a mod m},
each with at least two elements, with pairwise distinct moduli m.  H = sum of 1/m.

  python irdcs.py solve N [timelimit]     # exact minimisation of H for one n (MILP, HiGHS)
  python irdcs.py check N m1:a1 m2:a2 ... # verify a system with exact rational arithmetic
"""
import sys
from fractions import Fraction

import numpy as np


def classes(n):
    out = []
    for m in range(2, n):
        for a in range(1, m + 1):
            els = list(range(a, n + 1, m))
            if len(els) >= 2:
                out.append((m, a, els))
    return out


def check(n, system):
    """system: list of (m, a).  Returns exact H, raising on any violation."""
    seen = {}
    mods = set()
    for m, a in system:
        assert m not in mods, f"modulus {m} repeated"
        mods.add(m)
        els = [x for x in range(1, n + 1) if (x - a) % m == 0]
        assert len(els) >= 2, f"class {a} mod {m} has {len(els)} element(s)"
        for x in els:
            assert x not in seen, f"{x} covered by {seen[x]} and {(m, a)}"
            seen[x] = (m, a)
    missing = [x for x in range(1, n + 1) if x not in seen]
    assert not missing, f"uncovered: {missing}"
    return sum(Fraction(1, m) for m, _ in system)


def solve(n, timelimit=600.0, upper=None):
    from scipy.optimize import Bounds, LinearConstraint, milp
    from scipy.sparse import lil_matrix

    cl = classes(n)
    nv = len(cl)
    A = lil_matrix((n + (n - 2), nv))
    for j, (m, a, els) in enumerate(cl):
        for x in els:
            A[x - 1, j] = 1
        A[n + m - 2, j] = 1
    lo = np.concatenate([np.ones(n), np.zeros(n - 2)])
    hi = np.ones(n + n - 2)
    c = np.array([1.0 / m for m, _, _ in cl])
    cons = [LinearConstraint(A.tocsr(), lo, hi)]
    if upper is not None:
        cons.append(LinearConstraint(c.reshape(1, -1), -np.inf, upper))
    res = milp(c, constraints=cons, integrality=np.ones(nv), bounds=Bounds(0, 1),
               options={"time_limit": timelimit, "mip_rel_gap": 0.0})
    if res.x is None:
        return None, res.status, None
    sys_ = [(cl[j][0], cl[j][1]) for j in range(nv) if res.x[j] > 0.5]
    return sys_, res.status, getattr(res, "mip_dual_bound", None)


if __name__ == "__main__":
    if sys.argv[1] == "check":
        n = int(sys.argv[2])
        s = [tuple(int(t) for t in p.split(":")) for p in sys.argv[3:]]
        H = check(n, s)
        print(f"n={n} classes={len(s)} H={H} = {float(H):.9f}")
    else:
        n = int(sys.argv[2])
        tl = float(sys.argv[3]) if len(sys.argv) > 3 else 600.0
        s, status, bound = solve(n, tl)
        if s is None:
            print(f"n={n} status={status} no system (infeasible or timeout)")
        else:
            H = check(n, s)
            print(f"n={n} status={status} H={H} = {float(H):.9f} bound={bound} "
                  + " ".join(f"{m}:{a}" for m, a in sorted(s)))
