#!/usr/bin/env python3
"""Standalone all-characteristic double-Koszul certificate.

Audited adaptation of the supplied SER_COMPLEXITY_II_ALGEBRAIC_P01_integral.py
(original SHA256 b1c722989b99af2f9aca5654005984ff5f43ead3967177e2afd6b080933050f1).
The optimized integral Schur elimination and binary minor selection retain that
provenance. New checks reconstruct the tensor in two integer ways, verify every
complementary block by signed transpose, and save exact minors, determinants,
gcds, prime ranks, growth bounds, and structured assertions. No input data files.
"""
import argparse
import hashlib
import itertools as it
import json
import math
from pathlib import Path
import platform
import sys
import time
import numpy as np
import flint
from flint import fmpz_mat, nmod_mat

if not __debug__:
    raise RuntimeError('Assertions are part of the certificate; do not use python -O.')


def prime_factors(n):
    out, p = [], 2
    while p*p <= n:
        if n % p == 0:
            out.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        out.append(n)
    return out


def parity(p):
    return (-1)**sum(p[i] > p[j] for i in range(len(p)) for j in range(i+1, len(p)))


def coefficients(kind):
    P = np.zeros((7, 16), dtype=np.int64)
    Q = P.copy()
    P[:3,:8] = [[1,0,1,1,1,1,0,0],[0,0,0,1,1,0,0,1],[0,0,1,1,0,0,0,1]]
    Q[:3,:8] = [[0,1,0,0,0,1,0,0],[1,1,1,1,1,0,1,0],[1,1,0,1,0,1,1,1]]
    P[3:5,8:12] = [[1,1,0,1],[0,1,0,1]]
    Q[3:5,8:12] = [[0,1,0,0],[1,1,1,1]]
    P[5:7,12:16] = [[0,1,1,1],[0,0,0,1]]
    Q[5:7,12:16] = [[1,0,1,0],[1,0,0,1]]
    C = np.zeros((7,7,16,16), dtype=np.int64)
    for rs in it.permutations(range(4)):
        for cs in it.permutations(range(4)):
            a,b,c,d = (4*rs[i]+cs[i] for i in range(4))
            C[:,:,c,d] += np.outer(P[:,a],Q[:,b])*(parity(rs)*parity(cs) if kind=='determinant' else 1)
    D = np.zeros_like(C)
    # Second construction: fix the two last cells and complete the permutation.
    for c in range(16):
        for d in range(16):
            if c//4 == d//4 or c%4 == d%4:
                continue
            rr = [i for i in range(4) if i not in (c//4,d//4)]
            cc = [i for i in range(4) if i not in (c%4,d%4)]
            for i,j in it.product(range(2),repeat=2):
                a,b = 4*rr[i]+cc[j], 4*rr[1-i]+cc[1-j]
                pi = [0]*4
                for x in (a,b,c,d):
                    pi[x//4] = x%4
                D[:,:,c,d] += np.outer(P[:,a],Q[:,b])*(parity(pi) if kind=='determinant' else 1)
    assert np.array_equal(C,D)
    assert np.array_equal(C,C.transpose(0,1,3,2))
    assert int(nmod_mat(P.tolist(),2).rank()) == 7
    assert int(nmod_mat(Q.tolist(),2).rank()) == 7
    return C


S3 = list(it.combinations(range(7),3))
S4 = list(it.combinations(range(7),4))
I3 = {s:i for i,s in enumerate(S3)}
I4 = {s:i for i,s in enumerate(S4)}
WG = [0,0,0,1,1,2,2]
VC = [0]*8+[1]*4+[2]*4

def wt(s):
    return tuple(sum(WG[x]==g for x in s) for g in range(3))

def complement(s):
    return tuple(i for i in range(7) if i not in s)

def exterior_pair_sign(s):
    return parity(s+complement(s))


def degrees_and_indices():
    rows,cols = {},{}
    for c in range(16):
        for i,I in enumerate(S3):
            for j,J in enumerate(S3):
                w = tuple(wt(I)[g]+wt(J)[g]-(VC[c]==g) for g in range(3))
                cols.setdefault(w,[]).append((c,i,j))
        for i,I in enumerate(S4):
            for j,J in enumerate(S4):
                w = tuple(wt(I)[g]+wt(J)[g]+(VC[c]==g)-(2 if g==0 else 1) for g in range(3))
                rows.setdefault(w,[]).append((c,i,j))
    assert sum(map(len,rows.values())) == sum(map(len,cols.values())) == 19600
    degrees = sorted(rows.keys() & cols.keys())
    assert len(degrees) == 30
    assert sum(len(rows[w]) for w in degrees) == 19592
    assert sum(len(cols[w]) for w in degrees) == 19592
    assert [tuple(x-y for x,y in zip((4,3,3),w)) for w in degrees] == degrees[::-1]
    return degrees,rows,cols


def block(C,rr,cc):
    ridx = {x:i for i,x in enumerate(rr)}
    A = np.zeros((len(rr),len(cc)),dtype=np.int64)
    for j,(c,i,k) in enumerate(cc):
        I,J = S3[i],S3[k]
        for a in range(7):
            if a in I:
                continue
            x = I4[tuple(sorted(I+(a,)))]
            sa = (-1)**sum(z<a for z in I)
            for b in range(7):
                if b in J:
                    continue
                y = I4[tuple(sorted(J+(b,)))]
                sb = (-1)**sum(z<b for z in J)
                for d in np.flatnonzero(C[a,b,c,:]):
                    key = (int(d),x,y)
                    assert key in ridx
                    A[ridx[key],j] += sa*sb*C[a,b,c,d]
    return A


def verify_complement(A,B,rr,cc,rr2,cc2):
    ridx,cidx = {x:i for i,x in enumerate(rr2)}, {x:i for i,x in enumerate(cc2)}
    rp = [ridx[(c,I4[complement(S3[i])],I4[complement(S3[j])])] for c,i,j in cc]
    cp = [cidx[(d,I3[complement(S4[i])],I3[complement(S4[j])])] for d,i,j in rr]
    sc = np.array([exterior_pair_sign(S3[i])*exterior_pair_sign(S3[j]) for c,i,j in cc],dtype=np.int64)
    sr = np.array([exterior_pair_sign(complement(S4[i]))*exterior_pair_sign(complement(S4[j])) for d,i,j in rr],dtype=np.int64)
    assert np.array_equal(B[np.ix_(rp,cp)],sc[:,None]*A.T*sr[None,:])


def certify_block(source):
    shape = list(source.shape)
    initial_nonzeros = int(np.count_nonzero(source))
    A = source[np.any(source,axis=1)][:,np.any(source,axis=0)].copy()
    n,m = A.shape
    u = 0
    maxabs = int(np.max(np.abs(A))) if A.size else 0
    largest_update_bound = maxabs
    while n and m:
        view = A[:n,:m]
        units = np.abs(view)==1
        if not np.any(units):
            break
        # All entries stay below 2^40; these sums have < 2^12 terms.
        assert maxabs < 2**40 and max(n,m) < 2**12
        rn = np.sum(np.abs(view),axis=1)
        eligible = np.flatnonzero(np.any(units,axis=1))
        r = int(eligible[np.argmin(rn[eligible])])
        cs = np.flatnonzero(units[r])
        cn = np.sum(np.abs(view[:,cs]),axis=0)
        c = int(cs[np.argmin(cn)])
        eps = int(A[r,c])
        assert abs(eps)==1
        bound = maxabs+int(np.max(np.abs(A[:n,c])))*int(np.max(np.abs(A[r,:m])))
        if bound >= 2**40:
            break
        largest_update_bound = max(largest_update_bound,bound)
        A[[r,n-1],:m] = A[[n-1,r],:m]
        A[:n,[c,m-1]] = A[:n,[m-1,c]]
        n-=1; m-=1; u+=1
        ir,ic = np.flatnonzero(A[:n,m]),np.flatnonzero(A[n,:m])
        if len(ir) and len(ic):
            lv,rv = A[ir,m].copy(),A[n,ic].copy()
            loc = np.ix_(ir,ic)
            A[loc] -= eps*lv[:,None]*rv[None,:]
            maxabs = max(maxabs,int(np.max(np.abs(A[loc]))))
            assert maxabs <= largest_update_bound < 2**40
    R = A[:n,:m]
    R = R[np.any(R,axis=1)][:,np.any(R,axis=0)]
    gcd,exceptional,r2 = 0,{},0
    minors = []
    if R.size:
        for attempt in range(8):
            co,ro = list(range(R.shape[1])),list(range(R.shape[0]))
            if attempt%2:
                ro.reverse()
            shift = (attempt//2)*max(1,R.shape[1]//4)
            co = co[shift:]+co[:shift]
            bdict,rs,cs = {},[],[]
            packed = np.packbits((R[:,co]%2).astype(np.uint8),axis=1,bitorder='little')
            for ri in ro:
                bits = int.from_bytes(packed[ri].tobytes(),'little')
                while bits:
                    p = (bits&-bits).bit_length()-1
                    if p in bdict:
                        bits ^= bdict[p]
                    else:
                        bdict[p]=bits;rs.append(ri);cs.append(co[p]);break
            if attempt==0:
                r2 = len(rs)
            assert len(rs)==r2
            d = int(fmpz_mat(R[np.ix_(rs,cs)].tolist()).det())
            assert d%2==1
            minors.append({'attempt':attempt,'rows':rs,'columns':cs,'determinant':str(d)})
            gcd = math.gcd(gcd,abs(d))
            if gcd==1 or (attempt>=2 and gcd<1000000):
                break
        # Independent library confirmation of the binary residual rank.
        assert int(nmod_mat((R%2).tolist(),2).rank()) == r2
        for p in prime_factors(gcd):
            exceptional[p] = int(nmod_mat((R%p).tolist(),p).rank())
        extra = min([r2]+list(exceptional.values()))
    else:
        extra = 0
    return {'shape':shape,'initial_nonzeros':initial_nonzeros,'unit_pivots':u,
            'residual_shape':list(R.shape),'residual_binary_rank':r2,
            'minor_gcd':gcd,'selected_minors':minors,'exceptional_ranks':exceptional,
            'all_characteristic_rank':u+extra,'maximum_absolute_entry':maxabs,
            'largest_update_bound':largest_update_bound}


def self_tests():
    examples = [([[0,0],[0,0]],0), ([[1,2],[3,6]],1),
                ([[3,0],[0,5]],1), ([[2,0],[0,2]],0), ([[1,1],[0,1]],2)]
    out=[]
    for A,expected in examples:
        result=certify_block(np.array(A,dtype=np.int64))
        assert result['all_characteristic_rank']==expected
        out.append({'matrix':A,'expected':expected,'actual':result['all_characteristic_rank']})
    # An odd determinant is not a uniform rank certificate: rank drops at 3 and 5.
    ex=certify_block(np.array([[3,0],[0,5]],dtype=np.int64))
    assert ex['minor_gcd']==15 and ex['exceptional_ranks']=={3:1,5:1}
    return out


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('kind',choices=['determinant','permanent'])
    ap.add_argument('output',type=Path)
    args=ap.parse_args()
    started=time.perf_counter()
    controls=self_tests()
    C=coefficients(args.kind)
    degrees,rows,cols=degrees_and_indices()
    blocks=[]
    for bi,w in enumerate(degrees[:15]):
        opposite=tuple(x-y for x,y in zip((4,3,3),w))
        A=block(C,rows[w],cols[w]); B=block(C,rows[opposite],cols[opposite])
        verify_complement(A,B,rows[w],cols[w],rows[opposite],cols[opposite])
        del B
        cert=certify_block(A)
        cert.update({'index':bi,'degree':list(w),'paired_degree':list(opposite),'signed_transpose_verified':True})
        blocks.append(cert)
        print(bi,w,cert['unit_pivots'],cert['residual_binary_rank'],cert['minor_gcd'],cert['exceptional_ranks'],cert['all_characteristic_rank'],flush=True)
    total=2*sum(c['all_characteristic_rank'] for c in blocks)
    assert total==(17348 if args.kind=='determinant' else 17352)
    assert total > 43*400 and not total > 44*400
    result={'status':'PASS','kind':args.kind,'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            'python':platform.python_version(),'numpy':np.__version__,'python_flint':flint.__version__,
            'coefficient_generators_agree_over_integers':True,'pure_cost':400,'uniform_rank':total,
            'bound':(total+399)//400,'self_tests':controls,'blocks':blocks,'elapsed_seconds':time.perf_counter()-started}
    args.output.write_text(json.dumps(result,indent=2)+'\n')
    print(args.kind,'uniform rank',total,'cost 400 bound',result['bound'],flush=True)

if __name__=='__main__':
    main()
