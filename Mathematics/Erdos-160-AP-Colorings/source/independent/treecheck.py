# Independent exhaustiveness check of a cnc.py log (does not import cnc.py).
# Verifies: starting at the empty node, every node is either
#   INVALID (re-verified here by direct 4-AP check on the assigned positions),
#   UNSAT   (trusted from the SAT solver), or
#   SPLIT   with every restricted-growth child c=0..min(k-1,max+1) itself recursively covered.
import sys, re
lines = open(sys.argv[1]).read().split('\n')
h = re.match(r'# n=(\d+) k=(\d+) .*order=\[(.*)\]', lines[0])
n, k = int(h.group(1)), int(h.group(2)); o = [int(x) for x in h.group(3).split(',')]
assert sorted(o) == list(range(1, n+1))
st = {}
for l in lines[1:]:
    if not l or l[0] == '#': continue
    f = l.split()
    nd = '' if f[0] == '-' else f[0]
    assert nd not in st or st[nd] == f[1], 'conflicting entries ' + nd
    st[nd] = f[1]
APS = [(a, a+d, a+2*d, a+3*d) for d in range(1, n) for a in range(1, n-3*d+1)]
def invalid(nd):
    col = {o[j]: nd[j] for j in range(len(nd))}
    return any(all(i in col for i in ap) and len({col[i] for i in ap}) < 3 for ap in APS)
def refl_smaller(nd):
    # independent re-implementation of the reflection rule
    L = len(nd); off = n % 2
    if L < 2 or (L - off) % 2 != 0: return False
    # colouring on positions: reflect, then re-read in the order o and relabel by first appearance
    col = {o[j]: nd[j] for j in range(L)}
    rc = {n + 1 - p: c for p, c in col.items()}
    assert set(rc) == set(col)
    m = {}; out = ''
    for j in range(L):
        c = rc[o[j]]
        if c not in m: m[c] = str(len(m))
        out += m[c]
    return out < nd
cnt = dict(UNSAT=0, INVALID=0, SPLIT=0, SYMPRUNED=0); missing = []; maxd = 0
stack = ['']
while stack:
    nd = stack.pop(); maxd = max(maxd, len(nd))
    s = st.get(nd)
    if s is None: missing.append(nd); continue
    if s == 'SAT': print('SAT node present', nd); sys.exit(1)
    cnt[s] += 1
    if s == 'INVALID': assert invalid(nd), 'bogus INVALID ' + nd
    elif s == 'SYMPRUNED': assert refl_smaller(nd), 'bogus SYMPRUNED ' + nd
    elif s == 'SPLIT':
        assert len(nd) < n
        mx = max(map(int, nd)) if nd else -1
        for c in range(min(k-1, mx+1) + 1): stack.append(nd + str(c))
print('n=%d k=%d reachable nodes: %s  max depth %d  log entries %d' % (n, k, cnt, maxd, len(st)))
if missing: print('NOT EXHAUSTIVE: %d uncovered nodes, e.g. %s' % (len(missing), missing[:5]))
else: print('EXHAUSTIVE: every leaf of the case tree is UNSAT, INVALID or SYMPRUNED')
