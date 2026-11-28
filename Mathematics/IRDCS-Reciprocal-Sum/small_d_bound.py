"""Exact small-step bound for a piecewise linear weight (standard library only).

For w >= 0, continuous piecewise linear on [0,1] with nodes k/N, and w = 0 outside [0,1]:
    g(x,d) = d * sum_j w(x + j d)  <=  I + (d/2)(w_0 + w_N) + (d^2/8) K
for all x and d > 0, where I = integral of w and K = sum of positive slope changes of w on R
(including those at 0 and 1).  The bound increases with d, so its value at d = dmax covers
every d <= dmax.

  python3 small_d_bound.py weight-N240.txt 11/100
"""
import sys
from fractions import Fraction as F

tok = open(sys.argv[1]).read().split()
N = int(tok[0])
w = [F(t) for t in tok[1:]]
assert len(w) == N + 1 and min(w) >= 0
dmax = F(sys.argv[2])
I = (sum(w) - (w[0] + w[-1]) / 2) / N
slopes = [0] + [(w[k + 1] - w[k]) * N for k in range(N)] + [0]
K = sum(max(F(0), b - a) for a, b in zip(slopes, slopes[1:]))
bound = I + dmax / 2 * (w[0] + w[-1]) + dmax * dmax / 8 * K
print(f"N={N} I={I} ({float(I):.12f}) w0+wN={w[0] + w[-1]} K={K} ({float(K):.6f})")
print(f"bound at d={dmax}: {bound} = {float(bound):.9f}")
