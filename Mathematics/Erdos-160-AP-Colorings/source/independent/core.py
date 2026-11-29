# Independent verifier for Erdos #160 / A402186.  Written from scratch.
import itertools, sys, time
from pysat.solvers import Solver

def aps(n):
    return [(a, a+d, a+2*d, a+3*d) for d in range(1, n) for a in range(1, n-3*d+1)]

def check(col, n, k):
    """direct check: col dict 1..n -> colour; every 4-AP has >=3 distinct colours"""
    assert sorted(col) == list(range(1, n+1))
    assert len(set(col.values())) <= k
    for ap in aps(n):
        if len({col[i] for i in ap}) < 3:
            return False
    return True

def order(n):
    """middle-outward ordering of 1..n"""
    mid = (n+1)//2
    o = [mid]; lo, hi = mid-1, mid+1
    while len(o) < n:
        if hi <= n: o.append(hi); hi += 1
        if lo >= 1: o.append(lo); lo -= 1
    return o

def build(n, k, symbreak=True, eq=True):
    """clauses; x(i,c)= element i has colour c (c in 0..k-1)"""
    X = lambda i, c: (i-1)*k + c + 1
    nv = n*k
    cl = []
    for i in range(1, n+1):
        cl.append([X(i, c) for c in range(k)])
        for c in range(k):
            for c2 in range(c+1, k):
                cl.append([-X(i, c), -X(i, c2)])
    seen3 = set()
    for ap in aps(n):
        # >=3 colours  <=>  no two distinct pairs of the AP are both monochromatic
        for t in itertools.combinations(ap, 3):          # overlapping pairs -> mono triple
            if t in seen3: continue
            seen3.add(t)
            for c in range(k):
                cl.append([-X(t[0], c), -X(t[1], c), -X(t[2], c)])
        a, b, c_, d = ap
        for (p, q) in (((a, b), (c_, d)), ((a, c_), (b, d)), ((a, d), (b, c_))):  # 2+2 split
            for c1 in range(k):
                for c2 in range(k):
                    if c1 != c2:
                        cl.append([-X(p[0], c1), -X(p[1], c1), -X(q[0], c2), -X(q[1], c2)])
    if eq:
        # E(i,j) <-> i and j have the same colour, for pairs lying in a common 4-AP;
        # each 4-AP: at most one of its 6 pairs is monochromatic (redundant with the clauses above)
        E = {}
        for ap in aps(n):
            ps = list(itertools.combinations(ap, 2))
            for p in ps:
                if p not in E:
                    nv += 1; E[p] = nv
                    i, j = p
                    for c in range(k):
                        cl.append([-X(i, c), -X(j, c), E[p]])
                        cl.append([-E[p], -X(i, c), X(j, c)])
                        cl.append([-E[p], -X(j, c), X(i, c)])
            for p, q in itertools.combinations(ps, 2):
                cl.append([-E[p], -E[q]])
    o = order(n)
    if symbreak:
        # M(j,c): colour c used among o[0..j].  x(o[j],c) -> M(j-1,c-1) for c>=1
        M = {}
        for j in range(n):
            for c in range(k):
                nv += 1; M[j, c] = nv
        for j in range(n):
            for c in range(k):
                if j == 0:
                    cl.append([-M[0, c], X(o[0], c)])
                else:
                    cl.append([-M[j, c], M[j-1, c], X(o[j], c)])
            for c in range(1, k):
                if j == 0: cl.append([-X(o[0], c)])
                else: cl.append([-X(o[j], c), M[j-1, c-1]])
    return cl, X, o

def decode(model, n, k):
    s = set(l for l in model if l > 0)
    col = {}
    for i in range(1, n+1):
        cs = [c for c in range(k) if (i-1)*k + c + 1 in s]
        assert len(cs) == 1
        col[i] = cs[0]
    return col

def solve(n, k, solver='cadical153', symbreak=True, eq=True):
    cl, X, o = build(n, k, symbreak, eq)
    with Solver(name=solver, bootstrap_with=cl) as s:
        r = s.solve()
        if r:
            col = decode(s.get_model(), n, k)
            assert check(col, n, k), "solver model failed direct check"
            return True, col
        return False, None

