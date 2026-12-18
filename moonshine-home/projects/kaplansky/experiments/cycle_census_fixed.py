# DOMAIN: control groups T(a,b)=<x,y|x^a=y^b> are indicable (Hom!=0) — OUTSIDE the flat class; census is control/illustration, not proof for the flat class.
"""
cycle_census_fixed.py -- corrected census of self-contained positive cycles
in torus-knot groups  T(a,b) = <x,y | x^a = y^b>,  gcd(a,b)=1, a,b >= 2.

FIX relative to experiments/cycle_identity_check.py
---------------------------------------------------
The earlier script carried the central letter with the SAME sign for the
v-generator, which in fact models  <u,v | u^a = v^b>  and not
<u,v | u^a v^b = 1>.  Its own sanity assertion caught this before any number
was emitted; nothing from that run is evidence.

CORRECT MODEL (used here) -- and why it is faithful
---------------------------------------------------
G = <x,y | x^a = y^b> = <x> *_{<c>} <y>  with  c := x^a = y^b,  the
amalgamated free product of two infinite cyclic groups over Z with
inclusions c |-> x^a and c |-> y^b.  By the normal form theorem for
amalgamated products, every element has a UNIQUE normal form

        c^t * (alternating syllables),   syllables  x^i (1<=i<a),  y^j (1<=j<b),

so the model below is faithful, not just a quotient model.  Merging:
x^{i1+i2} = c * x^{i1+i2-a} and y^{j1+j2} = c * y^{j1+j2-b}: BOTH carries +1.
The quotient G/<c> is C_a * C_b.  Set u := x, v := y^{-1}; then
u^a v^b = x^a y^{-b} = c c^{-1} = 1.

VALIDATION -- every number printed is gated by these
----------------------------------------------------
 S1 mor   : u^a = c, v^b = c^{-1}, u^a v^b = 1, c central
 S2 inv   : g g^{-1} = g^{-1} g = 1 on 300 random elements
 S3 assoc : (gh)k = g(hk) on 300 random triples
 S4 inf   : (uv)^n != 1 for n = 1..6   (G/<c> = C_a * C_b is infinite)
 S5 dehn  : independent decision procedure (Dehn replacements for the
            one-relator presentation <x,y | x^a y^{-b}>).  EVERY replacement
            step is an identity IN G, so Dehn's algorithm is SOUND: if it
            says "trivial" the word is trivial.  It is used one-directionally
            (it need not be complete for this relator), i.e. as a check
            against the model MISSING identities.
 S6 ab    : every word the normal form calls trivial has abelian weight
            b*p - a*q = 0 (p = #u, q = #v), computed from LETTER COUNTS ONLY.
 S7 freeprod: killing c gives C_a * C_b; reduced independently by an
            obviously-correct routine (exponent sums mod a, mod b, drop
            identity syllables).  A trivial word must reduce to the empty
            syllable there, and the c-exponent bookkeeping must be consistent.
"""

from itertools import product
from math import gcd, comb


# ----------------------------------------------------------------- group model
class TorusKnot:
    def __init__(self, a, b):
        assert a >= 2 and b >= 2 and gcd(a, b) == 1, "need 2 <= a,b, gcd(a,b)=1"
        self.a, self.b = a, b
        self.one = (0, ())
        self.c = (1, ())
        self.x = (0, ((0, 1),))
        self.y = (0, ((1, 1),))
        self.u = self.x
        self.v = self.inv(self.y)

    def mul(self, g1, g2):
        a, b = self.a, self.b
        t = g1[0] + g2[0]
        s = [list(syl) for syl in g1[1]]
        for kind, e in g2[1]:
            if not s or s[-1][0] != kind:
                s.append([kind, e])
                continue
            mod = a if kind == 0 else b
            tot = s[-1][1] + e
            if tot < mod:
                s[-1][1] = tot
            elif tot == mod:
                s.pop()
                t += 1
            else:
                s[-1][1] = tot - mod
                t += 1
        return (t, tuple((k, e) for k, e in s))

    def inv(self, g):
        t, s = g
        out = (0, ())
        for kind, e in reversed(s):
            mod = self.a if kind == 0 else self.b
            out = self.mul(out, (-1, ((kind, mod - e),)))
        return self.mul((-t, ()), out)

    def word(self, bits):
        g = self.one
        for bit in bits:
            g = self.mul(g, self.u if bit == 0 else self.v)
        return g


