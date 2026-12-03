"""Checks of the duality: for D odd, the signed number of proper n-edge-colourings of an n-regular D-uniform hypergraph on m = 2Dk vertices
(sign: product over vertices of the sign of the colour order) equals +- q^n(e_J, J in H), q(x_1..x_2k) = x_1 ^ ... ^ x_2k on wedge^D C^m.
(1) the sign identity, colouring by colouring, on random hypergraphs; (2) the 2^(D-2) t construction: the signed count is n!/(t!)^(2^(D-2)) * (column-signed Latin squares)^(2^(D-2));
(3) K_{2,2,2}, K_6^(3); (4) restricted search on 12 points: hypergraphs made of n disjoint perfect matchings with nonzero signed count.
Claude Opus 5.5 at effort max, 1 December 2026."""
import itertools, random, math, sys
def sgn(p):
    p = list(p); s = 1; seen = [False]*len(p)
    for i in range(len(p)):
        if not seen[i]:
            j = i; l = 0
            while not seen[j]: seen[j] = True; j = p[j]; l += 1
            if l % 2 == 0: s = -s
    return s
def sgn_seq(seq):  # sign of the permutation sorting the sequence of distinct comparable items
    order = sorted(range(len(seq)), key=lambda i: seq[i])
    return sgn(order)
def matchings(edges, m):
    """all perfect matchings (as sorted tuples of edge indices)"""
    byv = [[] for _ in range(m)]
    for i, e in enumerate(edges):
        byv[min(e)].append(i)
    cont = [[] for _ in range(m)]
    for i, e in enumerate(edges):
        for v in e: cont[v].append(i)
    out = []
    masks = [sum(1 << v for v in e) for e in edges]
    full = (1 << m) - 1
    def rec(used, chosen):
        if used == full: out.append(tuple(sorted(chosen))); return
        v = 0
        while used >> v & 1: v += 1
        for i in cont[v]:
            if masks[i] & used == 0: rec(used | masks[i], chosen+[i])
    rec(0, [])
    return out
def signs(edges, m, n, D):
    """returns (unordered decompositions, signed count divided by n! by the vertex rule, signed count /n! by the exterior algebra rule)"""
    M = matchings(edges, m)
    cont = [[] for _ in range(m)]
    for i, e in enumerate(edges):
        for v in e: cont[v].append(i)
    assert all(len(c) == n for c in cont), "not regular"
    masksM = [sum(1 << i for i in mm) for mm in M]
    byedge = {}
    for a, mm in enumerate(M):
        byedge.setdefault(mm[0], []).append(a)
    full = (1 << len(edges)) - 1
    cnt = [0, 0, 0, 0]
    msign = [sgn_seq([v for i in mm for v in sorted(edges[i])]) for mm in M]
    def rec(used, chosen):
        if used == full:
            # colours in the order chosen
            col = {}
            for a, c in enumerate(chosen):
                for i in M[c]: col[i] = a
            s1 = 1
            for v in range(m): s1 *= sgn([col[i] for i in cont[v]])
            shuffle = sgn_seq([x for x in [i for c in chosen for i in M[c]]])
            s2 = shuffle
            for c in chosen: s2 *= msign[c]
            cnt[0] += 1; cnt[1] += s1; cnt[2] += s2
            if s1 == s2: cnt[3] += 1
            return
        i = 0
        while used >> i & 1: i += 1
        for a in byedge.get(i, []):
            if masksM[a] & used == 0: rec(used | masksM[a], chosen+[a])
    rec(0, [])
    return cnt
def main():
    # (1)+(3)
    K6 = list(itertools.combinations(range(6), 3))
    print("K_6^(3), n=10:", signs(K6, 6, 10, 3))
    K222 = [(x, 2+y, 4+z) for x in range(2) for y in range(2) for z in range(2)]
    print("K_222, n=4:", signs(K222, 6, 4, 3))
    K333 = None
    random.seed(1)
    for trial in range(6):
        while True:
            allM = []
            pts = list(range(12)); E = set(); ok = True
            n = random.choice([3, 4, 5])
            for a in range(n):
                for tries in range(200):
                    random.shuffle(pts)
                    mm = [tuple(sorted(pts[3*i:3*i+3])) for i in range(4)]
                    if not any(e in E for e in mm): break
                else: ok = False
                E |= set(mm)
            if ok: break
        E = sorted(E)
        c = signs(E, 12, n, 3)
        print("random, 12 points, n =", n, "decompositions", c[0], "signed (vertices)", c[1], "signed (exterior)", c[2], "same sign in", c[3], "-> sign ratio constant:", c[3] in (0, c[0]))
    # (2)
    def construction(D, t):
        edges = []
        for sig in itertools.product((0, 1), repeat=D-2):
            for s in range(t):
                for u in range(t):
                    e = [s] + [t*(c+1) + (s+sig[c]) % t for c in range(D-2)] + [t*(D-1)+u]
                    edges.append(tuple(e))
        return edges
    for D, t in ((3, 2), (3, 4), (5, 2)):
        E = construction(D, t); n = 2**(D-2)*t
        if t == 4 and D == 3:
            M = matchings(E, D*t)
            print("D=3,t=4: edges", len(E), "perfect matchings", len(M), "expected", 2*24)
            # signed count: product structure; count Latin squares of order 4 by column sign
            L = 0
            for rows in itertools.product(itertools.permutations(range(4)), repeat=4):
                if all(len({r[c] for r in rows}) == 4 for c in range(4)):
                    L += math.prod(sgn([r[c] for r in rows]) for c in range(4))
            print("   column-signed Latin squares of order 4:", L)
        else:
            c = signs(E, D*t, n, D)
            print("D=%d,t=%d:" % (D, t), c, "expected unordered", (math.factorial(n)//math.factorial(t)**(2**(D-2)))*2**(2**(D-2))//math.factorial(n), "x")


if __name__ == "__main__":
    main()
