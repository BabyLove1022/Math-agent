"""
Exact verification of the torsion in the family H_{n,m} = <u,v | u^2 v^3, (uv)^n u^{2m}>.

DOMAIN OF VALIDITY: purely group-theoretic / arithmetic. No 3-manifold topology,
no field, no characteristic, no orderability input. Everything below is exact
integer arithmetic (lattice membership over Z) plus the group-theoretic identities

    z := u^2 = v^{-3} is central in H_{n,m},      (uv)^n = z^{-m}   (from the relator),

so that for d = gcd(n,m) the element

    g := (uv)^{n/d} z^{m/d} = (uv)^{n/d} u^{2m/d}

satisfies   g^d = (uv)^n z^m = z^{-m} z^m = 1.

Claim checked here (the arithmetic half of Theorem TORS): the image of g in
H^ab = Z^2 / L,  L = span{(2,3), (n+2m, n)},  is nonzero whenever d > 1;
hence g has order exactly d in H_{n,m}.

CAUTION (enumeration hygiene): the printed counts are an illustration on a finite
range, not a census theorem. The proof is the general argument, not the table.
"""

from math import gcd


def abelian_data(n, m):
    """Return (ab_order, det, in_L) for H_{n,m}^ab = Z^2 / L."""
    e1 = (2, 3)
    e2 = (n + 2 * m, n)
    det = abs(e1[0] * e2[1] - e1[1] * e2[0])      # = n + 6m

    def in_L(v):
        x, y = v
        # v in L  <=>  det(v,e2) and det(e1,v) are both divisible by det(e1,e2)
        c1 = x * e2[1] - y * e2[0]
        c2 = e1[0] * y - e1[1] * x
        return c1 % det == 0 and c2 % det == 0

    return det, in_L


def order_in_quotient(v, ab_order, in_L):
    """Order of the class of v in Z^2/L (exact, by search over the finite group)."""
    for k in range(1, ab_order + 1):
        if in_L((k * v[0], k * v[1])):
            return k
    raise RuntimeError("element of infinite order in a finite group: bug")


def main():
    hdr = f"{'(n,m)':>9} {'d':>3} {'|H^ab|':>7} {'ord(g)':>7} {'g != 1?':>8} torsion?"
    print(hdr)
    print("-" * len(hdr))
    n_pairs = n_coprime = n_non_cop = n_d3 = 0
    d3_examples = []
    for n in range(6, 41):
        for m in range(1, n):
            d = gcd(n, m)
            ab_order, in_L = abelian_data(n, m)
            assert ab_order == n + 6 * m, (n, m)
            # image of u = (1,0), of v = (0,1); hence uv = (1,1) and z = u^2 = (2,0)
            gimg = (n // d + 2 * (m // d), n // d)
            ord_g = order_in_quotient(gimg, ab_order, in_L)
            assert ord_g == d, (n, m, ord_g, d)
            n_pairs += 1
            if d == 1:
                n_coprime += 1
            else:
                n_non_cop += 1
                if d == 3:
                    n_d3 += 1
                    d3_examples.append((n, m))
            if n <= 10:
                print(f"({n:2d},{m:2d}) {d:3d} {ab_order:7d} {ord_g:7d}"
                      f" {('yes' if ord_g > 1 else 'no'):>8} {'TORSION' if d > 1 else '-'}")
    print()
    print(f"pairs with 6 <= n <= 40, 1 <= m <= n-1 : {n_pairs}")
    print(f"  gcd(n,m) = 1  (no torsion of this form): {n_coprime}")
    print(f"  gcd(n,m) > 1  (element of order gcd(n,m)): {n_non_cop}")
    print(f"  of those, gcd(n,m) = 3 -> 3-element-support pair: {n_d3}")
    print(f"  examples with d = 3: {d3_examples[:12]}")
    print()
    print("The 3-support trap: for d = 3 the elements g and 1+g+g^2 in F[H_{n,m}] satisfy")
    print("   (g-1)(1+g+g^2) = g^3 - 1 = 0,  |supp(1+g+g^2)| = 3,  |supp(g-1)| = 2,")
    print("over ANY field and any characteristic (in char 3, 1+g+g^2 = (g-1)^2 still has support 3).")
    print("But H_{n,m} is then NOT torsion-free, so these are not target witnesses.")


if __name__ == "__main__":
    main()
