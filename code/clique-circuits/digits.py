"""Finite calculations for the digit crossings in Chapter VIII.
Use Python 3.10 or later, standard library only. Run without -O.
Bit i of a polynomial is its coefficient of X**i over F_2.
Bit ((a*Q+b)*Q+c)*Q+d of a tensor is its entry (a,b,c,d).
"""
from itertools import product, combinations
from functools import reduce
from operator import xor
from collections import Counter


def bits(x):
    while x:
        i = x & -x
        yield i.bit_length()-1
        x ^= i


def mul(x, y):
    if x.bit_count() < y.bit_count():
        x, y = y, x
    return reduce(xor, (x << i for i in bits(y)), 0)


def power(x, n):
    z = 1
    for _ in range(n):
        z = mul(z, x)
    return z


def divide(x, y):
    q = 0
    assert y
    while x.bit_length() >= y.bit_length():
        t = x.bit_length()-y.bit_length()
        x ^= y << t
        q ^= 1 << t
    return q, x


def quotient(x, y):
    q, r = divide(x, y)
    assert not r
    return q


def gcd(x, y):
    while y:
        x, y = y, divide(x, y)[1]
    return x


def order(x, y):
    e = 0
    assert x and y > 1
    while True:
        t, r = divide(x, y)
        if r:
            return e
        e += 1
        x = t


def eliminate(rows, target=0):
    """Echelon form with provenance and a membership test."""
    basis = {}
    witness = 0
    for i, x in enumerate(rows):
        a = 1 << i
        while x:
            t = x.bit_length()
            if t not in basis:
                basis[t] = x, a
                break
            b, c = basis[t]
            x ^= b
            a ^= c
    while target:
        t = target.bit_length()
        if t not in basis:
            return len(basis), None
        b, c = basis[t]
        witness ^= c
        target ^= b
    return len(basis), witness


def rank(rows):
    return eliminate(rows)[0]


def transpose(rows, n):
    columns = [0]*n
    for j, x in enumerate(rows):
        for i in bits(x):
            columns[i] |= 1 << j
    return columns


def coefficients(entries):
    return transpose(entries, max(entries).bit_length())


def moves(Q):
    return list(product(range(Q), repeat=4))


def flatten(t, q, cut):
    rows = [0]*(q*q)
    for i in bits(t):
        ab, cd = divmod(i, q*q)
        a, b = divmod(ab, q)
        c, d = divmod(cd, q)
        row, col = ((ab, cd), (a*q+d, b*q+c), (a*q+c, b*q+d))[cut]
        rows[row] ^= 1 << col
    return rows


def ranks(t, q):
    return tuple(rank(flatten(t, q, i)) for i in range(2))


def opposite(t, q):
    assert t
    a = flatten(t, q, 2)
    b = next(x for x in a if x)
    assert all(x in (0, b) for x in a)
    c = sum(bool(x) << i for i, x in enumerate(a))
    return [rank([(v >> (i*q)) % (1 << q) for i in range(q)]) for v in (b, c)]


def split(cs, q):
    """Cheapest prefix and complementary suffix, allowing either cut first."""
    t = reduce(xor, cs)
    a = 0
    best = None
    for b in [0]+cs:
        a ^= b
        for direction in (0, 1):
            pair = (rank(flatten(a, q, direction)), rank(flatten(a ^ t, q, 1-direction)))
            key = sum(pair), sorted(pair)
            if best is None or key < best:
                best = key
    return best[1]


def truncated_rank(cs, q, cut, bound):
    """Binary multiplication matrix modulo X**bound, one input column at a time."""
    w = q*q
    columns = [0]*w
    for j,c in enumerate(cs[:bound]):
        for i,col in enumerate(transpose(flatten(c,q,cut),w)):
            columns[i] |= col << (j*w)
    mask = (1 << (w*bound))-1
    return rank(((col << (t*w)) & mask)
                for t in range(bound) for col in columns)


