r"""Independent checks of the finite inputs of "Multiplicity obstructions for the padded permanent from four variables" (written from the statements by Claude Opus 5.5
at effort max, fork 2, 1 December 2026; none of the run's programs was used). Modular ranks are lower bounds for ranks in characteristic zero. Needs numpy and numba.
usage: python -I -B fork2_gct_padded_check.py [--fast]"""
import itertools
import random
import re
import sys
import time
from fractions import Fraction as Fr
from math import comb, factorial, isqrt, prod

import numpy as np
from numba import njit, prange

sys.stdout.reconfigure(encoding="utf-8")
random.seed(20261201)
rng = np.random.default_rng(20261201)
FAST = "--fast" in sys.argv
PR = 2147483629          # a prime below 2^31
N = [0]
T0 = time.time()


def ok(name, cond):
    N[0] += 1
    print(("PASS " if cond else "FAIL ") + name + "  [%.0f s]" % (time.time() - T0), flush=True)
    assert cond, name


def is_prime(n):
    return n > 1 and all(n % k for k in range(2, isqrt(n) + 1))


assert is_prime(PR)


@njit(cache=False)
def powmod(a, e, p):
    r = 1
    a %= p
    while e:
        if e & 1:
            r = r * a % p
        a = a * a % p
        e >>= 1
    return r


@njit(parallel=True, cache=False)
def rank_mod(M, p):
    """rank of an integer matrix modulo p (the array is overwritten); entries in [0, p), p < 2^31"""
    n, m = M.shape
    rk = 0
    for j in range(m):
        piv = -1
        for i in range(rk, n):
            if M[i, j] != 0:
                piv = i
                break
        if piv < 0:
            continue
        if piv != rk:
            for k in range(j, m):
                t = M[rk, k]
                M[rk, k] = M[piv, k]
                M[piv, k] = t
        inv = powmod(M[rk, j], p - 2, p)
        for k in range(j, m):
            M[rk, k] = M[rk, k] * inv % p
        for i in prange(rk + 1, n):
            f = M[i, j]
            if f != 0:
                for k in range(j, m):
                    M[i, k] = (M[i, k] - f * M[rk, k]) % p
        rk += 1
        if rk == n:
            break
    return rk


@njit(cache=False)
def grad_perm(A, m, p, F, B, G):
    """all complementary permanents of A modulo p, by a forward and a backward pass over subsets of columns"""
    full = 1 << m
    F[0] = 1
    for S in range(1, full):
        F[S] = 0
        B[S] = 0
    cnt = 0
    for S in range(1, full):
        r = 0
        s = S
        while s:
            s &= s - 1
            r += 1
        t = 0
        for j in range(m):
            if S >> j & 1:
                t = (t + A[r - 1, j] * F[S ^ (1 << j)]) % p
        F[S] = t
    for i in range(m):
        for j in range(m):
            G[i, j] = 0
    B[0] = 0
    B[full - 1] = 1
    for S in range(full - 1, 0, -1):
        b = B[S]
        if b == 0:
            continue
        r = 0
        s = S
        while s:
            s &= s - 1
            r += 1
        for j in range(m):
            if S >> j & 1:
                S2 = S ^ (1 << j)
                B[S2] = (B[S2] + b * A[r - 1, j]) % p
                G[r - 1, j] = (G[r - 1, j] + b * F[S2]) % p
    return F[full - 1]


@njit(parallel=True, cache=False)
def jac_rows(L, pts, m, p):
    """rows x_k G_ij(L(x)) for the points x"""
    n = pts.shape[0]
    out = np.zeros((n, 4 * m * m), dtype=np.int64)
    for t in prange(n):
        A = np.zeros((m, m), dtype=np.int64)
        for i in range(m):
            for j in range(m):
                s = 0
                for k in range(4):
                    s = (s + L[i, j, k] * pts[t, k]) % p
                A[i, j] = s
        F = np.zeros(1 << m, dtype=np.int64)
        B = np.zeros(1 << m, dtype=np.int64)
        G = np.zeros((m, m), dtype=np.int64)
        grad_perm(A, m, p, F, B, G)
        for i in range(m):
            for j in range(m):
                for k in range(4):
                    out[t, 4 * (m * i + j) + k] = pts[t, k] * G[i, j] % p
    return out


# 1. the dimensions c_m (Theorem 1.2), by the rank of the differential at a random pencil, for m up to 17
def c_formula(m):
    return min(comb(m + 3, 3), 4 * m * m - 2 * m + 2)


got = {}
for m in range(1, 14 if FAST else 18):
    L = rng.integers(0, PR, size=(m, m, 4), dtype=np.int64)
    n = min(comb(m + 3, 3), 4 * m * m) + 12
    pts = rng.integers(0, PR, size=(n, 4), dtype=np.int64)
    got[m] = rank_mod(jac_rows(L, pts, m, PR), PR)
print("    ranks:", got)
ok("c_m = min(binom(m+3,3), 4m^2 - 2m + 2) for m = 1..%d (random pencils and points modulo a prime below 2^31)" % max(got), all(got[m] == c_formula(m) for m in got))
tab = {}
for m in range(3, 18):
    tab[m] = [n for n in range(m + 1, 3 * m) if c_formula(m) + 3 > 2 * n * n + 2]
ok("the table of pairs after Theorem 1.2", {m: (v[0], v[-1]) for m, v in tab.items() if v} == {8: (9, 9), 9: (10, 10), 10: (11, 11), 11: (12, 13), 12: (13, 15), 13: (14, 16), 14: (15, 18), 15: (16, 20), 16: (17, 22), 17: (18, 23)}
   and all(not tab[m] for m in range(3, 8)))


# 2. the bordered increment (Lemma 5.1): the identity and the two cancellations, on random 4 x 4 data
def per(M):
    n = len(M)
    f = {0: 1}
    for row in M:
        g = {}
        for mask, v in f.items():
            for j in range(n):
                if not mask >> j & 1:
                    k = mask | 1 << j
                    g[k] = (g.get(k, 0) + v * row[j]) % PR
        f = g
    return f.get((1 << n) - 1, 0)


