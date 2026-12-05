r"""Own check of Paper VI's Theorem 1.1 (type A), written from the definitions, not from the run's programs (fork 2, Claude Opus 5.5 at effort
max, 4 Dec 2026).
Left side: [R_a (x) R_b - R_{a+1} (x) R_{b-1} : [nu]] for the coinvariant algebra R = C[x_1..x_n]/(e_1..e_n), computed from its graded
character at a permutation of cycle type mu, prod_{i<=n}(1-q^i) / prod_{parts m of mu}(1-q^m), and the Specht characters by the
Murnaghan-Nakayama rule (beta-sets); inner products as sum over mu of chi chi' / z_mu.
Right side: [M_kappa : S_(a,b) U] for M_kappa = Sym(det U (x) Sym U) (x) S_kappa(Sym_+ U), kappa = (nu_2, nu_3, ...), from its character in two
variables x, y: Sym(det U (x) Sym U) = prod_{j>=0} prod_{k=0..j} (1 - x^{k+1} y^{j-k+1})^{-1}; S_kappa(Sym_+ U) = det(h_{kappa_i - i + j}[Y]) for the
alphabet Y of all monomials x^i y^j with i+j >= 1 (Jacobi-Trudi), h_m[Y] = [t^m] prod_{y in Y} (1 - t y)^{-1}; then
[M : S_(a,b)] = [x^a y^b]F - [x^(a+1) y^(b-1)]F.
Checks, for n = 1..7: (i) equality for every nu |- n and every a >= b >= 0 with a + b <= n - nu_2; (ii) the left side >= 0 for every nu when
a + b <= ceil(n/2) + 1; (iii) prints where the equality first fails beyond n - nu_2 (the paper says an alternating formula gives that term).
usage: python -I -B fork2_gui_check.py [NMAX]"""
import itertools
import math
import sys
from collections import defaultdict
from fractions import Fraction

NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 7


def partitions(n, mx=None):
    mx = n if mx is None else mx
    if n == 0:
        yield ()
        return
    for k in range(min(n, mx), 0, -1):
        for rest in partitions(n - k, k):
            yield (k,) + rest


def z(mu):
    out = 1
    for m in set(mu):
        c = mu.count(m)
        out *= m ** c * math.factorial(c)
    return out


def mn_char(lam, mu):
    """Murnaghan-Nakayama with beta-sets: chi^lam(mu)."""
    if not mu:
        return 1 if sum(lam) == 0 else 0
    r, rest = mu[0], mu[1:]
    L = len(lam)
    beta = [lam[i] + (L - 1 - i) for i in range(L)]
    bs = set(beta)
    total = 0
    for b in beta:
        nb = b - r
        if nb < 0 or nb in bs:
            continue
        sign = (-1) ** sum(1 for c in beta if nb < c < b)
        newbeta = sorted([c for c in beta if c != b] + [nb], reverse=True)
        newlam = [newbeta[i] - (L - 1 - i) for i in range(L)]
        newlam = tuple(x for x in newlam if x > 0)
        total += sign * mn_char(newlam, rest)
    return total


def poly_mul(a, b, deg):
    out = [0] * (deg + 1)
    for i, x in enumerate(a[: deg + 1]):
        if x:
            for j, y in enumerate(b[: deg + 1 - i]):
                out[i + j] += x * y
    return out


def graded_char(n, mu, deg):
    """coefficients q^0..q^deg of prod_{i<=n}(1-q^i)/prod_{m in mu}(1-q^m)."""
    num = [1] + [0] * deg
    for i in range(1, n + 1):
        f = [0] * (deg + 1)
        f[0] = 1
        if i <= deg:
            f[i] = -1
        num = poly_mul(num, f, deg)
    for m in mu:        # divide by (1 - q^m): multiply by 1 + q^m + q^2m + ...
        g = [1 if k % m == 0 else 0 for k in range(deg + 1)]
        num = poly_mul(num, g, deg)
    return num


# two-variable truncated series as dicts {(i, j): c}, total degree <= D
def smul(A, B, D):
    out = defaultdict(int)
    for (i, j), c in A.items():
        for (k, l), d in B.items():
            if i + j + k + l <= D:
                out[(i + k, j + l)] += c * d
    return {k: v for k, v in out.items() if v}


