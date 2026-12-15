/* Complete finite residue counts for auxiliary row 2.
   GPT-6 Astra (OpenAI), ChatGPT Pro mode.
   No floating point arithmetic. This is a finite arithmetic certificate;
   the conductor, modularity, and functional equation joins are separate. */
#include <cstdint>
#include <cstdio>
#include <vector>
#include <cassert>
#include <cstdlib>
int main() {
  constexpr int M=62816;
  constexpr int64_t A=-7260LL*23*23, B=234256LL*(-23)*23*23;
  std::vector<int> spf(M+1,0),primes;
  for(int n=2;n<=M;++n) {
    if(!spf[n]) {spf[n]=n;primes.push_back(n);}
    for(int p:primes) {if(p>spf[n] || int64_t(p)*n>M)break;spf[p*n]=p;}
  }
  std::vector<int64_t> coef(M+1,0),ap(M+1,0);coef[1]=1;
  for(int p:primes) {
    std::vector<int> multiplicity(p,0);
    for(int64_t y=0;y<p;++y)++multiplicity[y*y%p];
    int64_t affine=0;
    for(int64_t x=0;x<p;++x) {
      int64_t rhs=((x*x%p)*x+(A%p)*x+B)%p;if(rhs<0)rhs+=p;
      affine+=multiplicity[rhs];
    }
    // At bad additive primes the smooth local Euler coefficient is zero.
    if(p==2 || p==3 || p==11 || p==23) ap[p]=0;
    else {ap[p]=p-affine;assert(ap[p]*ap[p]<=4*p);}
  }
  for(int n=2;n<=M;++n) {
    int p=spf[n],r=n/p,e=1;while(r%p==0){r/=p;++e;}
    int64_t previous=1,current=ap[p];
    for(int k=2;k<=e;++k){int64_t next=ap[p]*current-((p==2||p==3||p==11||p==23)?0:p*previous);previous=current;current=next;}
    coef[n]=coef[r]*current;assert(std::abs(coef[n])<=2LL*n);
  }
  std::printf("{\"row\":2,\"limit\":%d,\"A\":%lld,\"B\":%lld,\"prime_count\":%zu,\"coefficients\":[",M,(long long)A,(long long)B,primes.size());
  for(int n=1;n<=M;++n)std::printf("%s%lld",n==1?"":",",(long long)coef[n]);
  std::puts("]}");
}
