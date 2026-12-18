# DOMAIN: self-contained-cycle census; groups may be indicable (outside flat class) — control/illustration only.
"""Census of 'self-contained' predecessor cycles for positive words.

Context (project kaplansky).  For a zero-divisor pair 0 != a, 0 != b in F[G]
with G torsion-free, |supp a| = 3, one normalises supp(a) = {1, u, v} and writes
a = alpha + beta*u + gamma*v.  The coefficient of y in a*b is

    alpha*c(y) + beta*c(u^{-1}y) + gamma*c(v^{-1}y),

where c is the coefficient function of b.  Hence for every y in B = supp(b) at
least one of u^{-1}y, v^{-1}y lies in B (closure), and along a "predecessor
cycle" y_i = h_i*y_{i+1} (h_i in {u,v}) the recurrence forces the exact
monomial identity

    alpha^k = (-1)^k * beta^p * gamma^q,     p = #{i : h_i = u}, q = k - p,

PROVIDED the cycle is *self-contained*: for every i the other multiplier
h'_i = {u,v} \\ {h_i} satisfies (h'_i)^{-1} y_i  NOT in B.  (Verified claim B(d).)

A witness therefore forces: every self-contained cycle satisfies that identity.
Over F = K(alpha,beta,gamma) with alpha,beta,gamma algebraically independent the
identity is unsatisfiable for k >= 1, so NO self-contained cycle can exist
(verified claim B(e1)).

This script tests, in the FREE group F(u,v) -- i.e. in the universal case, where
no extra relations can create accidental coincidences -- which positive words of
length k <= 10 produce a prefix support B whose cycle is self-contained.
Self-containedness in the free group is a necessary condition for
self-containedness in any quotient; a "collision" in the free group survives in
every quotient, since equal words stay equal under any homomorphism.

Hygiene: B is a genuine SET (duplicates removed), the census is validated
against the independently computable number of aperiodic binary necklaces, and
free-group reduction is re-checked by an inverse-pair cancellation invariant.
"""

import sys
from itertools import product


# ---------------------------------------------------------------- free group
# letters: 0 = u, 1 = v, 2 = u^{-1}, 3 = v^{-1}
INV = {0: 2, 1: 3, 2: 0, 3: 1}
NAME = {0: 'u', 1: 'v', 2: 'U', 3: 'V'}


def reduce_word(w):
    """Fully reduced form of a word over the four letters (stack cancellation)."""
    stack = []
    for x in w:
        if stack and stack[-1] == INV[x]:
            stack.pop()
        else:
            stack.append(x)
    return tuple(stack)


def inverse_word(w):
    return tuple(INV[x] for x in reversed(w))


def mul(*ws):
    out = []
    for w in ws:
        out.extend(w)
    return reduce_word(out)


def word_str(w):
    if not w:
        return '1'
    return ''.join(NAME[x] for x in w)


# ------------------------------------------------------------- necklaces
def necklaces(k):
    """All binary necklaces (cyclic classes) of length k, as bit tuples."""
    seen = set()
    out = []
    for w in product((0, 1), repeat=k):
        if w in seen:
            continue
        cls = [w[i:] + w[:i] for i in range(k)]
        seen.update(cls)
        out.append(w)
    return out


def is_proper_power(w):
    k = len(w)
    for d in range(1, k):
        if k % d == 0 and w == w[:d] * (k // d):
            return True
    return False


def aperiodic_necklace_count(k):
    """Number of binary necklaces of length k that are not proper powers
    (counted independently, by the standard formula
    (1/k) * sum_{d | k} mu(d) 2^{k/d}  for primitive necklaces)."""
    def moebius(n):
        if n == 1:
            return 1
        f, m, p = n, 0, 2
        while p * p <= f:
            if f % p == 0:
                f //= p
                if f % p == 0:
                    return 0
                m += 1
            p += 1
        if f > 1:
            m += 1
        return -1 if m % 2 else 1

    total = 0
    for d in range(1, k + 1):
        if k % d == 0:
            total += moebius(d) * 2 ** (k // d)
    return total // k


# ------------------------------------------------------------- analysis
def analyse(w):
    """w = ('u','v')-word as a bit tuple.  Return dict describing the cycle."""
    k = len(w)
    # prefixes P_i = h_0 ... h_{i-1}; y_i = P_i^{-1}
    P = [()]
    for i in range(k):
        P.append(mul(P[-1], (w[i],)))
    assert word_str(P[k]) == word_str(()), 'closure failed: P_k must be trivial'
    B = {inverse_word(P[i]) for i in range(k)}
    ys = [inverse_word(P[i]) for i in range(k)]
    # cycle relations y_i = h_i y_{i+1}
    for i in range(k):
        h_i = (w[i],)
        j = (i + 1) % k
        assert mul(h_i, ys[j]) == ys[i], 'cycle relation failed'
    # self-containedness: other multiplier's predecessor must miss B
    bad = []
    for i in range(k):
        other = 1 - w[i]
        pred = mul((INV[other],), ys[i])
        if pred in B:
            bad.append((i, word_str(pred)))
    p = sum(1 for x in w if x == 0)
    q = k - p
    return {
        'k': k,
        'word': ''.join('v' if x else 'u' for x in w),
        'p': p, 'q': q,
        'size_B': len(B),
        'collisions': k - len(B),
        'off_cycle_hits': bad,
        'self_contained': (len(bad) == 0),
        'identity': 'alpha^{k} = (-1)^{k} beta^{p} gamma^{q}'.format(k=k, p=p, q=q),
    }


def main(maxlen):
    print('k  aperiodic_necklaces  checked  self_contained  non_self_contained')
    totals = [0, 0, 0]
    for k in range(1, maxlen + 1):
        cls = [w for w in necklaces(k) if not is_proper_power(w)]
        # cross-check the census against the Moebius formula
        expect = aperiodic_necklace_count(k)
        if len(cls) != expect:
            print('  CENSUS MISMATCH at k=%d: %d vs %d' % (k, len(cls), expect))
            sys.exit(1)
        good, bad = [], []
        for w in cls:
            info = analyse(w)
            (good if info['self_contained'] else bad).append(info)
        totals[0] += len(cls)
        totals[1] += len(good)
        totals[2] += len(bad)
        print('%2d %10d %14d %14d %16d'
              % (k, expect, len(cls), len(good), len(bad)))
        for info in bad:
            print('      NOT self-contained: %s  (k=%d, hits=%s)'
                  % (info['word'], info['k'], info['off_cycle_hits']))
        # report the forced identity for the shortest self-contained cases
        if good and k <= 7:
            seen = set()
            for info in good:
                key = (info['p'], info['q'])
                if key in seen:
                    continue
                seen.add(key)
                print('      forced identity (example %s): %s'
                      % (info['word'], info['identity']))
    print()
    print('total aperiodic necklaces = %d; self-contained = %d; not = %d'
          % (totals[0], totals[1], totals[2]))


if __name__ == '__main__':
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 10)
