"""Search: n pairwise disjoint perfect matchings of the 12 points by triples whose union has nonzero signed number of 1-factorizations (D = 3, k = 2).
By the interval property one such n_0 gives e_3(n) = 4n for 11 <= n <= n_0. Claude Opus 5.5 at effort max, 1 December 2026."""
import itertools, random, sys, json, time
from wedge_check import sgn, sgn_seq
T = list(itertools.combinations(range(12), 3)); idx = {t: i for i, t in enumerate(T)}
ALL = []
def rec(used, ch):
    if used == 4095: ALL.append(tuple(sorted(ch))); return
    v = 0
    while used >> v & 1: v += 1
    for t in T:
        if t[0] == v and not any(used >> x & 1 for x in t):
            rec(used | (1 << t[0]) | (1 << t[1]) | (1 << t[2]), ch+[idx[t]])
rec(0, [])
mask = [sum(1 << i for i in M) for M in ALL]
msign = [sgn_seq([v for i in M for v in T[i]]) for M in ALL]
print(len(T), len(ALL))
def unionmatchings(E): return [a for a in range(len(ALL)) if mask[a] & ~E == 0]
def signedcount(E, limit=10**7):
    ms = unionmatchings(E)
    by = {}
    for a in ms: by.setdefault(ALL[a][0], []).append(a)
    # choose always the edge with the fewest available matchings
    edges = [i for i in range(220) if E >> i & 1]
    cont = {i: [a for a in ms if mask[a] >> i & 1] for i in edges}
    tot = [0, 0, 0]
    def go(rem, chosen):
        tot[2] += 1
        if tot[2] > limit: raise OverflowError
        if rem == 0:
            s = sgn_seq([i for a in chosen for i in ALL[a]])
            for a in chosen: s *= msign[a]
            tot[0] += 1; tot[1] += s; return
        best = None
        r = rem
        while r:
            low = r & -r; i = low.bit_length()-1; r ^= low
            c = [a for a in cont[i] if mask[a] & ~rem == 0]
            if best is None or len(c) < len(best):
                best = c
                if len(c) <= 1: break
        for a in best: go(rem & ~mask[a], chosen+[a])
    go(E, [])
    return len(ms), tot[0], tot[1]
def build(n, rng, tries=40):
    """greedy: add the disjoint matching that creates the fewest new perfect matchings (sampled)"""
    E = 0; chosen = []
    while len(chosen) < n:
        best = None
        cand = rng.sample(range(len(ALL)), min(len(ALL), 4000))
        cand = [a for a in cand if mask[a] & E == 0][:tries]
        if not cand: return None
        for a in cand:
            k = len(unionmatchings(E | mask[a]))
            if best is None or k < best[0]: best = (k, a)
        chosen.append(best[1]); E |= mask[best[1]]
    return E, chosen
if __name__ == "__main__":
    rng = random.Random(5); t0 = time.time()
    for n in range(11, 21):
        found = None
        for trial in range(12):
            b = build(n, rng)
            if b is None: continue
            E, ch = b
            try: r = signedcount(E, 400000)
            except OverflowError: continue
            print("n", n, "trial", trial, "perfect matchings in the union", r[0], "1-factorizations", r[1], "signed", r[2], "%.0fs" % (time.time()-t0), flush=True)
            if r[2] != 0: found = [[T[i] for i in ALL[a]] for a in ch]; break
        if not found: print("none found for n", n); break
        json.dump({"n": n, "matchings": found, "unsigned": r[1], "signed": r[2]}, open("found_12_%d.json" % n, "w"))
        if time.time()-t0 > 500: break
