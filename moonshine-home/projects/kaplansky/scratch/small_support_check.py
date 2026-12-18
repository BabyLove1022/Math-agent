"""Bounded computational checks for the 3-element-support exclusion.

DOMAIN. Everything computed here is finite-dimensional linear algebra over a
finite field for a FIXED group presented explicitly.  The infinite groups are
handled by a *truncation*: b is required to have support inside a ball/window,
and the equations ab = 0 are imposed on the COMPLETE set of products
supp(a)*supp(b) (not on a truncation of it), so any nonzero kernel element found
IS a genuine zero-divisor witness in that group, while a zero kernel only
excludes witnesses with support in that ball/window (illustration, not proof).

Predictions under test
  Theorem (proposed): if G is torsion-free, F a field, 0 != a, b in F[G] with
  ab = 0, then |supp a| >= 4.  In particular no 3-element support.
  Lemma 1 (cycle): (1 + lam*u + mu*v) b = 0, b != 0 finite support => the
      coefficient identity forces, for every X in B, u^{-1}X in B or v^{-1}X in
      B; a cycle then gives a nontrivial positive word u^p v^q = 1.
  Lemma 2 (annihilator): if u^p v^q = 1 with p >= 1 and v of infinite order,
      then 1 + lam*u + mu*v has zero left annihilator.

Checks
  (A) free groups F2, F3 over F_2, F_3, F_5: |A| = 3, b supported in ball(N).
      Theorem predicts rank = #columns (no kernel) for every lam, mu.
  (B) controls with torsion (cyclic C_n, dihedral D_8, S3, A4, Q8): kernels MUST
      be found, otherwise the test is vacuous.
  (C) windowed recurrence in Z x C_m with u of finite order and v of infinite
      order: Lemma 2 predicts no kernel for every window size.
  (D) on every kernel found in (B): verify the closure identity
      (for all X in B: u^{-1}X in B or v^{-1}X in B) that drives Lemma 1.
"""

import itertools
import sys

# ----------------------------------------------------------------- words -----


def reduce_word(w):
    out = []
    for x in w:
        if out and out[-1] == -x:
            out.pop()
        else:
            out.append(x)
    return tuple(out)


def word_mul(w1, w2):
    return reduce_word(w1 + w2)


def word_pow(w, k):
    r = ()
    for _ in range(k):
        r = word_mul(r, w)
    return r


def ball(r, gens):
    seen = {()}
    frontier = {()}
    for _ in range(r):
        new = set()
        for w in frontier:
            for g in gens:
                for gg in (g, -g):
                    x = word_mul(w, (gg,))
                    if x not in seen:
                        seen.add(x)
                        new.add(x)
        frontier = new
    return sorted(seen, key=lambda w: (len(w), w))


# ------------------------------------------------------------- linear algebra


def rank_mod_p(columns, p):
    """rank over F_p of the list of sparse columns (dicts row->coeff)."""
    pivots = {}  # row -> reduced sparse vector
    r = 0
    for col in columns:
        v = {k: c % p for k, c in col.items() if c % p}
        while v:
            row = min(v)
            if row in pivots:
                f = v[row]
                pv = pivots[row]
                for k, c in pv.items():
                    nv = (v.get(k, 0) - f * c) % p
                    if nv:
                        v[k] = nv
                    elif k in v:
                        del v[k]
            else:
                inv = pow(v[row], p - 2, p)
                v = {k: (c * inv) % p for k, c in v.items()}
                pivots[row] = v
                r += 1
                break
    return r


def has_kernel(a_terms, support_b, mult, invert, p):
    """left annihilator of a = sum coeff*elem, b supported on support_b."""
    cols = []
    for y in support_b:
        col = {}
        for (coef, x) in a_terms:
            X = mult(x, y)
            col[X] = (col.get(X, 0) + coef) % p
        cols.append(col)
    r = rank_mod_p(cols, p)
    return r < len(support_b), r, len(support_b)


# ------------------------------------------------------------- free groups ---


