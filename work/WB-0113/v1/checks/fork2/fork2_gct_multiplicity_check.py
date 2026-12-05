r"""Own check program (Claude Opus 5.5 at effort max, fork 2 = session 78d702d1, 1 December 2026) for the paper "Explicit multiplicity
obstructions between the permanent and determinant without padding" (run GCT_SEPARATIONS, checkpoint 14). No code of the run is used.
Exact integers, or arithmetic modulo a prime; a rank found modulo a prime is a lower bound in characteristic zero.
usage: python -I -B fork2_gct_multiplicity_check.py"""
import itertools
import random
import sys
from fractions import Fraction as Fr
from functools import lru_cache
from math import comb, factorial

sys.stdout.reconfigure(encoding="utf-8")
random.seed(1201)
P = 2147483647
CNT = [0]


def ok(name, cond, extra=""):
    CNT[0] += 1
    print("%3d %s  %s%s" % (CNT[0], "ok" if cond else "FAILED", name, ("  [" + extra + "]") if extra else ""), flush=True)
    if not cond:
        raise SystemExit("FAILED: " + name)


def detmod(M, p=P):
    M = [[x % p for x in r] for r in M]
    n, d = len(M), 1
    for c in range(n):
        k = next((i for i in range(c, n) if M[i][c]), None)
        if k is None:
            return 0
        if k != c:
            M[c], M[k] = M[k], M[c]
            d = -d
        d = d * M[c][c] % p
        iv = pow(M[c][c], p - 2, p)
        for i in range(c + 1, n):
            if M[i][c]:
                f = M[i][c] * iv % p
                Mi, Mc = M[i], M[c]
                for j in range(c, n):
                    Mi[j] = (Mi[j] - f * Mc[j]) % p
    return d % p


def rankmod(M, p=P):
    M = [[x % p for x in r] for r in M]
    r, nr, nc = 0, len(M), len(M[0]) if M else 0
    for c in range(nc):
        k = next((i for i in range(r, nr) if M[i][c]), None)
        if k is None:
            continue
        M[r], M[k] = M[k], M[r]
        iv = pow(M[r][c], p - 2, p)
        for i in range(r + 1, nr):
            if M[i][c]:
                f = M[i][c] * iv % p
                Mi, Mr = M[i], M[r]
                for j in range(c, nc):
                    Mi[j] = (Mi[j] - f * Mr[j]) % p
        r += 1
        if r == nr:
            break
    return r


def permmod(M, p=P):
    n = len(M)
    if n == 0:
        return 1
    if n == 1:
        return M[0][0] % p
    return sum(M[0][j] * permmod([r[:j] + r[j + 1:] for r in M[1:]], p) for j in range(n) if M[0][j]) % p


def val(kind, M, p=P):
    return permmod(M, p) if kind == "per" else detmod(M, p)


def hess(kind, X, p=P):
    """second derivatives of per_n or det_n in all entries, at X"""
    n = len(X)
    idx = [(i, j) for i in range(n) for j in range(n)]
    H = [[0] * (n * n) for _ in idx]
    for a, (i, j) in enumerate(idx):
        for b in range(a + 1, n * n):
            k, l = idx[b]
            if i == k or j == l:
                continue
            m = [[X[r][c] for c in range(n) if c != j and c != l] for r in range(n) if r != i and r != k]
            v = val(kind, m, p)
            if kind == "det":
                s = (i + j + k + l) % 2
                # sign of the 2-minor complement: (-1)^(i+j+k+l), and the order of the columns
                if (i < k) != (j < l):
                    s += 1
                if s % 2:
                    v = -v
            H[a][b] = H[b][a] = v % p
    return H


def Hdet(kind, X, p=P):
    return detmod(hess(kind, X, p), p)


def rnd(n, p=P):
    return [[random.randrange(p) for _ in range(n)] for _ in range(n)]


def comb_mat(x, A, y, B, p=P):
    return [[(x * a + y * b) % p for a, b in zip(r, s)] for r, s in zip(A, B)]


