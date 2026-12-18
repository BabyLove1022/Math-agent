# Minimum support of a zero-divisor pair in a torsion-free group algebra

Status: DRAFT (pending verification). Setting throughout: F a field, G a group,
a = sum_{x in A} alpha_x x and b = sum_{y in B} beta_y y in the group algebra
F[G], so A = supp(a), B = supp(b) are finite and every listed coefficient is
nonzero, and ab = 0 with a, b both nonzero.

## Main claim

**Theorem.** Let F be a field and G a torsion-free group. If 0 != a, b in F[G]
and ab = 0, then |supp(a)| >= 4 and |supp(b)| >= 4.

The whole content is the exclusion of |supp(a)| = 3 (Section 3). Support 1 and
2 are elementary (Section 2); the right-hand factor is the mirror (Section 4).

## 1. Notation: the left-translation operators

For x in G and a function c : G -> F let L_x c be the function (L_x c)(z) =
c(x^{-1} z). Then L_x L_y = L_{xy}, because ((L_x L_y) c)(z) = (L_y c)(x^{-1}z)
= c(y^{-1} x^{-1} z) = c((xy)^{-1} z). In particular the operators L_x commute
pairwise (the group multiplication is associative), L_1 = id, and L_x is
bijective with inverse L_{x^{-1}}.

If a = 1 + lambda u + mu v with lambda, mu in F^x, then the coefficient of z in
ab is beta_z + lambda beta_{u^{-1}z} + mu beta_{v^{-1}z}, hence

    (0.1)   (1 + lambda U + mu V) b = 0,   where U := L_u, V := L_v,

as an identity between functions G -> F. (Recall b is the function y |-> beta_y,
extended by 0 off B.)

## 2. Supports 1 and 2

|supp(a)| = 1: a = alpha x with alpha != 0, so a is a unit of F[G] and b =
a^{-1}(ab) = 0, contrary to b != 0.

|supp(a)| = 2: a = alpha_1 x_1 + alpha_2 x_2 with x_1 != x_2, alpha_i != 0.
Replacing a by the unit multiple alpha_1^{-1} x_1^{-1} a preserves ab = 0, so
assume a = 1 + lambda g with g = x_1^{-1} x_2 != 1 and lambda = alpha_1^{-1}
alpha_2 != 0. The coefficient identity (0.1) reads beta_z + lambda
beta_{g^{-1}z} = 0 for all z in G, so for z in B we get g^{-1} z in B. Thus
g^{-1} B is a subset of B of the same cardinality, so g^{-1} B = B; the left
translation by g^{-1} permutes the finite set B, so (g^{-1})^{|B|!} fixes every
element of B, i.e. g^{|B|!} z = z for z in B, and then g^{|B|!} = 1 in G.
Torsion-freeness forces g = 1, contradicting x_1 != x_2.

## 3. Lemma 1: a 3-element support produces a positive relation

**Lemma 1.** Let F be a field, G a group, lambda, mu in F^x, and u, v in G with
1, u, v pairwise distinct. Let 0 != b in F[G] have finite support B and suppose
(1 + lambda u + mu v) b = 0. Then there are integers p, q >= 0, not both zero,
with u^p v^q = 1 in G.

*Proof.* By (0.1), beta_z + lambda beta_{u^{-1}z} + mu beta_{v^{-1}z} = 0 for
every z in G. If z lies in B then beta_z != 0, so lambda beta_{u^{-1}z} + mu
beta_{v^{-1}z} = -beta_z != 0, and therefore at least one of beta_{u^{-1}z},
beta_{v^{-1}z} is nonzero, i.e. u^{-1}z in B or v^{-1}z in B. Define

    sigma(z) = u^{-1} z   if beta_{u^{-1}z} != 0,
    sigma(z) = v^{-1} z   otherwise  (then beta_{v^{-1}z} != 0, so sigma(z) in B).

This is a self-map of the finite set B. Since b != 0, B is nonempty, so sigma
has a cycle: distinct z_1, ..., z_k in B with sigma(z_i) = z_{i+1} for
1 <= i < k and sigma(z_k) = z_1, where k >= 1. For each i let h_i in {u, v} be
such that z_i = h_i z_{i+1} (indices mod k). Then z_1 = h_1 z_2 = h_1 h_2 z_3 =
... = (h_1 h_2 ... h_k) z_1, so w := h_1 ... h_k satisfies w z_1 = z_1, and left
cancellation in G gives w = 1. Collecting the letters (u u = u^2, v v = v^2, so
a word in the two letters u, v collects) gives w = u^p v^q with p = #{i : h_i =
u} and q = k - p; moreover p + q = k >= 1. []

## 4. Lemma 2: a positive relation kills the annihilator

**Lemma 2.** Let F be a field, G a group, lambda, mu in F^x, and u, v in G with
v of infinite order. Suppose u^p v^q = 1 in G for some integers p >= 1 and q >=
0. Then the left annihilator of 1 + lambda u + mu v in F[G] vanishes: for every
b in F[G] of finite support with (1 + lambda u + mu v) b = 0 one has b = 0.

*Proof.* Put U = L_u and V = L_v as in Section 1, so that (0.1) holds, and note
U^p V^q = L_{u^p} L_{v^q} = L_{u^p v^q} = L_1 = id (using L_x L_y = L_{xy}).

Since lambda != 0, (0.1) is equivalent to

    (0.2)   U b = T b,   where T := -lambda^{-1} (id + mu V).

