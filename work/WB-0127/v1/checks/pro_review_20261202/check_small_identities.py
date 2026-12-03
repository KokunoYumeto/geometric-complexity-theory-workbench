#!/usr/bin/env python3
"""GPT-6 Astra Pro (OpenAI), 2026-12-02; CC0 1.0.

Exact, independent implementation from the submitted formulas after reading
the submitted proof. This is a targeted proof/computation check, not a blind
independent re-proof. All arithmetic affecting assertions is integer/rational.
"""
from __future__ import annotations

import hashlib
import itertools
import json
import math
from fractions import Fraction
from functools import lru_cache
from pathlib import Path


def sign(sequence):
    return -1 if sum(a > b for i, a in enumerate(sequence)
                     for b in sequence[i + 1:]) % 2 else 1


def parameters(edges, m):
    degree = [sum(v in e for e in edges) for v in range(m)]
    assert len(set(degree)) == 1 and degree[0] > 0
    n = degree[0]
    D = len(edges[0])
    assert D % 2 == 1 and m % (2 * D) == 0
    assert all(len(e) == D and tuple(sorted(set(e))) == tuple(e) for e in edges)
    assert D * len(edges) == m * n
    return D, n, m // D


def perfect_matchings(edges, m):
    """List indexed-edge partitions of the vertices; repeated edges allowed."""
    vertex_masks = [sum(1 << v for v in e) for e in edges]
    by_vertex = [[i for i, e in enumerate(edges) if v in e] for v in range(m)]
    full = (1 << m) - 1
    out = []

    def rec(covered, chosen):
        if covered == full:
            ids = tuple(sorted(chosen))
            out.append((sum(1 << i for i in ids), ids,
                        sign(tuple(v for i in ids for v in edges[i]))))
            return
        v = (full ^ covered).bit_length() - 1
        for i in by_vertex[v]:
            if not (covered & vertex_masks[i]):
                rec(covered | vertex_masks[i], chosen + (i,))

    rec(0, ())
    assert len({x[0] for x in out}) == len(out)
    return out


def wedge_count(edges, m):
    """Unordered factorization count and signed q evaluation divided by n!."""
    D, n, block_size = parameters(edges, m)
    matchings = perfect_matchings(edges, m)
    by_edge = [[] for _ in edges]
    for matching in matchings:
        assert len(matching[1]) == block_size
        for i in matching[1]:
            by_edge[i].append(matching)

    @lru_cache(None)
    def rec(remaining):
        if not remaining:
            return 1, 1
        pivot = (remaining & -remaining).bit_length() - 1
        count = signed = 0
        for mask, ids, vertex_sign in by_edge[pivot]:
            if mask & remaining != mask:
                continue
            parity = sum((remaining & ((1 << i) - 1)).bit_count() - j
                         for j, i in enumerate(ids))
            c, s = rec(remaining ^ mask)
            count += c
            signed += (-1 if parity % 2 else 1) * vertex_sign * s
        return count, signed

    count, signed = rec((1 << len(edges)) - 1)
    return {"perfect_matchings": len(matchings), "unordered": count,
            "signed_wedge": signed, "q_power_value": math.factorial(n) * signed}


def incidence_count(edges, m):
    """Direct sum over proper edge colourings, no matching/wedge signs."""
    _, n, _ = parameters(edges, m)
    occupied = [0] * m
    colours = [-1] * len(edges)
    count = signed = 0
    by_vertex = [[i for i, e in enumerate(edges) if v in e] for v in range(m)]

    def rec(i):
        nonlocal count, signed
        if i == len(edges):
            assert all(x == (1 << n) - 1 for x in occupied)
            weight = math.prod(sign(tuple(colours[j] for j in indices))
                               for indices in by_vertex)
            count += 1
            signed += weight
            return
        forbidden = 0
        for v in edges[i]:
            forbidden |= occupied[v]
        for colour in range(n):
            bit = 1 << colour
            if forbidden & bit:
                continue
            for v in edges[i]:
                occupied[v] |= bit
            colours[i] = colour
            rec(i + 1)
            for v in edges[i]:
                occupied[v] ^= bit

    rec(0)
    return {"proper_colourings": count, "P_value": signed}


