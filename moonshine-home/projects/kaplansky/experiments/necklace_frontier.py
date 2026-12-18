# DOMAIN: |A|=3 necklace/positive-word frontier; combinatorial, subject to the flat-class support-set caveat.
"""
Necklace frontier for the |A|=3 branch.

Setup.  G torsion-free, a = a1*1 + a2*u + a3*v (1,u,v distinct, coefficients nonzero),
0 != b with support B, ab = 0.  The closure lemma gives a positive word
W = h0...h_{k-1} = 1 of length k <= |B|.  When the predecessor cycle is Hamiltonian,
B = { P_i^{-1} : 0 <= i <= k-1 }, P_0 = 1, P_{i+1} = P_i h_i.

This script does two purely formal things (free group, no relation applied):

  1. classify all binary necklaces of length n into
        'one-block'      : u^n or v^n            (torsion)
        'proper-power'   : W = Z^m, m >= 2       (torsion)
        'two-block'      : u^a v^b up to rotation (killed by the pinned coefficient)
        'alternating'    : >= 3 blocks, not a proper power  (frontier)
  2. for every 'alternating' necklace, compute the prefix set B as reduced words
     and test the two formal conditions

        u in B   or   v^{-1} u in B

     which are the hypotheses needed by the single-contribution count.
     A word for which NEITHER holds formally needs genuine group relations.
"""

from math import gcd


def necklaces(n, alphabet=('u', 'v')):
    """All binary necklaces of length n, as canonical (lexicographically least) rotations."""
    seen = set()
    out = []
    for mask in range(1 << n):
        w = ''.join(alphabet[(mask >> i) & 1] for i in range(n))
        rots = [w[i:] + w[:i] for i in range(n)]
        canon = min(rots)
        if canon not in seen:
            seen.add(canon)
            out.append(canon)
    return sorted(out)


def num_blocks(w):
    return 1 + sum(1 for i in range(1, len(w)) if w[i] != w[i - 1])


def minimal_period(w):
    n = len(w)
    for p in range(1, n + 1):
        if n % p == 0 and w == w[:p] * (n // p):
            return p
    return n


def classify(w):
    n = len(w)
    if num_blocks(w) == 1:
        return 'one-block'
    if minimal_period(w) < n:
        return 'proper-power'
    if num_blocks(w) == 2:
        return 'two-block'
    return 'alternating'


# ---------- free-group words ----------

def inv_letter(c):
    return c.lower() if c.isupper() else c.upper()


def reduce_word(w):
    stack = []
    for c in w:
        if stack and stack[-1] == inv_letter(c):
            stack.pop()
        else:
            stack.append(c)
    return ''.join(stack)


def inverse(w):
    return reduce_word(''.join(inv_letter(c) for c in reversed(w)))


def prefix_inverses(W):
    """P_0 = 1, P_{i+1} = P_i * W[i];  return the reduced words P_i^{-1}."""
    P = ''
    out = ['']  # P_0^{-1}
    for c in W:
        P = reduce_word(P + c)
        out.append(inverse(P))
    return out


U_INVERSES = {'u'}          # reduced word for u
VINV_U = reduce_word('V' + 'u')   # v^{-1} u


def main():
    print(f"{'n':>2} {'necklaces':>9} {'one-block':>9} {'power':>6} {'two-block':>9} {'alt':>4}")
    tables = {}
    for n in range(2, 10):
        ws = necklaces(n)
        cls = {w: classify(w) for w in ws}
        counts = {c: sum(1 for w in ws if cls[w] == c)
                  for c in ('one-block', 'proper-power', 'two-block', 'alternating')}
        print(f"{n:>2} {len(ws):>9} {counts['one-block']:>9} {counts['proper-power']:>6} "
              f"{counts['two-block']:>9} {counts['alternating']:>4}")
        tables[n] = (ws, cls)

    print("\nFormal test on alternating words:  is  u in B  or  v^-1 u in B ?")
    print("(B = prefix-inverse set of W, as reduced words in the free group)\n")
    for n in sorted(tables):
        ws, cls = tables[n]
        alts = [w for w in ws if cls[w] == 'alternating']
        if not alts:
            continue
        print(f"--- n = {n}: {len(alts)} alternating ---")
        for w in alts:
            B = set(prefix_inverses(w))
            hit_u = 'u' in B
            hit_vu = VINV_U in B
            tag = 'formal-kill' if (hit_u or hit_vu) else 'NEEDS RELATIONS'
            print(f"  {w:<12} blocks={num_blocks(w)}  u_in_B={hit_u!s:<5} "
                  f"v^-1u_in_B={hit_vu!s:<5} {tag}")
        print()


if __name__ == '__main__':
    main()