# ---------------------------------------------------------------- Lemma 2.2
good = True
for n in (2, 3, 4, 5):
    for _ in range(2):
        X = rnd(n)
        c = (n - 1) * (-1) ** (n * (n + 1) // 2 - 1)
        good &= Hdet("det", X) == c * pow(detmod(X), n * (n - 2), P) % P
ok("Lemma 2.2: the full Hessian of det_n is c_n det^(n(n-2))", good, "n = 2..5, random matrices mod 2^31-1")
# covariance on det_3 and per_3 with a random linear change of all nine variables
for kind in ("det", "per"):
    n = 3
    g = [[random.randrange(P) for _ in range(9)] for _ in range(9)]
    v = [random.randrange(P) for _ in range(9)]
    gv = [sum(g[i][j] * v[j] for j in range(9)) % P for i in range(9)]
    X = [gv[3 * i:3 * i + 3] for i in range(3)]
    H = hess(kind, X)
    # Hessian of F o g at v is g^t H g
    Hg = [[sum(g[k][i] * H[k][l] % P * g[l][j] for k in range(9) for l in range(9)) % P for j in range(9)] for i in range(9)]
    good &= detmod(Hg) == pow(detmod(g), 2, P) * detmod(H) % P
ok("Hessian covariance (chain rule)", good)

# ---------------------------------------------------------------- Lemma 3.1
good = True
for n in (3, 4, 5, 6):
    k0, b0 = n - 1, factorial(n - 2)
    for t in (5, -7, 3 - n, 1 - n, 1234567):
        X = [[1] * n for _ in range(n)]
        X[0][0] = t
        c0 = factorial(n - 3) * (t + n - 3)
        good &= Hdet("per", X) == pow(b0, 4 * k0, P) * pow(k0, 2 * k0 + 2, P) * pow(c0 % P, (k0 - 1) ** 2, P) % P
        good &= permmod(X) == (t + n - 1) * factorial(n - 1) % P
ok("Lemma 3.1: the Hessian of per_n at X(t), and the two special points", good, "n = 3..6, five values of t each")
X = [[-2, 1, 1], [1, 1, 1], [1, 1, 1]]
ok("n = 3 at t = -2: H = -128, Z(A, E11) = 256/3", Hdet("per", X) == -128 % P and Fr(-2, 3) * Fr(-128) == Fr(256, 3))

# ---------------------------------------------------------------- Lemma 3.2
good = True
for n in (3, 4, 5, 6):
    for _ in range(2):
        t = n - 2
        C = [[random.randrange(P) for _ in range(2)] for _ in range(2)]
        z = [random.randrange(P) for _ in range(t)]
        X = [[0] * n for _ in range(n)]
        for i in range(2):
            for j in range(2):
                X[i][j] = C[i][j]
        zz = 1
        for i in range(t):
            X[2 + i][2 + i] = z[i]
            zz = zz * z[i] % P
        p2 = (C[0][0] * C[1][1] + C[0][1] * C[1][0]) % P
        r2 = (C[0][0] * C[1][1] - C[0][1] * C[1][0]) % P
        gam = (n - 1) * (-1) ** (t * (t + 1) // 2)
        good &= Hdet("per", X) == gam * pow(p2, t * t, P) * pow(r2, 2 * t, P) * pow(zz, n * (n - 2), P) % P
ok("Lemma 3.2: the Hessian of per_n on the block-diagonal slice", good, "n = 3..6")


# ---------------------------------------------------------------- Theorem 1.1
def hn(n, k):
    """partitions of k into parts 2..n"""
    if k < 0:
        return 0
    c = [1] + [0] * k
    for i in range(2, n + 1):
        for j in range(i, k + 1):
            c[j] += c[j - i]
    return c[k]


def pn(n, k):
    c = [1] + [0] * k
    for i in range(1, n + 1):
        for j in range(i, k + 1):
            c[j] += c[j - i]
    return c[k]


def interp(vals, p=P):
    """coefficients of the polynomial of degree < len(vals) with the values at 0, 1, ..."""
    n = len(vals)
    # Newton
    d = list(vals)
    co = []
    for k in range(n):
        co.append(d[0])
        d = [(d[i + 1] - d[i]) % p * pow(k + 1, p - 2, p) % p for i in range(len(d) - 1)]
    poly = [0]
    base = [1]
    for k in range(n):
        poly = [(a + co[k] * b) % p for a, b in itertools.zip_longest(poly, base, fillvalue=0)]
        nb = [0] * (len(base) + 1)
        for i, b in enumerate(base):
            nb[i + 1] = (nb[i + 1] + b) % p
            nb[i] = (nb[i] - k * b) % p
        base = nb
    return poly


def frameH(kind, n, frame, pt, p=P):
    """determinant of the second derivatives of kind_n in the directions of the frame (list of matrices), at the matrix pt"""
    H = hess(kind, pt, p)
    vec = [[x for r in f for x in r] for f in frame]
    Hv = [[sum(H[i][j] * v[j] for j in range(n * n) if H[i][j]) % p for i in range(n * n)] for v in vec]
    M = [[sum(v[i] * w[i] for i in range(n * n)) % p for w in Hv] for v in vec]
    return detmod(M, p)


def binary(kind, n, A, B, frame=None, p=P):
    """normalized F_0..F_n and H_0, H_1 (full Hessian, or in the frame if one is given)"""
    R = n * n if frame is None else len(frame)
    q0 = R * (n - 2)
    fv = interp([val(kind, comb_mat(1, A, y, B, p), p) for y in range(n + 1)], p)
    F = [fv[i] * pow(comb(n, i), p - 2, p) % p for i in range(n + 1)]
    if frame is None:
        hv = [Hdet(kind, comb_mat(1, A, y, B, p), p) for y in range(q0 + 1)]
    else:
        hv = [frameH(kind, n, frame, comb_mat(1, A, y, B, p), p) for y in range(q0 + 1)]
    hc = interp(hv, p)
    return F, hc[0], hc[1] * pow(q0, p - 2, p) % p


def centered(F, p=P):
    n = len(F) - 1
    I = {}
    for i in range(2, n + 1):
        s = (-1) ** (i - 1) * (i - 1) * pow(F[1], i, p)
        for l in range(2, i + 1):
            s += (-1) ** (i - l) * comb(i, l) * pow(F[0], l - 1, p) * pow(F[1], i - l, p) * F[l]
        I[i] = s % p
    return I


def monos(n, w):
    """exponent tuples (e_2..e_n) of weight w"""
    out = []

    def rec(i, rest, cur):
        if i > n:
            if rest == 0:
                out.append(tuple(cur))
            return
        for e in range(rest // i + 1):
            rec(i + 1, rest - e * i, cur + [e])

    rec(2, w, [])
    return out


def family(n, u, k, a, data, p=P):
    F, H0, H1 = data
    Z = (F[0] * H1 - F[1] * H0) % p
    I = centered(F, p)
    row = []
    for j in range(min(u, k) + 1):
        for e in monos(n, k - j):
            v = pow(Z, j, p) * pow(H0, u - j, p) % p * pow(F[0], a - k, p) % p
            for i, x in enumerate(e):
                v = v * pow(I[i + 2], x, p) % p
            row.append(v)
    return row


cases = [(3, u, k, a) for u in (0, 1, 2, 3) for k in (0, 1, 2, 3, 4) for a in (k, k + 1)] + [(4, 1, 1, 1), (4, 1, 2, 2), (4, 2, 2, 2), (4, 1, 3, 3), (4, 2, 3, 4), (4, 1, 4, 4)]
pts = {}
for n, m in ((3, 24), (4, 14)):
    for kind in ("per", "det"):
        pts[(n, kind)] = [binary(kind, n, rnd(n), rnd(n)) for _ in range(m)]
good = True
for n, u, k, a in cases:
    want = sum(hn(n, k - j) for j in range(min(u, k) + 1))
    M = [family(n, u, k, a, d) for d in pts[(n, "per")]]
    assert len(M[0]) == want
    good &= want <= len(M) and rankmod(M) == want
    D = [family(n, u, k, a, d) for d in pts[(n, "det")]]
    good &= rankmod(D) == hn(n, k)
    # degrees and weights
    R, q0 = n * n, n * n * (n - 2)
    d = a + u * R
    L = [n * a + u * (q0 + 2) - k, 2 * u + k] + [2 * u] * (R - 2)
    good &= sum(L) == n * d and L[0] >= L[1]
ok("Theorem 1.1: the displayed functions are independent on the permanent, and span h_n(k) on the determinant", good, "%d cases (n, u, k, a), n = 3, 4" % len(cases))
ok("Z vanishes on the determinant", all((F[0] * H1 - F[1] * H0) % P == 0 for n in (3, 4) for F, H0, H1 in pts[(n, "det")]))
ok("Z does not vanish on the permanent", all((F[0] * H1 - F[1] * H0) % P for n in (3, 4) for F, H0, H1 in pts[(n, "per")]))
ok("Corollary 1.2: p_n(s) = sum of h_n(s - j), and the table for n = 3", all(sum(hn(n, s - j) for j in range(s + 1)) == pn(n, s) for n in range(3, 8) for s in range(12))
   and [hn(3, s) for s in range(1, 7)] == [0, 1, 1, 1, 1, 2] and [pn(3, s) for s in range(1, 7)] == [1, 2, 3, 4, 5, 7])
# the slice of the proof of Theorem 1.1
good = True
for n in (3, 4):
    t = n - 2
    A = [[0] * n for _ in range(n)]
    A[0][0] = A[0][1] = A[1][0] = 1
    A[1][1] = 2
    for i in range(2, n):
        A[i][i] = 1
    for _ in range(3):
        al, be, ga, de = (random.randrange(P) for _ in range(4))
        B = [[0] * n for _ in range(n)]
        B[0][0], B[0][1], B[1][0], B[1][1] = al, be, ga, de
        for i in range(2, n):
            B[i][i] = random.randrange(P)
        F, H0, H1 = binary("per", n, A, B)
        J = (F[0] * H1 - F[1] * H0) % P * pow(H0, P - 2, P) % P
        good &= J == 4 * pow(n * n, P - 2, P) * (2 * al + de - 2 * be - 2 * ga) % P and F[0] == 3
        fv = interp([permmod(comb_mat(1, A, y, B)) for y in range(n + 1)])
        q = [3, (2 * al + de + be + ga) % P, (al * de + be * ga) % P]
        for i in range(2, n):
            q = [(a + b * B[i][i]) % P for a, b in zip(q + [0], [0] + q)]
        good &= fv == [x % P for x in q]
ok("proof of Theorem 1.1: J on the slice, and the binary permanent", good, "n = 3, 4")


# ---------------------------------------------------------------- plethysm multiplicities (Lemma 5.1, Theorem 1.3) and Kronecker numbers
def weightdims(d, n, r):
    """number of multisets of d monomials of degree n in r variables with given total exponent: dict"""
    mons = [e for e in itertools.product(range(n + 1), repeat=r) if sum(e) == n]
    cur = {(0,) * (r + 1): 1}
    for e in mons:
        new = dict(cur)
        # unlimited repetition: iterate by layers
        layer = cur
        while True:
            nxt = {}
            for k, v in layer.items():
                if k[r] + 1 <= d:
                    kk = tuple(a + b for a, b in zip(k[:r], e)) + (k[r] + 1,)
                    nxt[kk] = nxt.get(kk, 0) + v
            if not nxt:
                break
            for kk, v in nxt.items():
                new[kk] = new.get(kk, 0) + v
            layer = nxt
        cur = new
    return {k[:r]: v for k, v in cur.items() if k[r] == d}


def perm_sign(w):
    s = 1
    for i in range(len(w)):
        for j in range(i):
            if w[j] > w[i]:
                s = -s
    return s


def mult(W, lam):
    r = len(lam)
    tot = 0
    for w in itertools.permutations(range(r)):
        mu = tuple(lam[i] - i + w[i] for i in range(r))
        if min(mu) >= 0:
            tot += perm_sign(w) * W.get(mu, 0)
    return tot


good = True
done = []
for d, n in ((3, 3), (3, 4), (3, 5), (4, 3), (4, 4), (5, 3)):
    r = max(2, d - 1)
    lam = ([d * (n - 2) + 3, 3] + [2] * (d - 3))[:r]
    m = mult(weightdims(d, n, r), lam)
    done.append("(%d,%d):%d" % (d, n, m))
    good &= m == 1
ok("Lemma 5.1: the plethysm multiplicity is one", good, " ".join(done))


def mn(lam, rho, memo):
    """Murnaghan-Nakayama by beta numbers; lam as a tuple of beta numbers (strictly decreasing)"""
    if not rho:
        return 1
    key = (lam, rho)
    if key in memo:
        return memo[key]
    t = rho[0]
    s = set(lam)
    tot = 0
    for b in lam:
        if b >= t and (b - t) not in s:
            e = sum(1 for c in lam if b - t < c < b)
            nl = tuple(sorted((s - {b}) | {b - t}, reverse=True))
            tot += (-1) ** e * mn(nl, rho[1:], memo)
    memo[key] = tot
    return tot


def beta(lam, k=None):
    lam = [x for x in lam if x]
    k = k or len(lam)
    lam = lam + [0] * (k - len(lam))
    return tuple(lam[i] + k - 1 - i for i in range(k))


def partitions(n, mx=None):
    mx = mx or n
    if n == 0:
        yield ()
        return
    for f in range(min(n, mx), 0, -1):
        for r in partitions(n - f, f):
            yield (f,) + r


def zee(rho):
    z = 1
    for j in set(rho):
        m = rho.count(j)
        z *= j ** m * factorial(m)
    return z


def kron(a, b, c):
    n = sum(a)
    memo = {}
    tot = Fr(0)
    for rho in partitions(n):
        x = mn(beta(a), rho, memo)
        if x:
            y = mn(beta(b), rho, memo)
            if y:
                tot += Fr(x * y * mn(beta(c), rho, memo), zee(rho))
    return tot


def prect(n, b, k):
    """partitions of k in an n by b rectangle"""
    c = {}

    def rec(left, mx, k):
        if k == 0:
            return 1
        if left == 0:
            return 0
        return sum(rec(left - 1, f, k - f) for f in range(min(mx, k), 0, -1))

    return rec(n, b, k)


good = True
for n, b in ((2, 3), (2, 4), (3, 2), (3, 3), (3, 4), (4, 2), (4, 3)):
    for k in range(n * b // 2 + 1):
        lam = [n * b - k, k]
        good &= kron(lam, [b] * n, [b] * n) == prect(n, b, k) - (prect(n, b, k - 1) if k else 0)
ok("the two-row rectangle formula (Pak-Panova, Lemma 3)", good, "n b <= 12, all k")


# the cycle index of h_12[h_3] paired with s_(19,7,2^5)
def plethysm_12_3(lam):
    """<h_12[h_3], s_lam>"""
    ser = {}
    # h_12[h_3] = sum over mu of 12 of 1/z_mu prod_l (p_l^3 + 3 p_l p_2l + 2 p_3l)/6
    for mu in partitions(12):
        cur = {(): Fr(1, zee(mu))}
        for l in mu:
            new = {}
            for k, v in cur.items():
                for add, c in (((l, l, l), Fr(1, 6)), ((l, 2 * l), Fr(1, 2)), ((3 * l,), Fr(1, 3))):
                    kk = tuple(sorted(k + add, reverse=True))
                    new[kk] = new.get(kk, 0) + v * c
            cur = new
        for k, v in cur.items():
            ser[k] = ser.get(k, 0) + v
    memo = {}
    tot = Fr(0)
    b = beta(lam)
    for rho, c in ser.items():
        tot += c * mn(b, rho, memo)
    return tot, len(ser), sum(ser.values()), mn(b, (1,) * 36, memo)


LAM = [19, 7, 2, 2, 2, 2, 2]
m, types, mass, dim = plethysm_12_3(LAM)
hook = factorial(36)
conj = [sum(1 for x in LAM if x > j) for j in range(LAM[0])]
for i, x in enumerate(LAM):
    for j in range(x):
        hook //= (x - j - 1) + (conj[j] - i - 1) + 1
ok("Theorem 1.3: the ambient multiplicity of (19,7,2^5) in Sym^12 Sym^3 is 6", m == 6 and mass == 1 and dim == hook == 919850631932232, "%d power-sum types" % types)

# ---------------------------------------------------------------- the six functions of Section 4
Q = 1000003


def tri(kind, Ms, p=Q):
    inv6 = pow(6, p - 2, p)
    T = {}
    perms = list(itertools.permutations(range(3)))
    for ijk in itertools.combinations_with_replacement(range(7), 3):
        s = 0
        for tau in perms:
            for sg in perms:
                x = 1 if kind == "per" else perm_sign(sg)
                for r in range(3):
                    x = x * Ms[ijk[tau[r]]][r][sg[r]]
                s += x
        T[ijk] = s * inv6 % p
    return T


def gen_stream(seed):
    u = seed
    while True:
        u = (1664525 * u + 1013904223) % 2 ** 32
        yield (u // 2 ** 16) % 101


def six(T, p=Q):
    g = lambda i, j, k: T[tuple(sorted((i, j, k)))]
    a, b, c, d0 = g(0, 0, 0), g(0, 0, 1), g(0, 1, 1), g(1, 1, 1)
    S = [[[g(i, j, k) for k in range(7)] for j in range(7)] for i in (0, 1)]
    A = [g(0, 0, j) for j in range(7)]
    hv, bv = [], []
    for y in range(8):
        M = [[(S[0][j][k] + y * S[1][j][k]) % p for k in range(7)] for j in range(7)]
        hv.append(detmod(M, p))
        bv.append(detmod([M[j] + [A[j]] for j in range(7)] + [A + [0]], p))
    hc, bc = interp(hv, p), interp(bv[:7], p)
    h = [hc[k] * pow(comb(7, k), p - 2, p) % p for k in range(8)]
    bb = [bc[k] * pow(comb(6, k), p - 2, p) % p for k in range(7)]
    P0 = h[0] * (2 * b ** 5 - 5 * a * b ** 3 * c + 3 * a * a * b * c * c + a * a * b * b * d0 - a ** 3 * c * d0)
    P1 = h[0] * (b ** 5 - 2 * a * b ** 3 * c + a * a * b * c * c) + h[1] * (-a * b ** 4 + 2 * a * a * b * b * c - a ** 3 * c * c)
    P2 = h[0] * (2 * b ** 5 - 3 * a * b ** 3 * c + a * a * b * b * d0) + h[1] * (-4 * a * b ** 4 + 6 * a * a * b * b * c - 2 * a ** 3 * b * d0) + h[2] * (2 * a * a * b ** 3 - 3 * a ** 3 * b * c + a ** 4 * d0)
    P3 = h[0] * (b ** 5 - a * b ** 3 * c) + h[1] * (-3 * a * b ** 4 + 3 * a * a * b * b * c) + h[2] * (3 * a * a * b ** 3 - 3 * a ** 3 * b * c) + h[3] * (-a ** 3 * b * b + a ** 4 * c)
    P4 = h[0] * b ** 5 - 5 * h[1] * a * b ** 4 + 10 * h[2] * a * a * b ** 3 - 10 * h[3] * a ** 3 * b * b + 5 * h[4] * a ** 4 * b - h[5] * a ** 5
    R0 = bb[0] * (5 * b ** 3 * c - 3 * a * b * c * c - a * b * b * d0 + a * a * c * d0) - 10 * bb[1] * b ** 4 + 20 * bb[2] * a * b ** 3 - 20 * bb[3] * a * a * b * b + 10 * bb[4] * a ** 3 * b - 2 * bb[5] * a ** 4
    return [x % p for x in (P0, P1, P2, P3, P4, R0)]


def sample(kind, seed):
    st = gen_stream(seed)
    if kind == "gen":
        return {ijk: next(st) for ijk in itertools.combinations_with_replacement(range(7), 3)}
    Ms = [[[next(st) for _ in range(3)] for _ in range(3)] for _ in range(7)]
    return tri(kind, Ms)


seeds = range(20261122, 20261128)
V = {k: [six(sample(k, s)) for s in seeds] for k in ("gen", "det", "per")}
mg = detmod(V["gen"], Q)
md = detmod([[V["det"][i][j] for j in (0, 1, 2, 3, 5)] for i in range(5)], Q)
mp = detmod(V["per"], Q)
psi = lambda r: (2 * r[0] + 21 * r[1] + 7 * r[2] + 35 * r[3] + 7 * r[4]) % Q
ok("Section 4: the three printed minors and the printed value of Psi", (mg, md, mp, psi(V["per"][0])) == (921522, 170120, 851602, 715852), "%d %d %d %d" % (mg, md, mp, psi(V["per"][0])))
# own samples at another prime
Q2 = 1000000007


def own(kind, p):
    if kind == "gen":
        T = {ijk: random.randrange(p) for ijk in itertools.combinations_with_replacement(range(7), 3)}
    else:
        T = tri(kind, [[[random.randrange(p) for _ in range(3)] for _ in range(3)] for _ in range(7)], p)
    return six(T, p)


W = {k: [own(k, Q2) for _ in range(9)] for k in ("gen", "det", "per")}
ok("own samples mod 10^9+7: ranks 6 (generic), 5 (det_3), 6 (per_3)", (rankmod(W["gen"], Q2), rankmod(W["det"], Q2), rankmod(W["per"], Q2)) == (6, 5, 6))
ok("Psi vanishes on det_3 and not on per_3 or a generic cubic", all((2 * r[0] + 21 * r[1] + 7 * r[2] + 35 * r[3] + 7 * r[4]) % Q2 == 0 for r in W["det"])
   and all((2 * r[0] + 21 * r[1] + 7 * r[2] + 35 * r[3] + 7 * r[4]) % Q2 for r in W["per"] + W["gen"]))


# highest-weight: invariance under random upper unitriangular changes of the seven variables
def change(T, g, p):
    out = {}
    for ijk in itertools.combinations_with_replacement(range(7), 3):
        s = 0
        for x in range(7):
            if not g[x][ijk[0]]:
                continue
            for y in range(7):
                if not g[y][ijk[1]]:
                    continue
                for z in range(7):
                    if g[z][ijk[2]]:
                        s += g[x][ijk[0]] * g[y][ijk[1]] % p * g[z][ijk[2]] % p * T[tuple(sorted((x, y, z)))]
        out[ijk] = s % p
    return out


T = {ijk: random.randrange(Q2) for ijk in itertools.combinations_with_replacement(range(7), 3)}
g = [[1 if i == j else (random.randrange(Q2) if i < j else 0) for j in range(7)] for i in range(7)]
ok("Lemma 4.1: the six functions are fixed by a random upper unitriangular matrix", six(T, Q2) == six(change(T, g, Q2), Q2))
tt = [random.randrange(1, Q2) for _ in range(7)]
g = [[tt[i] if i == j else 0 for j in range(7)] for i in range(7)]
ch = 1
for i, e in enumerate(LAM):
    ch = ch * pow(tt[i], e, Q2) % Q2
ok("Lemma 4.1: their weight is (19,7,2^5)", six(change(T, g, Q2), Q2) == [x * ch % Q2 for x in six(T, Q2)])

# ---------------------------------------------------------------- partial Hessians


def frames(kind, n, r, N):
    out = []
    for _ in range(N):
        fr = [rnd(n) for _ in range(r)]
        F, H0, H1 = binary(kind, n, fr[0], fr[1], fr)
        out.append((F, H0, H1))
    return out


good, msg = True, []
for n, rs in ((3, range(2, 10)), (4, (2, 5, 8, 9, 12))):
    for r in rs:
        D = frames("det", n, r, 1 if n == 4 else 2)
        z = [(F[0] * H1 - F[1] * H0) % P for F, H0, H1 in D]
        good &= all(z) if r < n * n else not any(z)
ok("Proposition 5.2: the partial bracket is nonzero on det_n for r < n^2 and zero for r = n^2", good, "n = 3: r = 2..9; n = 4: r = 2, 5, 8, 9, 12")
good = True
for r in range(3, 9):
    D = frames("det", 3, r, 12)
    for s in (2, 3, 4, 5, 6):
        rows = []
        for F, H0, H1 in D:
            Z = (F[0] * H1 - F[1] * H0) % P
            I = centered(F)
            U = {1: Z, 2: pow(H0, 2, P) * I[2] % P, 3: pow(H0, 3, P) * I[3] % P}
            row = []
            for e3 in range(s // 3 + 1):
                for e2 in range((s - 3 * e3) // 2 + 1):
                    row.append(pow(U[1], s - 3 * e3 - 2 * e2, P) * pow(U[2], e2, P) % P * pow(U[3], e3, P) % P)
            rows.append(row)
        good &= rankmod(rows) == pn(3, s)
ok("Proposition 5.3: Z_r, U_2, U_3 have p_3(s) independent monomials in ray degree s on det_3", good, "r = 3..8, s = 2..6")
# the formula of Prop 5.2 for 2n < r < n^2
good = True
for n, k in ((3, 1), (3, 2), (4, 3)):
    r = 2 * n + k
    A = [[1 if i == j and i < n - 1 else 0 for j in range(n)] for i in range(n)]
    B = [[1 if i == j == n - 1 else 0 for j in range(n)] for i in range(n)]
    E = lambda a, b: [[1 if (i, j) == (a, b) else 0 for j in range(n)] for i in range(n)]
    L = []
    # a random k-space of trace-zero matrices in the corner
    for _ in range(k):
        M = [[random.randrange(1, 50) if i < n - 1 and j < n - 1 else 0 for j in range(n)] for i in range(n)]
        M[0][0] -= sum(M[i][i] for i in range(n - 1))
        L.append(M)
    X = comb_mat(1, A, 1, B)
    fr = [X, B] + [m for i in range(n - 1) for m in (E(i, n - 1), E(n - 1, i))] + L
    F, H0, H1 = binary("det", n, X, B, fr)
    TL = [[sum(a[i][j] * b[j][i] for i in range(n) for j in range(n)) for b in L] for a in L]
    c = (-1) ** (n + k) * (n - 1) ** 2 * detmod(TL) % P
    qr = r * (n - 2)
    good &= (F[0] * H1 - F[1] * H0) % P == -2 * (n * n - r) * pow(n * qr, P - 2, P) * c % P and c != 0
ok("Proposition 5.2: the displayed value of Z_r for 2n < r < n^2", good, "(n, r) = (3,7), (3,8), (4,11)")


# ---------------------------------------------------------------- Theorem 6.1 (second-order jets)
def padd(a, b):
    r = dict(a)
    for k, v in b.items():
        r[k] = (r.get(k, 0) + v) % P
    return r


def pmul(a, b, trunc):
    r = {}
    for k, v in a.items():
        for l, w in b.items():
            m = tuple(x + y for x, y in zip(k, l))
            if sum(m[2:]) <= trunc:
                r[m] = (r.get(m, 0) + v * w) % P
    return r


def pdet(M, kind, trunc, nv):
    n = len(M)
    if n == 0:
        return {(0,) * nv: 1}
    tot = {}
    for j in range(n):
        if not M[0][j]:
            continue
        c = pdet([r[:j] + r[j + 1:] for r in M[1:]], kind, trunc, nv)
        t = pmul(M[0][j], c, trunc)
        if kind == "det" and j % 2:
            t = {k: -v % P for k, v in t.items()}
        tot = padd(tot, t)
    return tot


def jetrank(n, kind):
    nv = 2 * n
    var = lambda i, c=1: {tuple(1 if k == i else 0 for k in range(nv)): c % P}
    a = list(range(1, n + 1))
    M = [[{} for _ in range(n)] for _ in range(n)]
    z = lambda i, c: 2 + 2 * i + c
    for i in range(n):
        M[i][i] = padd(var(1), var(0, -a[i]))
    for i in range(n - 1):
        for j in range(i + 1, n - 1):
            M[i][j] = padd(var(z(i, 0)), var(z(j, 0), 2))
            M[j][i] = padd(var(z(i, 1)), var(z(j, 1), 2))
        M[i][n - 1] = var(z(i, 0))
        M[n - 1][i] = var(z(i, 1))
    rows = []
    keys = {}
    for i in range(n):
        for j in range(n):
            minor = [[M[r][c] for c in range(n) if c != j] for r in range(n) if r != i]
            cof = pdet(minor, kind, 2, nv)
            if kind == "det" and (i + j) % 2:
                cof = {k: -v % P for k, v in cof.items()}
            for v in range(nv):
                t = pmul(var(v), cof, 2)
                for k in t:
                    keys.setdefault(k, len(keys))
                rows.append(t)
    mat = [[t.get(k, 0) for k in keys] for t in rows]
    Zd = 2 * n - 2
    want = (n + 1) + n * Zd + (n - 1) * Zd * (Zd + 1) // 2
    return rankmod(mat), want


good = True
for n in (2, 3, 4):
    for kind in ("det", "per"):
        rk, want = jetrank(n, kind)
        good &= rk == want
ok("Theorem 6.1: the differential at the displayed pencil is onto", good, "n = 2, 3, 4, det and per; target dimension 1 + ... checked")


# ---------------------------------------------------------------- Lemma 7.2 (the graph determinant)
def monomials(nv, d):
    return [e for e in itertools.product(range(d + 1), repeat=nv) if sum(e) <= d]


def mixed_matrix(f, m, p, q, R, u, v, n, vals):
    """f: dict (alpha, beta, eta) -> coefficient; vals: L, x, w, y numbers"""
    L, x, w, y = vals
    V1 = [(a, g) for a in monomials(p, m) for g in monomials(R, u)]
    V2 = [(b, d) for b in monomials(q, m) for d in monomials(R, v)]
    r1, r2 = ((0,) * p, (0,) * R), ((0,) * q, (0,) * R)
    idx = {}
    for vtx in V1:
        idx[(1, vtx)] = len(idx)
    for vtx in V2:
        idx[(2, vtx)] = idx[(1, r1)] if vtx == r2 else len(set(idx.values()))
    S = len(set(idx.values()))
    assert S == comb(m + p, p) * comb(R + u, u) + comb(m + q, q) * comb(R + v, v) - 1
    M = [[0] * n for _ in range(n)]
    for i in range(S, n):
        M[i][i] = L
    root = idx[(1, r1)]
    for i in range(S):
        if i != root:
            M[i][i] = L

    def parent(vtx):
        s = list(vtx[0] + vtx[1])
        k = max(i for i, e in enumerate(s) if e)
        s[k] -= 1
        return (tuple(s[:len(vtx[0])]), tuple(s[len(vtx[0]):])), k

    for vtx in V1:
        if vtx != r1:
            pa, k = parent(vtx)
            M[idx[(1, pa)]][idx[(1, vtx)]] -= (x + y)[k]
    for vtx in V2:
        if vtx != r2:
            pa, k = parent(vtx)
            M[idx[(2, vtx)]][idx[(2, pa)]] -= (w + y)[k]
    for (al, be, eta), c in f.items():
        if sum(eta) == 0:
            M[idx[(1, (al, (0,) * R))]][idx[(2, (be, (0,) * R))]] += c * L
        else:
            i = next(k for k, e in enumerate(eta) if e)
            rest = list(eta)
            rest[i] -= 1
            ga = [0] * R
            need = min(u, sum(rest))
            k = 0
            while sum(ga) < need:
                if rest[k] > ga[k]:
                    ga[k] += 1
                else:
                    k += 1
            de = tuple(a - b for a, b in zip(rest, ga))
            assert sum(ga) <= u and sum(de) <= v
            M[idx[(1, (al, tuple(ga)))]][idx[(2, (be, de))]] += c * y[i]
    return M, S


good = True
for m, p, q, R, u, v in ((3, 1, 1, 1, 0, 1), (3, 2, 1, 2, 1, 1), (2, 2, 2, 0, 0, 0), (4, 1, 1, 2, 1, 0), (3, 1, 2, 2, 0, 0)):
    f = {}
    for al in monomials(p, m):
        for be in monomials(q, m):
            for eta in monomials(R, min(m, u + v + 1)):
                if sum(al) + sum(be) + sum(eta) <= m:
                    f[(al, be, eta)] = random.randrange(P)
    S = comb(m + p, p) * comb(R + u, u) + comb(m + q, q) * comb(R + v, v) - 1
    for n in (max(m, S), max(m, S) + 2):
        L = random.randrange(1, P)
        x, w, y = ([random.randrange(P) for _ in range(k)] for k in (p, q, R))
        M, S0 = mixed_matrix(f, m, p, q, R, u, v, n, (L, x, w, y))
        tot = 0
        for (al, be, eta), c in f.items():
            t = c
            for vals, e in ((x, al), (w, be), (y, eta)):
                for a, k in zip(vals, e):
                    t = t * pow(a, k, P) % P
            tot += t * pow(L, m - sum(al) - sum(be) - sum(eta), P)
        good &= detmod(M) == tot * pow(L, n - m, P) % P
ok("Lemma 7.2: the graph determinant is L^(n-m) f", good, "five parameter sets, two sizes each, random forms")


# ---------------------------------------------------------------- Lemma 7.3 (compressed jets)
def compressed(r, l):
    R = r - 1
    h = 1
    while h * h < R:
        h += 1
    labels = list(itertools.product(range(h), repeat=2))[:R]
    mons = monomials(R, l)
    inn = {(a, e): i for i, (a, e) in enumerate(itertools.product(range(h), mons))}
    J = 2 * h * comb(R + l, l)
    out = {(c, e): len(inn) + i for i, (c, e) in enumerate(itertools.product(range(h), mons))}
    assert len(inn) + len(out) == J
    edges = {}
    for a in range(h):
        for e in mons:
            if sum(e):
                k = max(i for i, x in enumerate(e) if x)
                pe = tuple(x - (i == k) for i, x in enumerate(e))
                edges[(inn[(a, e)], inn[(a, pe)])] = k
                edges[(out[(a, pe)], out[(a, e)])] = k
    for k, (a, c) in enumerate(labels):
        edges[(inn[(a, (0,) * R)], out[(c, (0,) * R)])] = k
    # paths: inverse of I - B as polynomials in R variables
    adj = {}
    for (i, j), k in edges.items():
        adj.setdefault(i, []).append((j, k))
    got = set()
    direct = {}
    for i in range(J):
        stack = [(i, (0,) * R)]
        while stack:
            v, e = stack.pop()
            direct.setdefault((i, v), []).append(e)
            for j, k in adj.get(v, []):
                stack.append((j, tuple(x + (t == k) for t, x in enumerate(e))))
    single = [es[0] for es in direct.values() if len(es) == 1]
    allm = set(single)
    need1 = set(e for e in monomials(R, 2 * l + 1))
    need2 = set(e for e in monomials(R, 2 * l + 2))
    by_y = set(tuple(x + (t == k) for t, x in enumerate(e)) for e in allm for k in range(R)) | allm
    return need1 <= allm and need2 <= by_y and all(len(v) == 1 for v in direct.values())


ok("Lemma 7.3: the inverse entries are single monomials and give every monomial of degree <= 2l+1; one more variable gives 2l+2", all(compressed(r, l) for r, l in ((2, 0), (3, 0), (3, 1), (5, 0), (5, 1), (6, 1), (3, 2))))

# ---------------------------------------------------------------- Theorem 1.5 (staircase)
good = all(2 ** m - 1 <= m ** 25 for m in range(2, 190)) and 2 ** 190 - 1 > 190 ** 25 and 2 ** 189 <= 189 ** 25 and 191 ** 25 < 2 * 190 ** 25
good &= Fr(2 * comb(27, 25), 2 ** 25) == Fr(26 * 27, 2 ** 25) < 1 and Fr(2 * comb(16, 12), 2 ** 24) == Fr(455, 2097152)
for m in (2, 3, 5, 50, 190, 1000):
    good &= 2 * comb(m + 25, 25) - 1 < m ** 25 and 2 * m * comb(m * m + 12, 12) <= Fr(455, 2097152) * m ** 25
for s in range(1, 26):
    k = 54 - 2 * s
    u, v = (s - 1) // 2, s // 2
    assert u + v == s - 1
    p, q = 25 - 2 * u, 25 - 2 * v
    good &= 0 <= u <= v <= 12 and p >= 1 and q >= 1 and p + q == k - 2
    for m in (2, 7, 190, 4000):
        R = m * m
        sz = comb(m + p, p) * comb(R + u, u) + comb(m + q, q) * comb(R + v, v) - 1
        good &= sz <= Fr(275, 1024) * m ** 25
for j in range(13):
    a = 25 - 2 * j
    good &= Fr(comb(a + 2, 2), 2 ** a) * Fr(comb(j + 4, 4), 4 ** j) <= Fr(275, 2048)
stair = {2 * (27 - s): s + 1 for s in range(1, 26)}
stair[2] = 27
good &= all(stair[2 * j] == 28 - j for j in range(1, 27))
ok("Theorem 1.5: the integer inequalities, the choice of u, v, p, q, and the staircase", good)
print("\n%d checks, all pass" % CNT[0])
