r"""Finite computations for the paper "Equivariant log-concavity of coinvariant algebras: the stable range and the exceptional types"
(Claude Opus 5.5 at effort max, 1 December 2026). Integers are exact: products are computed modulo several 21-bit primes in double precision (no rounding: every sum stays below
2^53) and recombined by the Chinese remainder theorem, with the bound N_nu(1,1) = |W| deg(nu) on the sums.

Part A  symmetric groups: D_nu(a,b) = <nu, R_a x R_b> - <nu, R_{a+1} x R_{b-1}> >= 0 for all nu and all a >= b, n <= NA; and D_nu(a,b) <= D_nu(a+1,b+1)
        for a + b < M (for a = b this is Gui's unimodality).
Part B  W(B_n), 2 <= n <= NB, and W(D_n), 4 <= n <= NB.
Part C  W(E_6), W(E_7), W(E_8), W(F_4), W(G_2), W(H_3), W(H_4), with the class representatives and character tables of PyCox (M. Geck, LMS J. Comput. Math. 15 (2012),
        231-256, supplementary file); dihedral groups directly.
Part D  the formulas of Section 3 and 4 against characters: symmetric groups n <= 10, all degrees <= n; W(B_n), n <= 6, all degrees <= n + 1.
Part E  all n, degrees <= 20: n <= 38 with the formula of Proposition 3.1, truncated.
Part F  multiplication by Omega on R x R, n <= 5, ranks over the rational numbers.
usage: python -B SER_COMPLEXITY_I_GCT_verify_coinvariants.py [fast]      (PYCOX = folder with pycox.py, for Part C)"""
import contextlib
import io
import itertools
import os
import sys
import time
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from math import comb, factorial, prod

import numpy as np
from sympy import prevprime

sys.stdout.reconfigure(encoding="utf-8")
FAST = "fast" in sys.argv
NA, NB = (14, 8) if FAST else (22, 12)
PYCOX = os.environ.get("SER_GCT_PYCOX", "")
COUNT = [0, 0]
# Portability and exactness audit: GPT-6 Astra (OpenAI), ChatGPT Pro mode, 2026-12-01.
# Source SHA256: dc28c7b0be2788b72e31866185f513ff06dbd0a60016b85523c5f8ebc362f217
T0 = time.time()


def ok(cond, text):
    COUNT[0 if cond else 1] += 1
    print(("ok   " if cond else "FAIL ") + text + "  [%.0f s]" % (time.time() - T0), flush=True)


def partitions(n, m=None):
    if m is None:
        m = n
    if n == 0:
        yield ()
        return
    for k in range(min(n, m), 0, -1):
        for r in partitions(n - k, k):
            yield (k,) + r


def zee(p):
    z = 1
    for d, m in Counter(p).items():
        z *= d ** m * factorial(m)
    return z


def shape(mask, n):
    pos = [i for i in range(2 * n + 1) if (mask >> i) & 1]
    lam = sorted((p - i for i, p in enumerate(pos)), reverse=True)
    return tuple(x for x in lam if x > 0)


def add_strips(mask, k):
    """(new mask, sign) for all border strips of length k added to the partition with this set of first-column hook numbers."""
    mm = mask
    while mm:
        low = mm & (-mm)
        p = low.bit_length() - 1
        q = p + k
        if not (mask >> q) & 1:
            between = (mask >> (p + 1)) & ((1 << (q - p - 1)) - 1)
            yield (mask ^ low) | (1 << q), (-1 if bin(between).count("1") & 1 else 1)
        mm ^= low


@lru_cache(maxsize=None)
def sym_table(n):
    parts = list(partitions(n))
    idx = {p: i for i, p in enumerate(parts)}
    table = np.zeros((len(parts), len(parts)), dtype=object)

    def rec(prefix, state, rest, mx):
        if rest == 0:
            j = idx[prefix]
            for mask, c in state.items():
                table[idx[shape(mask, n)], j] = c
            return
        for k in range(min(rest, mx), 0, -1):
            new = {}
            for mask, c in state.items():
                for nm, s in add_strips(mask, k):
                    new[nm] = new.get(nm, 0) + s * c
            rec(prefix + (k,), {a: b for a, b in new.items() if b}, rest - k, k)

    rec((), {(1 << n) - 1: 1}, n, n)
    return parts, idx, table