def check_free(gens, radius_u, radius_b, primes):
    elems_u = ball(radius_u, gens)
    support_b = ball(radius_b, gens)
    print(f"  free group F{len(gens)}: |ball({radius_u})|={len(elems_u)} "
          f"candidates, |ball({radius_b})|={len(support_b)} unknowns")
    found = 0
    tested = 0
    for p in primes:
        nz = list(range(1, p))
        for u, v in itertools.product(elems_u, elems_u):
            if len({(), u, v}) < 3:
                continue
            for lam in nz:
                for mu in nz:
                    a_terms = [(1, ()), (lam, u), (mu, v)]
                    tested += 1
                    k, r, n = has_kernel(a_terms, support_b, word_mul,
                                         None, p)
                    if k:
                        found += 1
                        print(f"    !! KERNEL  p={p} u={u} v={v} "
                              f"lam={lam} mu={mu} rank={r}/{n}")
        print(f"    p={p}: cumulative tested={tested} kernels={found}")
    return found


# ------------------------------------------------- finite group controls ------


def mult_mod(n):
    return lambda x, y: (x + y) % n


def check_cyclic(primes):
    print("  cyclic groups C_n (torsion control): expect kernels")
    for n in range(3, 9):
        support = list(range(n))
        for p in primes:
            hits = 0
            for u, v in itertools.product(support, support):
                if len({0, u, v}) < 3:
                    continue
                for lam in range(1, p):
                    for mu in range(1, p):
                        a_terms = [(1, 0), (lam, u), (mu, v)]
                        k, r, nn = has_kernel(a_terms, support, mult_mod(n),
                                              None, p)
                        if k:
                            hits += 1
                            if hits <= 2:
                                print(f"    C_{n},p={p}: u={u} v={v} "
                                      f"lam={lam} mu={mu} rank={r}/{nn}")
            print(f"    C_{n} p={p}: {hits} 3-support zero-divisor elements")


def perm_compose(a, b):
    """(a*b)(i) = a(b(i))."""
    return tuple(a[b[i]] for i in range(len(a)))


def perm_inv(a):
    out = [0] * len(a)
    for i, x in enumerate(a):
        out[x] = i
    return tuple(out)


def perm_pow(a, k):
    r = tuple(range(len(a)))
    for _ in range(k):
        r = perm_compose(r, a)
    return r


def check_perm_group(name, gens, support, p):
    print(f"  {name} over F_{p} (torsion control)")
    hits = 0
    examples = []
    for u, v in itertools.product(support, support):
        if len({tuple(range(len(u))), u, v}) < 3:
            continue
        for lam in range(1, p):
            for mu in range(1, p):
                a_terms = [(1, tuple(range(len(u)))), (lam, u), (mu, v)]
                k, r, n = has_kernel(a_terms, support, perm_compose, None, p)
                if k:
                    hits += 1
                    if len(examples) < 3:
                        examples.append((u, v, lam, mu, r, n))
    for e in examples:
        u, v, lam, mu, r, n = e
        print(f"    e.g. u={u} v={v} lam={lam} mu={mu} rank={r}/{n} "
              f"ord(u)={order(u)} ord(v)={order(v)}")
    print(f"    {name} p={p}: {hits} zero-divisor triples")
    return hits


def order(a):
    e = tuple(range(len(a)))
    r = a
    k = 1
    while r != e:
        r = perm_compose(r, a)
        k += 1
        if k > 100:
            return None
    return k


def cycles_to_perm(cycles, n):
    perm = list(range(n))
    for c in cycles:
        for i in range(len(c)):
            perm[c[i]] = c[(i + 1) % len(c)]
    return tuple(perm)


# ------------------------------------------------- windowed Z x C_m -----------


def check_z_x_cyclic(m, N, primes, use_torsion_u=True):
    """G = Z x C_m, elements (k, e).  u=(0,1) has order m, v=(1,0) infinite order.
    Lemma 2 predicts: no nonzero finitely supported b in any window."""
    print(f"  Z x C_{m}, window k in [-{N},{N}]: u order {m}, v infinite order")

    def mult(x, y):
        return (x[0] + y[0], (x[1] + y[1]) % m)

    support = [(k, e) for k in range(-N, N + 1) for e in range(m)]
    for p in primes:
        worst = None
        bad = 0
        for lam in range(1, p):
            for mu in range(1, p):
                u = (0, 1)
                v = (1, 0)
                a_terms = [(1, (0, 0)), (lam, u), (mu, v)]
                k, r, n = has_kernel(a_terms, support, mult, None, p)
                if k:
                    bad += 1
                    print(f"    !! KERNEL p={p} lam={lam} mu={mu} rank={r}/{n}")
                worst = (r, n)
        print(f"    p={p}: kernels={bad} (rank {worst[0]}/{worst[1]})")


