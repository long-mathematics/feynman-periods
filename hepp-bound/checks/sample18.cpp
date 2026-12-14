// Optional paired, self-normalization-free Monte Carlo check. See NUMERICS.md.
// g++ -std=c++20 -O3 -fopenmp checks/sample18.cpp -o sample18
#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <fstream>
#include <random>
#include <vector>
using namespace std;
constexpr unsigned n=19, top=(1u<<n)-1;
constexpr double H=11453861079557697988.0/1771875;
using tri=array<double,3>;
struct split_t{double total; unsigned a,cut;};
vector<split_t> splits[top+1];
unsigned adj[n], ed[top+1], which[n][n];
double h[top+1], inv[top+1];
int edge[36][2];
void prepare(){
    ifstream in("checks/parallel.txt");
    int u,v,k=0;
    while(in>>u>>v)if(u && v){
        --u;--v;
        assert(k<36 && u>=0 && u<v && v<int(n));
        which[u][v]=which[v][u]=k;
        adj[u]|=1u<<v; adj[v]|=1u<<u;
        edge[k][0]=u; edge[k++][1]=v;
    }
    assert(k==36);
    for(unsigned s=1;s<=top;s++){
        unsigned t=s&(s-1);
        ed[s]=ed[t]+popcount(t&adj[countr_zero(s)]);
        if(!t){h[s]=1;continue;}
        if(ed[s]<unsigned(popcount(s)-1))continue;
        unsigned todo=s&-s, seen=todo;
        while(todo){
            unsigned z=todo&-todo;todo-=z;
            todo|=adj[countr_zero(z)]&s&~seen;seen|=todo;
        }
        if(seen!=s)continue;
        double sum=0;
        for(unsigned a=t;a;a=(a-1)&t){
            unsigned b=s^a;
            if(h[a] && h[b]){
                unsigned c=ed[s]-ed[a]-ed[b];
                sum+=c*h[a]*h[b];
                splits[s].push_back({sum,a,c});
            }
        }
        int w=2*(popcount(s)-1)-int(ed[s]);
        assert(s==top?w==0:w>0);
        inv[s]=w?1.0/w:0;
        h[s]=sum*(w?inv[s]:1);
    }
    assert(abs(h[top]/H-1)<1e-10);
    fprintf(stderr,"Hepp recurrence %.13g\n",h[top]);
}
struct draw {
    mt19937_64 gen;
    double a[36];
    double uniform(){return (double(gen()>>12)+.5)*0x1p-52;}
    void sample(unsigned s,double parent){
        if(!(s&(s-1)))return;
        double scale=s==top?1:parent*exp(-log(uniform())*inv[s]);
        auto &V=splits[s];
        double x=V.back().total*uniform();
        auto it=lower_bound(V.begin(),V.end(),x,[](const split_t& z,double y){return z.total<y;});
        unsigned l=it->a, r=s^l;
        int pick=int(it->cut*uniform());
        for(unsigned p=l;p;p&=p-1){
            int u=countr_zero(p);
            for(unsigned q=adj[u]&r;q;q&=q-1)
                a[which[u][countr_zero(q)]]=scale*(pick--==0?1:uniform());
        }
        sample(l,scale);sample(r,scale);
    }
};
struct half {
    double w[11][11]{},m[11][11]{};
    tri y,t;
    double ratio=1;
    void reduce(){
        for(int i=10;i>2;i--){
            double d=0;int b=0;
            for(int j=0;j<i;j++){
                d+=w[i][j];
                if(m[i][j]>m[i][b])b=j;
            }
            assert(d>0 && m[i][b]>0);
            ratio*=m[i][b]/d;
            for(int j=0;j<i;j++){
                if(j!=b)m[max(j,b)][min(j,b)]=max(m[max(j,b)][min(j,b)],m[i][j]);
                double f=w[i][j]/d;
                for(int k=0;k<j;k++)w[j][k]+=f*w[i][k];
            }
        }
        y={w[2][1],w[2][0],w[1][0]};
        t={m[2][1],m[2][0],m[1][0]};
    }
};
double tree(tri z){return z[0]*z[1]+z[1]*z[2]+z[2]*z[0];}
double best(tri z){return max({z[0]*z[1],z[1]*z[2],z[2]*z[0]});}
double sq(double z){return z*z;}
using values=array<double,4>;
values estimate(draw &d){
    d.sample(top,1);
    half p[2];
    for(int k=0;k<36;k++){
        int i=edge[k][0],j=edge[k][1],b=j>=11;
        if(b){if(i>=11)i-=8;j-=8;}
        assert(i<j && j<11);
        p[b].w[j][i]=p[b].m[j][i]=d.a[k];
    }
    for(auto &u:p)u.reduce();
    double r=p[0].ratio*p[1].ratio;
    double denom=0, sums[2]={},plain=0,base=0;
    for(int b=0;b<2;b++)for(int i=0;i<3;i++){
        tri z,t;
        for(int j=0;j<3;j++){
            int k=(i+(b?2:1)*j)%3;
            z[j]=p[0].y[j]+p[1].y[k];
            t[j]=max(p[0].t[j],p[1].t[k]);
        }
        if(!b && !i){
            base=best(t);
            plain=H*sq(r*base/tree(z));
        }
        denom+=sq(base/best(t));
        sums[b]+=sq(r*base/tree(z));
    }
    double x=2*H*sums[0]/denom, y=2*H*sums[1]/denom;
    assert(x>0 && x<=2*H && y>0 && y<=2*H);
    return {x,y,x-y,plain};
}
int main(int argc,char **argv){
    int batches=argc>1?atoi(argv[1]):64;
    int reps=argc>2?atoi(argv[2]):10000;
    uint64_t seed=argc>3?strtoull(argv[3],nullptr,10):14467;
    assert(batches>=2 && reps>0);
    prepare();
    vector<values> vals(batches);
    #pragma omp parallel for schedule(dynamic)
    for(int b=0;b<batches;b++){
        draw d{mt19937_64(seed+b)};
        for(int i=0;i<reps;i++){
            values z=estimate(d);
            for(int j=0;j<4;j++)vals[b][j]+=z[j]/reps;
        }
    }
    printf("batches %d draws per batch %d first seed %llu\n",batches,reps,(unsigned long long)seed);
    const char *names[]={"parallel","swapped","difference","plain parallel"};
    for(int j=0;j<4;j++){
        double z=0,s=0;
        for(auto &a:vals)z+=a[j]/batches;
        for(auto &a:vals)s+=sq(a[j]-z);
        printf("%s %.12g SE %.6g\n",names[j],z,sqrt(s/(batches*(batches-1.0))));
    }
    return 0;
}