def smith(cs, q, cut, bound):
    """Row reduction over F_2[[X]] modulo X**bound.
    Each row packs successive coefficient vectors with width q*q.
    Process rows in order of increasing valuation. Cancel a repeated
    leading pivot by a shifted earlier row. The surviving leading
    vectors are independent after dividing out the individual powers
    of X, so the recorded orders are exactly the Smith valuations.
    """
    w = q*q
    mask = (1 << w)-1
    rows = [0]*w
    for c in reversed(cs[:bound]):
        rows = [(x << w) | y for x, y in zip(rows, flatten(c, q, cut))]
    pivots = {}
    result = []
    for t in range(bound):
        remaining = []
        for x in rows:
            while x & mask:
                i = (x & mask).bit_length()
                if i not in pivots:
                    pivots[i] = x
                    result.append(t)
                    break
                x ^= pivots[i]
            else:
                remaining.append(x >> w)
        rows = remaining
    return result


def det(shifts):
    """Characteristic two determinant with monomials X**i (None for zero)."""
    n = len(shifts)
    d = [0]*(1 << n)
    d[0] = 1
    for s in range(len(d)-1):
        if not d[s]:
            continue
        for j, i in enumerate(shifts[s.bit_count()]):
            if i is not None and not (s >> j) & 1:
                d[s | (1 << j)] ^= d[s] << i
    return d[-1]


def digits(i, q):
    return sum(q**j for j in bits(i))


def symbols(q, n, energy):
    modes = []
    while 2*(q-1)*digits(len(modes), q) + 1 <= energy:
        modes.append(len(modes))
    subs = list(combinations(modes, n))
    return [(I, J) for I, J in product(subs, repeat=2)
            if sum(2*(q-1)*digits(i, q)+1 for i in I+J) == energy]


def array(q, labels, block=512):
    """Pack independent powers of f using a stride of block bits."""
    def weight(i):
        return 2*(q-1)*digits(i, q)

    def entry(a, i, b, j):
        if a == b:
            return None
        if a > b:
            return entry(b, j, a, i)
        if b-a == 2:
            return 1+weight(i) if i == j else None
        u = block if 1 in (a, b) else 0
        if (a, b) in ((0, 3), (1, 2)):
            return u+weight(i & j)
        return u+1+weight(i | j)

    n = len(labels[0][0])
    assert 4*n*(1+weight(max(max(I+J) for I, J in labels))) < block
    sides = [[[(p, i) for i in sym[side]] for sym in labels]
             for side in range(2) for p in range(4)]
    values = []
    for word in moves(len(labels)):
        row, col = [sum((sides[4*s+a][b] for a, b in enumerate(word)), [])
                    for s in (0, 1)]
        values.append(det([[entry(*i, *j) for j in col] for i in row]))
    assert max(values).bit_length() <= (2*n+1)*block
    return [[(v >> (j*block)) % (1 << block) for v in values] for j in range(2*n+1)]


def crossing(labels):
    tr = [labels.index((J, I)) for I, J in labels]
    return sum(1 << i for i, (a, b, c, d) in enumerate(moves(len(labels)))
               if tr[a] == c and tr[b] == d)


def add(values):
    return [reduce(xor, t) for t in zip(*values)]


def scale(p, entries):
    return [mul(x, p) for x in entries]