T is an F-linear combination of powers of V, so T commutes with V, and U commutes
with V because U = L_u and V = L_v are left translations. Hence U commutes with
T as well.

Claim: U^m b = T^m b for every m >= 0. For m = 0 this is b = b. Inductively,
U^{m+1} b = U (T^m b) = T^m (U b) (as U is F-linear and commutes with T) =
T^m (T b) = T^{m+1} b, using (0.2).

Applying the claim with m = p and then U^p = V^{-q} (which follows from
U^p V^q = id by multiplying on the right by V^{-q}, an operator that exists and
is bijective) gives

    V^{-q} b = U^p b = T^p b = (-lambda^{-1})^p (id + mu V)^p b.

Applying the bijective operator V^q to both sides,

    b = (-lambda^{-1})^p V^q (id + mu V)^p b,   i.e.   R(V) b = 0,

where R(t) := (-lambda^{-1})^p t^q (1 + mu t)^p - 1 in F[t, t^{-1}]. The Laurent
polynomial R is nonzero: (-lambda^{-1})^p t^q (1 + mu t)^p is nonzero of degree
p + q >= 1, and no Laurent polynomial of positive degree equals the constant 1.

Now decompose b along the right cosets of the infinite cyclic subgroup <v> of G.
Let G = disjoint union over j of <v> z_j be the right-coset decomposition and
b = sum_j b_j the corresponding decomposition of the coefficient function, so
supp(b_j) is a subset of <v> z_j. Left translation by v preserves every right
coset: v^{-1}(v^k z_j) = v^{k-1} z_j, so V, and hence every power of V and every
polynomial in V, preserves each of the summands. Therefore R(V)b = 0 gives, for
each j, R(V) b_j = 0 (the summands are disjointly supported).

Fix j. Since v has infinite order, the map k |-> v^k z_j identifies <v> z_j with
Z, and b_j corresponds to the Laurent polynomial f_j(t) = sum_k beta_{v^k z_j}
t^k with finite support. Under this identification the operator V = L_v sends
v^k z_j |-> its value at v^{-1} v^k z_j = v^{k-1} z_j, i.e. it corresponds to
multiplication by t. Hence R(V) b_j = 0 says R(t) f_j(t) = 0 in the Laurent
polynomial ring F[t, t^{-1}], which is an integral domain. Since R != 0 we get
f_j = 0, so b_j = 0. This holds for every j, so b = 0. []

## 5. The theorem for a 3-element support

**Theorem 3.** Let F be a field and G a torsion-free group. If 0 != a, b in F[G]
and ab = 0, then |supp(a)| != 3.

*Proof.* Suppose A = supp(a) = {x_1, x_2, x_3}. Replacing a by the unit multiple
alpha_1^{-1} x_1^{-1} a does not change the zero-divisor relation ab = 0, so we
may assume

    a = 1 + lambda u + mu v,   u = x_1^{-1} x_2,  v = x_1^{-1} x_3,
    lambda = alpha_1^{-1} alpha_2 != 0,   mu = alpha_1^{-1} alpha_3 != 0,

with 1, u, v pairwise distinct. Then b != 0 has finite support and ab = 0. By
Lemma 1 there are p, q >= 0, not both zero, with u^p v^q = 1.

Torsion-freeness of G and v != 1 give v of infinite order. If p = 0 then v^q = 1
with q >= 1, forcing v = 1, a contradiction; hence p >= 1. Lemma 2 now applies
with these p >= 1 and q >= 0, and yields b = 0, contradicting b != 0. []

Together with Section 2 this gives |supp(a)| >= 4, and the two-sided statement
follows by transporting to the opposite group.

## 6. Mirror to the right-hand factor

Let G^op be the opposite group (same set, x . y = yx). The map psi : F[G] ->
F[G^op], psi(sum alpha_g g) = sum alpha_g g^{-1}, is an additive bijection, and
psi(xy) = (xy)^{-1} = y^{-1} x^{-1} = x^{-1} . y^{-1} = psi(x) . psi(y), so psi
is a ring isomorphism. Hence ab = 0 in F[G] iff psi(a) psi(b) = 0 in F[G^op],
with |supp psi(b)| = |supp(b)|, and G^op is torsion-free whenever G is. Applying
Theorem 3 to the pair (psi(b), psi(a)) in F[G^op] gives |supp(b)| != 3. Combined
with Sections 2 and 5:

    min(|supp(a)|, |supp(b)|) >= 4.

## 7. What this does and does not claim

* It does not prove Kaplansky's zero-divisor conjecture: supports >= 4 remain
  open, and no claim is made about them.
* It uses no orderability, unique-product, local indicability, character or
  height function. The only hypotheses are: F a field (any characteristic), G
  torsion-free, finite supports, ab = 0.
* Sharpness of the hypotheses: with v of finite order the conclusion fails;
  e.g. in G = C_3 with char != 2, a = 1 + g + g^2 (support 3) and b = 1 - g
  satisfy ab = 0, and V = L_v then satisfies t^3 = 1, so the domain step
  F[t, t^{-1}] is replaced by F[t]/(t^3 - 1).
* Lemma 1 alone is the project's already-verified "positive relation lemma"
  (closure B subset of uB union vB implies a nontrivial positive word = 1);
  the new device is Lemma 2, which converts that word into a Laurent polynomial
  identity in a single variable along the cosets of <v>.
