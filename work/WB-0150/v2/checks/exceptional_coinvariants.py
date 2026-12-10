r"""Exact exceptional coinvariant witnesses and invariant-degree certificates.

Arithmetic and matrix helpers: Claude Opus 5.5 (Anthropic), effort max.
Molien/distribution extension: GPT-6 Astra (OpenAI), ChatGPT Pro mode.
Python 3.9+, standard library only.

Usage: python -I -B exceptional_coinvariants.py F4 H3 H4
The JSON contains the full determinant distribution, invariant dimensions,
reconstructed generator degrees, and all three character witness sums.
"""
import sys
import json
from itertools import permutations
from collections import Counter

def mul(a, b):
    return (a[0] * b[0] + a[1] * b[1], a[0] * b[1] + a[1] * b[0] + a[1] * b[1])


def add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def neg(a):
    return (-a[0], -a[1])


Z0, Z1, PHI = (0, 0), (1, 0), (0, 1)


def matmul(A, B):
    n = len(A)
    return tuple(tuple(_dot(A[i], [B[k][j] for k in range(n)]) for j in range(n)) for i in range(n))


def _dot(r, c):
    s = Z0
    for x, y in zip(r, c):
        if x != Z0 and y != Z0:
            s = add(s, mul(x, y))
    return s


def pmul(p, q):          # polynomials in z with Z[phi] coefficients, lists
    out = [Z0] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        if x == Z0:
            continue
        for j, y in enumerate(q):
            if y != Z0:
                out[i + j] = add(out[i + j], mul(x, y))
    return out


def padd(p, q):
    n = max(len(p), len(q))
    return [add(p[i] if i < len(p) else Z0, q[i] if i < len(q) else Z0) for i in range(n)]


def sign(perm):
    s, p = 1, list(perm)
    for i in range(len(p)):
        for j in range(i + 1, len(p)):
            if p[i] > p[j]:
                s = -s
    return s


def det_one_minus_zA(A):
    n = len(A)
    M = [[[Z1 if i == j else Z0, neg(A[i][j])] for j in range(n)] for i in range(n)]   # entries: delta_ij - z A_ij
    total = [Z0]
    for perm in permutations(range(n)):
        term = [Z1]
        for i in range(n):
            term = pmul(term, M[i][perm[i]])
        if sign(perm) < 0:
            term = [neg(x) for x in term]
        total = padd(total, term)
    return total


def group(C):
    n = len(C)
    gens = []
    for i in range(n):
        g = [[Z1 if r == c else Z0 for c in range(n)] for r in range(n)]
        g[i] = [add(Z1 if i == j else Z0, neg(C[i][j])) for j in range(n)]
        gens.append(tuple(tuple(r) for r in g))
    I = tuple(tuple(Z1 if r == c else Z0 for c in range(n)) for r in range(n))
    seen, frontier = {I}, [I]
    while frontier:
        new = []
        for A in frontier:
            for s in gens:
                B = matmul(s, A)
                if B not in seen:
                    seen.add(B)
                    new.append(B)
        frontier = new
    return list(seen)


def series_inverse(d, N):        # coefficients h_0..h_N of 1/d(z), d_0 = 1
    h = [Z1]
    for k in range(1, N + 1):
        s = Z0
        for j in range(1, min(k, len(d) - 1) + 1):
            s = add(s, mul(d[j], h[k - j]))
        h.append(neg(s))
    return h


Ph = (0, 1)
CART = {
    "F4": [[(2, 0), (-1, 0), Z0, Z0], [(-1, 0), (2, 0), (-1, 0), Z0], [Z0, (-2, 0), (2, 0), (-1, 0)], [Z0, Z0, (-1, 0), (2, 0)]],
    "H4": [[(2, 0), neg(Ph), Z0, Z0], [neg(Ph), (2, 0), (-1, 0), Z0], [Z0, (-1, 0), (2, 0), (-1, 0)], [Z0, Z0, (-1, 0), (2, 0)]],
}
CART["H3"] = [row[:3] for row in CART["H4"][:3]]
DEG = {"F4": (2, 6, 8, 12), "H3": (2, 6, 10), "H4": (2, 12, 20, 30)}
A_OF = {"F4": 9, "H3": 7, "H4": 12}
EXPECT = {"F4": (1152, 9, 102, 103), "H3": (120, 4, 9, 10), "H4": (14400, 16, 64, 65)}


def eta(W, h):
    if W == "F4":
        return add(h[2], neg(Z1))
    if W == "H3":
        return add(add(h[4], neg(mul((2, 0), h[2]))), Z1)
    t = neg(Z1)
    for x in (h[8], mul(h[1], h[1]), mul(h[2], h[2]), neg(mul(h[3], h[1])), neg(mul(h[5], h[1])), neg(mul(h[6], h[2])), mul(h[9], h[1])):
        t = add(t, x)
    return t



