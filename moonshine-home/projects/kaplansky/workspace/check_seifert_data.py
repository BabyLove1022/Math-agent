"""Cross-check Seifert data against the VERIFIED abelianization of H_{n,m}.

Verified ledger fact (ABEL, rec-ec9b51aba0826a5e / rec-df5f21cb2b7591ff):
    H_{n,m} = <u,v | u^2v^3, (uv)^n u^{2m}>  has  H^ab = Z/(n+6m).

Standard Seifert presentation for a closed orientable Seifert fibered space over
S^2 with exceptional fibers (alpha_i,beta_i), i=1..3, and section obstruction b0:
    S = < a1,a2,a3,h | h central, a_i^{alpha_i} h^{beta_i} = 1 (i=1,2,3),
                         a1 a2 a3 h^{b0} = 1 >.
Abelianizing (columns a1,a2,a3,h) gives the 4x4 relation matrix
    [[alpha1,0,0,beta1],[0,alpha2,0,beta2],[0,0,alpha3,beta3],[1,1,1,b0]]
and |S^ab| = |det| = |alpha1 alpha2 alpha3 b0 - sum_i beta_i * prod_{j!=i} alpha_j|,
so the Euler number is e = -b0 + sum_i beta_i/alpha_i and |S^ab| = |e| * alpha1 alpha2 alpha3.

DOMAIN OF THIS CHECK: illustration / consistency only. It shows which Seifert data is
compatible with the verified value n+6m; it does NOT prove an isomorphism.
"""

from math import gcd


def snf2x2_count(rows):
    """Return the product of invariant factors of the integer matrix (4x4 -> use minors)."""
    # full Smith normal form via repeated gcd elimination on a small integer matrix
    m = [row[:] for row in rows]
    r, c = len(m), len(m[0])
    t = 0
    while t < min(r, c):
        piv = None
        for i in range(t, r):
            for j in range(t, c):
                if m[i][j] != 0 and (piv is None or abs(m[i][j]) < abs(m[piv[0]][piv[1]])):
                    piv = (i, j)
        if piv is None:
            break
        i0, j0 = piv
        m[t], m[i0] = m[i0], m[t]
        for row in m:
            row[t], row[j0] = row[j0], row[t]
        done = False
        while not done:
            done = True
            for i in range(t + 1, r):
                if m[i][t] != 0:
                    q = m[i][t] // m[t][t]
                    for j in range(t, c):
                        m[i][j] -= q * m[t][j]
                    if m[i][t] != 0:
                        m[t], m[i] = m[i], m[t]
                        done = False
            for j in range(t + 1, c):
                if m[t][j] != 0:
                    q = m[t][j] // m[t][t]
                    for i in range(t, r):
                        m[i][j] -= q * m[i][t]
                    if m[t][j] != 0:
                        for row in m:
                            row[t], row[j] = row[j], row[t]
                        done = False
        if m[t][t] < 0:
            m[t][t] = -m[t][t]
        t += 1
    diag = [abs(m[i][i]) for i in range(min(r, c)) if m[i][i] != 0]
    prod = 1
    for d in diag:
        prod *= d
    return diag, prod


def seifert_matrix(a, b, b0):
    (a1, a2, a3), (b1, b2, b3) = a, b
    return [[a1, 0, 0, b1], [0, a2, 0, b2], [0, 0, a3, b3], [1, 1, 1, b0]]


def order_of_coker(a, b, b0):
    diag, prod = snf2x2_count(seifert_matrix(a, b, b0))
    return diag, prod


print("H_{n,m} verified: |H^ab| = n + 6m   (gcd(n,m)=1 slice, n>=6)")
print()
cands = {
    "ledger data  ((2,1),(3,1),(n,m), b0=0)": ((2, 3, None), (1, 1, None), 0),
    "proposed     ((2,1),(3,2),(n,m), b0=1)": ((2, 3, None), (1, 2, None), 1),
}

for label, (a, b, b0) in cands.items():
    print("=" * 74)
    print(label)
    bad = 0
    checked = 0
    for n in range(6, 41):
        for m in range(1, n):
            if gcd(n, m) != 1:
                continue
            checked += 1
            aa = (a[0], a[1], n)
            bb = (b[0], b[1], m)
            diag, prod = order_of_coker(aa, bb, b0)
            target = n + 6 * m
            if prod != target:
                bad += 1
                if bad <= 3:
                    print(f"  MISMATCH n={n} m={m}: |S^ab|={prod} (SNF {diag}) vs n+6m={target}")
    print(f"  coprime pairs checked: {checked}, mismatches: {bad}")
