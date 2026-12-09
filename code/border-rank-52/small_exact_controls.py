#!/usr/bin/env python3
"""Independent exact finite controls for the double-Koszul bound paper.

No input manuscript, supplied program, or saved result is read.  The
projection constants and selected small minors are transcribed from the
mathematical statement.  Output is written beside this program.
"""
from collections import Counter
from itertools import combinations, permutations, product
from math import comb
from pathlib import Path
import hashlib
import json
import platform

from flint import nmod_mat
import flint

P = (57,145,132,247,68,148,232,99,43,36,135,45,76,159,53,221)
Q = (51,126,83,8,36,191,111,107,169,166,132,207,254,230,21,110)
SMALL_P = (1,1,4,7,4,4,0,3,3,4,7,5,4,7,5,5)
D_ROWS = (0,1,2,3,5,6,7,8,9,12,13,18,19,21,25,36)
G_ROWS = (0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,18,19,20,21,22,23,
          24,25,26,28,29,30,32,36,37,38,39,40,41,42,43,44,45,48,49,
          54,55,57,61,72,73)


def parity(p):
    return -1 if sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))%2 else 1


def coefficient(cells, determinant=False):
    rows=[x//4 for x in cells]; columns=[x%4 for x in cells]
    if len(set(rows))<4 or len(set(columns))<4:
        return 0
    return parity(rows)*parity(columns) if determinant else 1


def projected_by_permutations(determinant):
    result=Counter()
    for rows in permutations(range(4)):
        for columns in permutations(range(4)):
            x,y,c,d=[4*r+s for r,s in zip(rows,columns)]
            sign=parity(rows)*parity(columns) if determinant else 1
            for a,b in product(range(8),repeat=2):
                result[a,b,c,d]+=sign*((P[x]>>a)&1)*((Q[y]>>b)&1)
    return result


def projected_by_completion(determinant):
    result=Counter()
    for c,d in product(range(16),repeat=2):
        if c//4==d//4 or c%4==d%4:
            continue
        rows=[r for r in range(4) if r not in (c//4,d//4)]
        columns=[s for s in range(4) if s not in (c%4,d%4)]
        for r,s in product(range(2),repeat=2):
            x=4*rows[r]+columns[s]
            y=4*rows[1-r]+columns[1-s]
            sign=coefficient((x,y,c,d),determinant)
            for a,b in product(range(8),repeat=2):
                result[a,b,c,d]+=sign*((P[x]>>a)&1)*((Q[y]>>b)&1)
    return result


def binary_rank(matrix):
    pivots={}
    for row in matrix:
        value=sum((x%2)<<i for i,x in enumerate(row))
        while value:
            pivot=value.bit_length()-1
            if pivot in pivots:
                value^=pivots[pivot]
            else:
                pivots[pivot]=value
                break
    return len(pivots)


def small_minors():
    pairs=list(combinations(range(4),2))
    rectangles=list(product(pairs,pairs))
    s={}
    for a,c,h in product(range(3),range(16),range(36)):
        (r,t),(u,v)=rectangles[h]
        y,z=4*r+u,4*t+v
        s[a,c,h]=sum(((SMALL_P[x]>>a)&1)*coefficient((x,c,y,z)) for x in range(16))%2
    D=[[s[a,c,h] for c in range(16)] for a in range(3) for h in range(36)]
    G=[[(int(j==b)*s[a,c,h]+int(j==a)*s[b,c,h])%2
        for j in range(3) for c in range(16)]
       for a,b in combinations(range(3),2) for h in range(36)]
    dm=[[D[i][j] for j in range(16)] for i in D_ROWS]
    gm=[[G[i][j] for j in range(1,48)] for i in G_ROWS]
    assert binary_rank(D)==nmod_mat(D,2).rank()==16
    assert binary_rank(G)==nmod_mat(G,2).rank()==47
    assert int(nmod_mat(dm,2).det())==int(nmod_mat(gm,2).det())==1
    damaged=[row[:] for row in dm];damaged[0]=[0]*16
    assert int(nmod_mat(damaged,2).det())==0
    # The coevaluation vector gives a structurally forced kernel vector.
    coev=[(SMALL_P[c]>>a)&1 for a in range(3) for c in range(16)]
    assert any(coev) and all(sum(x*y for x,y in zip(row,coev))%2==0 for row in G)
    return dict(D=D,G=G,D_selected_rows=D_ROWS,G_selected_rows=G_ROWS,
                G_selected_columns=list(range(1,48)),D_rank=16,G_rank=47,
                D_minor_mod2=1,G_minor_mod2=1,zeroed_row_minor_mod2=0,
                coevaluation_kernel=coev)


def bitplane_control():
    records=[]
    mask=1
    for a,b in product(range(3),repeat=2):
        a1,a2=int(a==1),int(a==2)
        b1,b2=int(b==1),int(b==2)
        an=(~(a1|a2))&mask;bn=(~(b1|b2))&mask
        one=(a1&bn)|(b1&an)|(a2&b2)
        two=(a2&bn)|(b2&an)|(a1&b1)
        assert not(one&two)
        actual=one+2*two
        assert actual==(a+b)%3
        records.append([a,b,actual])
    return records


def main():
    projections={}
    for determinant in (False,True):
        first=projected_by_permutations(determinant)
        second=projected_by_completion(determinant)
        assert all(first[key]==second[key] for key in set(first)|set(second))
        projections[determinant]=first
    assert all(projections[False][key]%2==projections[True][key]%2 for key in set(projections[False])|set(projections[True]))
    assert any(projections[False][key]%3!=projections[True][key]%3 for key in projections[False])
    counts={f'{name}_mod{p}':sum(v%p!=0 for v in projections[determinant].values())
            for determinant,name in ((False,'permanent'),(True,'determinant')) for p in (2,3)}
    assert counts==dict(permanent_mod2=4444,permanent_mod3=6144,determinant_mod2=4444,determinant_mod3=5040)
    ceilings=[]
    for p,q in ((2,5),(3,4)):
        n=16*comb(8,p)*comb(8,q)
        forced=comb(8,p-1)*comb(8,q)+comb(8,p)*comb(8,q-1)
        cost=comb(7,p)*comb(7,q)
        ceiling=n-forced
        ceilings.append(dict(p=p,q=q,dimension=n,pure_cost=cost,
                             symmetry_rank_ceiling=ceiling,largest_bound=(ceiling+cost-1)//cost))
    assert ceilings[0]['symmetry_rank_ceiling']==22680 and ceilings[0]['largest_bound']==52
    assert ceilings[1]['symmetry_rank_ceiling']==57624 and ceilings[1]['largest_bound']==48
    assert 22666>51*441 and 22560>51*441
    assert not 22680>52*441  # The format cannot certify a bound of 53.
    propagation={}
    for seed in (44,52):
        bounds={2:4,3:16,4:seed}
        for n in range(5,13):
            bounds[n]=comb(n,n//2)**2+bounds[(n+1)//2]-1
        propagation[str(seed)]={str(n):bounds[n] for n in range(5,13)}
    assert list(propagation['52'].values())==[115,415,1276,4951,15990,63618,213858,854190]
    assert propagation['44']['7']==1268 and propagation['44']['8']==4943
    direct_four_seed={str(seed):{str(n):comb(n,4)**2-1+seed for n in range(4,13)} for seed in (44,52)}
    assert direct_four_seed['52']['4']==52 and direct_four_seed['44']['4']==44
    assert direct_four_seed['52']['7']==1276 and direct_four_seed['44']['7']==1268
    assert direct_four_seed['52']['8']==4951 and direct_four_seed['44']['8']==4943
    assert comb(7,4)**2-1+52==1276
    assert comb(8,4)**2-1+52==4951
    assert nmod_mat([[(P[x]>>a)&1 for x in range(16)] for a in range(8)],2).rank()==8
    assert nmod_mat([[(Q[x]>>a)&1 for x in range(16)] for a in range(8)],2).rank()==8
    result=dict(status='PASS',python=platform.python_version(),python_flint=flint.__version__,
                source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                projected_nonzeros=counts,bitplane_addition=bitplane_control(),
                small_minors=small_minors(),ceilings=ceilings,propagation=propagation,direct_four_seed=direct_four_seed,
                nine_dimensional=dict(rank_ceiling=comb(9,2)*(36*comb(9,2)-16*9+1),pure_cost=784,largest_bound=53),
                negative_controls=dict(zeroed_minor_rejected=True,signs_distinct_mod3=True,bound53_rejected=True))
    import sys
    path=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('small_exact_results.json')
    path.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k not in ('small_minors','bitplane_addition')},indent=2))


if __name__=='__main__':
    main()