# --------------------------------------------------- free-product invariant S7
def freeprod_reduce(bits, a, b):
    """Independent, trivially-correct reduction in C_a * C_b (kill c)."""
    s = []            # list of [kind, exp]
    for bit in bits:
        kind = 0 if bit == 0 else 1
        mod = a if kind == 0 else b
        if s and s[-1][0] == kind:
            s[-1][1] = (s[-1][1] + 1) % mod
            if s[-1][1] == 0:
                s.pop()
        else:
            if 1 % mod == 0:
                continue
            s.append([kind, 1 % mod])
    return tuple((k, e) for k, e in s)


# ---------------------------------------------- independent decision method S5
def invert_word(w):
    return [(g, -e) for g, e in reversed(w)]


def free_reduce(w):
    out = []
    for g, e in w:
        if out and out[-1][0] == g and out[-1][1] + e == 0:
            out.pop()
        else:
            out.append((g, e))
    return out


def dehn_says_trivial(w, R, max_steps=4000):
    """Sound direction only: True  ==>  w = 1 in G."""
    L = len(R)
    thresh = L // 2 + 1
    cands = []
    for base in (R, invert_word(R)):
        for p in range(L):
            cands.append(base[p:] + base[:p])
    w = free_reduce(list(w))
    steps = 0
    while True:
        steps += 1
        if steps > max_steps:
            return None                      # inconclusive, not evidence
        if not w:
            return True
        found = False
        for C in cands:
            for p in range(L):
                win = [C[(p + i) % L] for i in range(thresh)]
                for i in range(len(w) - thresh + 1):
                    if w[i:i + thresh] == win:
                        comp = [C[(p + thresh + j) % L] for j in range(L - thresh)]
                        w = free_reduce(w[:i] + invert_word(comp) + w[i + thresh:])
                        found = True
                        break
                if found:
                    break
            if found:
                break
        if not found:
            return None                      # inconclusive (completeness not claimed)


def word_in_xy(bits):
    return [('x', 1) if bit == 0 else ('y', -1) for bit in bits]


# ---------------------------------------------------------------------- census
def canon(ws):
    k = len(ws)
    return min(ws[i:] + ws[:i] for i in range(k))


def period(ws):
    k = len(ws)
    for d in range(1, k + 1):
        if k % d == 0 and all(ws[i] == ws[i % d] for i in range(k)):
            return d
    return k


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def mobius(n):
    if n == 1:
        return 1
    res, m, d = 1, n, 2
    while d * d <= m:
        if m % d == 0:
            m //= d
            if m % d == 0:
                return 0          # square factor
            res = -res
        d += 1
    if m > 1:                     # one prime factor left over
        res = -res
    return res


