"""Exact certificate for H >= 0.9812385 for finite interval partitions
into congruence classes, each having at least two elements.

Run with Python 3; only standard library; no floating point in verification.
The accompanying proof reduces the claim to d*sum_j w(x+j*d) <= 1
for lattices with >=2 points in [0,1]. w is linear between the knots below
and zero outside [0,1]. Symmetry reduces the knot phases to 0,...,1/2.
"""
from fractions import Fraction as F
from bisect import bisect_right

N = 20
heights = [0,15980,31515,49364,72023,98135,123970,149806,
           165786,181767,185785]
heights += heights[-2::-1]
b = [F(i,N) for i in range(N+1)]
y = [F(a,100000) for a in heights]
assert y[0] == y[-1] == 0 and min(y) >= 0 and y == y[::-1]
I = sum(y)/N
assert I == F(1962477,2000000) > F(98,100)
slopes = [(y[i+1]-y[i])*N for i in range(N)]
intercepts = [y[i]-slopes[i]*b[i] for i in range(N)]
d0 = F(1,40)

# For small d, the trapezoidal-rule overestimate on a grid cell is
# at most d^2/8 times the sum of positive slope jumps in that cell.
extended = [F(0)] + slopes + [F(0)]
P = sum(max(F(0),r-l) for l,r in zip(extended,extended[1:]))
small_bound = I + d0*d0*P/8
assert small_bound <= 1

# For d >= d0, maximize over phase. At fixed d, the lattice sum is
# piecewise linear in phase, so a maximum is at a knot phase, including
# the boundaries where the lattice first has two points (knots 0 or 1).
# At each knot phase bi, there are >=2 points iff d <= max(bi,1-bi).
# Between successive cut points, every lattice point stays in the same
# linear piece of w, so d*sum w = A*d+B*d^2. Check its exact maximum.
maximum = F(0)
count = 0
for bi in b[:N//2+1]:
    end = max(bi,1-bi)
    cuts = {d0,end}
    for c in b:
        delta = abs(c-bi)
        if delta:
            for j in range(1,int(delta/d0)+1):
                q = delta/j
                if d0 < q < end:
                    cuts.add(q)
    cuts = sorted(cuts)
    for lo,hi in zip(cuts,cuts[1:]):
        mid = (lo+hi)/2
        A = B = F(0)
        for j in range(-int(bi/mid),int((1-bi)/mid)+1):
            x = bi+j*mid
            k = min(bisect_right(b,x)-1,N-1)
            A += slopes[k]*bi+intercepts[k]
            B += slopes[k]*j
        candidates = [lo,hi]
        if B < 0 and lo < -A/(2*B) < hi:
            candidates.append(-A/(2*B))
        value = max(q*(A+B*q) for q in candidates)
        assert value <= 1, (bi,lo,hi,value)
        maximum = max(maximum,value)
        count += 1
assert count == 1669
assert maximum == F(10653976947,10654000000)
print('Verified intervals:',count)
print('Small-step upper bound:',small_bound)
print('Large-step maximum:',maximum)
print('Universal lower bound for H:',I)
print('All exact checks passed.')