def as_integer(x):
    assert x[1] == 0, ("nonzero phi coefficient", x)
    return x[0]


def certificate(W):
    G = group(CART[W])
    order = len(G)
    assert order == EXPECT[W][0], (W, "order", order)
    distribution = Counter(tuple(det_one_minus_zA(A)) for A in G)
    rank = len(CART[W])
    a = A_OF[W]
    cutoff = max(DEG[W])
    N = max(a + 1, 9, cutoff)
    sum_h = [Z0] * (N + 1)
    totals = dict(eta2=Z0, aa=Z0, pm=Z0)
    Q = [Z1]
    for degree in DEG[W]:
        factor = [Z0] * (degree + 1)
        factor[0], factor[degree] = Z1, neg(Z1)
        Q = pmul(Q, factor)
    for det, count in distribution.items():
        h = series_inverse(det, N)
        for d in range(N + 1):
            sum_h[d] = add(sum_h[d], mul((count, 0), h[d]))
        c = []
        for d in range(N + 1):
            value = Z0
            for j in range(min(d, len(Q)-1) + 1):
                value = add(value, mul(Q[j], h[d-j]))
            c.append(value)
        e = eta(W, h)
        for name,value in [('eta2',mul(e,e)),('aa',mul(e,mul(c[a],c[a]))),
                           ('pm',mul(e,mul(c[a+1],c[a-1])))]:
            totals[name] = add(totals[name], mul((count,0),value))
    invariant_dimensions = []
    for d in range(cutoff + 1):
        value = as_integer(sum_h[d])
        assert value % order == 0, (W, d, "nonintegral Molien average")
        invariant_dimensions.append(value // order)
    known = [1] + [0] * cutoff
    recovered = []
    for d in range(1, cutoff + 1):
        new = invariant_dimensions[d] - known[d]
        assert new >= 0, (W, d, "negative new-generator count")
        for _ in range(new):
            recovered.append(d)
            for j in range(d, cutoff + 1):
                known[j] += known[j-d]
        assert len(recovered) <= rank, (W, "too many generators")
        assert known[d] == invariant_dimensions[d]
    assert len(recovered) == rank
    assert tuple(recovered) == DEG[W]
    assert known == invariant_dimensions
    identity = tuple(tuple(Z1 if i == j else Z0 for j in range(rank)) for i in range(rank))
    dimension = as_integer(eta(W,series_inverse(det_one_minus_zA(identity),N)))
    integers = {k:as_integer(v) for k,v in totals.items()}
    assert dimension == EXPECT[W][1]
    assert integers['eta2'] == order
    assert integers['aa'] == EXPECT[W][2]*order
    assert integers['pm'] == EXPECT[W][3]*order
    return {
        'group': W,
        'cartan_matrix_pairs': CART[W],
        'order': order,
        'arithmetic': 'Pairs [u,v] represent u+v*phi, with phi^2=phi+1.',
        'determinant_method': 'Exact Laplace expansion; identical helper to the credited antecedent program.',
        'determinant_distribution': [
            {'coefficients': list(det), 'multiplicity': count}
            for det,count in sorted(distribution.items())
        ],
        'molien_cutoff': cutoff,
        'invariant_dimensions': invariant_dimensions,
        'generator_degrees_recovered_from_dimensions': recovered,
        'polynomiality_input': 'Chevalley, Theorem A: a real reflection invariant ring has exactly rank-many polynomial generators.',
        'eta_dimension': dimension,
        'diagonal_degree': a,
        'sum_eta_squared': integers['eta2'],
        'sum_eta_c_a_squared': integers['aa'],
        'sum_eta_c_a_plus_1_c_a_minus_1': integers['pm'],
        'tensor_multiplicities': [integers['aa']//order,integers['pm']//order],
        'adjacent_difference': (integers['aa']-integers['pm'])//order,
        'all_phi_coefficients_zero_in_reported_sums': True,
        'checks_passed': True
    }


if __name__ == '__main__':
    requested = sys.argv[1:] or ['F4','H3','H4']
    assert requested and len(set(requested)) == len(requested)
    assert all(w in CART for w in requested)
    result = {
        'schema': 'exceptional-coinvariants-certificate-1',
        'scope': 'Only F4,H3,H4 matrix enumeration, determinant distribution, Molien invariant degrees, and the displayed witness norms/multiplicities.',
        'certificates': [certificate(w) for w in requested],
        'all_checks_passed': True
    }
    print(json.dumps(result,sort_keys=True,indent=2))