def rmat(n, m):
    return [[random.randrange(PR) for _ in range(m)] for _ in range(n)]


good = True
for m in (3, 4, 5):
    A, u, v, l, e = rmat(m, m), rmat(1, m)[0], rmat(1, m)[0], random.randrange(PR), random.randrange(PR)
    G = [[per([[A[a][b] for b in range(m) if b != j] for a in range(m) if a != i]) for j in range(m)] for i in range(m)]
    Q = sum(u[i] * v[j] * G[i][j] for i in range(m) for j in range(m)) % PR
    Bm = [A[i] + [e * u[i] % PR] for i in range(m)] + [[e * x % PR for x in v] + [l]]
    good &= per(Bm) == (l * per(A) + e * e * Q) % PR

    def D2(X, Y):
        """D^2 per_A[X, Y] for X = x y^t, Y = z w^t given as pairs, by the second complementary permanents"""
        (x, y), (z, w) = X, Y
        s = 0
        for i, k in itertools.permutations(range(m), 2):
            for j, q in itertools.permutations(range(m), 2):
                s += x[i] * y[j] * z[k] * w[q] * per([[A[a][b] for b in range(m) if b not in (j, q)] for a in range(m) if a not in (i, k)])
        return s % PR
    h = rmat(1, m)[0]
    a_ = [sum(G[i][j] * v[j] for j in range(m)) % PR for i in range(m)]
    # the differential of l P(A) + e^2 Q_A(u, v) in the direction (upper right: l h; upper left: - e h v^t) is - e^3 D^2 P[h v^t, u v^t]
    d1 = e * l * sum(h[i] * a_[i] for i in range(m)) - l * e * sum(h[i] * v[j] * G[i][j] for i in range(m) for j in range(m)) - e ** 3 * D2((h, v), (u, v))
    t_ = [D2(([1 if k == i else 0 for k in range(m)], v), (u, v)) for i in range(m)]
    good &= d1 % PR == (-e ** 3 * sum(h[i] * t_[i] for i in range(m))) % PR
    good &= sum(u[i] * a_[i] for i in range(m)) % PR == sum(v[j] * sum(G[i][j] * u[i] for i in range(m)) for j in range(m)) % PR
ok("the bordered permanent, the cancellation and the scaling relation on random data (orders 3 to 5)", good)


# 3. the endpoint formulas (a), (b), (t), (t') against direct enumeration, then the rank 8m + 2 for many m
def contin(al, de, x, h, a, b):
    """P_[a,b]"""
    if b < a:
        return 1
    p0, p1 = 1, al[a] * x % PR
    for i in range(a + 1, b + 1):
        p0, p1 = p1, (al[i] * x * p1 + de[i - 1] * h * p0) % PR
    return p1


def columns(m, al, de, x, y, z, U, V, direct=False):
    """values at (x, y, z) of P, a_i, b_i, t_i, t'_i for endpoint vectors U = (U0, U1), V = (V0, V1)"""
    L, h = m - 1, y * z % PR
    U0, U1 = U
    V0, V1 = V
    if direct:
        A = [[0] * m for _ in range(m)]
        for i in range(m):
            A[i][i] = al[i] * x % PR
            if i < L:
                A[i][i + 1] = y
                A[i + 1][i] = de[i] * z % PR
        u = [U0] + [0] * (m - 2) + [U1]
        v = [V0] + [0] * (m - 2) + [V1]
        G = [[per([[A[a][b] for b in range(m) if b != j] for a in range(m) if a != i]) for j in range(m)] for i in range(m)]
        aa = [sum(G[i][j] * v[j] for j in range(m)) % PR for i in range(m)]
        bb = [sum(G[i][j] * u[i] for i in range(m)) % PR for j in range(m)]

        def d2(X, Y):
            (x1, y1), (z1, w1) = X, Y
            s = 0
            for i, k in itertools.permutations(range(m), 2):
                if not x1[i] or not z1[k]:
                    continue
                for j, q in itertools.permutations(range(m), 2):
                    if y1[j] and w1[q]:
                        s += x1[i] * y1[j] * z1[k] * w1[q] * per([[A[a][b] for b in range(m) if b not in (j, q)] for a in range(m) if a not in (i, k)])
            return s % PR
        E = [[1 if k == i else 0 for k in range(m)] for i in range(m)]
        return per(A), aa, bb, [d2((E[i], v), (u, v)) for i in range(m)], [d2((u, E[j]), (u, v)) for j in range(m)]
    Dd = [1] * (m + 1)
    for i in range(L - 1, -1, -1):
        Dd[i] = Dd[i + 1] * de[i] % PR if i < L else 1
    Dd[L] = 1
    for i in range(L - 1, -1, -1):
        Dd[i] = Dd[i + 1] * de[i] % PR
    Ee = [1] * (m + 1)
    for i in range(1, m):
        Ee[i] = Ee[i - 1] * de[i - 1] % PR
    pre = [contin(al, de, x, h, 0, i - 1) for i in range(m + 1)]       # P_[0,i-1]
    suf = [contin(al, de, x, h, i, L) for i in range(m + 2)]           # P_[i,L]
    pre1 = [contin(al, de, x, h, 1, i - 1) if i >= 1 else 0 for i in range(m + 1)]      # P_[1,i-1]
    suf1 = [contin(al, de, x, h, i, L - 1) if i <= L else 0 for i in range(m + 2)]      # P_[i,L-1]
    yp = [pow(y, k, PR) for k in range(m + 1)]
    zp = [pow(z, k, PR) for k in range(m + 1)]
    aa = [(V0 * yp[i] * suf[i + 1] + V1 * Dd[i] * zp[L - i] * pre[i]) % PR for i in range(m)]
    bb = [(U0 * Ee[i] * zp[i] * suf[i + 1] + U1 * yp[L - i] * pre[i]) % PR for i in range(m)]
    tt, tp = [], []
    for i in range(m):
        s = r = 0
        if i > 0:
            s += U0 * Dd[i] * zp[L - i] * pre1[i]
            r += V0 * yp[L - i] * pre1[i]
        if i < L:
            s += U1 * yp[i] * suf1[i + 1]
            r += V1 * Ee[i] * zp[i] * suf1[i + 1]
        tt.append(2 * V0 * V1 * s % PR)
        tp.append(2 * U0 * U1 * r % PR)
    return pre[m], aa, bb, tt, tp