def aperiodic_necklaces_with_content(k, p):
    g = gcd(k, p)
    tot = 0
    for d in divisors(g):
        tot += mobius(d) * comb(k // d, p // d)
    assert tot % k == 0, ("necklace count not integral", k, p, tot)
    return tot // k


# ---------------------------------------------------------------- validation
def validate(a, b, full_dehn_upto=8, verbose=True):
    import random
    G = TorusKnot(a, b)

    def power(g, n):
        out = G.one
        for _ in range(n):
            out = G.mul(out, g)
        return out

    # S1
    assert power(G.u, a) == G.c, f"S1: u^{a} != c in T({a},{b})"
    assert power(G.v, b) == G.inv(G.c), f"S1: v^{b} != c^-1 in T({a},{b})"
    assert G.mul(power(G.u, a), power(G.v, b)) == G.one, f"S1: u^a v^b != 1 in T({a},{b})"
    assert G.mul(G.c, G.x) == G.mul(G.x, G.c), f"S1: c x != x c in T({a},{b})"
    assert G.mul(G.c, G.y) == G.mul(G.y, G.c), f"S1: c y != y c in T({a},{b})"

    rnd = random.Random(12345)

    def rand_elt(maxlen=8):
        g = G.one
        for _ in range(rnd.randint(0, maxlen)):
            g = G.mul(g, rnd.choice((G.u, G.v, G.inv(G.u), G.inv(G.v))))
        return g

    for _ in range(300):
        g = rand_elt()
        assert G.mul(g, G.inv(g)) == G.one, f"S2 (right) at {g}"
        assert G.mul(G.inv(g), g) == G.one, f"S2 (left) at {g}"
    for _ in range(300):
        g, h, k = rand_elt(), rand_elt(), rand_elt()
        assert G.mul(G.mul(g, h), k) == G.mul(g, G.mul(h, k)), "S3 associativity"

    uv = G.mul(G.u, G.v)
    for n in range(1, 7):
        assert power(uv, n) != G.one, f"S4: (uv)^{n} = 1 in T({a},{b})"

    R = [('x', 1)] * a + [('y', -1)] * b
    n_checked = n_sound = n_inconc = 0
    for k in range(0, full_dehn_upto + 1):
        for bits in product((0, 1), repeat=k):
            nf_trivial = (G.word(bits) == G.one)
            # S6
            if nf_trivial:
                p, q = bits.count(0), bits.count(1)
                assert b * p - a * q == 0, f"S6 at {bits}: weight {b*p-a*q} != 0"
                # S7
                assert freeprod_reduce(bits, a, b) == (), f"S7 at {bits}: nontrivial in C_a*C_b"
            # S5, sound direction
            d = dehn_says_trivial(word_in_xy(bits), R)
            if d is True:
                n_sound += 1
                assert nf_trivial, f"S5 (sound) at {bits}: Dehn proves trivial, model says no"
            elif d is None:
                n_inconc += 1
            n_checked += 1

    if verbose:
        print(f"  S1-S7 OK  T({a},{b}): {n_checked} words of length<={full_dehn_upto} checked "
              f"(Dehn: {n_sound} independently proved trivial, {n_inconc} inconclusive)")
    return G, R


def census(G, R, k, dehn_all=False, dehn_sample=0, seed=7):
    import random
    a, b = G.a, G.b
    id_words = [bits for bits in product((0, 1), repeat=k) if G.word(bits) == G.one]
    claimed = set(id_words)
    for bits in id_words:
        p, q = bits.count(0), bits.count(1)
        assert b * p - a * q == 0, f"S6 violation (census) at {bits}"
        assert freeprod_reduce(bits, a, b) == (), f"S7 violation (census) at {bits}"
    todo = list(product((0, 1), repeat=k)) if dehn_all else (
        random.Random(seed).sample(list(product((0, 1), repeat=k)),
                                   min(dehn_sample, 2 ** k)) if dehn_sample else [])
    n_proved = 0
    for bits in todo:
        if dehn_says_trivial(word_in_xy(bits), R) is True:
            assert bits in claimed, f"S5 (sound) violation (census) at {bits}"
            n_proved += 1
    classes = {}
    for bits in id_words:
        classes.setdefault(canon(bits), []).append(bits)
    aperiodic = [c for c in classes if period(c) == len(c)]
    for c, members in classes.items():
        assert len(members) == period(c), "orbit size != period"
    return {
        "k": k, "n_words": len(id_words), "n_classes": len(classes),
        "n_aperiodic": len(aperiodic),
        "content": sorted({(x.count(0), x.count(1)) for x in id_words}),
        "classes": classes, "n_dehn_proved": n_proved, "n_dehn_tested": len(todo),
    }


def main():
    print("=" * 74)
    print("corrected census of self-contained positive cycles in T(a,b)")
    print("=" * 74)
    print("\n[model validation]")
    Gs = {}
    for (a, b) in [(2, 3), (3, 2), (2, 5), (3, 4)]:
        Gs[(a, b)] = validate(a, b, full_dehn_upto=8)

    print("\n[census]")
    plan = {(2, 3): [5, 10, 15], (3, 2): [5, 10], (2, 5): [7, 14], (3, 4): [7, 14]}
    for (a, b), ks in plan.items():
        G, R = Gs[(a, b)]
        print(f"--- T({a},{b}) = <x,y | x^{a}=y^{b}>, u=x, v=y^-1, "
              f"psi(u)={b}, psi(v)={-a}")
        for k in ks:
            big = (k >= 14)
            res = census(G, R, k, dehn_all=not big, dehn_sample=600 if big else 0)
            print(f"  k={k:2d}: trivial words={res['n_words']:6d}  "
                  f"cyclic classes={res['n_classes']:5d}  "
                  f"aperiodic={res['n_aperiodic']:5d}  contents={res['content']}"
                  f"   [Dehn re-proved {res['n_dehn_proved']}/{res['n_dehn_tested']}]")
            for (p, q) in res["content"]:
                ub = aperiodic_necklaces_with_content(k, p)
                print(f"        (p,q)=({p},{q}): aperiodic necklaces among ALL words "
                      f"with that content = {ub}   (upper bound)")
            if k <= 10:
                for c, members in sorted(res["classes"].items()):
                    w = "".join("u" if x == 0 else "v" for x in c)
                    print(f"        class {w}  period={period(c)}  orbit={len(members)}")
        print()

    print("=" * 74)
    print("every number above is gated by S1-S7 (all assertions passed)")


if __name__ == "__main__":
    main()
