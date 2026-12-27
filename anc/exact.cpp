// Integer lower bound from hidden-state output prediction.
#include <iostream>
#include <fstream>
#include <vector>
#include <cassert>
#include <cmath>
#include <cstdlib>
using namespace std;
using U=unsigned long long; using W=unsigned __int128;
constexpr U M=1ULL<<62,G=1<<14,H=1<<15,F=1ULL<<40;
struct State {int stay,flip; U p;};
struct Pair {U a,b;};
int N; vector<State> chain; U h[H+1];
thread_local vector<vector<Pair>> levels;
thread_local vector<U> totals;
#include <thread>
#include <array>
thread_local int part;
inline U chord(U a,U b){
 if(!a||!b)return 0;
 U m=a+b; assert(m<=M);
 W num=(W)H*a;
 U i=(U)((double)num/(double)m);
 while((W)i*m>num)--i;
 while((W)(i+1)*m<=num)++i;
 assert(i<H);
 U r=num-(W)i*m;
 return ((W)h[i]*(m-r)+(W)h[i+1]*r)>>40;
}
void visit(int depth){
 Pair *p=levels[depth].data();
 if(!depth){
  for(int i=0;i<N;++i)totals[i]+=chord(p[2*i].a,p[2*i].b)+chord(p[2*i+1].a,p[2*i+1].b);
  return;
 }
 Pair *next=levels[depth-1].data();
 for(int y=0;y<(depth==(int)levels.size()-1?1:2);y++){
  if(depth>=int(levels.size())-4 && depth<int(levels.size())-1 && y!=((part>>(int(levels.size())-2-depth))&1))continue;
  for(int i=0;i<N;++i){
   State st=chain[i]; W a=st.p,b=2*(G-a);
   Pair r=p[2*st.stay+y],c=p[2*st.flip+1-y],d=p[2*st.flip+y];
   next[2*i+y]={U((r.a*b+c.a*a)>>15),U((r.b*b+c.b*a)>>15)};
   next[2*i+1-y]={U((d.a*a)>>15),U((d.b*a)>>15)};
  }
  visit(depth-1);
 }
}
int main(int argc,char**argv){
 assert(argc==2); int k=atoi(argv[1]); assert(k>=4 && k<=30);
 ifstream channel("high16_21.chain"); channel>>N; assert(N==4872);
 chain.resize(N);
 for(auto& st:chain){
  channel>>st.stay>>st.flip>>st.p;assert(channel && st.stay>=0 && st.flip>=0 && st.stay<N && st.flip<N && st.p<=G);
 }
 ifstream grid("heights.txt");for(U& v:h){grid>>v;assert(grid && v<=F);}
 array<vector<U>,8> results;
 vector<thread> jobs;
 for(int t=0;t<8;++t)jobs.emplace_back([&,t]{
 part=t;
 levels.resize(k+1,vector<Pair>(2*N)); totals.resize(N);
 for(int i=0;i<N;++i){
  U a=chain[i].p*(M/(2*G));
  levels[k][2*i]={M-a,a}; levels[k][2*i+1]={a,M-a};
 }
 // Use one newest observation. Symmetry permits just one and both orientations.
 visit(k);
 results[t]=totals;
 });
 for(auto &j:jobs) j.join();
 totals.resize(N);
 for(auto &a:results)for(int i=0;i<N;++i)totals[i]+=a[i];
 for(U v:totals){assert(v<=2*M);cout<<v<<"\n";}
}
