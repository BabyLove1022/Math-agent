"""
Prime-3 cell, NON-commutative branch: symbolic expansion of the elimination
expressions when p = l1*h and q = l2*g do NOT commute.

We work in a tiny noncommutative polynomial ring: elements are Q-linear
combinations of words over the alphabet {p, q}, with coefficients that are
polynomials in a CENTRAL symbol c (and a formal symbol 'z' used only to
express the commutator [p,q] = pq - qp).

Words are tuples of characters ('p','q').
"""
from collections import defaultdict
import sympy as sp

c, lam, mu = sp.symbols('c lam mu')

def W(s):
    return tuple(s)

def add(a, b, sign=1):
    r = defaultdict(lambda: sp.Integer(0), a)
    for w, v in b.items():
        r[w] = sp.expand(r[w] + sign * v)
        if r[w] == 0:
            del r[w]
    return dict(r)

def mul(a, b):
    r = defaultdict(lambda: sp.Integer(0))
    for wa, va in a.items():
        for wb, vb in b.items():
            r[wa + wb] += sp.expand(va * vb)
    return {w: sp.expand(v) for w, v in r.items() if sp.expand(v) != 0}

def scal(k, a):
    return {w: sp.expand(k * v) for w, v in a.items() if sp.expand(k * v) != 0}

one = {(): sp.Integer(1)}
P = {W('p'): sp.Integer(1)}
Q = {W('q'): sp.Integer(1)}
# central c times word:
def C(a):
    return {w: sp.expand(c * v) for w, v in a.items()}

cP = C(P)
cQ = C(Q)
c1 = C(one)

def show(name, a):
    terms = []
    for w in sorted(a.keys(), key=lambda t: (len(t), t)):
        coeff = sp.factor(a[w])
        word = ''.join(w) if w else '1'
        terms.append(f"({coeff})*{word}")
    print(f"{name} = " + " + ".join(terms) if terms else f"{name} = 0")

# ---------------------------------------------------------------------
# The 3x3 system after eliminating r0 (unit pivot from eq (2)):
#   (I)  A r1 + B r2 = 0,  A = qc - p^2,  B = c(1 - pq)
#   (II) C r1 + D r2 = 0,  C = 1 - qp,    D = p - q^2 c
# ---------------------------------------------------------------------
A_ = add(cQ, mul(P, P), sign=-1)          # qc - p^2
B_ = C(add(one, mul(P, Q), sign=-1))      # c(1 - pq)
C_ = add(one, mul(Q, P), sign=-1)         # 1 - qp
D_ = add(P, mul(mul(Q, Q), c1), sign=-1)  # p - q^2 c

show("A = qc - p^2", A_)
show("B = c(1-pq)", B_)
show("C = 1-qp", C_)
show("D = p-q^2c", D_)

CB = mul(C_, B_)
AD = mul(A_, D_)
det  = add(CB, AD, sign=-1)   # CB - AD
comm = add(mul(A_, C_), mul(C_, A_), sign=-1)  # AC - CA  (note order)

print()
show("CB - AD", det)
show("AC - CA", comm)

# Compare with the commutative value f = p^3 + q^3 c^2 + c - 3 p q c
p3 = mul(P, mul(P, P))
q3c2 = mul(mul(Q, mul(Q, Q)), {(): sp.expand(c**2)})
pqc = mul(mul(P, Q), c1)
f_comm = add(add(p3, q3c2), add(c1, scal(-3, pqc), sign=-1))

print()
show("f (commutative value)", f_comm)

# CB - AD = f + (correction); compute the correction
corr = add(det, f_comm, sign=-1)
show("(CB - AD) - f", corr)

# Express correction in terms of commutator k := pq - qp
K_ = add(mul(P, Q), mul(Q, P), sign=-1)   # [p,q]
# candidate: c*(2*[p,q] - p*[p,q]*q)
cand = C(add(scal(2, K_), mul(mul(P, K_), Q), sign=-1))
show("c*(2[p,q] - p[p,q]q)", cand)
print("correction equals c*(2[p,q] - p[p,q]q):",
      add(corr, cand, sign=-1) == {})

# ---------------------------------------------------------------------
# Alternative elimination (unit pivot r1 from eq (3))?
#   eliminating r1 between (1)[coeff qc] and (3)[coeff 1]:
#   (1) - qc*(3)  ->  (p - qcq) r0 + c(1 - qp) r2 = 0
#   (2) - p*(3)   ->  (1 - pq) r0 + (qc - p^2) r2 = 0
# ---------------------------------------------------------------------
print()
print("Alternative 2x2 system (eliminating r1 by the unit coefficient in eq (3)):")
A2 = add(P, mul(mul(Q, c1), Q), sign=-1)     # p - q c q
B2 = C(add(one, mul(Q, P), sign=-1))         # c(1 - qp)
C2 = add(one, mul(P, Q), sign=-1)            # 1 - pq
D2 = add(cQ, mul(P, P), sign=-1)             # qc - p^2
show("A2 = p - qcq", A2)
show("B2 = c(1-qp)", B2)
show("C2 = 1-pq", C2)
show("D2 = qc-p^2", D2)
det2 = add(mul(C2, B2), mul(A2, D2), sign=-1)   # C2 B2 - A2 D2
comm2 = add(mul(A2, C2), mul(C2, A2), sign=-1)
show("C2 B2 - A2 D2", det2)
show("A2 C2 - C2 A2", comm2)
show("(C2 B2 - A2 D2) - f", add(det2, f_comm, sign=-1))

# ---------------------------------------------------------------------
# Third elimination (unit pivot r2 from eq (1), coefficient c is a unit):
#   (1) => r2 = -c^{-1}(p r0 + qc r1)
#   (2) -> (1 - qp) r0 + (p - q c q) r1 = 0
#   (3) -> (q - p c^{-1} p) r0 + (1 - pq) r1 = 0
# ---------------------------------------------------------------------
print()
print("Third 2x2 system (solving eq (1) for r2, using that c is a unit):")
A3 = add(one, mul(Q, P), sign=-1)                    # 1 - qp
B3 = add(P, mul(mul(Q, c1), Q), sign=-1)             # p - q c q
c_inv = {(): sp.expand(1 / c)}
C3 = add(Q, mul(mul(P, c_inv), P), sign=-1)          # q - p c^{-1} p
D3 = add(one, mul(P, Q), sign=-1)                    # 1 - pq
show("A3 = 1-qp", A3)
show("B3 = p-qcq", B3)
show("C3 = q - p c^{-1} p", C3)
show("D3 = 1-pq", D3)
det3 = add(mul(C3, B3), mul(A3, D3), sign=-1)        # C3 B3 - A3 D3
show("C3 B3 - A3 D3", det3)
print("det3 * (-c) == f ?", add(scal(-c, det3), f_comm, sign=-1) == {})
