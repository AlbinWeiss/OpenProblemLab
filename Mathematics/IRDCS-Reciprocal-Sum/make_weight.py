"""Compute a candidate weight function w for the lower bound on the IRDCS reciprocal sum.

w is continuous and piecewise linear on [0,1] with nodes k/N, and 0 outside [0,1].  We maximise
the integral of w subject to sampled constraints  d * sum_j w(x + j d) <= 1  for progressions
with at least two points in [0,1], on the grid x = i/G, d = s/G with G = 2N.

The output is only a CANDIDATE: constraints are sampled.  certify.cpp bounds the true supremum
of d * sum_j w(x + j d) rigorously; dividing w by that bound gives a valid weight function.

  python make_weight.py N out.txt      # writes N+1 node values, rounded DOWN to 1e-7
"""
import sys

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix

N = int(sys.argv[1])
G = 2 * N
rows, cols, vals = [], [], []
r = 0
for s in range(2, G):
    for i in range(0, min(s, G - s + 1)):
        if i + s > G:
            break
        p = i
        while p <= G:
            k, odd = divmod(p, 2)
            if odd:
                rows += [r, r]; cols += [k, k + 1]; vals += [0.5 * s / G, 0.5 * s / G]
            else:
                rows.append(r); cols.append(k); vals.append(s / G)
            p += s
        r += 1
A = csr_matrix((vals, (rows, cols)), shape=(r, N + 1))
c = -np.ones(N + 1) / N
c[0] = c[-1] = -0.5 / N
res = linprog(c, A_ub=A, b_ub=np.ones(r), bounds=(0, None), method="highs")
w = np.floor(res.x * 1e7) / 1e7
integral = (w.sum() - 0.5 * (w[0] + w[-1])) / N
print(f"N={N} rows={r} LP value={-res.fun:.9f} integral after rounding={integral:.9f} "
      f"max w={w.max():.4f} TV={abs(np.diff(w)).sum() + w[0] + w[-1]:.4f}")
with open(sys.argv[2], "w") as f:
    f.write(f"{N}\n" + "\n".join(f"{v:.7f}" for v in w) + "\n")
