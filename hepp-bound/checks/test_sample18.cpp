// Cross-check both tree factors without using terminal elimination.
// Build with g++ -O3 -std=c++20 checks/test_sample18.cpp -o test_sample18
#define main sample_main
#include "sample18.cpp"
#undef main

int main(){
    prepare();
    draw d{mt19937_64(3927)};
    for(int test=0;test<3000;test++){
        auto result=estimate(d);
        long double D[2]{},N[2]{};
        int order[36];
        for(int i=0;i<36;i++)order[i]=i;
        sort(order,order+36,[&](int i,int j){return d.a[i]>d.a[j];});
        for(int parity=0;parity<=1;parity++)for(int i=0;i<3;i++){
            int comp[n];for(int j=0;j<19;j++)comp[j]=j;
            long double w[n][n]{}, M=1,T=1;
            int rank=0;
            for(int e:order){
                int u=edge[e][0],v=edge[e][1];
                if(u<3 && v>=11)u=(i+(parity?2:1)*u)%3;
                w[u][v]+=d.a[e];w[v][u]+=d.a[e];
                int a=comp[u],b=comp[v];
                if(a==b)continue;
                M*=d.a[e];rank++;
                for(int &c:comp)if(c==b)c=a;
            }
            assert(rank==18);
            // Ground vertex 18. Eliminate 0,...,17 in order, terminals first.
            for(int j=0;j<18;j++){
                long double q=0;
                for(int k=j+1;k<19;k++)q+=w[j][k];
                T*=q;
                for(int k=j+1;k<19;k++)for(int l=k+1;l<19;l++)
                    w[k][l]+=w[j][k]*w[j][l]/q;
            }
            D[parity]+=1/(M*M); N[parity]+=1/(T*T);
            if(!i&&!parity)assert(abs(H*(M/T)*(M/T)/result[3]-1)<1e-11L);
        }
        assert(abs(D[0]/D[1]-1)<1e-12L);
        for(int j=0;j<2;j++)assert(abs(H*N[j]/D[j]/result[j]-1)<1e-11L);
    }
    puts("3000 draws x six gluings: direct pairing and normalization checks passed.");
}
