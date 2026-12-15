// Fresh exact coefficient replay by direct finite-field enumeration.
// Every y is counted in y^2+a3*y; every x is then counted in the cubic.
// Euler recursions and multiplicativity produce every coefficient to M.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <vector>
int main(int argc,char**argv){
  assert(argc==5);
  int64_t a3=std::stoll(argv[2]),a4=std::stoll(argv[3]),a6=std::stoll(argv[4]);
  std::ifstream f(argv[1]);int64_t N;int M,w;f>>N>>M>>w;assert(f);
  std::vector<int64_t> expected(M+1);char c;f>>c;assert(c=='[');
  for(int n=1;n<=M;++n){f>>expected[n]>>c;assert(f&&c==(n==M?']':','));}
  std::vector<int> spf(M+1),primes;
  for(int p=2;p<=M;++p)if(!spf[p]){
    primes.push_back(p);
    for(int k=p;k<=M;k+=p)if(!spf[k])spf[k]=p;
  }
  const __int128 b6=__int128(a3)*a3+4*__int128(a6);
  const __int128 delta=-64*__int128(a4)*a4*a4-27*b6*b6;
  std::vector<int64_t> ap(M+1),actual(M+1);actual[1]=1;
  uint64_t enumerated=0;
  for(int p:primes){
    std::vector<int> ys(p);
    for(int64_t y=0;y<p;++y)++ys[(y*y+a3*y)%p];
    int64_t count=1;
    for(int64_t x=0;x<p;++x){
      int64_t v=(x*x*x+a4*x+a6)%p;if(v<0)v+=p;
      count+=ys[v];
    }
    ap[p]=p+1-count;enumerated+=2*uint64_t(p);
    assert((delta%p==0)==(N%p==0));
    if(delta%p==0)assert(ap[p]==0);
  }
  for(int n=2;n<=M;++n){
    int p=spf[n],m=n/p;actual[n]=ap[p]*actual[m];
    if(m%p==0&&delta%p!=0)actual[n]-=p*actual[m/p];
    if(actual[n]!=expected[n]){
      std::cerr<<"mismatch n="<<n<<" "<<actual[n]<<" versus "<<expected[n]<<"\n";return 3;
    }
  }
  std::cout<<"PASS M="<<M<<" primes="<<primes.size()<<" coordinate_residues="<<enumerated<<"\n";
}
