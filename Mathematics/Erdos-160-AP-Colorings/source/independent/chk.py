# standalone checker: chk.py <colour string>, element i has colour s[i-1]
import sys
s = sys.argv[1]; n = len(s); bad = 0; cnt = 0
for a in range(n):
    d = 1
    while a + 3*d < n:
        cnt += 1
        if len(set(s[a::d][:4])) < 3: bad += 1; print('violation', a+1, d)
        d += 1
print('n=%d colours=%d 4-APs checked=%d violations=%d -> %s' % (n, len(set(s)), cnt, bad, 'VALID' if not bad else 'INVALID'))
