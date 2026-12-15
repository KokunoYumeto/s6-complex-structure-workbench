/* Independent global lattice-point accumulation, rather than coefficients by block.
   GPT-6 Astra (OpenAI), ChatGPT Pro mode. Public mathematical input: IA08.
   Compile with c++ -O3 -std=c++17 root_global_moments.cpp -lgmp -o /tmp/root_global_moments.
   This checks every signed moment. It does not certify local conductor or root numbers. */
#include <gmp.h>
#include <vector>
#include <array>
#include <cstdint>
#include <iostream>
#include <algorithm>
struct Block {long lo,hi,mid; std::array<mpz_t,25> sums;};
static constexpr long M=313306309;
static std::vector<Block*> b;
static std::vector<long> upper;
static long direct[256]={0};
static int symbol(long n,int p){n%=p;if(n<0)n+=p;if(!n)return 0;long ans=1,x=n;int e=(p-1)/2;while(e){if(e&1)ans=ans*x%p;x=x*x%p;e>>=1;}return ans==1?1:-1;}
static std::vector<int> tw(185801),ch(163);
static mpz_t term;
static uint64_t raw_terms=0;
static void add(long n,long weight){if(!weight)return;++raw_terms;if(n<=256){direct[n-1]+=weight;return;}size_t j=std::lower_bound(upper.begin(),upper.end(),n)-upper.begin();Block *q=b[j];if(n<q->lo||n>q->hi)std::abort();mpz_set_si(term,weight);for(int k=0;k<25;k++){mpz_add(q->sums[k],q->sums[k],term);if(k<24)mpz_mul_si(term,term,n-q->mid);}}
int main(){
 for(long n=0;n<185801;n++)tw[n]=symbol(n,7)*symbol(n,11)*symbol(n,19)*symbol(n,127);
 for(long n=0;n<163;n++)ch[n]=symbol(n,163);
 for(long lo=257;lo<=M;){long r=lo/127;Block *q=new Block;q->lo=lo;q->mid=lo+r;q->hi=std::min(M,lo+2*r);for(auto &x:q->sums)mpz_init(x);b.push_back(q);upper.push_back(q->hi);lo=q->hi+1;}
 mpz_init(term);
 for(long k=1;k*k<=M;k++)add(k*k,k*ch[k%163]*tw[k*k%185801]);
 for(long v=1;163*v*v<4*M;v++){
  long start=v%2?1:2;
  for(long u=start;u*u+163*v*v<=4*M;u+=2){long n=(u*u+163*v*v)/4;add(n,u*ch[(82*u)%163]*tw[n%185801]);}
  if(v%250==0)std::cerr<<"v="<<v<<" signed terms="<<raw_terms<<"\n";
 }
 std::cout<<"{\"direct\":[";for(int i=0;i<256;i++)std::cout<<(i?",":"")<<direct[i];std::cout<<"],\"blocks\":[\n";
 for(size_t j=0;j<b.size();j++){auto*q=b[j];if(j)std::cout<<",\n";std::cout<<"{\"lo\":"<<q->lo<<",\"hi\":"<<q->hi<<",\"mid\":"<<q->mid<<",\"moments\":[";for(int k=0;k<25;k++){if(k)std::cout<<",";char*t=mpz_get_str(nullptr,10,q->sums[k]);std::cout<<"\""<<t<<"\"";std::free(t);}std::cout<<"]}";}
 std::cout<<"],\"raw_nonzero_terms\":"<<raw_terms<<"}\n";
}
