// Compile with g++ -std=c++20 -O3 check18.cpp -o check18
#ifdef NDEBUG
#error "Assertions required"
#endif
#include <boost/multiprecision/cpp_int.hpp>
#include <array>
#include <algorithm>
#include <bit>
#include <iostream>
#include <cassert>
#include <numeric>
#include <utility>
#include <vector>
using namespace std;
using boost::multiprecision::cpp_int;
using edge=pair<int,int>;
const vector<edge> block = {
   {0,4},{0,5},{1,6},{1,9},{2,8},{2,11},{3,7},{3,10},
   {4,9},{4,10},{4,11},{5,9},{5,10},{5,11},
   {6,7},{6,8},{6,11},{7,8},{7,9},{8,10}
};
constexpr int N=20;
using Graph=array<unsigned,N>;
Graph glue(bool twist, int deleted=0){
   Graph g={};
   for(int copy=0;copy<2;copy++){
      auto label=[&](int x){
         if(!copy)return x;
         if(x>=4)return x+8;
         if(twist && (x==1||x==2))return 3-x;
         return x;
      };
      for(auto [a,b]:block){
         auto flip=[deleted](int x){return x==deleted ? 19 : x==19 ? deleted : x;};
         int u=flip(label(a)),v=flip(label(b));
         assert(u!=v && !(g[u]>>v&1));
         g[u]|=1u<<v;
         g[v]|=1u<<u;
      }
   }
   return g;
}
bool connected(const Graph& g,unsigned S){
   unsigned seen=S&-S, todo=seen;
   while(todo){
      unsigned b=todo&-todo;
      todo^=b;
      todo|=g[countr_zero(b)]&S&~seen;
      seen|=todo;
   }
   return seen==S;
}
void check(const Graph& g){
   for(auto mask:g)assert(popcount(mask)==4);
   for(unsigned S=1;S<(1u<<N);S++){
      int k=popcount(S);
      if(k>=N-3)assert(connected(g,S));
      if(k>=2 && k<=N-2){
         int cut=0;
         for(unsigned s=S;s;s&=s-1)cut+=popcount(g[countr_zero(s)]&~S);
         assert(cut>=6);
      }
   }
}
pair<cpp_int,cpp_int> hepp(const Graph& g){
   // Swap the chosen label and 19 first, then delete 19. Define h(singleton)=1. For connected S of rank
   // k=|S|-1, clear h(S)'s denominator by D[k]. For the full set omit its
   // zero final weight and hence retain D[17].
   constexpr unsigned full=(1u<<(N-1))-1;
   vector<cpp_int> H(full+1), D(N-1);
   vector<unsigned char> e(full+1),active(full+1);
   vector<int> L(N-1);
   L[0]=1;
   D[0]=1;
   for(int k=1;k<=N-2;k++){
      L[k]=(k==N-2 ? 1 : lcm(L[k-1],k));
      D[k]=D[k-1]*L[k];
   }
   cpp_int C[N][N];
   for(int k=1;k<=N-2;k++)for(int j=0;j<k;j++){
      C[k][j]=D[k-1]/(D[j]*D[k-1-j]);
      assert(C[k][j]*D[j]*D[k-1-j]==D[k-1]);
   }
   for(unsigned S=1;S<=full;S++){
      int k=popcount(S)-1;
      unsigned rest=S&(S-1);
      e[S]=e[rest]+popcount(g[countr_zero(S)]&rest);
      if(e[S]<k || !connected(g,S))continue;
      active[S]=1;
      if(!k){H[S]=1;continue;}
      int w=(S==full?1:2*k-e[S]);
      assert(w>0 && L[k]%w==0);
      cpp_int z=0;
      for(unsigned A=rest;A;A=(A-1)&rest){
         unsigned B=S^A;
         if(!active[A] || !active[B])continue;
         int cut=e[S]-e[A]-e[B];
         z+=H[A]*H[B]*C[k][popcount(A)-1]*cut;
      }
      H[S]=z*(L[k]/w);
   }
   assert(H[full]>0);
   cpp_int d=gcd(H[full],D[N-2]);
   return {H[full]/d,D[N-2]/d};
}
int main(){
   auto a=glue(false), b=glue(true);
   check(a);check(b);
   auto p=hepp(a),q=hepp(b);
   cout<<"H(parallel) = "<<p.first<<"/"<<p.second<<"\n";
   cout<<"H(swapped) = "<<q.first<<"/"<<q.second<<endl;
   assert(p==q);
   for(bool twist : {false,true}){
       auto z=hepp(glue(twist,4));
       assert(z==p);
       cout<<"Deletion 4, "<<(twist ? "swapped" : "parallel")<<" = "<<z.first<<"/"<<z.second<<endl;
   }
   assert(p.first==cpp_int("11453861079557697988") && p.second==1771875);
}
