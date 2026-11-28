# Exact verification: sup over d in [dmin,1] of G_j(d) = d*sum_{i: j/N+i d in [0,1]} w(j/N+i d), for all grid points j.
import sys, time
from fractions import Fraction as F
from multiprocessing import Pool
fn=sys.argv[1]; IMAX=int(sys.argv[2])   # dmin = 1/IMAX
L=open(fn).read().split(); N=int(L[0])
W=[int(s.replace('.','')) for s in L[1:]]   # units 1e-7
assert all(len(s.split('.')[1])==7 for s in L[1:]) and len(W)==N+1 and min(W)>=0
Dmin=F(N,IMAX)
bps=sorted({F(q,i) for i in range(1,IMAX+1) for q in range(1,N+1) if F(q,i)>=Dmin})
assert bps[0]==Dmin and bps[-1]==N
dW=[W[c+1]-W[c] for c in range(N)]
def work(j):
    best=(F(-1),None); npieces=0
    for D1,D2 in zip(bps,bps[1:]):
        Dm=(D1+D2)/2; a,b=Dm.numerator,Dm.denominator
        ihi=(N-j)*b//a; ilo=-(j*b//a)
        if ihi-ilo+1<2: continue
        npieces+=1
        al=0; be=0
        jb=j*b
        for i in range(ilo,ihi+1):
            c=(jb+i*a)//b
            if c>=N: c=N-1
            al+=W[c]+dW[c]*(j-c); be+=dW[c]*i
        cands=[D1,D2]
        if be<0:
            Dv=F(-al,2*be)
            if D1<Dv<D2: cands.append(Dv)
        for D in cands:
            h=D*(al+be*D)
            if h>best[0]: best=(h,(D,ihi-ilo+1))
    return j,best,npieces
if __name__=='__main__':
    t=time.time()
    with Pool(10) as p: res=p.map(work,range(N+1))
    scale=N*10**7
    res.sort(key=lambda r:-r[1][0])
    print(fn,'N',N,'dmin',float(Dmin/N),'breakpoints',len(bps),'pieces evaluated',sum(r[2] for r in res))
    for j,(h,(D,k)),_ in res[:8]:
        g=h/scale
        print('j=%d p=%s d=%s (=%.10f) npts=%d g=%s = %.12f'%(j,F(j,N),D/N,float(D/N),k,g if g.denominator<10**30 else '(big rational)',float(g)))
    print('per-j max range: min over j of max =',float(res[-1][1][0]/scale))
    print('time %.1fs'%(time.time()-t))
