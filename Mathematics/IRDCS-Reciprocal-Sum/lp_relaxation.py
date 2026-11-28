"""LP relaxation of the IRDCS reciprocal-sum problem (falsification test for lower bounds).

LP(n) = min sum_c y_c / m_c  over y >= 0 with  sum_{c contains x} y_c = 1 for every x in [1, n],
where c ranges over all classes {x in [1,n] : x = a mod m} with at least two elements.
Moduli may repeat and classes may be used fractionally, so LP(n) <= min H over IRDCS of [1, n].

Any weight-function proof of "H >= B" that does not use distinctness of the moduli (i.e. a w on
[0,1] with d * sum_j w(x + j d) <= 1 for every progression with >= 2 points, and integral B)
also proves LP(n) >= B for every n.  So a single n with LP(n) < B refutes such a proof.

  python lp_relaxation.py 45 60 100 200
"""
import sys

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix


def lp(n):
    rows, cols, cost = [], [], []
    j = 0
    for m in range(2, n):
        for a in range(1, m + 1):
            els = range(a, n + 1, m)
            if len(els) >= 2:
                rows.extend(x - 1 for x in els)
                cols.extend([j] * len(els))
                cost.append(1.0 / m)
                j += 1
    A = csr_matrix((np.ones(len(rows)), (rows, cols)), shape=(n, j))
    res = linprog(cost, A_eq=A, b_eq=np.ones(n), bounds=(0, None), method="highs")
    return res.fun, -res.eqlin.marginals if res.eqlin is not None else None


if __name__ == "__main__":
    for n in map(int, sys.argv[1:]):
        val, dual = lp(n)
        print(f"n={n} LP={val:.9f}", flush=True)
