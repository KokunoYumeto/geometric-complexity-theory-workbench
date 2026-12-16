from math import comb
from itertools import combinations as choose,product
from functools import lru_cache
def rank(rows):
    basis={}
    for v in rows:
        while v:
            lead=v.bit_length()
            if lead not in basis:
                basis[lead]=v
                break
            v ^=basis[lead]
    return len(basis)
@lru_cache(None)
def classes(r):
    S=[sum(1<<j for j in c)for c in choose(range(2*r),r)]
    return [[sum(1<<j for j,V in enumerate(S) if (U&V).bit_count()==h)for h in range(r+1)] for U in S]
@lru_cache(None)
def block(a):
    cols=[m for m in range(len(a)) if sum(x*comb(m,i)for i,x in enumerate(a))%2]
    return rank(sum(row[j]for j in cols)for row in classes(len(a)-1))
def cost(a):
    n=len(a)-1
    return sum(comb(2*n,k)*comb(2*n-k,k)*block(a[k:]) for k in range(n+1))
def minor(n):
    from itertools import permutations
    sz=2*n;sets=list(choose(range(sz),n))
    for a,b,c,d in product(sets,repeat=4):
        rows=a+c;cols=d+b;poly=0
        for perm in permutations(range(sz)):
            if all(rows[j]==cols[perm[j]]for j in range(sz)):
                poly ^= 1<<sum(perm[j]>=n for j in range(n))
        A,B,C,D=map(set,(a,b,c,d))
        blockpoly=sum((comb(len(A&C),j)%2)<<(len(A-D)+j)for j in range(n+1)) if A-D==B-C and D-A==C-B else 0
        assert poly==blockpoly
    return len(sets)**4
def multiply(k,pair_degrees):
    masks=[sum(3<<(2*j)for j in C)for d in pair_degrees for C in choose(range(k),d)]
    return rank(sum(1<<(a|b) for b in masks if not a&b) for a in range(1<<(2*k)))
def test():
    out=[]
    for n in range(1,7):
        row=[]
        for a in product(range(2),repeat=n+1):
            u,v=cost(a),cost(tuple(1-x for x in a[::-1]))
            row.append((u+v,u,v,''.join(map(str,a))))
        out.append(min(row))
    print('costs',out,'minor comparisons',minor(1),minor(2),'ranks',multiply(3,[2]),multiply(5,[3,4]))
if __name__=='__main__':test()
