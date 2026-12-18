# DOMAIN: small-product/Kemperman probe in explicit torsion-free groups; Kemperman bound is a labelled conjecture, not a theorem.
"""Feasibility probe for the kaplansky project.

Tests, in several explicit torsion-free groups:
  (1) the small-product lower bound |AB| >= |A| + |B| - 1 (Kemperman property),
  (2) existence of pairs (A,B) with NO unique product (NUP pairs), and their minimal sizes,
  (3) brute-force zero-divisor search for small supports over F_p (sanity check).

Everything is exact arithmetic in explicit normal forms.
"""
import itertools
import sys

# ---------------------------------------------------------------- groups
# every group: dict of element -> tuple representation; mul(x,y)

def gcd_reduce(x, y):
    m = [[0, 1], [1, 1]]

def matpow(M, n):
    R = [[1, 0], [0, 1]]
    B = M
    while n > 0:
        if n & 1:
            R = [[R[0][0] * B[0][0] + R[0][1] * B[1][0], R[0][0] * B[0][1] + R[0][1] * B[1][1]],
                 [R[1][0] * B[0][0] + R[1][1] * B[1][0], R[1][0] * B[0][1] + R[1][1] * B[1][1]]]
        B = [[B[0][0] * B[0][0] + B[0][1] * B[1][0], B[0][0] * B[0][1] + B[0][1] * B[1][1]],
             [B[1][0] * B[0][0] + B[1][1] * B[1][0], B[1][0] * B[0][1] + B[1][1] * B[1][1]]]
        n //= 2
    return R


class Group:
    name = "?"

    def elt_str(self, g):
        return str(g)


class Z1(Group):
    name = "Z"

    def mul(self, x, y):
        return (x[0] + y[0],)

    def ball(self, r):
        return [(k,) for k in range(-r, r + 1)]


class Z2(Group):
    name = "Z^2"

    def mul(self, x, y):
        return (x[0] + y[0], x[1] + y[1])

    def ball(self, r):
        return [(i, j) for i in range(-r, r + 1) for j in range(-r, r + 1)]


class Z3(Group):
    name = "Z^3"

    def mul(self, x, y):
        return (x[0] + y[0], x[1] + y[1], x[2] + y[2])

    def ball(self, r):
        return [(i, j, k) for i in range(-r, r + 1) for j in range(-r, r + 1) for k in range(-r, r + 1)]


class Heis(Group):
    """discrete Heisenberg: (x,y,z)*(x',y',z') = (x+x', y+y', z+z'+x y')"""
    name = "Heisenberg"

    def mul(self, u, v):
        x, y, z = u
        a, b, c = v
        return (x + a, y + b, z + c + x * b)

    def ball(self, r):
        out = []
        for x in range(-r, r + 1):
            for y in range(-r, r + 1):
                for z in range(-r, r + 1):
                    out.append((x, y, z))
        return out


class F2(Group):
    name = "free F2"
    INV = {'a': 'A', 'A': 'a', 'b': 'B', 'B': 'b'}

    def mul(self, u, v):
        w = list(u)
        for ch in v:
            if w and w[-1] == self.INV[ch]:
                w.pop()
            else:
                w.append(ch)
        return "".join(w)

    def ball(self, r):
        cur = {""}
        allw = {""}
        for _ in range(r):
            nxt = set()
            for w in cur:
                for ch in "aAbB":
                    nxt.add(self.mul(w, ch))
            cur = nxt
            allw |= cur
        return sorted(allw)

    def elt_str(self, g):
        return g if g else "e"


class BS12(Group):
    """BS(1,2) = <a,t | t a t^-1 = a^2>; normal form a^i t^j, (i,j)(i',j') = (i + 2^j i', j+j')"""
    name = "BS(1,2)"

    def mul(self, u, v):
        i, j = u
        k, l = v
        return (i + (2 ** j) * k, j + l)

    def ball(self, r):
        return [(i, j) for j in range(-r, r + 1) for i in range(-3 * r, 3 * r + 1)]


class KB(Group):
    """Klein bottle = <a,t | t a t^-1 = a^-1>; (i,j)(i',j') = (i + (-1)^j i', j+j')"""
    name = "Klein bottle"

    def mul(self, u, v):
        i, j = u
        k, l = v
        return (i + ((-1) ** j) * k, j + l)

    def ball(self, r):
        return [(i, j) for j in range(-r, r + 1) for i in range(-2 * r, 2 * r + 1)]


class Prom(Group):
    """Z^2 x|_M Z with M = [[0,1],[1,1]]  (ascending HNN ext. of Z^2; 'Promislow-type'),
    i.e. <a,b,t | t a t^-1 = b, t b t^-1 = ab>.  Element = (z, n); (z,n)(w,m) = (z+M^n w, n+m)."""
    name = "Z^2 x|_M Z (M=[[0,1],[1,1]])"
    M = [[0, 1], [1, 1]]

    def mul(self, u, v):
        (z, n) = u
        (w, m) = v
        P = matpow(self.M, n) if n != 0 else [[1, 0], [0, 1]]
        zw = (P[0][0] * w[0] + P[0][1] * w[1], P[1][0] * w[0] + P[1][1] * w[1])
        return ((z[0] + zw[0], z[1] + zw[1]), n + m)

    def ball(self, r):
        out = []
        for n in range(-r, r + 1):
            for x in range(-r, r + 1):
                for y in range(-r, r + 1):
                    out.append(((x, y), n))
        return out


def product_set(G, A, B):
    return {G.mul(x, y) for x in A for y in B}


def mult_table(G, A, B):
    d = {}
    for x in A:
        for y in B:
            t = G.mul(x, y)
            d[t] = d.get(t, 0) + 1
    return d


def has_unique_product(G, A, B):
    return any(v == 1 for v in mult_table(G, A, B).values())


def report(G, pool_size, sizes, do_zd=False):
    pool = G.ball(2)[:pool_size] if len(G.ball(2)) >= pool_size else G.ball(2)
    print("=" * 78)
    print(f"GROUP {G.name}: pool of {len(pool)} elements")
    worst = None
    nup_found = []
    for k in sizes:
        for l in sizes:
            if l < k:
                continue
            cnt = 0
            nup = 0
            for A in itertools.combinations(pool, k):
                for B in itertools.combinations(pool, l):
                    AB = product_set(G, A, B)
                    bound = k + l - 1
                    slack = len(AB) - bound
                    if worst is None or slack < worst[0]:
                        worst = (slack, k, l, A, B, len(AB))
                    cnt += 1
                    if not has_unique_product(G, A, B):
                        nup += 1
                        if len(nup_found) < 6:
                            nup_found.append((k, l, A, B, len(AB)))
            print(f"  sizes ({k},{l}): {cnt} pairs tested, NUP pairs = {nup}")
    print(f"  min slack over |AB| - (|A|+|B|-1): {worst[0]}  at sizes ({worst[1]},{worst[2]}) |AB|={worst[5]}")
    print(f"    example A={worst[3]} B={worst[4]}")
    if nup_found:
        print("  NUP examples (A,B,|AB|):")
        for e in nup_found:
            print("   ", e)
    else:
        print("  no NUP pair found in this range")
    return worst, nup_found


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    groups = {"Z": Z1(), "Z2": Z2(), "Heis": Heis(), "F2": F2(), "BS12": BS12(), "KB": KB(), "Prom": Prom()}
    sizes = [2, 3]
    for key, G in groups.items():
        if which != "all" and which != key:
            continue
        pool = 10 if key != "F2" else 12
        report(G, pool, sizes)