good = True
for m in (3, 4, 5, 6):
    al, de = [random.randrange(1, PR) for _ in range(m)], [random.randrange(1, PR) for _ in range(m - 1)]
    x, y, z, U0, U1, V0, V1 = [random.randrange(1, PR) for _ in range(7)]
    d = columns(m, al, de, x, y, z, (U0, U1), (V0, V1), True)
    f = columns(m, al, de, x, y, z, (U0, U1), (V0, V1), False)
    good &= d == f
ok("the endpoint formulas for a_i, b_i, t_i, t'_i against direct enumeration (orders 3 to 6)", good)


def crank(m, eps):
    al, de = [random.randrange(1, PR) for _ in range(m)], [random.randrange(1, PR) for _ in range(m - 1)]
    rows = []
    for _ in range(8 * m + 12):
        x, y, z = [random.randrange(1, PR) for _ in range(3)]
        U = ((x + eps * (y + 2 * z)) % PR, (y + eps * (3 * x + 4 * z)) % PR)
        V = ((x + eps * (5 * y + 6 * z)) % PR, (z + eps * (7 * x + 8 * y)) % PR)
        P, a, b, t, tp = columns(m, al, de, x, y, z, U, V)
        rows.append([x * P % PR, y * P % PR, z * P % PR] + [w * c % PR for c in a for w in (x, y, z)] + [w * c % PR for c in b for w in (x, y, z)] + t + tp)
    return rank_mod(np.array(rows, dtype=np.int64), PR)


ms = [17, 18, 19, 20, 23, 26, 31] if FAST else list(range(17, 42)) + [48, 55, 64]
r1 = {m: crank(m, random.randrange(1, PR)) for m in ms}
ok("dim C_A(u, v) = 8m + 2 for the endpoint line at a random parameter, m in %s..%s (%d sizes)" % (ms[0], ms[-1], len(ms)), all(r1[m] == 8 * m + 2 for m in ms))
r0 = {m: crank(m, 0) for m in ms[:12]}
ok("at the base point the dimension is 8m - 4 (%d sizes)" % len(r0), all(r0[m] == 8 * m - 4 for m in r0))


