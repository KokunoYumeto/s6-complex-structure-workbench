/* Exact finite certificate for a CM theta coefficient stream.
   Adapted from the independently replayed row11_moments.cpp; all changes are explicit parameters.
   GPT-6 Astra (OpenAI), ChatGPT Pro mode.
   Compile: c++ -O3 -std=c++17 row11_moments.cpp -lgmp -o row11_moments
   Run: row11_moments > row11_moments.jsonl
   No floating point is used in coefficient or moment arithmetic.
   The proof and outward kernel evaluation are separate from this program. */
#include <gmp.h>
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <vector>

static int D=163,d=185801;
static constexpr int K=24,DIRECT=256;
static int64_t LIMIT=313306309;
static int64_t isqrt(int64_t n) {
  if(n<=0)return 0;
  int64_t lo=0,hi=100000;
  assert(n<hi*hi);
  while(hi-lo>1){int64_t m=(lo+hi)/2;if(m*m<=n)lo=m;else hi=m;}
  return lo;
}
static std::vector<int> legendre(int p) {
  std::vector<int> t(p,-1);t[0]=0;
  for(int64_t x=1;x<p;++x)t[x*x%p]=1;
  return t;
}
static void coefficients(std::vector<int64_t>&a,int64_t lo,int64_t hi,
                         const std::vector<int>&chi,const std::vector<int>&twist) {
  a.assign(hi-lo+1,0);
  for(int64_t k=isqrt(lo-1)+1;k*k<=hi;++k)
    a[k*k-lo]+=int64_t(chi[k%D])*k*twist[k*k%std::abs(d)];
  for(int64_t v=1;D*v*v<4*hi;++v) {
    const int64_t vv=D*v*v;
    int64_t u=std::max<int64_t>(1,isqrt(std::max<int64_t>(0,4*lo-vv)));
    while(u*u+vv<4*lo)++u;
    if((u-v)%2)++u;
    for(int64_t top=isqrt(4*hi-vv);u<=top;u+=2) {
      int64_t n=(u*u+vv)/4;
      a[n-lo]+=int64_t(chi[(((D+1)/2)*u)%D])*u*twist[n%std::abs(d)];
    }
  }
  for(int64_t n=lo;n<=hi;++n)assert(std::abs(a[n-lo])<=2*n);
}
int main(int argc,char**argv) {
  assert(argc==4); D=std::atoi(argv[1]); d=std::atoi(argv[2]); LIMIT=std::atoll(argv[3]);
  assert(D>=7 && D%4==3 && d && LIMIT>DIRECT);
  auto chi=legendre(D);std::vector<int> twist(std::abs(d));
  mpz_t disc;mpz_init_set_si(disc,d);
  for(int n=0;n<std::abs(d);++n)twist[n]=mpz_kronecker_ui(disc,n);
  mpz_clear(disc);
  std::printf("{\"type\":\"header\",\"D\":%d,\"d\":%d,\"limit\":%lld,\"degree\":24,\"direct\":256,\"block_rule\":\"R=floor(lo/127), center=lo+R, hi=min(limit,lo+2R)\"}\n",D,d,(long long)LIMIT);
  std::vector<int64_t>a;coefficients(a,1,DIRECT,chi,twist);
  std::printf("{\"type\":\"direct\",\"coefficients\":[");
  for(int i=0;i<DIRECT;++i)std::printf("%s%lld",i?",":"",(long long)a[i]);
  std::puts("]}");
  mpz_t moment[K+1],term;
  mpz_init(term);for(int k=0;k<=K;++k)mpz_init(moment[k]);
  uint64_t all_nonzero=0,all_sumabs=0,all_count=0;int blocks=0;int64_t maxabs=0;
  for(int64_t lo=DIRECT+1;lo<=LIMIT;) {
    const int64_t R=lo/127,center=lo+R,hi=std::min(LIMIT,lo+2*R);
    assert(128*R<=center);
    coefficients(a,lo,hi,chi,twist);
    for(int k=0;k<=K;++k)mpz_set_ui(moment[k],0);
    uint64_t nonzero=0,sumabs=0;
    for(int64_t n=lo;n<=hi;++n) {
      const int64_t an=a[n-lo];if(!an)continue;
      ++nonzero;sumabs+=std::abs(an);maxabs=std::max(maxabs,std::abs(an));
      mpz_set_si(term,an);
      for(int k=0;k<=K;++k) {
        mpz_add(moment[k],moment[k],term);
        if(k<K)mpz_mul_si(term,term,n-center);
      }
    }
    std::printf("{\"type\":\"block\",\"lo\":%lld,\"hi\":%lld,\"center\":%lld,\"radius\":%lld,\"nonzero\":%llu,\"sumabs\":%llu,\"moments\":[",(long long)lo,(long long)hi,(long long)center,(long long)R,(unsigned long long)nonzero,(unsigned long long)sumabs);
    for(int k=0;k<=K;++k){if(k)std::putchar(',');gmp_printf("\"%Zd\"",moment[k]);}
    std::puts("]}");
    ++blocks;all_nonzero+=nonzero;all_sumabs+=sumabs;all_count+=hi-lo+1;
    if(blocks%100==0){std::fflush(stdout);std::fprintf(stderr,"blocks %d through %lld nonzero %llu\n",blocks,(long long)hi,(unsigned long long)all_nonzero);}
    lo=hi+1;
  }
  assert(all_count==LIMIT-DIRECT);
  std::printf("{\"type\":\"complete\",\"blocks\":%d,\"block_coefficient_count\":%llu,\"block_nonzero\":%llu,\"block_sumabs\":%llu,\"max_abs_block_coefficient\":%lld}\n",blocks,(unsigned long long)all_count,(unsigned long long)all_nonzero,(unsigned long long)all_sumabs,(long long)maxabs);
}
