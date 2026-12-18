"""Bounded computational check (DOMAIN: control/flat-class bookkeeping, NOT proof).

Group: H_{n,m} = <u,v | u^2 v^3, (uv)^n u^{2m}>.
Abelianization: Z^2 / im(M), M = [[2,3],[n+2m, n]] (rows = exponent vectors of relators).
det(M) = -(n+6m).

Checks:
  (1) SNF([[2,3],[n+2m,n]]) == diag(1, n+6m)  => H^ab is cyclic of order n+6m.
  (2) order of the class of t = uv in H^ab, computed as
          index(<rows>) / index(<rows, (1,1)>)
      equals n+6m  <=>  [uv] generates H^ab.

Illustration only: a sequence of examples, not a theorem.
"""
from math import gcd

from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form


def snf_diag(rows):
    """Diagonal entries (absolute values) of the Smith normal form of an integer matrix."""
    M = Matrix(rows)
    S = smith_normal_form(M, domain=ZZ)
    d = []
    for i in range(min(S.rows, S.cols)):
        d.append(abs(int(S[i, i])))
    return d


def lattice_index(rows):
    """Index in Z^(#cols) of the lattice spanned by the given rows (0 if dependent/rank-deficient)."""
    idx = 1
    for x in snf_diag(rows):
        if x == 0:
            return 0
        idx *= x
    return idx


def analyse(n, m):
    rows = [[2, 3], [n + 2 * m, n]]
    det = 2 * n - 3 * (n + 2 * m)
    idx = lattice_index(rows)                 # = |Z^2 / im M| = |H^ab|
    idx_t = lattice_index(rows + [[1, 1]])    # index of <rows, (1,1)>
    ord_t = idx // idx_t if idx_t else 0      # order of [uv] in H^ab
    return {
        "n": n, "m": m, "gcd": gcd(n, m),
        "det": det, "snf": snf_diag(rows),
        "h_ab_order": idx, "n+6m": n + 6 * m,
        "ord_uv": ord_t,
        "ab_cyclic_ok": snf_diag(rows) == [1, n + 6 * m],
        "uv_generates": idx_t != 0 and ord_t == idx,
    }


def main():
    rows = []
    for n in range(7, 41):
        for m in range(1, n):
            if gcd(n, m) != 1:
                continue
            rows.append(analyse(n, m))

    print("tested coprime pairs (7 <= n <= 40, 1 <= m < n):", len(rows))
    bad_snf = [r for r in rows if not r["ab_cyclic_ok"]]
    bad_ord = [r for r in rows if not r["uv_generates"]]
    bad_det = [r for r in rows if abs(r["det"]) != r["n+6m"]]

    print("failures of SNF == diag(1, n+6m):", len(bad_snf))
    print("failures of |det| == n+6m      :", len(bad_det))
    print("pairs where [uv] does NOT generate H^ab:", len(bad_ord))
    for r in bad_ord[:10]:
        print("   counterexample:", r)

    for r in rows[:8]:
        print(r)


if __name__ == "__main__":
    main()
