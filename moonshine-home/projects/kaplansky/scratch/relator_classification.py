"""Relator classification at k=5, content (2,3), and the abelianization family.

DOMAIN / CLAIM STATUS
---------------------
Part A is an exhaustive verification over a *genuine enumerated set* (all
C(5,2)=10 words with two u-letters and three v-letters; no multiset, no
sampling).  It checks:
  A1  the 10 words fall into exactly 2 cyclic-rotation (= conjugacy) classes;
  A2  the classes have representatives u^2v^3 and uvuv^2, and uvuv^2 is a
      cyclic rotation of uv^2uv;
  A3  a fingerprint distinguishing the two classes: a word in the class of
      uv^2uv admits NO non-abelian finite quotient (consistent with SEP:
      <u,v|uv^2uv> = Z is abelian), whereas a word in the class of u^2v^3 does
      (the trefoil group surjects onto S_3, u->(12), v->(23)).
      This is a check of SEP, not a proof of it.
Part B computes Smith normal forms of abelianizations of the two-relator
family <u,v | u^2v^3, (uv)^n u^{2m}> and of <u,v | uv^2uv>, via determinants.
These are finite-index computations on explicit integer matrices: exact.

NOT claimed: torsion-freeness of any of these groups, and nothing about
group algebras.  Everything here is group theory / integer linear algebra.
"""

from itertools import product, permutations

U, V = "u", "v"


def words_content(p, q):
    """All strings of length p+q with exactly p letters u and q letters v."""
    n = p + q
    out = []
    for pos in range(1 << n):
        bits = [(pos >> i) & 1 for i in range(n)]
        if sum(bits) != p:
            continue
        out.append("".join(U if b else V for b in bits))
    return out


def rotations(w):
    return [w[i:] + w[:i] for i in range(len(w))]


def canon(w):
    return min(rotations(w))


# ---------------------------------------------------------------- Part A
def compose(p, q):
    """(p o q)(i) = p[q[i]] ; permutations as tuples."""
    return tuple(p[q[i]] for i in range(len(q)))


def evaluate(w, sigma, tau):
    """Product of the letters of w, left to right, starting at identity."""
    n = len(sigma)
    acc = tuple(range(n))
    for ch in w:
        acc = compose(acc, sigma if ch == U else tau)
    return acc


def nonabelian_solutions(w, n):
    """Pairs (sigma,tau) in S_n^2 satisfying w=1, with sigma*tau != tau*sigma."""
    ident = tuple(range(n))
    perms = list(permutations(range(n)))
    found = []
    for sigma in perms:
        for tau in perms:
            if evaluate(w, sigma, tau) == ident:
                if compose(sigma, tau) != compose(tau, sigma):
                    found.append((sigma, tau))
    return found


def solve_count(w, n):
    ident = tuple(range(n))
    perms = list(permutations(range(n)))
    return sum(1 for s in perms for t in perms if evaluate(w, s, t) == ident)


def part_a():
    ws = words_content(2, 3)
    print("Part A: content (2,3), length 5 -> %d words" % len(ws))
    assert len(ws) == 10 and len(set(ws)) == 10
    classes = {}
    for w in ws:
        classes.setdefault(canon(w), []).append(w)
    print("  A1  cyclic-rotation classes: %d" % len(classes))
    for c, members in sorted(classes.items()):
        print("      class canon=%-6s members=%s" % (c, sorted(members)))
    assert len(classes) == 2

    # A2: identify the two representatives
    reps = sorted(classes)
    print("  A2  representatives: %s" % reps)
    assert "uuvvv" in reps                      # u^2 v^3
    sep = [r for r in reps if r != "uuvvv"][0]
    print("      separated class rep = %s ; uvuvv is a rotation: %s"
          % (sep, "uvuvv" in rotations(sep)))
    print("      uv^2uv in the same class as uvuvv: %s"
          % (canon("uvvuv") == canon("uvuvv")))

    # A3: non-abelian finite quotient fingerprint
    print("  A3  non-abelian finite quotients (S_3, S_4):")
    for rep in reps:
        for n in (3, 4):
            hits = nonabelian_solutions(rep, n)
            print("      %-6s S_%d : nonabelian solutions = %d %s"
                  % (rep, n, len(hits), "(e.g. %s)" % (hits[0],) if hits else ""))
    abl_adj = nonabelian_solutions("uuvvv", 3)
    abl_sep = nonabelian_solutions("uvuvv", 3) + nonabelian_solutions("uvuvv", 4)
    assert abl_adj, "trefoil word must have a non-abelian finite quotient"
    assert not abl_sep, "separated word must have none (it presents Z)"
    print("      -> separated word: abelian-only (consistent with SEP);"
          "  adjacent word: non-abelian (S_3 present)")


# ---------------------------------------------------------------- Part B
def det2(a, b, c, d):
    return a * d - b * c


def part_b():
    print("\nPart B: abelianizations (order = |det| of the 2x2 relation matrix)")
    fam = []
    for n in range(0, 9):
        for m in range(0, 4):
            if n + 2 * m == 0:
                continue
            # relations: 2u+3v=0 ; (n+2m)u + n v = 0
            det = det2(2, 3, n + 2 * m, n)
            fam.append((n, m, det, n + 6 * m))
    print("  <u,v | u^2 v^3, (uv)^n u^{2m}>:  det = -(n+6m), |H^ab| = |n+6m|")
    for n, m, det, order in fam:
        assert det == -(n + 6 * m)
    bad = [x for x in fam if x[2] == 0]
    print("  degenerate (det 0 -> infinite abelianization): %s"
          % [(n, m) for (n, m, d, o) in bad])
    interesting = [(n, m, o) for (n, m, d, o) in fam if d != 0 and n >= 6 and m >= 1]
    print("  infinite-Q candidates (n>=6, m>=1), finite H^ab:")
    for n, m, order in interesting[:12]:
        print("      n=%d m=%d  H^ab = Z/%d   (Q = Delta(2,3,%d))" % (n, m, order, n))
    # the specific witness used in the note
    det = det2(2, 3, 9, 7)
    print("  witness H = <u,v | u^2v^3, (uv)^7 u^2>: relations (2,3),(9,7),"
          " det = %d, H^ab = Z/%d" % (det, abs(det)))
    assert abs(det) == 13
    # separated group
    d_sep = None
    print("  separated group <u,v | uv^2uv>: content (2,3) so abelianization is"
          " Z^2/<(2,3)> = Z (gcd(2,3)=1)")


if __name__ == "__main__":
    part_a()
    part_b()
    print("\nOK: all assertions in this script passed.")
