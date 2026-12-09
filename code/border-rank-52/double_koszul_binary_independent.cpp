// Independent reconstruction of the displayed 8-by-8 projected double
// Koszul map.  No supplied source, saved matrix, or saved pivots are read.
// Subsets are in lexicographic combination order. Rows are reduced from
// last to first, using their highest surviving column as pivot; these
// conventions differ from the supplied modular verifier.
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

using Word = std::uint64_t;
using Bits = std::vector<Word>;
const std::array<unsigned,16> P={57,145,132,247,68,148,232,99,43,36,135,45,76,159,53,221};
const std::array<unsigned,16> Q={51,126,83,8,36,191,111,107,169,166,132,207,254,230,21,110};

std::vector<unsigned> subsets(int size) {
    std::vector<unsigned> answer;
    auto visit=[&](auto&& self,int start,int remaining,unsigned mask)->void {
        if(!remaining) { answer.push_back(mask); return; }
        for(int i=start;i<=8-remaining;++i) self(self,i+1,remaining-1,mask|(1U<<i));
    };
    visit(visit,0,size,0);
    return answer;
}

struct Certificate { std::vector<int> rows,columns; };
Certificate eliminate(std::vector<Bits>& matrix,int n) {
    std::vector<int> owner(n,-1);
    Certificate result;
    for(int row=int(matrix.size())-1;row>=0;--row) {
        Bits& current=matrix[row];
        int block=int(current.size())-1;
        while(block>=0) {
            while(block>=0 && current[block]==0) --block;
            if(block<0) break;
            int pivot=64*block+63-__builtin_clzll(current[block]);
            if(pivot>=n) throw std::runtime_error("padding bit set");
            if(owner[pivot]<0) {
                owner[pivot]=row; result.rows.push_back(row);
                result.columns.push_back(pivot); break;
            }
            const Bits& previous=matrix[owner[pivot]];
            for(int j=0;j<=block;++j) current[j]^=previous[j];
        }
    }
    return result;
}

void json_list(std::ostream& out,const std::vector<int>& values) {
    out<<'[';
    for(std::size_t i=0;i<values.size();++i) { if(i)out<<',';out<<values[i]; }
    out<<']';
}

int main(int argc,char** argv) {
    if(argc!=3) throw std::runtime_error("usage: binary_map full|pure|zero receipt.json");
    const std::string mode=argv[1];
    if(mode!="full" && mode!="pure" && mode!="zero") throw std::runtime_error("unknown mode");
    // C[d][c] is the 64-bit support of (a,b), encoded at 8*a+b.
    std::array<std::array<Word,16>,16> C{};
    int terms=0;
    if(mode=="full") {
        std::array<int,4> rows={0,1,2,3};
        do {
            std::array<int,4> columns={0,1,2,3};
            do {
                int x=4*rows[0]+columns[0],y=4*rows[1]+columns[1];
                int c=4*rows[2]+columns[2],d=4*rows[3]+columns[3];
                for(int a=0;a<8;++a) if((P[x]>>a)&1U)
                    for(int b=0;b<8;++b) if((Q[y]>>b)&1U)
                        C[d][c]^=Word(1)<<(8*a+b);
                ++terms;
            } while(std::next_permutation(columns.begin(),columns.end()));
        } while(std::next_permutation(rows.begin(),rows.end()));
    } else if(mode=="pure") {
        // A single pure tensor a_0 tensor b_0 tensor x_0 tensor x_0.
        C[0][0]=1;
        terms=1;
    }
    const auto sourceA=subsets(2),sourceB=subsets(5),targetA=subsets(3),targetB=subsets(6);
    std::array<int,256> targetAIndex{},targetBIndex{};
    for(int i=0;i<int(targetA.size());++i) targetAIndex[targetA[i]]=i;
    for(int i=0;i<int(targetB.size());++i) targetBIndex[targetB[i]]=i;
    const int n=int(sourceA.size()*sourceB.size()*16);
    if(n!=int(targetA.size()*targetB.size()*16)) throw std::runtime_error("not square");
    std::vector<Bits> matrix(n,Bits((n+63)/64));
    std::uint64_t matrixNonzeros=0; int coefficientNonzeros=0;
    for(const auto& row:C)for(Word x:row)coefficientNonzeros+=__builtin_popcountll(x);
    // Generate by source columns, in contrast with the supplied row generator.
    for(int ia=0;ia<int(sourceA.size());++ia)for(int ib=0;ib<int(sourceB.size());++ib) {
        unsigned I=sourceA[ia],J=sourceB[ib];
        for(int c=0;c<16;++c) {
            int column=(ia*int(sourceB.size())+ib)*16+c;
            for(int d=0;d<16;++d) {
                Word coefficients=C[d][c];
                while(coefficients) {
                    int index=__builtin_ctzll(coefficients);coefficients&=coefficients-1;
                    int a=index/8,b=index%8;
                    if(((I>>a)&1U)||((J>>b)&1U))continue;
                    int row=(targetAIndex[I|(1U<<a)]*int(targetB.size())+targetBIndex[J|(1U<<b)])*16+d;
                    matrix[row][column/64]^=Word(1)<<(column%64);
                    ++matrixNonzeros;
                }
            }
        }
    }
    auto certificate=eliminate(matrix,n);
    std::ofstream out(argv[2]);
    if(!out)throw std::runtime_error("cannot create receipt");
    out<<"{\n\"mode\":\""<<mode<<"\",\"field\":2,\"dimension\":"<<n
       <<",\"input_terms\":"<<terms<<",\"coefficient_nonzeros\":"<<coefficientNonzeros
       <<",\"matrix_nonzeros\":"<<matrixNonzeros<<",\"rank\":"<<certificate.rows.size()
       <<",\"pure_cost\":441,\"bound\":"<<(certificate.rows.size()+440)/441<<",\n\"independent_original_rows\":";
    json_list(out,certificate.rows);out<<",\n\"pivot_columns\":";json_list(out,certificate.columns);out<<"\n}\n";
    std::cout<<mode<<" rank "<<certificate.rows.size()<<" coefficient_nonzeros "<<coefficientNonzeros
             <<" matrix_nonzeros "<<matrixNonzeros<<" bound "<<(certificate.rows.size()+440)/441<<'\n';
}
