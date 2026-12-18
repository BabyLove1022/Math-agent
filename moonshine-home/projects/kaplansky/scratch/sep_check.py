"""Bounded check of the length-5 dichotomy (evidence only; the proof is by group identities).

For each length-5 positive word w in u,v: enumerate ALL pairs (sigma,tau) in S_n x S_n with
w(sigma,tau) = id, and ask whether <sigma,tau> is non-abelian.
  * If w is 'alternating' (uv^2uv or u^2vuv) we expect: every solution generates an ABELIAN
    subgroup (consistent with <u,v|w> being cyclic, so that no non-abelian quotient exists).
  * Control: w = u^2v^3 (adjacent/block) should admit NON-ABELIAN solutions
    (trefoil-type group, e.g. sigma order 2, tau order 3 in A_4).

DOMAIN / LIMITS.  Finite quotients only, n <= 6: this is illustration, not proof.
Absence of non-abelian solutions in small symmetric groups is *consistent with* cyclicity
but proves nothing; the mathematical content is the two-line group computation in notes.
"""
import itertools
from sympy.combinatorics import Permutation
from sympy.combinatorics.named_groups import SymmetricGroup


def word_maps(words):
    """words: list of (letter, exponent) with letter in {'u','v'} -> function (s,t) -> Permutation."""
    def f(s, t):
        out = Permutation([0])
        for letter, e in words:
            g = s if letter == "u" else t
            out = out * (g ** e)
        return out
    return f


def is_abelian_pair(s, t):
    return (s * t) == (t * s)


def scan(w_label, words, nmax=6):
    f = word_maps(words)
    total_solutions = 0
    nonabelian = []
    for n in range(2, nmax + 1):
        G = SymmetricGroup(n)
        elems = list(G.generate())
        for s in elems:
            for t in elems:
                if f(s, t).is_Identity:
                    total_solutions += 1
                    if not is_abelian_pair(s, t):
                        nonabelian.append((n, s, t))
    print("=" * 72)
    print("word:", w_label)
    print("  solutions in S_2..S_%d:" % nmax, total_solutions)
    print("  non-abelian solutions:", len(nonabelian))
    for n, s, t in nonabelian[:3]:
        print("    n=%d  sigma=%s  tau=%s" % (n, s, t))
    return total_solutions, len(nonabelian)


tests = [
    ("u v^2 u v   (alternating)", [("u", 1), ("v", 2), ("u", 1), ("v", 1)]),
    ("u^2 v u v   (alternating)", [("u", 2), ("v", 1), ("u", 1), ("v", 1)]),
    ("u^2 v^3     (block, control)", [("u", 2), ("v", 3)]),
    ("u^3 v^2     (block, control)", [("u", 3), ("v", 2)]),
]

for label, words in tests:
    scan(label, words)
