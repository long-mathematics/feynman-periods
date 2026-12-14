// See README.md for inputs, references, integer bounds and proof details.
#ifdef NDEBUG
#error "Compile with assertions enabled."
#endif
#include <boost/multiprecision/cpp_int.hpp>
#include <cassert>
#include <iostream>
#include <numeric>
#include <vector>
#include <array>
#include <unordered_map>
#include <algorithm>
#include <string>
using namespace std; using boost::multiprecision::uint256_t;
using Graph=array<array<unsigned char,15>,15>;
unordered_map<string,uint256_t> memo;

using Dist=unordered_map<string,int>;
unordered_map<string,Dist> cache;
// List all labelled pairings. Pairing two copies of the same neighbor
// creates a loop, so that transition vanishes.
void pairings(string s, string out, Dist& d){
 if(s.empty()){d[out]++;return;}
 for(int i=1;i<(int)s.size();i++){
  if(s[i]==s[0])continue;
  pairings(s.substr(1,i-1)+s.substr(i+1),out+s[0]+s[i],d);
 }
}
// Memoized Martin recursion. Any edge multiplicity over 4 forces zero.
uint256_t solve(Graph& g,unsigned m){
 int v=-1, top=-1;
 for(int i=0;i<15;i++) if(m&(1<<i)){
  int q=0;
  for(int j=0;j<15;j++){
   if(g[i][j]>4)return 0;
   q+=g[i][j]*g[i][j];
  }
  if(q>top){v=i;top=q;}
 }
 if(__builtin_popcount(m)==3)return 1;
 string key;
 key.push_back(m&255);key.push_back(m>>8);
 for(int i=0;i<15;i++)if(m&(1<<i))
   for(int j=0;j<i;j++)if(m&(1<<j))key.push_back(g[i][j]);
 auto pos=memo.find(key);if(pos!=memo.end())return pos->second;
 string nb;
 for(int i=0;i<15;i++)nb.append(g[v][i],char(i));
 assert(nb.size()==8);
 auto& entries=cache[nb];
 if(entries.empty())pairings(nb,"",entries);
 Graph h=g;
 for(int i=0;i<15;i++) h[v][i]=h[i][v]=0;
 uint256_t ans=0;
 for(auto& [s,c]:entries){
  for(int i=0;i<8;i+=2){h[s[i]][s[i+1]]++;h[s[i+1]][s[i]]++;}
  ans+=c*solve(h,m^(1<<v));
  for(int i=0;i<8;i+=2){h[s[i]][s[i+1]]--;h[s[i+1]][s[i]]--;}
 }

 memo[move(key)]=ans;
 return ans;
}

const int N=15,E=26,F=(1<<E)-1;
int p[N],a[E],b[E]; unsigned adj[N];
vector<unsigned char> w(F+1);
// Store 2r(S)-|S| for all edge sets via a rollback forest.
void visit(int mask,int j,int weight){
 for(int i=j;i<E;i++){
   int u=a[i],v=b[i]; while(u!=p[u])u=p[u];while(v!=p[v])v=p[v];
   int z=weight+(u==v?-1:1),next=mask|(1<<i);
   assert(z>0||(z==0&&next==F)); w[next]=z; p[u]=v;
   if(i+1<E)visit(next,i+1,z);
   p[u]=u;
 }
}
bool connected(unsigned s){
 unsigned t=s&-s, q=t;
 while(q){int u=__builtin_ctz(q);q&=q-1;q|=adj[u]&s&~t;t|=q;}
 return t==s;
}
void verify(string nick, int expect_m, int expect_c2) {
 Graph doubled={};
 fill(adj,adj+N,0); int u=-1,idx=0;
 for(char c:nick) {
   if(c=='/') {u++;continue;}
   int v=c<='9'? c-'0':c-'a'+10;
   assert(u>=0 && u<v && v<N && !(adj[u]&(1<<v)));
   doubled[u][v]=doubled[v][u]=2;
   adj[u]|=1<<v; adj[v]|=1<<u;
   if(u){assert(idx<E);a[idx]=u;b[idx++]=v;}
 }
 assert(idx==E);
 for(int i=0;i<N;i++)assert(__builtin_popcount(adj[i])==4);
 for(unsigned s=1;s<(1<<N);s++){
   int k=__builtin_popcount(s),cut=0;
   if(k<=N-2&&k>=2){
    for(int i=0;i<N;i++)if((s>>i)&1)cut+=__builtin_popcount(adj[i]&~s);
    assert(cut>=6);
   }
   if(k>=N-3)assert(connected(s));
 }
 iota(p,p+N,0);visit(0,0,0);
 // Count unordered complementary spanning-tree pairs.
 long martin=0;
 for(int m=1;m<F;m+=2)if(w[m]==13&&w[m^F]==13)martin++;
 cout<<nick<<" M="<<martin<<" H="<<flush;
 // Clear each layer using the least common multiple of possible weights.
 int scale[E+1]={};uint256_t D=1;
 for(int k=1;k<=E;k++){
  scale[k]=1;
  for(int z=min(k,E-k);z>0;z-=2)scale[k]=lcm(z,scale[k]);
  D*=scale[k];
 }
 vector<uint256_t> dp(F+1);dp[0]=1;
 for(int m=1;m<=F;m++){
  uint256_t h=0;
  for(int q=m;q;q&=q-1) h+=dp[m^(q&-q)];
  assert(m==F || scale[__builtin_popcount(m)]%w[m]==0);
  dp[m]=h*(m==F?1:scale[__builtin_popcount(m)]/w[m]);
 }
 auto g=gcd(dp[F],D);
 assert(dp[F]/g==5237427787193ULL && D/g==1944 && martin==expect_m);
 cout<<dp[F]/g<<"/"<<D/g<<endl;
 auto M2=solve(doubled,(1<<N)-1);
 assert(M2%9==0 && (M2/9)%3==expect_c2);
 cout<<"M(G doubled)="<<M2<<", c2(3)="<<(M2/9)%3<<endl;

}

int main(){
 verify("/bcde/2469/89a/4578/57/6e/ab/ce/bd/cd/bc///e//",71544,1);
 verify("/bcde/489a/3567/578/569/e/ab/ce/bd/cd/bc///e//",71604,0);
 cout<<"All exact graph checks passed."<<endl;
}
