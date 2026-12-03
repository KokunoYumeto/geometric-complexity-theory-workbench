"""Degrees of the invariants C_{p-1,n}(H^h F^j) that do not vanish on the Fermat form X_1^D+...+X_n^D: p prime, n(D-2)h + Dj = p-1, nj < p; degree n(nh+j).
Claude Opus 5.5 at effort max, 1 December 2026. Prints the least such degree divided by n^2 and by n^3/gcd(n,D)."""
from math import gcd
from sympy import isprime, primerange, binomial
def least(n, D, pmax):
    best = None
    for p in primerange(3, pmax):
        for j in range(0, (p-1)//n + 1):
            r = p-1-D*j
            if r < 0: break
            if r % (n*(D-2)) == 0:
                h = r//(n*(D-2)); d = n*(n*h+j)
                if best is None or d < best[0]: best = (d, p, h, j)
        if best and n*(p-1)*(1-2.0/n)/(D-2) > best[0]: break
    return best
def lower(n, D):
    k = 1
    while 2*n*k > binomial(2*D*k, D): k += 1
    return 2*n*k
for D in (3, 5):
    print("D =", D)
    for n in [2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,20,21,30,33,50,55,56,100,101,102,150,200,300,500,1000,1001]:
        b = least(n, D, 4*n*n*(D-2)+200)
        print(n, "least degree", b, "lower bound", lower(n, D), "d/n^2 = %.2f" % (b[0]/n**2), "2n" if 2*n <= binomial(2*D, D) else "")