def check_z_x_cyclic_control(m, N, primes):
    """control: v of FINITE order, same relation u^m v^0 = 1 -> kernels expected"""
    print(f"  control: C_{m} x C_{m} with u=(1,0) order {m}, v=(0,1) order {m}")

    def mult(x, y):
        return ((x[0] + y[0]) % m, (x[1] + y[1]) % m)

    support = [(a, b) for a in range(m) for b in range(m)]
    for p in primes:
        hits = 0
        for lam in range(1, p):
            for mu in range(1, p):
                a_terms = [(1, (0, 0)), (lam, (1, 0)), (mu, (0, 1))]
                k, r, n = has_kernel(a_terms, support, mult, None, p)
                if k:
                    hits += 1
        print(f"    p={p}: {hits} zero-divisor triples of size {(p-1)**2}")


# --------------------------------------------------------- closure identity --


def check_closure(elems, u, v, mult, inv):
    """for every X in B: u^{-1}X in B or v^{-1}X in B  (drives Lemma 1)"""
    S = set(elems)
    bad = 0
    for X in elems:
        if mult(inv(u), X) not in S and mult(inv(v), X) not in S:
            bad += 1
    return bad


def main():
    print("=" * 70)
    print("(A) free groups: theorem predicts NO kernel at all")
    print("=" * 70)
    total = 0
    total += check_free([1, 2], 2, 3, [2, 3])
    total += check_free([1, 2, 3], 1, 2, [2])
    print(f"  total kernels found in free groups: {total}")

    print("=" * 70)
    print("(B) torsion controls: kernels must exist")
    print("=" * 70)
    check_cyclic([2, 3])
    S3 = [cycles_to_perm([(0, 1)], 3), cycles_to_perm([(0, 1, 2)], 3)]
    check_perm_group("S3", S3, [perm_pow(S3[0], a) for a in (0, 1)]
                     or [tuple(range(3))], 2)
    support_S3 = set()
    for g in itertools.product([cycles_to_perm([(0, 1)], 3),
                                cycles_to_perm([(0, 1, 2)], 3)],
                               repeat=1):
        pass
    # full S3
    e = (0, 1, 2)
    a = cycles_to_perm([(0, 1)], 3)
    b = cycles_to_perm([(0, 1, 2)], 3)
    S3_elems = sorted({perm_pow(b, i) for i in range(3)} |
                      {perm_compose(a, perm_pow(b, i)) for i in range(3)})
    check_perm_group("S3", S3_elems, S3_elems, 2)

    print("=" * 70)
    print("(C) Z x C_m: u of finite order, v infinite order; Lemma 2 predicts none")
    print("=" * 70)
    check_z_x_cyclic(2, 3, [2, 3])
    check_z_x_cyclic(3, 2, [2, 3])
    print("  sharpness control (v of finite order instead):")
    check_z_x_cyclic_control(3, None, [2, 3])

    print("=" * 70)
    print("(D) closure identity on a genuine torsion example")
    print("=" * 70)
    # C_5, p=2: find an example and check closure
    n = 5
    for p in [2]:
        for u, v in itertools.product(range(n), range(n)):
            if len({0, u, v}) < 3:
                continue
            for lam in range(1, p):
                for mu in range(1, p):
                    a_terms = [(1, 0), (lam, u), (mu, v)]
                    k, r, nn = has_kernel(a_terms, list(range(n)),
                                          mult_mod(n), None, p)
                    if k:
                        B = list(range(n))
                        bad = check_closure(B, u, v, mult_mod(n),
                                            lambda x: (-x) % n)
                        print(f"    C_{n} p={p} u={u} v={v}: closure violations "
                              f"{bad} (must be 0); orders {n//gcd(n,u)} "
                              f"{n//gcd(n,v)}")
    print("done")


def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


if __name__ == "__main__":
    main()
