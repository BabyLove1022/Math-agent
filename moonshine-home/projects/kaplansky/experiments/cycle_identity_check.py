# DOMAIN: control one-relator torus-knot groups (indicable, outside flat class); normal-form validation only.
"""Validation of the predecessor-digraph identity  t = |C| = |D_u| + |D_v| - |B|.

Model groups:  T(a,b) = <u,v | u^a v^b = 1>,  a,b >= 1.
With c = u^a = v^{-b} (central), every element has a unique normal form
    c^k * w,   w an alternating word in u,v with 1 <= e_u <= a-1 (mod a),
    1 <= e_v <= b-1 (mod b).
So the machinery below is an exact normal-form model of these one-relator
(torus-knot) groups; membership tests are therefore exact.

For W = u^m v^n (m,n >= 1) in T(m,n):
    P_i = i-th prefix of W,  y_i = P_i^{-1},  B = {y_0,...,y_{k-1}},  k = |W|,
    A = {1,u,v},  D_u = {y in B : u^{-1}y in B},  D_v likewise,  C = D_u cap D_v,
    mu_X = #{x in A : x^{-1}X in B} for X in AB, t = #{mu_X = 3}, s = #{mu_X = 2}.
Checks: normal-form sanity, |B| = k (genuine set), cycle relations,
        t = |C|,  |C| = |D_u|+|D_v|-|B|,  3t+2s = 3|B|.
Plus a Mobius cross-check of the number of binary necklaces of length 5 (= 8),
the census of length-5 positive relations up to cyclic rotation.
"""
import itertools


# ---------------------------------------------------------------- necklaces
def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def moebius(n):
    m, p, x = 1, 2, n
    while p * p <= x:
        if x % p == 0:
            x //= p
            if x % p == 0:
                return 0
            m = -m
        p += 1
    if x > 1:
        m = -m
    return m


def primitive_necklaces(n, q):
    """Aperiodic length-n words over q letters, up to rotation."""
    return sum(moebius(d) * q ** (n // d) for d in divisors(n)) // n


def necklaces(n, q):
    """Canonical (lexicographically least rotation) representatives."""
    reps, seen = [], set()
    for w in itertools.product(range(q), repeat=n):
        if w in seen:
            continue
        rots = [w[i:] + w[:i] for i in range(n)]
        reps.append(min(rots))
        seen.update(rots)
    return sorted(reps)


# ---------------------------------------------------------------- T(a,b)
class Torus:
    """<u,v | u^a v^b = 1>, exact normal forms."""

    def __init__(self, a, b):
        self.a, self.b = a, b
        self.mod = (a, b)

    def one(self):
        return (0, ())

    def gen(self, L, e=1):
        """u^e (L=0) or v^e (L=1)."""
        q, r = divmod(e, self.mod[L])
        return (q, ((L, r),) if r else ())

    def _push(self, seq, k, L, e):
        mod = self.mod[L]
        k += e // mod
        r = e % mod
        if seq and seq[-1][0] == L:
            e2 = seq[-1][1] + r
            k += e2 // mod
            r2 = e2 % mod
            if r2 == 0:
                seq.pop()
            else:
                seq[-1] = (L, r2)
        elif r != 0:
            seq.append((L, r))
        return k

    def mul(self, x, y):
        k = x[0] + y[0]
        seq = list(x[1])
        for L, e in y[1]:
            k = self._push(seq, k, L, e)
        return (k, tuple(seq))

    def inv(self, x):
        k, seq = x
        acc = self.one()
        for L, e in reversed(seq):
            acc = self.mul(acc, self.gen(L, -e))
        return (acc[0] - k, acc[1])

    def show(self, x):
        k, seq = x
        out = []
        if k:
            out.append(f"c^{k}")
        for L, e in seq:
            out.append(("u" if L == 0 else "v") + (f"^{e}" if e != 1 else ""))
        return "".join(out) or "1"


def run(m, n):
    """Case W = u^m v^n in T(m,n)."""
    G = Torus(m, n)
    u, v = G.gen(0), G.gen(1)
    uinv, vinv = G.inv(u), G.inv(v)
    letters = [(0, 1)] * m + [(1, 1)] * n
    k = len(letters)

    P, cur = [], G.one()
    for L, _ in letters:
        P.append(cur)
        cur = G.mul(cur, G.gen(L, 1))
    assert cur == G.one(), "W must be trivial in T(m,n)"

    B = []
    for p in P[:k]:
        y = G.inv(p)
        assert y not in B, "prefix collision: |B| < k"
        B.append(y)
    Bset = set(B)

    for i in range(k):
        L = letters[i][0]
        assert G.mul(G.gen(L, 1), B[(i + 1) % k]) == B[i], "cycle relation fails"

    Du = [y for y in B if G.mul(uinv, y) in Bset]
    Dv = [y for y in B if G.mul(vinv, y) in Bset]
    Dvset = set(Dv)
    C = [y for y in Du if y in Dvset]

    mu = {}
    for x in (G.one(), u, v):
        for y in B:
            X = G.mul(x, y)
            mu[X] = mu.get(X, 0) + 1
    t = sum(1 for val in mu.values() if val == 3)
    s = sum(1 for val in mu.values() if val == 2)
    singles = sum(1 for val in mu.values() if val == 1)

    print(f"W = u^{m} v^{n} in T({m},{n})")
    print(f"  |B| = {len(B)} (word length {k})   B = {[G.show(y) for y in B]}")
    print(f"  |D_u| = {len(Du)}, |D_v| = {len(Dv)}, |C| = {len(C)}")
    print(f"  t = {t}, s = {s}, singletons = {singles}")
    print(f"  t = |C| : {t == len(C)}    |C| = |D_u|+|D_v|-|B| : {len(C) == len(Du)+len(Dv)-len(B)}"
          f"    3t+2s = 3|B| : {3*t+2*s == 3*len(B)}")
    print()
    return dict(W=f"u^{m}v^{n}", T=f"T({m},{n})", nB=len(B),
                Du=len(Du), Dv=len(Dv), C=len(C), t=t, s=s, singles=singles)


def sanity():
    G = Torus(3, 2)
    gens = [G.one(), G.gen(0), G.gen(1), G.gen(0, -1), G.gen(1, -2), G.gen(0, 5), G.gen(1, 3)]
    for x in gens:
        assert G.mul(x, G.inv(x)) == G.one() and G.mul(G.inv(x), x) == G.one()
    for x in gens:
        for y in gens:
            for z in gens:
                assert G.mul(G.mul(x, y), z) == G.mul(x, G.mul(y, z))
    assert G.mul(G.gen(0, 3), G.gen(1, 2)) == G.one()          # u^3 v^2 = 1
    assert G.mul(G.gen(0, 3), G.gen(1, -2)) != G.one()
    assert G.gen(0, 3) == G.gen(1, -2)                          # u^3 = v^{-2}
    print("normal-form sanity: ok (inverse, associativity, defining relation)\n")


if __name__ == "__main__":
    sanity()
    print("binary necklaces of length 5:", len(necklaces(5, 2)),
          "; aperiodic via Mobius:", primitive_necklaces(5, 2))
    print("representatives:", ["".join("uv"[i] for i in w) for w in necklaces(5, 2)], "\n")
    rows = [run(4, 1), run(1, 4), run(3, 2), run(2, 3)]
    print("summary:")
    for r in rows:
        print("  ", r)