# 4. the seventeen finite core minors (Lemma 5.2)
def cont_poly(al, de, a, b, p):
    """P_[a,b] as a polynomial: list over k of the coefficient of x^{s-2k} h^k, s = b - a + 1"""
    if b < a:
        return [1]
    prev, cur = [1], [al[a] % p]
    for i in range(a + 1, b + 1):
        s = i - a + 1
        nxt = [0] * (s // 2 + 1)
        for k, c in enumerate(cur):
            nxt[k] = (nxt[k] + al[i] * c) % p
        for k, c in enumerate(prev):
            nxt[k + 1] = (nxt[k + 1] + de[i - 1] * c) % p
        prev, cur = cur, nxt
    return cur


def det_mod(M, p):
    M = [list(r) for r in M]
    d, n = 1, len(M)
    for j in range(n):
        i = next((i for i in range(j, n) if M[i][j] % p), None)
        if i is None:
            return 0
        if i != j:
            M[i], M[j] = M[j], M[i]
            d = -d
        d = d * M[j][j] % p
        inv = pow(M[j][j], -1, p)
        for i in range(j + 1, n):
            f = M[i][j] * inv % p
            if f:
                M[i] = [(x - f * y) % p for x, y in zip(M[i], M[j])]
    return d % p


CORES = """10 6 14 0,1,4,2,3,5,6,7 73
9 6 14 0,1,4,2,3,5,6,7 58
8 6 14 0,1,4,2,3,5,6,7 16
7 6 14 0,1,4,2,3,5,6,7 8
6 6 14 0,1,4,2,3,5,6,7 53
6 7 14 0,1,5,3,2,6,7,8 51
6 8 14 0,1,5,3,4,6,2,7 72
6 9 14 0,1,6,3,4,7,2,8 20
6 10 14 0,1,6,3,4,7,2,8 90
2 15 34 0,1,9,3,4,10,6,7 51
15 2 34 0,1,2,3,4,5,6,7 16
3 14 61 0,1,8,3,4,9,6,7 88
14 3 61 0,1,3,4,2,5,6,7 93
4 13 88 0,1,8,3,4,9,6,7 23
13 4 88 0,1,3,2,4,5,6,7 24
5 12 82 0,1,7,3,4,8,6,2 83
12 5 82 0,1,4,2,3,5,6,7 40"""
p = 101
good = True
for line in CORES.split("\n"):
    r, j, K, rl, dt = line.split()
    r, j, K, dt = int(r), int(j), int(K), int(dt)
    rl = [int(x) for x in rl.split(",")]
    m = r + j
    L = m - 1
    de = [((7 * i * i + 13 * i + 36) % p) or 1 for i in range(m - 1)]
    full = list(de)
    if min(r, j) >= 6:
        de[2] = de[m - 4] = 0
        if abs(r - j) == 4:
            de[min(r, j) + 1] = 0
    else:
        de[min(r, j) + 1] = 0
        lo, hi = min(r, j), max(r, j)
        num = prod(de[:lo]) % p
        den = prod(de[hi:m - 1]) % p
        good &= num * pow(den, -1, p) % p == K
    al = [1] * m
    P = lambda a, b: cont_poly(al, de, a, b, p)

    def X(poly, sx, sh, scal=1):
        """x^sx h^sh times a continuant, as the vector of coefficients of h^k"""
        return [0] * sh + [c * scal % p for c in poly]

    def pad(v, n):
        assert len(v) <= n or not any(v[n:]), (v, n)
        return (v + [0] * n)[:n]
    inv = lambda a: pow(a, -1, p)
    cols = [(X(P(r + 1, L), 2, 0), X(P(0, r - 1), 1, 0)),
            (X(P(r, L), 1, 0), X(P(0, r - 2), 0, 1, de[r - 1])),
            (X(P(r + 2, L), 1, 1), X(P(0, r), 0, 0, inv(de[r]))),
            (X(P(0, j - 1), 1, 0), X(P(j + 1, L), 2, 0, K)),
            (X(P(0, j), 0, 0), X(P(j + 2, L), 1, 1, K * de[j])),
            (X(P(0, j - 2), 0, 1), X(P(j, L), 1, 0, K * inv(de[j - 1]))),
            (X(P(r + 1, L - 1), 1, 1, 2), X(P(1, r - 1), 2, 0, 2)),
            (X(P(1, j - 1), 2, 0, 2), X(P(j + 1, L - 1), 1, 1, 2 * K))]
    n1, n2 = (j + 1) // 2 + 1, (r + 1) // 2 + 1
    vec = [pad(a, n1) + pad(b, n2) for a, b in cols]
    M = [[vec[c][k] for c in range(8)] for k in rl]
    good &= det_mod(M, p) == dt
ok("the seventeen core minors modulo 101 have the printed residues", good)

# 5. the boundary certificate at size seventeen: ranks of T_0, T_1, T_2 (Theorem 5.3)
p = 101
m, L = 17, 16
al = [86, 18, 1, 17, 95, 90, 80, 90, 48, 100, 9, 60, 2, 25, 78, 53, 54]
de = [34, 1, 37, 24, 47, 1, 59, 41, 0, 92, 38, 56, 75, 6, 44, 14]


def pmul(A, B):
    out = {}
    for k1, c1 in A.items():
        for k2, c2 in B.items():
            k = tuple(a + b for a, b in zip(k1, k2))
            out[k] = (out.get(k, 0) + c1 * c2) % p
    return {k: c for k, c in out.items() if c}


def padd(A, B, s=1):
    out = dict(A)
    for k, c in B.items():
        out[k] = (out.get(k, 0) + s * c) % p
    return {k: c for k, c in out.items() if c}


# exponents (x, y, z, eps); a separate marker variable tracks whether a term carries the long lower path over the cut edge
def cpoly(a, b, dd):
    c = cont_poly(al, dd, a, b, p)
    s = b - a + 1
    return {(s - 2 * k, k, k, 0): v for k, v in enumerate(c) if v}


one = {(0, 0, 0, 0): 1}


def mono(x=0, y=0, z=0, e=0, c=1):
    return {(x, y, z, e): c % p} if c % p else {}


def lin(base, pert):
    """base monomial + eps * (coefficients of x, y, z)"""
    out = dict(base)
    for (ex, c) in zip(((1, 0, 0), (0, 1, 0), (0, 0, 1)), pert):
        if c:
            out = padd(out, {ex + (1,): c})
    return out


U0, U1 = lin(mono(x=1), (0, 1, 2)), lin(mono(y=1), (3, 0, 4))
V0, V1 = lin(mono(x=1), (0, 5, 6)), lin(mono(z=1), (7, 8, 0))


def all_columns(dd, norm):
    """the columns with edges dd; if norm, the long lower path products over the cut are taken with delta_8 = 1 and divided by the product of the other edges"""
    other = prod(x for i, x in enumerate(de) if i != 8) % p
    Dd = lambda i: prod(dd[i:L]) % p
    Ee = lambda i: prod(dd[:i]) % p
    PP = lambda a, b: cpoly(a, b, dd) if b >= a - 1 else {}
    P = PP(0, L)
    a_, b_, t_, tp_ = [], [], [], []
    for i in range(m):
        a_.append(padd(pmul(pmul(V0, mono(y=i)), PP(i + 1, L)), pmul(pmul(V1, mono(z=L - i, c=Dd(i))), PP(0, i - 1))))
        b_.append(padd(pmul(pmul(U0, mono(z=i, c=Ee(i))), PP(i + 1, L)), pmul(pmul(U1, mono(y=L - i)), PP(0, i - 1))))
        s, r = {}, {}
        if i > 0:
            s = pmul(pmul(U0, mono(z=L - i, c=Dd(i))), PP(1, i - 1))
            r = pmul(pmul(V0, mono(y=L - i)), PP(1, i - 1))
        if i < L:
            s = padd(s, pmul(pmul(U1, mono(y=i)), PP(i + 1, L - 1)))
            r = padd(r, pmul(pmul(V1, mono(z=i, c=Ee(i))), PP(i + 1, L - 1)))
        t_.append(pmul(pmul(pmul(V0, V1), s), mono(c=2)))
        tp_.append(pmul(pmul(pmul(U0, U1), r), mono(c=2)))
    X3 = [mono(x=1), mono(y=1), mono(z=1)]
    out, ch = [], []
    for w, k in zip(X3, (0, 1, -1)):
        out.append(pmul(w, P))
        ch.append(k)
    for i in range(m):
        for w, k in zip(X3, (0, 1, -1)):
            out.append(pmul(w, a_[i]))
            ch.append(i + k)
    for i in range(m):
        for w, k in zip(X3, (0, 1, -1)):
            out.append(pmul(w, b_[i]))
            ch.append(-i + k)
    for i in range(m):
        out.append(t_[i])
        ch.append(i)
    for i in range(m):
        out.append(tp_[i])
        ch.append(-i)
    return out, ch


cut0, ch = all_columns(de, False)
de1 = list(de)
de1[8] = 1
cut1, _ = all_columns(de1, True)
other = prod(x for i, x in enumerate(de) if i != 8) % p
ok("the product of the other edges is 1 modulo 101", other == 1)
Bset = {k % 17 for k in range(-5, 6)}
sel = [c for c in range(len(ch)) if ch[c] % 17 in Bset]
rowsm = [(a, b, 18 - a - b) for a in range(18, -1, -1) for b in range(18 - a, -1, -1)]
rowsm = [r for r in rowsm if (r[1] - r[2]) % 17 in Bset]
ok("124 rows and 91 columns", len(rowsm) == 124 and len(sel) == 91)
S = []
for e in range(3):
    Me = []
    for (a, b, c) in rowsm:
        w = b - c
        src = cut1 if -m - 5 <= w <= -m + 5 else cut0
        Me.append([src[k].get((a, b, c, e), 0) for k in sel])
    S.append(Me)


def block(k):
    Z = [[0] * 91 for _ in range(124)]
    out = []
    for i in range(k + 1):
        for r in range(124):
            row = []
            for j in range(k + 1):
                row += S[i - j][r] if 0 <= i - j <= 2 else Z[r]
            out.append(row)
    return out


rk = [rank_mod(np.array(block(k), dtype=np.int64), 101) for k in range(3)]
print("    ranks of T_0, T_1, T_2:", rk)
ok("the boundary certificate: ranks 84, 172, 262 modulo 101", rk == [84, 172, 262])


# 6. the phase boundary (Theorem 7.1)
good = True
for m in range(3, 400):
    C = c_formula(m)
    Nm = isqrt(C // 2)
    for n in range(m + 1, 2 * m):
        good &= ((C - 2 * n * n + 1 > 0) == (n <= Nm)) and C - 2 * n * n + 1 != 0
        if m >= 17:
            good &= (n * n <= 2 * m * m - m + 1) == (n <= Nm)
    if m >= 14:
        good &= all((n <= Nm) for n in range(m + 1, (4 * m - 1) // 3 + 1))
    if m >= 3:
        n = isqrt(2 * m * m)
        while n * n < 2 * m * m:
            n += 1
        good &= C - 2 * n * n + 1 < 0
ok("the phase boundary, its rectangular form and the ceiling n >= sqrt(2) m, m up to 399", good and c_formula(13) - 2 * 17 * 17 + 1 == -17 and 16 == 4 * (17 - 13))

# 7. the quartic exclusion (Section 9)
EDGE = [[1, 1, 0, -1], [-1, 1, -1, 1], [0, 0, 1, -1], [-1, 1, -1, -1], [0, 1, 0, 1], [-1, 1, -1, 0], [0, 0, 1, 0], [-1, -1, 0, -1], [0, 1, -1, -1], [1, 0, 1, -1], [1, 1, 0, 0], [0, 1, 0, 1], [1, 0, 0, 1], [-1, 1, 1, 1], [1, 0, 0, 0]]
SUM = [((i, 4 + 2 * i + j, 8 + 2 * j + k, 2 + k), 0) for i in (0, 1) for j in (0, 1) for k in (0, 1)] + [((12 + k, 2 + k), 2) for k in (0, 1)] + [((14,), 3)]


def poly_mul(A, B):
    out = {}
    for k1, c1 in A.items():
        for k2, c2 in B.items():
            k = tuple(a + b for a, b in zip(k1, k2))
            out[k] = out.get(k, 0) + c1 * c2
    return out


def linform(row):
    return {tuple(1 if i == j else 0 for i in range(4)): c for j, c in enumerate(row) if c}


mons = [(4 - a - b - c, a, b, c) for a in range(5) for b in range(5 - a) for c in range(5 - a - b)]
J = [[0] * 60 for _ in mons]
ind = {mm: k for k, mm in enumerate(mons)}
for fac, t in SUM:
    for pos, e in enumerate(fac):
        poly = {(t, 0, 0, 0): 1}
        for q, e2 in enumerate(fac):
            if q != pos:
                poly = poly_mul(poly, linform(EDGE[e2]))
        for j in range(4):
            for k, c in poly.items():
                kk = list(k)
                kk[j] += 1
                J[ind[tuple(kk)]][4 * e + j] += c
SELC = list(range(22)) + [24, 25, 26, 28, 32, 33, 34, 35, 37, 40, 41, 42, 56]


def det_int(M):
    M = [[Fr(x) for x in r] for r in M]
    n, d = len(M), Fr(1)
    for j in range(n):
        i = next((i for i in range(j, n) if M[i][j]), None)
        if i is None:
            return 0
        if i != j:
            M[i], M[j] = M[j], M[i]
            d = -d
        d *= M[j][j]
        for i in range(j + 1, n):
            f = M[i][j] / M[j][j]
            if f:
                M[i] = [x - f * y for x, y in zip(M[i], M[j])]
    return d


ok("the quartic Jacobian minor is 72 185 580 000, 88 modulo 101", det_int([[J[r][c] for c in SELC] for r in range(35)]) == 72185580000 and 72185580000 % 101 == 88 and len(SELC) == 35)
good = True
for _ in range(10):
    z = random.randrange(1, PR)
    E = [random.randrange(PR) for _ in range(15)]
    l0, l1, r0_, r1_, A00, A01, A10, A11, B00, B01, B10, B11, a0, a1, h = E
    M = [[l0, l1, 0, 0, a0, a1, h], [z, 0, -A00, -A01, 0, 0, 0], [0, z, -A10, -A11, 0, 0, 0], [0, 0, z, 0, -B00, -B01, 0], [0, 0, 0, z, -B10, -B11, 0], [0, 0, 0, 0, z, 0, -r0_], [0, 0, 0, 0, 0, z, -r1_]]
    Phi = 0
    for fac, t in SUM:
        Phi += pow(z, t, PR) * prod(E[e] for e in fac)
    good &= det_mod([[x % PR for x in r] for r in M], PR) == pow(z, 3, PR) * Phi % PR
ok("the seven-row determinant is z^3 Phi at random points", good)


# 8. the binary sextic against the unrestricted first-part bound (Proposition 3.6)
def Qsext(F):
    return 2 * F[0] * F[6] - 12 * F[1] * F[5] + 30 * F[2] * F[4] - 20 * F[3] ** 2


def sub_sextic(F, a, b, c, d):
    """coefficients F_i (with binomials) of F(ax + by, cx + dy)"""
    out = [0] * 7
    for i in range(7):
        # binom(6,i) F_i (ax+by)^(6-i) (cx+dy)^i
        pol = [1]
        for _ in range(6 - i):
            pol = [x * a + y * b for x, y in zip(pol + [0], [0] + pol)]
        for _ in range(i):
            pol = [x * c + y * d for x, y in zip(pol + [0], [0] + pol)]
        for k in range(7):
            out[k] += Fr(comb(6, i) * F[i] * pol[k], comb(6, k))
    return out


good = True
for _ in range(6):
    F = [random.randint(-5, 5) for _ in range(7)]
    a, b, c, d = [random.randint(-3, 3) for _ in range(4)]
    good &= Qsext(sub_sextic(F, a, b, c, d)) == (a * d - b * c) ** 6 * Qsext(F)
    q = [Fr(random.randint(-5, 5), comb(6, i)) for i in range(3)] + [0] * 4
    good &= Qsext(sub_sextic(q, a, b, c, d)) == 0
ok("the sextic invariant is an invariant, vanishes on l^4 q_2, and is 2 on x^6 + y^6", good and Qsext([1, 0, 0, 0, 0, 0, 1]) == 2)

# 9. the explicit ray (Theorem 1.5): the determinant slice
s = 202611220620
pt = []
for _ in range(243):
    s = (1664525 * s + 1013904223) % 2 ** 32
    pt.append((s // 2 ** 16) % 101)
COLS = list(range(76)) + list(range(81, 93)) + list(range(162, 166))


def tangent(pt, p):
    A = [[[pt[81 * k + 9 * i + j] for j in range(9)] for i in range(9)] for k in range(3)]
    rows = []
    for i in range(9):
        for j in range(9):
            if (i, j) == (8, 8):
                continue
            v = [0] * 243
            for k in range(3):
                # [E_ij, A] = E_ij A - A E_ij: row i gets row j of A; column j gets minus column i of A
                for q in range(9):
                    v[81 * k + 9 * i + q] += A[k][j][q]
                    v[81 * k + 9 * q + j] -= A[k][q][i]
            rows.append([x % p for x in v])
    for k in range(3):
        v = [0] * 243
        for i in range(9):
            v[81 * k + 10 * i] = 1
        rows.append(v)
    for out in range(3):
        for inn in range(3):
            v = [0] * 243
            for q in range(81):
                v[81 * out + q] = pt[81 * inn + q]
            rows.append([x % p for x in v])
    return rows


TV = tangent(pt, 101)
dv = det_mod([[r[c] for c in COLS] for r in TV], 101)
ok("the determinant slice: 92 tangent vectors, the selected minor is 55 modulo 101 and the free coordinates are 5, 69, 77",
   len(TV) == 92 and len(COLS) == 92 and dv == 55 and [81 - sum(1 for c in COLS if 81 * k <= c < 81 * (k + 1)) for k in range(3)] == [5, 69, 77])
ptr = [random.randrange(PR) for _ in range(243)]
ok("the same minor is not zero at a random point modulo a prime below 2^31", det_mod([[r[c] for c in COLS] for r in tangent(ptr, PR)], PR) != 0)

# 10. the weighted Jacobian of the 156 graph functions at a random point of the padded family, modulo a 31-bit prime
WORDS = open(__file__.replace("fork2_gct_padded_check.py", "graph_words.txt"), encoding="utf-8").read().split()
ok("156 graphs with weights 1, 6, 50, 26, 70, 3 in w = 2, 4, 6, 7, 8, 9", len(WORDS) == 156 and [sum(1 for x in WORDS if x.count(".") + 1 == k) for k in (2, 4, 6, 7, 8, 9)] == [1, 6, 50, 26, 70, 3])
IDX = {}
for j in range(2, 10):
    for a in range(j, -1, -1):
        for b in range(j - a, -1, -1):
            IDX[(a, b, j - a - b)] = len(IDX)
NC = len(IDX)
LUT = np.full((10, 10, 10), -1, dtype=np.int64)
for (a, b, c), k in IDX.items():
    LUT[a, b, c] = k
PERMS = np.array([(0, 1, 2), (1, 2, 0), (2, 0, 1), (0, 2, 1), (2, 1, 0), (1, 0, 2)], dtype=np.int64)
SIG = np.array([1, 1, 1, -1, -1, -1], dtype=np.int64)


@njit(cache=False)
def contraction(tri, w, nv, val, PERMS, SIG, C, LUT, p, grad, start, stop):
    """sum over the 6^w colourings with the first triple's permutation in [start, stop): value, and gradient in the centred coordinates (val[v] = valency)"""
    total = 0
    cnt = np.zeros((nv, 3), dtype=np.int64)
    ch = np.zeros(w, dtype=np.int64)
    vals = np.zeros(nv, dtype=np.int64)
    idx = np.zeros(nv, dtype=np.int64)
    pos = 0
    ch[0] = start - 1
    sg = np.ones(w + 1, dtype=np.int64)
    while pos >= 0:
        if ch[pos] >= 0 and not (pos == 0 and ch[pos] < start):
            q = ch[pos]
            for r in range(3):
                cnt[tri[pos, r], PERMS[q, r]] -= 1
        ch[pos] += 1
        lim = stop if pos == 0 else 6
        if ch[pos] >= lim:
            pos -= 1
            continue
        q = ch[pos]
        for r in range(3):
            cnt[tri[pos, r], PERMS[q, r]] += 1
        # a quadratic vertex that is complete must have two equal colours (C_2 is diagonal)
        bad = False
        for r in range(3):
            v = tri[pos, r]
            if val[v] == 2 and cnt[v, 0] + cnt[v, 1] + cnt[v, 2] == 2 and not (cnt[v, 0] == 2 or cnt[v, 1] == 2 or cnt[v, 2] == 2):
                bad = True
        if bad:
            continue
        sg[pos + 1] = sg[pos] * SIG[q]
        if pos + 1 < w:
            pos += 1
            ch[pos] = -1
            continue
        pr = sg[w] % p
        for v in range(nv):
            idx[v] = LUT[cnt[v, 0], cnt[v, 1], cnt[v, 2]]
            vals[v] = C[idx[v]]
        full = pr
        for v in range(nv):
            full = full * vals[v] % p
        total = (total + full) % p
        for v in range(nv):
            t = pr
            for u in range(nv):
                if u != v:
                    t = t * vals[u] % p
            grad[idx[v]] = (grad[idx[v]] + t) % p
    return total


@njit(parallel=True, cache=False)
def contraction_par(tri, w, nv, val, PERMS, SIG, C, LUT, p, NC):
    G = np.zeros((6, NC), dtype=np.int64)
    S = np.zeros(6, dtype=np.int64)
    for s in prange(6):
        S[s] = contraction(tri, w, nv, val, PERMS, SIG, C, LUT, p, G[s], s, s + 1)
    tot = 0
    g = np.zeros(NC, dtype=np.int64)
    for s in range(6):
        tot = (tot + S[s]) % p
        for k in range(NC):
            g[k] = (g[k] + G[s, k]) % p
    return tot, g


def padded_point(params, p):
    """params: dict (a,b,c) with 3 <= a+b+c <= 8 -> coefficient of B_j; l = (l1, l2, l3). Returns B_j for j = 2..9 as dicts, and the derivative of B_9 by each parameter"""
    B = {j: {} for j in range(2, 10)}
    for k, c in params["B"].items():
        B[sum(k)][k] = c
    B[2] = {(2, 0, 0): 36, (0, 2, 0): 36, (0, 0, 2): 36}
    l = {(1, 0, 0): params["l"][0], (0, 1, 0): params["l"][1], (0, 0, 1): params["l"][2]}

    def mul(X, Y):
        out = {}
        for k1, c1 in X.items():
            for k2, c2 in Y.items():
                k = (k1[0] + k2[0], k1[1] + k2[1], k1[2] + k2[2])
                out[k] = (out.get(k, 0) + c1 * c2) % p
        return out
    lp = [{(0, 0, 0): 1}]
    for _ in range(9):
        lp.append(mul(lp[-1], l))
    B9 = dict(lp[9])
    dl = {k: 9 * c % p for k, c in lp[8].items()}
    for j in range(2, 9):
        sgn = (-1) ** j
        for k, c in mul(lp[9 - j], B[j]).items():
            B9[k] = (B9.get(k, 0) + sgn * c) % p
        for k, c in mul(lp[8 - j], B[j]).items():
            dl[k] = (dl.get(k, 0) + sgn * (9 - j) * c) % p
    B[9] = B9
    return B, lp, dl


def run_jacobian(p, params, want=None):
    inv = lambda a: pow(a % p, -1, p)
    B, lp, dl = padded_point(params, p)
    cf = {k: factorial(9 - sum(k)) * factorial(k[0]) * factorial(k[1]) * factorial(k[2]) % p * inv(factorial(9)) % p for k in IDX}
    C = np.zeros(NC, dtype=np.int64)
    for k, i in IDX.items():
        C[i] = cf[k] * B[sum(k)].get(k, 0) % p
    assert all(C[IDX[k]] == 1 for k in ((2, 0, 0), (0, 2, 0), (0, 0, 2)))
    plist = [k for j in range(3, 9) for a in range(0, j + 1) for b in range(0, j - a + 1) for k in [(a, b, j - a - b)]]
    vals, rows = [], []
    for word in WORDS:
        tri = np.array([[int(c) for c in t] for t in word.split(".")], dtype=np.int64)
        w, nv = len(tri), int(tri.max()) + 1
        val = np.zeros(nv, dtype=np.int64)
        for t in tri:
            for x in t:
                val[x] += 1
        tot, g = contraction_par(tri, w, nv, val, PERMS, SIG, C, LUT, p, NC)
        vals.append(int(tot))
        row = []
        d9 = {k: int(g[IDX[k]]) * cf[k] % p for k in IDX if sum(k) == 9}
        for k in plist:
            j = sum(k)
            s_ = int(g[IDX[k]]) * cf[k] % p
            sgn = (-1) ** j
            for k2, c2 in lp[9 - j].items():
                kk = (k[0] + k2[0], k[1] + k2[1], k[2] + k2[2])
                s_ += sgn * c2 * d9[kk]
            row.append(s_ % p)
        for q in range(3):
            e = tuple(1 if r == q else 0 for r in range(3))
            row.append(sum(c2 * d9[(k2[0] + e[0], k2[1] + e[1], k2[2] + e[2])] for k2, c2 in dl.items()) % p)
        row.append(3 * w * int(tot) % p)
        rows.append(row)
    return vals, rows, plist


params = {"B": {(a, b, j - a - b): random.randrange(PR) for j in range(3, 9) for a in range(j + 1) for b in range(j - a + 1)}, "l": [random.randrange(PR) for _ in range(3)]}
vals, rows, plist = run_jacobian(PR, params)
rk = rank_mod(np.array(rows, dtype=np.int64), PR)
print("    rank of the 156 x 159 Jacobian at a random point:", rk, "with", len(plist), "coefficients")
ok("the 156 graph functions are independent on the padded family (rank 156 at a random point modulo a prime below 2^31)", rk == 156 and len(plist) == 155)
# the family is divisible by x_0 + l: check at a random point
B, lp, dl = padded_point(params, PR)
good = True
for _ in range(5):
    X_ = [random.randrange(PR) for _ in range(3)]
    ev = lambda P_: sum(c * pow(X_[0], k[0], PR) * pow(X_[1], k[1], PR) * pow(X_[2], k[2], PR) for k, c in P_.items()) % PR
    lv = ev(lp[1])
    tot = pow(-lv, 9, PR)
    for j in range(2, 10):
        tot += pow(-lv, 9 - j, PR) * ev(B[j])
    good &= tot % PR == 0
ok("F(-l, x) = 0 on the family", good)

# 11. the numbers of the comparison
W = 2 ** 273 * 3 ** 56 * 7 ** 26
wts = [2] + [4] * 6 + [6] * 50 + [7] * 26 + [8] * 70 + [9] * 3
ok("the product of the weights", prod(wts) == W and len(wts) == 156)
A_ = Fr(factorial(155) * W, factorial(5) * factorial(69) * factorial(77))
ok("floor(1000 * 155! W / (10^191 5! 69! 77!)) = 1197 and A < (6/5) 10^191", int(1000 * A_ / 10 ** 191) == 1197 and A_ < Fr(6, 5) * 10 ** 191)
b = 6 * 10 ** 47
ok("the final comparison at b = 6 * 10^47", Fr(99, 100) ** 2 * Fr(b) ** 4 / A_ > Fr(99, 100) ** 2 * Fr(27, 25) and Fr(99, 100) ** 2 * Fr(27, 25) == Fr(264627, 250000) > 1
   and b >= 1162700 and 151 * 77 == 11627 and 155 * 7 == 1085 and 155 - 151 == 4 and 5 + 69 + 77 == 151)


# the weighted monomial count on small cases
def count_exact(ws, b):
    c = [1] + [0] * b
    for w in ws:
        for k in range(w, b + 1):
            c[k] += c[k - w]
    return c[b]


good = True
for ws in ([2, 3, 4], [2, 7, 4, 6], [2, 5, 5, 6, 8]):
    w = ws[1]
    for b_ in range(w, 60):
        good &= count_exact(ws, b_) * factorial(len(ws) - 1) * prod(ws) >= (b_ - w) ** (len(ws) - 1)
ok("the lower bound for the number of monomials of exact weight (small cases)", good)
# 12. the printed certificates of Section 4: the pencils of the recurrence, the minors modulo 101
@njit(parallel=True, cache=False)
def elim_minor(M, p, cols):
    """Gaussian elimination, columns left to right, first nonzero row: (rank, product of the pivots with the sign of the row permutation); cols receives the pivot columns"""
    n, m = M.shape
    rk, d, sgn = 0, 1, 1
    for j in range(m):
        piv = -1
        for i in range(rk, n):
            if M[i, j] != 0:
                piv = i
                break
        if piv < 0:
            continue
        if piv != rk:
            for k in range(m):
                t = M[rk, k]
                M[rk, k] = M[piv, k]
                M[piv, k] = t
            sgn = -sgn
        d = d * M[rk, j] % p
        inv = powmod(M[rk, j], p - 2, p)
        for i in prange(rk + 1, n):
            f = M[i, j] * inv % p
            if f != 0:
                for k in range(j, m):
                    M[i, k] = (M[i, k] - f * M[rk, k]) % p
        cols[rk] = j
        rk += 1
        if rk == n:
            break
    return rk, (d * sgn) % p


def lcg_pencil(m):
    s = 20261121 + 1009 * m
    out = []
    for _ in range(4 * m * m):
        s = (1664525 * s + 1013904223) % 2 ** 32
        out.append((s // 2 ** 16) % 101)
    return np.array(out, dtype=np.int64).reshape(m, m, 4)


PRINTED = {1: (4, 1), 2: (10, 11), 3: (20, 64), 4: (35, 49), 5: (56, 85), 6: (84, 28), 7: (120, 25), 8: (165, 59), 9: (220, 67), 10: (286, 67), 11: (364, 42), 12: (455, 87), 13: (560, 25), 14: (680, 69), 15: (816, 73), 16: (969, 8)}
good, found = True, {}
for m in range(1, 13 if FAST else 17):
    pts = np.array([(a, b, c, m - a - b - c) for a in range(m, -1, -1) for b in range(m - a, -1, -1) for c in range(m - a - b, -1, -1)], dtype=np.int64)
    Mx = jac_rows(lcg_pencil(m), pts % 101, m, 101)
    cols = np.zeros(Mx.shape[0], dtype=np.int64)
    rk_, d_ = elim_minor(Mx.copy(), 101, cols)
    # the sign convention: rows and selected columns in their original order
    found[m] = (int(rk_), int(d_))
    good &= found[m] == PRINTED[m]
print("    minors:", found)
ok("the ranks and the minors modulo 101 printed in Section 4, m = 1..%d" % max(found), good)
if not FAST:
    m = 17
    pts = np.array([(a, b, c, m - a - b - c) for a in range(m, -1, -1) for b in range(m - a, -1, -1) for c in range(m - a - b, -1, -1)], dtype=np.int64)[:1124]
    Mx = jac_rows(lcg_pencil(17), pts % 101, 17, 101)
    drop = {68 * i + 67 for i in range(1, 16)} | {1091 + 4 * j for j in range(17)}
    keep = [c for c in range(1156) if c not in drop]
    sq = Mx[:, keep]
    cols = np.zeros(1124, dtype=np.int64)
    rk_, d_ = elim_minor(sq.copy(), 101, cols)
    ok("the 1124 x 1124 minor at m = 17 is 88 modulo 101", sq.shape == (1124, 1124) and rk_ == 1124 and d_ == 88 and 20261121 + 1009 * 17 == 20278274)

# 13. the appendix: the values of the 156 functions at the printed point and the minor 41 modulo 101
HERE = __file__.replace("fork2_gct_padded_check.py", "")
pt = [int(x) for x in open(HERE + "graph_point.txt", encoding="utf-8").read().split()]
pv = [int(x) for x in open(HERE + "graph_values.txt", encoding="utf-8").read().split()]
plist = [(a, b, j - a - b) for j in range(3, 9) for a in range(j + 1) for b in range(j - a + 1)]
vals, rows, pl2 = run_jacobian(101, {"B": dict(zip(plist, pt[:155])), "l": pt[155:158]})
ok("the 156 values printed in the appendix", vals == pv and pl2 == plist)
sc = list(range(154)) + [155, 158]
dm = det_mod([[r[c] for c in sc] for r in rows], 101)
print("    minor:", dm)
ok("the 156 x 156 minor of the appendix is 41 modulo 101", dm == 41 and len(sc) == 156)
print(N[0], "checks")
