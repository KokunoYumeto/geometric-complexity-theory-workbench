// Audited, standalone adaptation of the supplied modular verifier.
// Original SHA256: 3cec03ca206954a3642ce8ef70a800966104b357a2a20aa1b292a4e9ed783a50
// The coefficient generators and packed elimination are retained with credit.
// New: strict input validation, arithmetic self-tests, zero/pure controls,
// exact support-count checks, and explicit original-row/pivot-column certificates.
#ifdef NDEBUG
#error "Assertions are essential to this verifier; compile without -DNDEBUG."
#endif
#include <fstream>
#include <stdexcept>
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <string>
#include <vector>
using namespace std;
using U=uint64_t;
int pc(int x){return __builtin_popcount((unsigned)x);}
int parity(const array<int,4>&a){int n=0;for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)n+=a[i]>a[j];return n%2?-1:1;}
int main(int argc,char**argv){
 if(argc!=5){cerr<<"usage: modular_certificate 2|3 determinant|permanent full|pure|zero receipt.json\n";return 2;}
 const int mod=stoi(argv[1]); const string kind=argv[2], mode=argv[3];
 if((mod!=2&&mod!=3)||(kind!="determinant"&&kind!="permanent")||(mode!="full"&&mode!="pure"&&mode!="zero")){cerr<<"invalid argument\n";return 2;}
 const bool det=kind=="determinant";
 // Check all scalar cases of the GF(3) bitplane addition identity.
 for(U x=0;x<3;x++)for(U y=0;y<3;y++){
  U a1=x==1,a2=x==2,b1=y==1,b2=y==2,an=~(a1|a2),bn=~(b1|b2);
  U one=((a1&bn)|(b1&an)|(a2&b2))&1, two=((a2&bn)|(b2&an)|(a1&b1))&1;
  assert(!(one&two));assert(one+2*two==(x+y)%3);
 }
 const int P[16]={57,145,132,247,68,148,232,99,43,36,135,45,76,159,53,221};
 const int Q[16]={51,126,83,8,36,191,111,107,169,166,132,207,254,230,21,110};
 static int C[8][8][16][16],D[8][8][16][16];
 // Generator A: independently enumerate row and column permutations.
 array<int,4>rs={0,1,2,3};int terms=0;
 do{array<int,4>cs={0,1,2,3};do{
  int x=4*rs[0]+cs[0],y=4*rs[1]+cs[1],c=4*rs[2]+cs[2],d=4*rs[3]+cs[3];
  int s=det?parity(rs)*parity(cs):1;terms++;
  for(int a=0;a<8;a++)if(P[x]>>a&1)for(int b=0;b<8;b++)if(Q[y]>>b&1)C[a][b][c][d]+=s;
 }while(next_permutation(cs.begin(),cs.end()));}while(next_permutation(rs.begin(),rs.end()));
 assert(terms==576);
 // Generator B: fix last two cells; enumerate the four ordered completions.
 for(int c=0;c<16;c++)for(int d=0;d<16;d++)if(c/4!=d/4&&c%4!=d%4){
  vector<int>rr,cc;for(int i=0;i<4;i++){if(i!=c/4&&i!=d/4)rr.push_back(i);if(i!=c%4&&i!=d%4)cc.push_back(i);}
  for(int h=0;h<2;h++)for(int j=0;j<2;j++){
   int x=rr[h]*4+cc[j],y=rr[1-h]*4+cc[1-j];array<int,4>pi;
   pi[x/4]=x%4;pi[y/4]=y%4;pi[c/4]=c%4;pi[d/4]=d%4;
   int s=det?parity(pi):1;
   for(int a=0;a<8;a++)if(P[x]>>a&1)for(int b=0;b<8;b++)if(Q[y]>>b&1)D[a][b][c][d]+=s;
  }
 }
 // Compare the integer constructions before any reduction or control mutation.
 for(int a=0;a<8;a++)for(int b=0;b<8;b++)for(int c=0;c<16;c++)for(int d=0;d<16;d++){
  assert(C[a][b][c][d]==D[a][b][c][d]);
  assert(C[a][b][c][d]==C[a][b][d][c]);
 }
 if(mode!="full"){
  for(int a=0;a<8;a++)for(int b=0;b<8;b++)for(int c=0;c<16;c++)for(int d=0;d<16;d++) C[a][b][c][d]=D[a][b][c][d]=0;
  if(mode=="pure")C[0][0][0][0]=D[0][0][0][0]=1;
 }
 int coeffnnz=0;for(int a=0;a<8;a++)for(int b=0;b<8;b++)for(int c=0;c<16;c++)for(int d=0;d<16;d++){
  assert(C[a][b][c][d]==D[a][b][c][d]);int &v=C[a][b][c][d];v=(v%mod+mod)%mod;coeffnnz+=v!=0;
 }
 vector<int>s2,s3,s5,s6;int ix2[256],ix3[256],ix5[256],ix6[256];
 for(int i=0;i<256;i++){if(pc(i)==2){ix2[i]=s2.size();s2.push_back(i);}if(pc(i)==3){ix3[i]=s3.size();s3.push_back(i);}if(pc(i)==5){ix5[i]=s5.size();s5.push_back(i);}if(pc(i)==6){ix6[i]=s6.size();s6.push_back(i);}}
 const int n=25088,w=(n+63)/64; vector<int>owner(n,-1),original,pivots;
 vector<vector<U>>basis1,basis2; basis1.reserve(n);basis2.reserve(n);
 size_t nnz=0;
 for(int ri=0;ri<n;ri++){
  int d=ri%16,z=ri/16,L=s6[z%28],K=s3[z/28];vector<U>one(w),two(mod==3?w:0);
  for(int a=0;a<8;a++)if(K>>a&1)for(int b=0;b<8;b++)if(L>>b&1){
   int I=K^(1<<a),J=L^(1<<b),sign=(pc(I&((1<<a)-1))+pc(J&((1<<b)-1)))%2?-1:1;
   for(int c=0;c<16;c++){
    int v=(sign*C[a][b][c][d]%mod+mod)%mod;if(!v)continue;
    int ci=16*(56*ix2[I]+ix5[J])+c;U bit=U(1)<<(ci%64);
    if(v==1)one[ci/64]|=bit;else two[ci/64]|=bit;nnz++;
   }
  }
  int lo=0;while(true){
   while(lo<w&&(one[lo]|(mod==3?two[lo]:0))==0)lo++;if(lo==w)break;
   int p=64*lo+__builtin_ctzll(one[lo]|(mod==3?two[lo]:0));int oi=owner[p];
   if(oi<0){
    if(mod==3&&(two[lo]>>(p%64)&1))one.swap(two);
    owner[p]=basis1.size();basis1.push_back(move(one));if(mod==3)basis2.push_back(move(two));original.push_back(ri);pivots.push_back(p);break;
   }
   const auto&u=basis1[oi];
   if(mod==2){for(int k=lo;k<w;k++)one[k]^=u[k];}
   else{
    bool subtract=bool(one[lo]>>(p%64)&1);const auto&v=basis2[oi];
    for(int k=lo;k<w;k++){
     U a1=one[k],a2=two[k],b1=subtract?v[k]:u[k],b2=subtract?u[k]:v[k];
     U an=~(a1|a2),bn=~(b1|b2);
     one[k]=(a1&bn)|(b1&an)|(a2&b2);two[k]=(a2&bn)|(b2&an)|(a1&b1);
    }
   }
  }
 }
 cout << (det?"determinant":"permanent") << " F" << mod
      << " coefficients " << coeffnnz << " rank " << original.size()
      << " cost 441 bound " << (original.size()+440)/441 << endl;
 const int expected=mode=="zero"?0:mode=="pure"?441:(mod==3&&det)?22560:22666;
 const int expected_coeff=mode=="zero"?0:mode=="pure"?1:mod==2?4444:det?5040:6144;
 assert((int)original.size()==expected);assert(coeffnnz==expected_coeff);
 assert(original.size()==pivots.size());
 for(size_t i=0;i<original.size();i++){assert(original[i]>=0&&original[i]<n);assert(pivots[i]>=0&&pivots[i]<n);if(i)assert(original[i]>original[i-1]);}
 vector<int> sorted=pivots;sort(sorted.begin(),sorted.end());assert(adjacent_find(sorted.begin(),sorted.end())==sorted.end());
 if(mode=="full"){assert(original.size()>51*441);assert(original.size()<=22680);}
 if(mode=="pure")assert(nnz==441);
 ofstream out(argv[4]);if(!out)throw runtime_error("cannot create receipt");
 out<<"{\n  \"status\": \"PASS\",\n  \"kind\": \""<<kind<<"\",\n  \"mode\": \""<<mode<<"\",\n  \"prime\": "<<mod<<",\n  \"dimension\": "<<n<<",\n  \"coefficient_nonzeros\": "<<coeffnnz<<",\n  \"matrix_nonzeros\": "<<nnz<<",\n  \"rank\": "<<original.size()<<",\n  \"pure_cost\": 441,\n  \"bound\": "<<(original.size()+440)/441<<",\n  \"original_rows\": [";
 for(size_t i=0;i<original.size();i++){if(i)out<<",";out<<original[i];}
 out<<"],\n  \"pivot_columns\": [";for(size_t i=0;i<pivots.size();i++){if(i)out<<",";out<<pivots[i];}out<<"]\n}\n";
 if(!out)throw runtime_error("receipt write failed");
}