def alpha_beta(edges, m):
    _, n, _ = parameters(edges, m)
    alpha = sum(a > b for i, edge in enumerate(edges)
                for later in edges[i + 1:] for a in edge for b in later)
    beta = math.comb(m, 2) * math.comb(n, 2)
    return (-1 if alpha % 2 else 1), (-1 if beta % 2 else 1)


def latin_squares(t):
    rows = list(itertools.permutations(range(t)))
    used = [set() for _ in range(t)]
    out = []

    def rec(chosen):
        if len(chosen) == t:
            out.append(tuple(chosen))
            return
        for row in rows:
            if any(row[j] in used[j] for j in range(t)):
                continue
            for j in range(t):
                used[j].add(row[j])
            rec(chosen + [row])
            for j in range(t):
                used[j].remove(row[j])

    rec([])
    return out


def latin_construction(D, t):
    return [tuple([s] + [c * t + (s + sigma[c - 1]) % t
                         for c in range(1, D - 1)] + [(D - 1) * t + u])
            for sigma in itertools.product((0, 1), repeat=D - 2)
            for s in range(t) for u in range(t)]


def main():
    here = Path(__file__).resolve().parent
    printed = [tuple(int(c, 12) for c in token)
               for token in (here / "cubic_hypergraph.txt").read_text().split()]
    base_cases = [
        ("D3_k1_n1", [(0, 1, 2), (3, 4, 5)], 6),
        ("D3_k1_n2", [(0, 1, 2), (3, 4, 5), (0, 1, 3), (2, 4, 5)], 6),
        ("D3_k1_n3", [(0, 1, 2), (3, 4, 5), (0, 1, 3), (2, 4, 5),
                         (0, 1, 4), (2, 3, 5)], 6),
        ("D3_k2_n2_printed", printed[:8], 12),
        ("D5_k1_n2", [(0, 1, 2, 3, 4), (5, 6, 7, 8, 9),
                        (0, 1, 2, 3, 5), (4, 6, 7, 8, 9)], 10),
        ("D3_k1_duplicate_arguments", [(0, 1, 2), (3, 4, 5)] * 2, 6),
        ("D3_k2_duplicate_arguments", printed[:4] * 2, 12),
        ("D3_t2_Latin_construction", latin_construction(3, 2), 6),
    ]
    tiny = []
    for name, edges, m in base_cases:
        for variant in ("original", "reverse_edges", "cycle_vertices"):
            transformed = edges
            if variant == "reverse_edges":
                transformed = edges[::-1]
            elif variant == "cycle_vertices":
                transformed = [tuple(sorted((v + 1) % m for v in e)) for e in edges]
            exterior = wedge_count(transformed, m)
            incidence = incidence_count(transformed, m)
            alpha, beta = alpha_beta(transformed, m)
            _, n, _ = parameters(transformed, m)
            assert incidence["proper_colourings"] == math.factorial(n) * exterior["unordered"]
            assert incidence["P_value"] == alpha * beta * exterior["q_power_value"]
            if "duplicate" in name:
                assert incidence["P_value"] == exterior["q_power_value"] == 0
            tiny.append({"case": name, "variant": variant, "D": len(edges[0]),
                         "m": m, "n": n, "alpha": alpha, "beta": beta,
                         **exterior, **incidence})

    latin = []
    values = {}
    for t, expected_count, expected_A in ((2, 2, -2), (4, 576, 576)):
        squares = latin_squares(t)
        A = row_column = 0
        for L in squares:
            colsign = math.prod(sign(tuple(L[i][j] for i in range(t))) for j in range(t))
            rowsign = math.prod(sign(row) for row in L)
            A += colsign
            row_column += rowsign * colsign
        assert len(squares) == expected_count and A == expected_A
        assert A % (t + 1) == 1
        values[t] = A
        latin.append({"order": t, "total": len(squares), "column_sign_sum": A,
                      "row_column_sign_sum": row_column,
                      "Glynn_residue_mod_t_plus_1": A % (t + 1)})

    constructions = []
    for D, t in ((3, 2), (3, 4), (5, 2)):
        edges = latin_construction(D, t)
        m, n, r = D * t, 2 ** (D - 2) * t, 2 ** (D - 2)
        exterior = wedge_count(edges, m)
        alpha, beta = alpha_beta(edges, m)
        expected = math.factorial(n) // math.factorial(t) ** r * values[t] ** r
        actual = alpha * beta * exterior["q_power_value"]
        assert actual == expected and actual != 0
        # Check the proof's structural claim: every matching has constant sigma.
        for _, ids, _ in perfect_matchings(edges, m):
            assert len({i // (t * t) for i in ids}) == 1
        constructions.append({"D": D, "t": t, "n": n, "edges": len(edges),
                              "alpha": alpha, "beta": beta, **exterior,
                              "P_value": actual, "Latin_formula_value": expected})

    # The complete D-partite t=2 hypergraph gives a Latin hypercube case in
    # exactly the definition used in this paper, independently of Latin squares.
    hypercube_edges = [tuple(c * 2 + x[c] for c in range(3))
                       for x in itertools.product(range(2), repeat=3)]
    hypercube = incidence_count(hypercube_edges, 6)
    assert hypercube == {"proper_colourings": 24, "P_value": 24}

    dimension = []
    for D in (3, 5, 7, 9):
        for k in (1, 2, 3, 4, 10):
            a = math.comb(2 * D * k, D)
            b = math.comb(2 * D * k - 1, D - 1)
            assert a == 2 * k * b
            coefficient = Fraction(2 * math.factorial(D), (2 * D) ** D)
            assert Fraction(b) <= k ** (D - 1) / coefficient
            constant_power = 2 ** (D - 1) * coefficient
            assert constant_power == Fraction(math.factorial(D - 1), D ** (D - 1))
            dimension.append({"D": D, "k": k, "dimension": a, "nu_upper": b,
                              "lower_constant_power_D_minus_1": str(constant_power)})
    assert [math.comb(6 * k - 1, 2) for k in (1, 2, 3)] == [10, 55, 136]
    lower_cubic_squared = 4 * Fraction(2 * math.factorial(3), 6 ** 3)
    assert lower_cubic_squared == Fraction(2, 9)

    # This finite check is a guard against transcription/integer-rounding errors;
    # the general bounds are justified symbolically in the accompanying report.
    primes = [p for p in range(3, 2001, 2)
              if all(p % q for q in range(2, math.isqrt(p) + 1))]
    bertrand_cases = 0
    for D in (3, 5, 7, 9):
        factor = 2 ** (D - 2)
        for n in range(2, 1001):
            N = (n + factor - 1) // factor
            p = 3 if N == 1 else next(p for p in primes if N < p < 2 * N)
            assert factor * (p - 1) >= n
            assert n * (p - 1) <= max(2 * n, Fraction(2, factor) * n * n)
            if N >= 2:
                assert p - 1 <= 2 * N - 2 < Fraction(2 * n, factor)
            conditional_k = (n + 2 * factor - 1) // (2 * factor)
            assert 2 * factor * conditional_k >= n
            assert conditional_k == 1 or 2 * factor * (conditional_k - 1) < n
            bertrand_cases += 1

    result = {
        "provenance": "Independent exact implementation after reading submitted proof; targeted computation check.",
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "tiny_sign_identity_cases": tiny,
        "Latin_square_enumeration": latin,
        "Latin_construction_checks": constructions,
        "Latin_cube_order_2": hypercube,
        "dimension_checks": dimension,
        "cubic_lower_constant_squared": str(lower_cubic_squared),
        "cubic_asymptotic_upper_constant": "1/2",
        "cubic_all_large_degrees_constant": "3/2",
        "cubic_dimension_thresholds": [10, 55, 136],
        "Bertrand_integer_rounding_checks": bertrand_cases,
        "status": "PASS",
    }
    (here / "small_identities_results.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"status": "PASS", "tiny_sign_cases": len(tiny),
                      "Latin_orders": [2, 4], "constructions": len(constructions),
                      "Bertrand_integer_rounding_checks": bertrand_cases}))


if __name__ == "__main__":
    main()