def gradings(degs, dens):
    """prod (1 - q^d) / prod of the given denominators, each a list of coefficients with constant term 1."""
    Q = [1]
    for d in degs:
        new = Q + [0] * d
        for j, c in enumerate(Q):
            new[j + d] -= c
        Q = new
    M = sum(d - 1 for d in degs)
    out = []
    for den in dens:
        p = []
        for i in range(M + 1):
            v = Q[i] if i < len(Q) else 0
            for k in range(1, min(i, len(den) - 1) + 1):
                v -= den[k] * p[i - k]
            p.append(v)
        out.append(p)
    return M, out


def mulpoly(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] += x * y
    return r


def differences(T, Pm, cl, order, M, keep=None):
    """iterates over total degrees s: (pairs, matrix of <chi, R_a R_b> - <chi, R_{a+1} R_{b-1}>), exact."""
    fdim = max(abs(int(x)) for row in T for x in row)
    assert T.shape[1] * (2**21 - 1)**2 < 2**53, "float dot products are not provably exact"
    primes, pr, pp = [], 1, 1 << 21
    while pr < order * fdim * 16:
        pp = prevprime(pp)
        if order % pp:
            primes.append(pp)
            pr *= pp
    g = [[pow(primes[j] % p, p - 2, p) for j in range(i)] for i, p in enumerate(primes)]
    pre = [(np.array(T % p, dtype=np.float64), np.array(Pm % p, dtype=np.int64),
            np.array([(x % p) * pow(order % p, p - 2, p) % p for x in cl], dtype=np.int64)) for p in primes]
    for s in range(0, 2 * M + 1):
        prs = [(s - b, b) for b in range(max(0, s - M), s // 2 + 1)]
        A = np.array([x[0] for x in prs])
        B = np.array([x[1] for x in prs])
        digs = []
        for i, p in enumerate(primes):
            Tm, Pp, w = pre[i]
            pv = ((Pp[:, A] * Pp[:, B]) % p * w[:, None]) % p
            out = np.fmod(pv.T.astype(np.float64) @ Tm.T, p).astype(np.int64)
            D = out.copy()
            D[1:] -= out[:-1]
            x = D % p
            for j in range(i):
                x = ((x - digs[j]) % p) * g[i][j] % p
            digs.append(x)
        val = np.zeros(digs[0].shape, dtype=object)
        mul = 1
        for i, p in enumerate(primes):
            val = val + digs[i].astype(object) * mul
            mul *= p
        yield prs, np.where(val > pr // 2, val - pr, val)


def scan(T, Pm, cl, order, M, names):
    """negative differences D(a,b); and failures of D(a,b) <= D(a+1,b+1), a + b + 1 <= M (the second direction)."""
    neg, tot, first, two = 0, 0, None, 0
    before = {0: None, 1: None}
    for prs, val in differences(T, Pm, cl, order, M):
        tot += val.size
        mask = val < 0
        if mask.any():
            neg += int(mask.sum())
            if first is None:
                i, j = [int(x[0]) for x in np.nonzero(mask)]
                first = (prs[i], names[j], int(val[i, j]))
        s = prs[0][0] + prs[0][1]
        cur = {pr: val[i] for i, pr in enumerate(prs)}
        old = before[s % 2]
        if old is not None and s - 1 <= M:
            for (a, b), v in old.items():
                if (a + 1, b + 1) in cur:
                    two += int(((cur[(a + 1, b + 1)] - v) < 0).sum())
        before[s % 2] = cur
    return neg, tot, first, two


# ------------------------------------------------------------------ Part A
print("Part A: symmetric groups", flush=True)
for n in range(2, NA + 1):
    parts, idx, T = sym_table(n)
    M, rows = gradings(list(range(1, n + 1)), [__import__("functools").reduce(mulpoly, [[1] + [0] * (d - 1) + [-1] for d in rho], [1]) for rho in parts])
    Pm = np.array(rows, dtype=object)
    order = factorial(n)
    cl = [order // zee(p) for p in parts]
    neg, tot, first, two = scan(T, Pm, cl, order, M, parts)
    ok(neg == 0 and two == 0, "S_%d: %d differences, none negative; D(a,b) <= D(a+1,b+1) for all a + b < M" % (n, tot))
sym_table.cache_clear()


# ------------------------------------------------------------------ Part B
def bn_data(typ, n):
    bip = [(a, b) for k in range(n, -1, -1) for a in partitions(k) for b in partitions(n - k)]
    bidx = {p: i for i, p in enumerate(bip)}
    classes = [(a, b) for (a, b) in bip if typ == "B" or len(b) % 2 == 0]
    cidx = {c: j for j, c in enumerate(classes)}
    table = np.zeros((len(bip), len(classes)), dtype=object)
    full = (1 << n) - 1

    def mul(state, k, sign):
        new = {}
        for (mx, my), c in state.items():
            for nm, s in add_strips(mx, k):
                new[(nm, my)] = new.get((nm, my), 0) + s * c
            for nm, s in add_strips(my, k):
                new[(mx, nm)] = new.get((mx, nm), 0) + s * sign * c
        return {a: b for a, b in new.items() if b}

    def rec_minus(plus, minus, state, rest, mx):
        if rest == 0:
            if (plus, minus) in cidx:
                for (x, y), c in state.items():
                    table[bidx[(shape(x, n), shape(y, n))], cidx[(plus, minus)]] = c
            return
        for k in range(min(rest, mx), 0, -1):
            rec_minus(plus, minus + (k,), mul(state, k, -1), rest - k, k)

    def rec_plus(plus, state, rest, mx):
        rec_minus(plus, (), state, rest, rest)
        for k in range(min(rest, mx), 0, -1):
            rec_plus(plus + (k,), mul(state, k, 1), rest - k, k)

    rec_plus((), {(full, full): 1}, n, n)
    degs = [2 * i for i in range(1, n + 1)] if typ == "B" else [2 * i for i in range(1, n)] + [n]
    dens = []
    for rp, rm in classes:
        d = [1]
        for k in rp:
            d = mulpoly(d, [1] + [0] * (k - 1) + [-1])
        for k in rm:
            d = mulpoly(d, [1] + [0] * (k - 1) + [1])
        dens.append(d)
    M, rows = gradings(degs, dens)
    cl = [2 ** n * factorial(n) // (zee(rp) * zee(rm) * 2 ** (len(rp) + len(rm))) for rp, rm in classes]
    order = 2 ** n * factorial(n) // (1 if typ == "B" else 2)
    assert sum(cl) == order
    keep = list(range(len(bip))) if typ == "B" else [i for i, (a, b) in enumerate(bip) if a >= b]
    return table[keep], np.array(rows, dtype=object), cl, order, M, [bip[i] for i in keep]


print("Part B: types B and D", flush=True)
SECOND = {}
for typ, lo in (("B", 2), ("D", 4)):
    for n in range(lo, NB + 1):
        T, Pm, cl, order, M, names = bn_data(typ, n)
        neg, tot, first, two = scan(T, Pm, cl, order, M, names)
        if typ == "B" and n == 2:
            ok(neg == 2 and first[0] == (2, 2), "W(B_2): %d of %d differences are negative (degree 4 only), the first at %s" % (neg, tot, first))
        else:
            ok(neg == 0, "W(%s_%d): %d differences, none negative; failures of D(a,b) <= D(a+1,b+1): %d" % (typ, n, tot, two))
            SECOND["%s%d" % (typ, n)] = two


# ------------------------------------------------------------------ Part C
print("Part C: exceptional types", flush=True)
DEG = {"E6": [2, 5, 6, 8, 9, 12], "E7": [2, 6, 8, 10, 12, 14, 18], "E8": [2, 8, 12, 14, 18, 20, 24, 30], "F4": [2, 6, 8, 12], "G2": [2, 6], "H3": [2, 6, 10], "H4": [2, 12, 20, 30]}
if os.path.isfile(os.path.join(PYCOX, "pycox.py")):
    sys.path.insert(0, PYCOX)
    import warnings
    warnings.simplefilter("ignore")
    with contextlib.redirect_stdout(io.StringIO()):
        import pycox
        import functools
        pycox.reduce = functools.reduce

    class Z5:
        """a + b phi, phi^2 = phi + 1."""
        __slots__ = ("a", "b")

        def __init__(self, a, b=0):
            self.a, self.b = int(a), int(b)

        def __add__(self, o):
            return Z5(self.a + o.a, self.b + o.b)

        def __sub__(self, o):
            return Z5(self.a - o.a, self.b - o.b)

        def __mul__(self, o):
            return Z5(self.a * o.a + self.b * o.b, self.a * o.b + self.b * o.a + self.b * o.b)

    def conv(x):
        return Z5(x.a, x.b) if hasattr(x, "b") and hasattr(x, "a") else Z5(x)

    for name in ("E6", "E7", "E8", "F4", "G2", "H3", "H4"):
        W = pycox.coxeter(name[0], int(name[1]))
        ch = pycox.chartable(W)
        rank = int(name[1])
        cl = [int(x) for x in ch["classlengths"]]
        order = sum(cl)
        assert order == prod(DEG[name])
        K = len(cl)
        mats = [W.wordtomat(w) if w else pycox.idmat(range(rank), 1) for w in ch["classreps"]]

        def charpoly(m):
            """coefficients of det(1 - q m), by Faddeev and LeVerrier."""
            A = [[conv(x) for x in row] for row in m]
            N = len(A)
            Mk = [[Z5(0) for _ in range(N)] for _ in range(N)]
            c = [Z5(1)]
            for k in range(1, N + 1):
                AM = [[functools.reduce(lambda u, v: u + v, (A[i][l] * Mk[l][j] for l in range(N))) for j in range(N)] for i in range(N)]
                for i in range(N):
                    AM[i][i] = AM[i][i] + c[-1]
                Mk = AM
                tr = functools.reduce(lambda u, v: u + v, (A[i][l] * Mk[l][i] for i in range(N) for l in range(N)))
                assert tr.a % k == 0 and tr.b % k == 0
                c.append(Z5(-tr.a // k, -tr.b // k))
            return c
        cps = [charpoly(m) for m in mats]
        if name[0] != "H":
            assert all(x.b == 0 for c in cps for x in c)
            M, rows = gradings(DEG[name], [[x.a for x in c] for c in cps])
            T = np.array([[int(x) for x in row] for row in ch["irreducibles"]], dtype=object)
            G = (T * np.array(cl, dtype=object)[None, :]) @ T.T
            orth = all(int(G[i, j]) == (order if i == j else 0) for i in range(K) for j in range(K))
            Pm = np.array(rows, dtype=object)
            fd = (T * np.array(cl, dtype=object)[None, :]) @ Pm
            fine = all(int(x) >= 0 and int(x) % order == 0 for x in fd.flatten()) and all(sum(int(x) // order for x in fd[i]) == int(T[i, [j for j in range(K) if not ch["classreps"][j]][0]]) for i in range(K))
            neg, tot, first, two = scan(T, Pm, cl, order, M, ch["charnames"])
        else:
            # exact arithmetic in Z[phi]
            M = sum(d - 1 for d in DEG[name])
            Q = [1]
            for d in DEG[name]:
                new = Q + [0] * d
                for j, c in enumerate(Q):
                    new[j + d] -= c
                Q = new
            Pa = np.zeros((K, M + 1), dtype=object)
            Pb = np.zeros((K, M + 1), dtype=object)
            for j, c in enumerate(cps):
                p = []
                for i in range(M + 1):
                    v = Z5(Q[i] if i < len(Q) else 0)
                    for k in range(1, min(i, rank) + 1):
                        v = v - c[k] * p[i - k]
                    p.append(v)
                Pa[j], Pb[j] = [x.a for x in p], [x.b for x in p]
            Ta = np.array([[conv(x).a for x in row] for row in ch["irreducibles"]], dtype=object)
            Tb = np.array([[conv(x).b for x in row] for row in ch["irreducibles"]], dtype=object)
            c = np.array(cl, dtype=object)

            def mult(Xa, Xb):
                """sum over classes of cl * T * X for X of shape (K, N): pair (rational part, phi part)."""
                a = (Ta * c) @ Xa + (Tb * c) @ Xb
                b = (Ta * c) @ Xb + (Tb * c) @ Xa + (Tb * c) @ Xb
                return a, b
            ga, gb = mult(Ta.T, Tb.T)
            orth = all(int(ga[i, j]) == (order if i == j else 0) and int(gb[i, j]) == 0 for i in range(K) for j in range(K))
            fa, fb = mult(Pa, Pb)
            fine = all(int(x) >= 0 and int(x) % order == 0 for x in fa.flatten()) and all(int(x) == 0 for x in fb.flatten())
            identity_class = next(j for j, word in enumerate(ch["classreps"]) if not word)
            fine = fine and all(sum(int(x) // order for x in fa[i]) == int(Ta[i, identity_class]) and int(Tb[i, identity_class]) == 0 for i in range(K))
            neg, tot, first, two = 0, 0, None, None
            for s in range(0, 2 * M + 1):
                prs = [(s - b, b) for b in range(max(0, s - M), s // 2 + 1)]
                A, B = [x[0] for x in prs], [x[1] for x in prs]
                Xa = Pa[:, A] * Pa[:, B] + Pb[:, A] * Pb[:, B]
                Xb = Pa[:, A] * Pb[:, B] + Pb[:, A] * Pa[:, B] + Pb[:, A] * Pb[:, B]
                va, vb = mult(Xa, Xb)
                assert all(int(x) == 0 for x in vb.flatten()) and all(int(x) % order == 0 for x in va.flatten())
                v = (va // order).T
                D = v.copy()
                D[1:] = D[1:] - v[:-1]
                tot += D.size
                for i, j in zip(*np.nonzero(D < 0)):
                    neg += 1
                    if first is None:
                        first = (prs[i], ch["charnames"][j], int(D[i, j]))
        ok(orth and fine, "W(%s): orthogonality of the table; every fake degree has nonnegative integral coefficients and the right sum" % name)
        if name in ("E6", "E7", "E8"):
            ok(neg == 0, "W(%s): %d differences, none negative; failures of D(a,b) <= D(a+1,b+1): %d" % (name, tot, two))
            SECOND[name] = two
        else:
            ok(neg > 0, "W(%s): %d of %d differences are negative, the first at %s" % (name, neg, tot, first))
else:
    print("     SKIPPED: PyCox unavailable; Part C is NOT verified")
print("     failures in the second direction:", SECOND)
# dihedral groups I_2(m): R_0 = 1, R_d = V_d (1 <= d <= m - 1), R_m = det; V_d = V_{-d} = V_{d + m}, V_0 = 1 + det
for m in range(3, 13):
    def piece(d):
        if d < 0 or d > m:
            return None
        return {0: ["1"], m: ["det"]}.get(d, None) or [d]

    def V(d):
        d %= m
        d = min(d, m - d)
        if d == 0:
            return Counter({"1": 1, "det": 1})
        if 2 * d == m:
            return Counter({"e1": 1, "e2": 1})
        return Counter({d: 1})

    def tens(a, b):
        if min(a, b) < 0 or max(a, b) > m:
            return Counter()
        if a in (0, m) and b in (0, m):
            return Counter({"1" if a == b else "det": 1})
        if a in (0, m):
            return V(b)
        if b in (0, m):
            return V(a)
        return V(a + b) + V(a - b)
    fails = [(a, b) for a in range(m + 1) for b in range(1, a + 1) if tens(a + 1, b - 1) - tens(a, b)]
    ok((not fails) == (m == 3), "I_2(%d): %s" % (m, "none negative" if not fails else "fails at %s" % fails[:4]))

# ------------------------------------------------------------------ Part D
print("Part D: the formulas of Sections 3 and 4 against characters", flush=True)


def trunc_mul(f, g, D):
    r = {}
    for (a, b), x in f.items():
        for (c, d), y in g.items():
            if a + b + c + d <= D:
                r[(a + c, b + d)] = r.get((a + c, b + d), 0) + x * y
    return r


def power_alphabet(j, D, letters):
    """p_j of the alphabet of the monomials q^a t^b, (a, b) in letters (a function), up to total degree D."""
    return {(j * a, j * b): 1 for a in range(D // j + 1) for b in range(D // j + 1 - a) if letters(a, b)}


@lru_cache(maxsize=None)
def schur_alphabet(kappa, D, which):
    """s_kappa of the alphabet, truncated at total degree D, by the Frobenius formula."""
    k = sum(kappa)
    if k == 0:
        return {(0, 0): 1}
    letters = ALPH[which]
    parts, idx, T = sym_table(k)
    tot = {}
    for j, rho in enumerate(parts):
        c = int(T[idx[kappa], j])
        if c == 0:
            continue
        f = power_rho(rho, D, which)
        w = factorial(k) // zee(rho) * c
        for e, x in f.items():
            tot[e] = tot.get(e, 0) + w * x
    out = {}
    for e, x in tot.items():
        assert x % factorial(k) == 0
        if x:
            out[e] = x // factorial(k)
    return out


@lru_cache(maxsize=None)
def power_rho(rho, D, which):
    f = {(0, 0): 1}
    for j in rho:
        f = trunc_mul(f, power_alphabet(j, D, ALPH[which]), D)
    return f


ALPH = {"A'": lambda a, b: a + b >= 1, "E'": lambda a, b: a + b >= 1 and (a + b) % 2 == 0, "O": lambda a, b: (a + b) % 2 == 1}


def geometric(letters, D):
    """H of the alphabet (generating function of multisets), truncated."""
    f = {(0, 0): 1}
    for a in range(D + 1):
        for b in range(D + 1 - a):
            if letters(a, b):
                g = {(a * e, b * e): 1 for e in range(D // (a + b) + 1)}
                f = trunc_mul(f, g, D)
    return f


def gl2(f, D):
    """Schur coefficients in two variables: coefficients of (1 - t/q) f at (a, b), a >= b."""
    return {(a, b): f.get((a, b), 0) - f.get((a + 1, b - 1), 0) for a in range(D + 1) for b in range(min(a, D - a) + 1)}


def removed(nu, k):
    """nu^(k) = (nu_1 + 1, ..., nu_{k-1} + 1, nu_{k+1}, ...)."""
    nu = list(nu) + [0] * (k + 1)
    return tuple(x for x in [y + 1 for y in nu[:k - 1]] + nu[k:] if x > 0)


NS = 8 if FAST else 10
for n in range(2, NS + 1):
    parts, idx, T = sym_table(n)
    M, rows = gradings(list(range(1, n + 1)), [__import__("functools").reduce(mulpoly, [[1] + [0] * (d - 1) + [-1] for d in rho], [1]) for rho in parts])
    Pm = np.array(rows, dtype=object)
    order = factorial(n)
    cl = [order // zee(p) for p in parts]
    diffs = {}
    for prs, val in differences(T, Pm, cl, order, M):
        if prs[0][0] + prs[0][1] > n:
            break
        for i, pr in enumerate(prs):
            diffs[pr] = val[i]
    HB = geometric(lambda a, b: a >= 1 and b >= 1, n)
    good_stable = good_all = sharp = True
    for j, nu in enumerate(parts):
        T_nu = {}
        for k in range(1, n + 3):
            mu = removed(nu, k)
            if sum(mu) > n:
                continue
            for e, x in schur_alphabet(mu, n, "A'").items():
                T_nu[e] = T_nu.get(e, 0) + (-1) ** (k - 1) * x
        f = gl2(trunc_mul(HB, T_nu, n), n)
        kap = tuple(nu[1:])
        h = gl2(trunc_mul(HB, schur_alphabet(kap, n, "A'"), n), n)
        nu2 = nu[1] if len(nu) > 1 else 0
        for (a, b), x in f.items():
            if a > M:
                real = 0 - 0
                continue
            real = int(diffs[(a, b)][j])
            good_all &= (x == real)
            if a + b <= n - nu2:
                good_stable &= (h[(a, b)] == real)
        if nu2 >= 1:
            d = n - nu2 + 1
            differs = any(h[(a, d - a)] != (int(diffs[(a, d - a)][j]) if a <= M else 0) for a in range((d + 1) // 2, d + 1))
            sharp &= (differs == (len(nu) <= 3))
    ok(good_stable, "S_%d: Theorem 1.1 for every nu and every a + b <= n - nu_2" % n)
    ok(good_all, "S_%d: Proposition 3.1 in all degrees <= n" % n)
    ok(sharp, "S_%d: in degree n - nu_2 + 1 the formula of Theorem 1.1 fails exactly for 2 or 3 rows" % n)
for n in range(2, (4 if FAST else 6) + 1):
    Tb, Pm, cl, order, M, names = bn_data("B", n)
    D = n + 1
    diffs = {}
    for prs, val in differences(Tb, Pm, cl, order, M):
        if prs[0][0] + prs[0][1] > D + 1:
            break
        for i, pr in enumerate(prs):
            diffs[pr] = val[i]
    HB = geometric(lambda a, b: a >= 1 and b >= 1 and (a + b) % 2 == 0, D)
    good = True
    for j, (al, be) in enumerate(names):
        f = trunc_mul(HB, schur_alphabet(tuple(al[1:]), D, "E'"), D)
        f = gl2(trunc_mul(f, schur_alphabet(be, D, "O"), D), D)
        for (a, b), x in f.items():
            if a <= M:
                good &= (x == int(diffs[(a, b)][j]))
    ok(good, "W(B_%d): Theorem 1.3 for every label and every a + b <= n + 1" % n)

# ------------------------------------------------------------------ Part E
print("Part E: all n, small degrees", flush=True)
D = 12 if FAST else 20
expo = [(a, d - a) for d in range(D + 1) for a in range(d, -1, -1)]
pos = {e: i for i, e in enumerate(expo)}
letters = [e for e in expo if sum(e) >= 1]
# s_mu[X'] for all |mu| <= D, truncated at degree D
pw = {}


def pvec(rho):
    if rho in pw:
        return pw[rho]
    if not rho:
        v = np.zeros(len(expo), dtype=object)
        v[0] = 1
    else:
        base = pvec(rho[1:])
        j = rho[0]
        v = np.zeros(len(expo), dtype=object)
        for i, x in enumerate(base):
            if x == 0:
                continue
            a, b = expo[i]
            for (c, d) in letters:
                if a + b + j * (c + d) > D:
                    break
                v[pos[(a + j * c, b + j * d)]] += x
    pw[rho] = v
    return v


S = {(): pvec(())}
for k in range(1, D + 1):
    parts, idx, T = sym_table(k)
    P = np.array([pvec(tuple(r)) for r in parts], dtype=object)
    cls = np.array([factorial(k) // zee(r) for r in parts], dtype=object)
    cols = [i for i in range(len(expo)) if sum(expo[i]) >= k]
    val = (T * cls[None, :]) @ P[:, cols]
    for i, mu in enumerate(parts):
        v = np.zeros(len(expo), dtype=object)
        for c, x in zip(cols, val[i]):
            assert x % factorial(k) == 0
            v[c] = x // factorial(k)
        S[mu] = v
print("     Schur functions of X' up to degree %d: %d  [%.0f s]" % (D, len(S), time.time() - T0), flush=True)
kappas = list(S)
HB = geometric(lambda a, b: a >= 1 and b >= 1, D)
worst = 0
for n in range(2, 2 * D - 1):
    tail = {(0, 0): 1}
    for i in range(n + 1, D + 1):
        for e in ((i, 0), (0, i)):
            tail = trunc_mul(tail, {(e[0] * c, e[1] * c): 1 for c in range(D // i + 1)}, D)
    mulser = trunc_mul(HB, tail, D)
    L = np.zeros((len(expo), len(expo)), dtype=np.int64)          # row e of the result from row e' of T
    for (a, b), x in mulser.items():
        for (c, d), i in pos.items():
            if a + b + c + d <= D:
                L[i, pos[(a + c, b + d)]] += x
    nus, Tm = [], []
    for kap in kappas:
        k = sum(kap)
        if k > n or (kap and n - k < kap[0]):
            continue
        nu = (n - k,) + kap
        v = S[kap].copy()
        for j in range(2, D + 3):
            mu = removed(nu, j)
            if sum(mu) <= D:
                v = v + (-1) ** (j - 1) * S[mu]
        nus.append(nu)
        Tm.append(v)
    A = np.array(Tm, dtype=object)
    assert max(abs(int(x)) for x in A.flatten()) * int(np.abs(L).sum(axis=0).max()) < 2 ** 62
    N = A.astype(np.int64) @ L
    bad = 0
    negcoef = int((N < 0).sum())
    for d in range(D + 1):
        for b in range(1, d // 2 + 1):
            a = d - b
            diff = N[:, pos[(a, b)]] - N[:, pos[(a + 1, b - 1)]]
            bad += int((diff < 0).sum())
    worst += bad + negcoef
    if n in (2, 10, 20, 2 * D - 2):
        print("     n = %d: %d labels, %d negative differences, %d negative multiplicities  [%.0f s]" % (n, len(nus), bad, negcoef, time.time() - T0), flush=True)
ok(worst == 0, "S_n for all n <= %d, total degree <= %d: no negative difference" % (2 * D - 2, D))

# ------------------------------------------------------------------ Part F
print("Part F: multiplication by Omega", flush=True)
try:
    from flint import fmpz_mat
except ImportError:
    fmpz_mat = None


def omega(m):
    M = m * (m - 1) // 2
    basis = list(itertools.product(*[range(i + 1) for i in range(m)]))
    bydeg = [[] for _ in range(M + 1)]
    index = {}
    for a in basis:
        index[a] = len(bydeg[sum(a)])
        bydeg[sum(a)].append(a)
    terms = []
    for i in range(m):
        t = [c for c in itertools.product(range(i + 2), repeat=m - i) if sum(c) == i + 1 and c[0] != i + 1]
        terms.append(t)

    @lru_cache(maxsize=None)
    def nf(a):
        for i in range(m):
            if a[i] > i:
                res = {}
                base = list(a)
                base[i] -= i + 1
                for c in terms[i]:
                    b = list(base)
                    for j, e in enumerate(c):
                        b[i + j] += e
                    for k, v in nf(tuple(b)):
                        res[k] = res.get(k, 0) - v
                return tuple((k, v) for k, v in res.items() if v)
        return ((a, 1),)

    def mult(i, d):
        A = np.zeros((len(bydeg[d + 1]), len(bydeg[d])), dtype=object)
        for j, a in enumerate(bydeg[d]):
            b = list(a)
            b[i] += 1
            for k, v in nf(tuple(b)):
                A[index[k], j] += v
        return A
    X = [[mult(i, d) for d in range(M)] for i in range(m)]
    defect = {}
    for c in range(M + 1):
        for b in range(c, M + 1):
            k = M - b - c
            if k <= 0:
                continue
            dc, db = len(bydeg[c]), len(bydeg[b])
            N = dc * db
            T = np.zeros((dc, db, N), dtype=object)
            for i in range(dc):
                for j in range(db):
                    T[i, j, i * db + j] = 1
            cc, bb = c, b
            for _ in range(k):
                out = None
                for i in range(m):
                    U = np.tensordot(X[i][cc], T, axes=(1, 0))
                    V = np.tensordot(X[i][bb], U, axes=(1, 1)).transpose(1, 0, 2)
                    out = V if out is None else out + V
                T = out
                cc += 1
                bb += 1
            mat = T.reshape(T.shape[0] * T.shape[1], N)
            if fmpz_mat is not None:
                r = fmpz_mat([[int(x) for x in row] for row in mat]).rank()
            else:
                from sympy import Matrix
                r = Matrix(mat.tolist()).rank()
            if r != N:
                defect[(c, b)] = (N, r)
    return defect


for m in (2, 3, 4) if FAST else (2, 3, 4, 5):
    d = omega(m)
    expect = {2: {}, 3: {(1, 1): (4, 2)}, 4: {}, 5: {(1, 6): (80, 74), (2, 6): (180, 176), (3, 6): (300, 289), (4, 4): (400, 388)}}[m]
    ok(d == expect, "n = %d: bidegrees (c, b), c <= b, where the power of Omega is not bijective: %s" % (m, d if d else "none"))
print("%d checks passed, %d failed, %.0f s" % (COUNT[0], COUNT[1], time.time() - T0))
