// Independent exhaustive search for sets with distinct {0,1,2}-sums.
// usage: s n Nlo Nhi threads usevar
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <vector>
#include <thread>
#include <atomic>
#include <mutex>
#include <chrono>
typedef uint64_t u64; typedef long long ll;
static const int NWORDS=512, OFF=16384;
static int n; static ll B; static bool usevar;
static std::mutex mtx;
static std::atomic<ll> nodes5{0};
struct Ctx {
  u64 D[8][NWORDS]; u64 W[64]; int a[8]; int Nmax; ll found; ll leafnodes;
  std::vector<std::vector<int>> sols;
};
static inline bool tb(const u64*d,int p){return (d[p>>6]>>(p&63))&1;}
static inline u64 ext(const u64*s,int bitpos){int q=bitpos>>6,r=bitpos&63;return (s[q]>>r)|((s[q+1]<<1)<<(63-r));}
// minimal sum of squares condition: Q + sum_{i=0..j-1}(x-i)^2 >= B  (x = largest remaining candidate)
static inline bool varok(ll Q,int x,int j){ if(!usevar) return true; ll s=Q; for(int i=0;i<j;i++){ll t=x-i; s+=t*t;} return s>=B; }
// last two elements: k=n-2 chosen in c.a[0..k-1], window c.W holds D_{n-2} on [0,4m)
static void pairs(Ctx&c,int m,ll Q){
  c.leafnodes++;
  int cand[512]; int nc=0; const u64*W=c.W;
  u64 CM[10]={0,0,0,0,0,0,0,0,0,0};
  int xmin=1;
  if(usevar){ // smallest x with Q+x^2+(x-1)^2>=B (monotone in x)
    if(m-1<2 || Q+(ll)(m-1)*(m-1)+(ll)(m-2)*(m-2)<B) return;
    double t=(double)(B-Q)/2.0; int g=t>0?(int)__builtin_sqrt(t):1; if(g<2)g=2; if(g>m-1)g=m-1;
    while(g>2 && Q+(ll)(g-1)*(g-1)+(ll)(g-2)*(g-2)>=B) g--;
    while(Q+(ll)g*g+(ll)(g-1)*(g-1)<B) g++;
    xmin=g;
  }
  for(int w=(m-1)>>6;w>=(xmin>>6);w--){
    u64 mk=~W[w];
    if(w==(xmin>>6)) mk&=~0ULL<<(xmin&63);
    if(w==(m>>6)) mk&=(1ULL<<(m&63))-1;
    while(mk){ int x=64*w+63-__builtin_clzll(mk); mk&=~(1ULL<<(x&63));
      if(!tb(W,2*x)){ cand[nc++]=x; CM[x>>6]|=1ULL<<(x&63);} }
  }
  if(nc<2) return;
  int nwW=(4*m+63)/64+1; int R=64*nwW-1; u64 Wr[48];
  for(int j=0;j<nwW;j++) Wr[j]=__builtin_bitreverse64(W[nwW-1-j]);
  for(int j=nwW;j<nwW+10;j++) Wr[j]=0;
  int cmin=cand[nc-1];
  for(int i=0;i<nc-1;i++){ int x=cand[i]; ll Qx=Q+(ll)x*x;
    int ylo=cmin;
    if(usevar){ // smallest admissible y: Qx+y*y>=B
      if(Qx+(ll)(x-1)*(x-1)<B) break; // no y<x works, and smaller x are worse
      ll need=B-Qx; if(need>0){ int g=(int)__builtin_sqrt((double)need); while((ll)g*g<need) g++; while(g>0 && (ll)(g-1)*(g-1)>=need) g--; if(g>ylo) ylo=g; }
    }
    int w0=ylo>>6, w1=(x-1)>>6;
    for(int w=w0;w<=w1;w++){
      u64 mk=CM[w]; if(!mk) continue;
      if(w==w0) mk&=~0ULL<<(ylo&63);
      if(w==w1){ int r=x&63; mk&= ((x>>6)==w)? ((1ULL<<r)-1) : ~0ULL; }
      if(!mk) continue;
      int p=64*w;
      mk&=~(ext(W,p+x)|ext(W,p+2*x)|ext(Wr,p+R-x)|ext(Wr,p+R-2*x));
      while(mk){ int y=p+__builtin_ctzll(mk); mk&=mk-1;
        if(tb(W,x+2*y)||tb(W,abs(x-2*y))||tb(W,2*x+2*y)||tb(W,2*x-2*y)) continue;
        c.found++; std::vector<int> s(c.a,c.a+n-2); s.push_back(x); s.push_back(y); c.sols.push_back(s);
      }
    }
  }
}
static void buildwin(Ctx&c,const u64*src,int x){ // window for new min x : need [0,4x)
  int nw=(4*x+63)/64+1;
  for(int i=0;i<nw;i++){int p=OFF+64*i; c.W[i]=src[p>>6]|ext(src,p+x)|ext(src,p-x)|ext(src,p+2*x)|ext(src,p-2*x);}
  for(int i=nw;i<nw+6;i++) c.W[i]=0;
}
static void buildfull(u64*dst,const u64*src,int x,int k1,int Nmax){ // k1 = number of elements after adding
  int lo=(OFF-2*k1*Nmax)>>6, hi=(OFF+2*k1*Nmax)>>6;
  int s[4]={x,-x,2*x,-2*x};
  for(int i=lo;i<=hi;i++) dst[i]=src[i];
  for(int t=0;t<4;t++){int q=s[t]>>6,r=s[t]&63;
    for(int i=lo;i<=hi;i++) dst[i]|=(src[i+q]>>r)|((src[i+q+1]<<1)<<(63-r));
  }
}
// k elements chosen (k<=n-3), full D[k] valid, m = current min (exclusive upper bound for next)
static void rec(Ctx&c,int k,int m,ll Q){
  const u64*d=c.D[k]; int j=n-k; // remaining
  for(int x=m-1;x>=j;x--){
    if(!varok(Q,x,j)) break;
    if(tb(d,OFF+x)||tb(d,OFF+2*x)) continue;
    c.a[k]=x; ll Q2=Q+(ll)x*x;
    if(k+1==n-2){ buildwin(c,d,x); pairs(c,x,Q2);} 
    else { buildfull(c.D[k+1],d,x,k+1,c.Nmax); rec(c,k+1,x,Q2);} 
  }
}
int main(int argc,char**argv){
  n=atoi(argv[1]); int Nlo=atoi(argv[2]),Nhi=atoi(argv[3]),T=atoi(argv[4]); usevar=atoi(argv[5]);
  ll p=1; for(int i=0;i<n;i++)p*=9; B=(p-1)/8;
  if(n<4){fprintf(stderr,"n>=4 only\n");return 1;}
  // tasks: (N, second element)
  std::vector<std::pair<int,int>> tasks;
  for(int N=Nhi;N>=Nlo;N--) for(int b=N-1;b>=n-1;b--) tasks.push_back({N,b});
  std::vector<ll> cnt(Nhi+1,0); std::atomic<size_t> next{0}; std::atomic<ll> leaves{0};
  auto t0=std::chrono::steady_clock::now();
  auto work=[&](){
    Ctx*c=new Ctx; memset(c,0,sizeof(Ctx)); new(&c->sols) std::vector<std::vector<int>>();
    for(;;){ size_t id=next.fetch_add(1); if(id>=tasks.size())break;
      int N=tasks[id].first,b=tasks[id].second;
      c->Nmax=Nhi; c->found=0; c->leafnodes=0; c->sols.clear();
      memset(c->D,0,sizeof(c->D)); c->D[0][OFF>>6]=1;
      if(N<n) continue;
      ll Q=(ll)N*N;
      if(!varok(Q,N-1,n-1)) { continue; }
      c->a[0]=N; buildfull(c->D[1],c->D[0],N,1,Nhi);
      // second element b
      if(varok(Q,b,n-1) && !tb(c->D[1],OFF+b) && !tb(c->D[1],OFF+2*b)){
        c->a[1]=b; ll Q2=Q+(ll)b*b;
        if(n-2==2){ buildwin(*c,c->D[1],b); pairs(*c,b,Q2);} 
        else { buildfull(c->D[2],c->D[1],b,2,Nhi); rec(*c,2,b,Q2);} 
      }
      leaves+=c->leafnodes;
      if(c->found){ std::lock_guard<std::mutex> g(mtx); cnt[N]+=c->found;
        for(auto&s:c->sols){ printf("SOL max=%d:",N); for(int i=n-1;i>=0;i--)printf(" %d",s[i]); printf("\n"); } fflush(stdout);} 
      if(b==n-1){ std::lock_guard<std::mutex> g(mtx); double el=std::chrono::duration<double>(std::chrono::steady_clock::now()-t0).count();
        fprintf(stderr,"done-ish N=%d t=%.1fs\n",N,el);} 
    }
  };
  std::vector<std::thread> th; for(int i=0;i<T;i++)th.emplace_back(work); for(auto&t:th)t.join();
  double el=std::chrono::duration<double>(std::chrono::steady_clock::now()-t0).count();
  for(int N=Nlo;N<=Nhi;N++) if(cnt[N]) printf("COUNT n=%d max=%d : %lld\n",n,N,cnt[N]);
  ll tot=0; for(int N=Nlo;N<=Nhi;N++) tot+=cnt[N];
  printf("TOTAL n=%d N in [%d,%d] usevar=%d : %lld valid sets; depth-(n-2) nodes=%lld; time %.1fs\n",n,Nlo,Nhi,(int)usevar,tot,(ll)leaves,el);
}