def sym_det_sym(D):
    """character of Sym(det U (x) Sym U), truncated at total degree D."""
    F = {(0, 0): 1}
    for j in range(0, D):
        for k in range(0, j + 1):
            e = (k + 1, j - k + 1)
            if e[0] + e[1] > D:
                continue
            geo = {(e[0] * t, e[1] * t): 1 for t in range(0, D // (e[0] + e[1]) + 1)}
            F = smul(F, geo, D)
    return F


def h_alphabet(m, D):
    """h_m[Y] for Y = monomials x^i y^j, i+j>=1, truncated at total degree D (each letter has degree >= 1)."""
    # generating function prod_{y}(1 - t y)^{-1}; track t-degree up to m
    G = {(0, 0, 0): 1}     # (t, i, j)
    for s in range(1, D + 1):
        for i in range(0, s + 1):
            letter = (i, s - i)
            new = defaultdict(int)
            for (t, a, b), c in G.items():
                k = 0
                while t + k <= m and a + b + k * s <= D:
                    new[(t + k, a + k * letter[0], b + k * letter[1])] += c
                    k += 1
            G = dict(new)
    return {(a, b): c for (t, a, b), c in G.items() if t == m and c}


def schur_Y(kappa, D):
    k = len(kappa)
    if k == 0:
        return {(0, 0): 1}
    H = {}

    def h(m):
        if m < 0:
            return {}
        if m == 0:
            return {(0, 0): 1}
        if m not in H:
            H[m] = h_alphabet(m, D)
        return H[m]
    total = defaultdict(int)
    for perm in itertools.permutations(range(k)):
        sign = 1
        for i in range(k):
            for j in range(i + 1, k):
                if perm[i] > perm[j]:
                    sign = -sign
        term = {(0, 0): 1}
        for i in range(k):
            term = smul(term, h(kappa[i] - i + perm[i]), D)
            if not term:
                break
        for key, c in term.items():
            total[key] += sign * c
    return {key: v for key, v in total.items() if v}


def model_mult(kappa, a, b, cache={}):
    D = a + b + 1
    key = (kappa, D)
    if key not in cache:
        cache[key] = smul(sym_det_sym(D), schur_Y(kappa, D), D)
    F = cache[key]
    return F.get((a, b), 0) - F.get((a + 1, b - 1), 0) if b >= 1 else F.get((a, b), 0) - F.get((a + 1, -1), 0)


bad = 0
for n in range(1, NMAX + 1):
    mus = list(partitions(n))
    deg = n * (n - 1) // 2 + 1
    ch = {mu: graded_char(n, mu, deg) for mu in mus}
    nus = list(partitions(n))
    chi = {(nu, mu): mn_char(nu, mu) for nu in nus for mu in mus}
    eq = neg = 0
    first_fail = []
    for nu in nus:
        nu2 = nu[1] if len(nu) > 1 else 0
        kappa = tuple(nu[1:])
        for s in range(0, deg + 1):
            for b in range(0, s // 2 + 1):
                a = s - b

                def coef(x):
                    return lambda mu: ch[mu][x] if 0 <= x <= deg else 0
                lhs = Fraction(0)
                for mu in mus:
                    v = coef(a)(mu) * coef(b)(mu) - (coef(a + 1)(mu) * coef(b - 1)(mu) if b >= 1 else 0)
                    lhs += Fraction(v * chi[(nu, mu)], z(mu))
                assert lhs.denominator == 1
                lhs = int(lhs)
                if s <= math.ceil(n / 2) + 1 and lhs < 0:
                    neg += 1
                    bad += 1
                    print("NEGATIVE in the uniform range:", n, nu, a, b, lhs)
                if s <= n - nu2:
                    rhs = model_mult(kappa, a, b)
                    if lhs != rhs:
                        bad += 1
                        print("IDENTITY FAILS:", n, nu, a, b, lhs, rhs)
                    else:
                        eq += 1
                elif s == n - nu2 + 1 and s <= 8:
                    rhs = model_mult(kappa, a, b)
                    if lhs != rhs:
                        first_fail.append((nu, a, b, lhs, rhs))
    print("n=%d: identity checked in %d cases; uniform-range negatives %d; first term beyond n-nu_2 differing in %d cases%s"
          % (n, eq, neg, len(first_fail), (" e.g. " + str(first_fail[:2])) if first_fail else ""))
print("ALL AGREE" if bad == 0 else "DISAGREEMENTS: %d" % bad)