def characters(A, N):
    return [add([scale(power(1 | 1 << (2*N), j // N), A[j])
                 for j in range(r, len(A), N)]) for r in range(N)]


def trace_case(q, n, E, count, peak, orders):
    labels = symbols(q, n, E)
    Q = len(labels)
    C = crossing(labels)
    A = array(q, labels)
    T = characters(A, q-1)
    cs = coefficients(T[0])
    assert reduce(xor, cs) == C
    assert sum(bool(t) for t in cs) == count
    assert max(min(ranks(t, Q)) for t in cs) == peak
    assert ranks(C, Q) == (Q*Q, Q*Q)
    if q == 4:
        assert cs[128] == C
    top = coefficients(A[-1])
    v = smith(top, Q, 1, 4*E+1)
    assert v == [i for i, j in orders.items() for _ in range(j)], v
    if q == 4:
        assert truncated_rank(top,Q,1,97) == sum(max(97-a,0) for a in v) == 1091
    print('radix, energy, labels, trace terms, peak, Smith factors', q, E, Q, count, peak, len(v))
    return A, T, C


def check_traces():
    trace_case(2, 1, 4, 8, 2, {0:1, 8:2, 16:1})
    A, T, C = trace_case(4, 2, 64, 65, 64,
        {0:1,38:6,56:4,64:10,70:2,72:2,76:2,128:10,
         180:2,184:2,186:2,192:10,200:4,218:6,256:1})
    for i, vals in enumerate(T):
        g = reduce(gcd, vals)
        cs = coefficients([quotient(z, g) for z in vals])
        out = reduce(xor, cs)
        info = rank(cs), order(g, 3), g.bit_length()-1, len(cs)-1, opposite(out, 8), split(cs, 8)
        assert info == [(13,0,38,180,[8,8],[0,64]), (28,42,62,192,[8,8],[1,28]),
                        (16,4,68,120,[2,2],[0,4])][i]
        print('character', i, info)
        if i == 1:
            assert g == mul(power(65, 5), power(3, 32))
            assert rank(flatten(cs[0],8,2)) > 1
            assert out == pairing((0,1,5,4,3,2,6,7),2)
            assert cs[0] == pairing((0,1,2,4,3,5,6,7),1)
    for H in (5, 21):
        cleared = add([scale(power(65, H*(4-i)), v) for i, v in enumerate(A)])
        cs = coefficients(cleared)
        r, w = eliminate(cs, C)
        assert (r,w is not None) == ((24,False) if H == 5 else (45,True))
        print('auxiliary sum, span, contains crossing', H, r, w is not None)
        if H == 21:
            assert cs[512] == C
    return T, C


def pairing(p, cut):
    return sum(1 << i for i,(a,b,c,d) in enumerate(moves(8))
               if ((p[a],p[b]) == (d,c) if cut == 1 else (p[a],p[b]) == (c,d)))


def independent(rows):
    pivots = {}
    for r in rows:
        v = r
        while v:
            i = v.bit_length()
            if i not in pivots:
                pivots[i] = v
                yield r
                break
            v ^= pivots[i]


def kernel(rows):
    pivots = {}
    for v in rows:
        while v:
            i = v.bit_length()-1
            if i not in pivots:
                pivots[i] = v
                break
            v ^= pivots[i]
    for i in range(64):
        if i not in pivots:
            v = 1 << i
            for j, r in sorted(pivots.items()):
                v ^= ((r & v).bit_count()%2) << j
            yield v


def matrix(x):
    a = flatten(x,8,0)
    assert transpose(a,64) == a
    return a


def apply(a,x):
    return reduce(xor, (a[i] for i in bits(x)), 0)


def restricted(a,p):
    return [apply(a,v) for v in p]


def quotient_basis(space,p):
    # Split the matrix space by the action on p while tracking the tensors.
    pivots = {}
    forward, zero = [], []
    for t in space:
        v = sum(y << (64*i) for i,y in enumerate(restricted(matrix(t),p)))
        while v:
            i = v.bit_length()
            if i not in pivots:
                pivots[i] = v,t
                forward.append(t)
                break
            w, x = pivots[i]
            v ^= w
            t ^= x
        if not v:
            zero.append(t)
    return forward, zero


def certificate(a,p,e):
    image = list(independent(restricted(a,p)))
    if len(image) >= 28:
        return (len(image),)
    dual = list(kernel(image))
    q = list(kernel(apply(y,z) for y in e for z in dual))
    perp = list(kernel(q))
    # E(q) is perpendicular to q.
    assert rank(perp+[v for y in e for v in restricted(y,q)]) == len(perp)
    aq = restricted(a,q)
    return len(image),len(q),rank(aq),rank(perp+aq)-len(perp)


def jets(T, C):
    # f = product_{j>=0}(1+X**(6*4**j))**(-1) through order 256.
    m = (1 << 257)-1
    f = 1
    for t in (6, 24, 96):
        f = mul(f, sum(1 << i for i in range(0, 257, t))) & m
    assert mul(f, mul(f, f)) & m == 65
    entries = add([scale(power(f, j), vals) for j, vals in enumerate(T)])
    Z = transpose([x & m for x in entries], 257)
    order_bd = [((a*8+d)*8+c)*8+b for a,b,c,d in moves(8)]
    W = transpose([entries[i] & m for i in order_bd], 257)
    test = sum(1 << int(s, 8) for s in ('7610','7660','7676','7700','7761','7766','7770'))
    assert all((t & test).bit_count()%2 == 0 for t in Z[:-1]+W[:-1])
    assert (C & test).bit_count()%2 == 1
    assert (rank(Z),rank(W),rank(Z+W)) == (37,37,45)
    assert rank(Z[:-1]+W[:-1]) == 44
    assert rank(Z[:64]+W) == 44 and eliminate(Z[:64]+W,C)[1] is None
    assert rank(Z[:65]+W) == 45
    v = reduce(xor,[Z[i] for i in (0,12,48,60,64)])
    assert v^C == reduce(xor,[W[i] for i in (36,60,64,96,112,128,140,164,176,256)])
    s = reduce(xor,[Z[i] for i in (24,48,72,96,128,152,176,200)])
    assert C^s == W[0]^W[112]^W[256]
    assert s == pairing((0,1,5,4,3,2,6,7),1)
    assert ranks(s,8)[1] == 1 and ranks(C^s,8)[0] == 28
    def swap(x):
        return sum(1 << j for j,k in enumerate(order_bd) if (x >> k) & 1)
    space = list(independent(sum(map(coefficients,T), [])))
    assert len(space) == rank(space+Z+W) == 45
    assert all(((x ^ swap(x)) & test).bit_count()%2 == 0 for x in space)
    p = list(kernel(row for y in independent(W[:-1]) for row in matrix(y)))
    forward, zero = quotient_basis(space,p)
    assert (len(p),len(forward),len(zero)) == (34,7,38)
    assert all((x & test).bit_count()%2 == 0 for x in zero)
    e = [matrix(y) for y in zero]
    assert certificate(matrix(C^s),p,e) == (8,54,21,14)
    counts = Counter()
    for i in range(1 << len(forward)):
        x = apply(forward,i)
        if (x & test).bit_count()%2:
            counts[certificate(matrix(x),p,e)] += 1
    assert counts == {(34,):32, (8,54,21,14):8, (8,54,22,14):24}
    print('jet and coefficient certificates',counts)


def middle():
    labs = [a for a in combinations(range(8),4) if sum(digits(i,4) for i in a)==42]
    assert len(labs) == 8
    G = mul(power(65,20),power(3,128))
    def entry(i, j):
        if i//8 == j//8:
            return 6*digits((i & j) % 8,4)
        return 1+6*digits((i | j) % 8,4)
    vals = []
    for a,b,c,d in moves(8):
        rows = labs[a]+tuple(8+i for i in labs[c])
        cols = labs[b]+tuple(8+i for i in labs[d])
        vals.append(quotient(det([[entry(i,j) for j in cols] for i in rows]),G))
    cs = coefficients(vals)
    info = G.bit_length()-1,len(cs)-1,rank(cs),reduce(gcd,vals),split(cs,8),len(smith(cs,8,0,385))
    assert info == (248,768,51,1,[1,28],27)
    print('middle',info)


if __name__ == '__main__':
    jets(*check_traces())
    middle()
