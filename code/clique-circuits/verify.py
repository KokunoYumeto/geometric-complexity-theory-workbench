"""Integer certificates for the six-vertex and four-vertex graph tensors.

Python 3.9 or later, standard library only. Run python verify.py.
Every array and index in the calculation is constructed below.
"""
from itertools import product
from math import gcd


def determinant(matrix):
    """Fraction-free elimination on an integer square matrix."""
    a = [r[:] for r in matrix]
    n = len(a)
    sign, divisor = 1, 1
    for i in range(n-1):
        p = next((p for p in range(i, n) if a[p][i]), None)
        if p is None:
            return 0
        if p != i:
            a[i], a[p] = a[p], a[i]
            sign = -sign
        for j in range(i+1, n):
            for h in range(i+1, n):
                u = a[j][h]*a[i][i] - a[j][i]*a[i][h]
                a[j][h], rem = divmod(u, divisor)
                assert rem == 0
            a[j][i] = 0
        divisor = a[i][i]
    return sign*a[-1][-1]


def jacobian():
    """Differentiate the sum over all 512 assignments of nine binary edges."""
    codes = 'FA007670 4B4B7761 263901BC EB26017E 9804A921 8F9C5E3C'.split()
    maps = [list(map(int, format(int(s, 16), '032b'))) for s in codes]
    J = [[0]*192 for _ in range(4096)]
    E = [(0,1,2), (3,4,5), (6,7,8), (0,3,6), (1,4,7), (2,5,8)]
    for x in product(range(2), repeat=9):
        col = [4*x[a]+2*x[b]+x[c] for a,b,c in E]
        options = [[a for a in range(4) if M[8*a+u]] for M,u in zip(maps, col)]
        for i in range(6):
            choices = options[:i] + [range(4)] + options[i+1:]
            for y in product(*choices):
                index = sum(u << (10-2*j) for j,u in enumerate(y))
                J[index][32*i+8*y[i]+col[i]] += 1
    return J


def select(J, reverse=False):
    """Select rows and columns over F_2, then evaluate the original integer minor."""
    R, C = list(range(4096)), list(range(192))
    if reverse:
        R = [(105-i) % 4096 for i in R]
        C = [(33-j) % 192 for j in C]
    parity = [sum((J[i][j] & 1) << j for j in range(192)) for i in R]
    cols = []
    for c in C:
        r = len(cols)
        p = next((a for a in range(r, len(R)) if parity[a] >> c & 1), None)
        if p is None:
            continue
        R[p], R[r] = R[r], R[p]
        parity[p], parity[r] = parity[r], parity[p]
        for j in range(r+1, len(R)):
            if parity[j] >> c & 1:
                parity[j] ^= parity[r]
        cols.append(c)
        if len(cols) == 160:
            break
    assert len(cols) == 160
    return determinant([[J[i][j] for j in cols] for i in R[:160]])


def cycle():
    """Check the integer Jacobian minor and the quadratic-factor witness."""
    point = '00011111 11001011 11101100 01000010'.split()
    point = [list(map(int, s)) for s in point]
    J = [[0]*32 for _ in range(16)]
    for r, y in enumerate(product(range(2), repeat=4)):
        for x in product(range(2), repeat=4):
            u = [4*y[i]+2*x[i-1]+x[i] for i in range(4)]
            for s in range(4):
                if all(point[i][u[i]] for i in range(4) if i != s):
                    J[r][8*s+u[s]] += 1
    R = [1,5,2,6,9,13,10,14,8,12,4,0,11,15,7]
    C = list(range(12))+[17,19,29]
    d = determinant([[J[i][j] for j in C] for i in R])
    t = list(map(int, '1001010001000010'))
    H = sum(t[i]*t[15-i] for i in range(8))
    K = [[0]*3 for _ in range(3)]
    for a,c,e,g in product(range(2), repeat=4):
        for b in range(2):
            K[a+e][c+g] += (-1)**b*t[8*a+4*b+2*c]*t[8*e+4*(1-b)+2*g+1]
    return d, H, determinant(K)


def matching_identity():
    """Evaluate the thirteen products of slot operators on alternating wires."""
    # A term (sign, swaps, choice) means sign times the swaps times
    # (I - S_choice), with no last factor if choice is None.
    terms = {
        '012': [(-1,6,3), (-1,9,None), (-1,44,0)],
        '021': [(1,0,None)],
        '102': [(1,1,3), (1,8,None)],
        '120': [(-1,17,1), (-1,18,None), (-1,38,4)],
        '201': [(-1,0,None)],
        '210': [(1,22,None), (1,33,None), (-1,55,None)]}
    def slot(i,j):
        return 2*i + int(j > min(k for k in range(3) if k != i%3))
    def add(arr, edges, mask, scale):
        for bits in product(range(2),repeat=6):
            index = 0
            for b,(i,j) in zip(bits,edges):
                index |= b << (i ^ ((mask >> (i//2)) & 1))
                index |= (1-b) << (j ^ ((mask >> (j//2)) & 1))
            arr[index] += scale*(-1)**sum(bits)
    target = [0]*4096
    edges = [(slot(s+i,j),slot(s+j,i)) for s in (0,3)
             for i in range(3) for j in range(i+1,3)]
    add(target,edges,0,1)
    result = [0]*4096
    n = 0
    for word,ops in terms.items():
        p = list(map(int,word))
        edges = [(slot(i,j),slot(3+p[j],p[i])) for i in range(3)
                 for j in range(3) if i!=j]
        assert sorted(u for pair in edges for u in pair) == list(range(12))
        for sign,mask,choice in ops:
            add(result,edges,mask,sign)
            n += 1
            if choice is not None:
                add(result,edges,mask^(1 << choice),-sign)
                n += 1
    assert n==18 and result==target and sum(abs(x) for x in target)==64
    return n


if __name__ == '__main__':
    J = jacobian()
    a, b = select(J), select(J, True)
    print('K33 integer minors:', a, b, 'gcd:', gcd(a,b))
    assert (a,b) == (42288107833797510799758025607765625, 179204480653109364316066715281)
    assert gcd(a,b) == 1
    d, H, I = cycle()
    print('Cycle minor, quadratic and sextic:', d,H,I)
    assert (d,H,I) == (-1,0,-1)
    print('Matching identity in all 4096 coordinates:', matching_identity(), 'terms')
