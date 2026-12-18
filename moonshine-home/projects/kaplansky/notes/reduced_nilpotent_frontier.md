# Reducedness / nilpotent frontier note

> Status header. Kaplansky's zero-divisor conjecture (K) remains **open**; no
> project-level result. `verify_overall(scope="final")` not called and not warranted.
> Two new **verified intermediate** results this turn (both standalone, no bundling):
> **Lemma RED** (prime + reduced <=> domain) and **Theorem TORS-GCD** (torsion in
> H_{n,m} whenever gcd(n,m) >= 2). Everything else below is a *derived* statement
> and is labelled: `[derived]` = follows from verified Lemma RED/Lemma Z plus a
> *cited classical* input; `[open]` = not established.

## 1. Lemma RED (verified 2026-12-10T08:30:08Z)

**Statement.** Let A be a nonzero associative ring with 1 that is prime
(aAb = 0 => a = 0 or b = 0). Then

  (i) A is a domain (ab = 0 => a = 0 or b = 0)   <=>   (ii) A is reduced (x^k = 0 => x = 0).

**Proof.** (i)=>(ii): if 0 != x and m >= 2 minimal with x^m = 0, then x and
x^{m-1} are both nonzero and multiply to 0. (ii)=>(i): from ab = 0 get
(ba)^2 = b(ab)a = 0, so ba = 0; then for every r, (arb)^2 = a r (ba) r b = 0, so
arb = 0; hence aAb = 0 and primeness gives a = 0 or b = 0. QED

No commutativity, no finiteness, no group ring needed. VERIFIED: assumption /
computation / logic all passed, 0 errors, confidences 0.98 / 0.99 / 0.99.

**Consequence RED-G (derived; uses the cited classical input).** If G is torsion-free
then G has no nontrivial finite normal subgroup, so F[G] is prime — this is the
classical Connell theorem, CITED, not verified in-project. Hence for every field F
and torsion-free G:

  F[G] is a domain  <=>  F[G] is reduced  <=>  F[G] has no nonzero nilpotent element.

So (K) is *equivalent* to the nilpotent-freeness statement "for every field F and
torsion-free G, F[G] has no nonzero nilpotent". Equivalently: a nonzero nilpotent
in some F[G], G torsion-free, is the same obstruction as a zero-divisor pair. Note
the equivalence is exact — a nilpotent x != 0 with x^2 = 0 is itself a zero-divisor
pair (x,x), and the substance of the reformulation is the converse direction coming
from primeness.

## 2. What this settles about the recorded failed path (rec-06535b5c07f5edce)

That failed path recorded: "Kharchenko's outer-action theorem cannot supply
domain-ness for K_t[Delta]: outer action gives primeness, not a domain".

RED-G upgrades the lesson from an observation to a **theorem-level statement**:
by Lemma RED, a primeness theorem can never by itself produce domain-ness; the
*exactly missing* input is nilpotent-freeness. Concretely, the finite-index step

  **GAP-COMM-norm**: K normal finite index in a torsion-free G, F[K] a domain =>
  F[G] a domain

is, by RED-G applied on both sides, *logically equivalent* to its nilpotent-transfer
form: F[K] reduced => F[G] reduced. Any proof of GAP-COMM-norm must therefore at some
point control nilpotent elements (an equational condition), and no crossed-product /
outer-action / primeness device can replace that step. This is a permanent constraint
on the branch, not a heuristic.

## 3. Consequence: the residual class does not need GAP-COMM at all (derived)

Verified project input used: **Lemma Z** (2026-11-19T05:44:10Z) — for z in Z(G) of
infinite order, A = F[z,z^{-1}], Sigma = A \ {0}, R = F[G][Sigma^{-1}]: Sigma is a
central Ore set and F[G] -> R is **injective**.

**Criterion RED-LOC.** Let F be a field, G a group, z in Z(G) of infinite order, and
R = F[G][Sigma^{-1}] as above. If R is reduced, then F[G] is reduced; and if moreover
G is torsion-free, then F[G] is a domain.

Proof: F[G] -> R is injective (Lemma Z(c)), so a nilpotent of F[G] maps to a nonzero
nilpotent of R; if R is reduced then no nonzero nilpotent exists in F[G] either. Then
RED-G gives a domain. QED

**Why this matters for the residual class.** Applied to the SL2~ family H_{n,m}
(n >= 7, gcd(n,m) = 1), whose central element z = u^2 = v^{-3} has infinite order
(verified Lemma ZC), the criterion replaces the whole commensurability route:

  F[H_{n,m}] is a domain  <==  R_{n,m} := K_t[Delta(2,3,n)] is reduced, K = F(z),

where R_{n,m} = F[H_{n,m}] tensored over F[z] with F(z) is the **twisted group
algebra** of Delta(2,3,n) = <a,b | a^2, b^3, (ab)^n> over the field K with
multiplication e_x e_y = z^{c(x,y)} e_{xy} for the integer 2-cocycle c of the central
extension. No finite-index subgroup, no commensurability, and no transfer across a
finite quotient is involved. The earlier verified Theorem SLE / F[E] a domain and
GAP-COMM can both be set aside for this branch.

**One-way warning (record before use).** The implication is one-way and must stay so:
(a) a nilpotent *in R* does not descend to F[H_{n,m}] — R is a localization, so
F[H] -> R injective but not surjective, and nilpotents can be created by inverting
(standard: F[x,y]/(xy) is not a domain, and its localization at x is F[x,x^{-1}]).
(b) reducedness does not pass to quotients (Z is reduced, Z/4 is not), so a
non-reduced finite quotient of R is no obstruction to R being reduced. Both
directions are exactly the traps the project has already recorded in other forms.

## 4. Structural facts about R_{n,m} (derived, elementary; useful for the attack)

(a) **Torsion-unfolding.** In R = R_{n,m} the lifts u, v are units with
u^2 = z, v^3 = z^{-1}, (uv)^n = z^{-m} — as *elements of the field K*, z is a
transcendental, so the usual torsion mechanism is switched off: the subalgebra K[u]
is K[t]/(t^2 - z), which is a **field**, because t^2 - z is irreducible over
K = F(z) (the z-adic valuation of z is 1, odd, and a square would need even
valuation; this argument is insensitive to whether F contains -1 or roots of unity).
Likewise K[v] = K[t]/(t^3 - z^{-1}) is a **field**: v_z(z^{-1}) = -1 is not divisible
by 3, so no cube root of z^{-1} lies in F(z). Hence torsion in Delta does not
manufacture zero divisors, let alone nilpotents, in these subalgebras — consistent
with the verified support- >= 3 bound for zero-divisor factors.

(b) **The naive valuation/order device fails.** The natural attempt to prove
reducedness of R by a max-support or Gauss-valuation argument (order the support with
respect to v_z, take the leading term) does not go through: elements of R have
*infinite* support in Delta, so the infimum of v_z over the support need not be
attained, and the cocycle shift z^{c(x,y)} moves valuations by an unbounded amount.
Any successful device must use the group structure of Delta itself, not a
support-lexicographic order.

(c) **Scalar extension is not a shortcut.** Extending K to a field containing
z^{1/2} and z^{1/3} turns the lifts into elements with u^2 = 1, v^3 = 1, i.e. it
reintroduces the torsion of Delta; and R has finite quotients isomorphic to twisted
group algebras K_t[Q] for finite Q (e.g. Q = PSL(2,7) for n = 7), which for K
algebraically closed split as products of matrix algebras and are therefore not
reduced once Q is nonabelian. By the quotient trap (3b) this is not an obstruction,
but it does mean no argument that first extends scalars and then reads off a
semisimple structure can establish reducedness of R.

## 5. Theorem TORS-GCD (verified 2026-12-10T08:32:31Z)

**Statement.** Let n >= 2, m >= 1, d = gcd(n,m) >= 2, and
H = <u,v | u^2 v^3 = 1, (uv)^n u^{2m} = 1>. Then H has an element of order exactly d;
in particular H is not torsion-free.

**Proof.** z := u^2 = v^{-3} is central (v u^2 = v^{-2} = u^2 v). So the second
relation reads (uv)^n = z^{-m}. With n = dn', m = dm' set g = (uv)^{n'} z^{m'}; then
g^d = (uv)^n z^m = 1. Put N = n + 6m and psi: H -> Z/N by psi(u) = 3, psi(v) = -2;
both relators map to 0 mod N (6 - 6 = 0 and n + 6m = N), so psi is a well-defined
homomorphism. Then psi(uv) = 1, psi(z) = 6, so psi(g) = n' + 6m' = N/d, which is a
nonzero residue mod N because d >= 2; and j*N/d = 0 mod N iff d | j, so ord(g) = d.
QED (assumption 0.94 / computation 0.99 / logic 0.99, 0 errors.)

**Ledger correction.** The earlier statement that H_{n,m} is torsion-free for all
1 <= m <= n-1 is **FALSE**; the torsion-free slice is contained in gcd(n,m) = 1. The
converse (gcd(n,m) = 1 => torsion-free) is NOT proved here and remains a cited
Seifert-geometry input; it must carry that citation. Numerically |H_{n,m}^ab| = n+6m
is unaffected, and H^ab is still cyclic of that order.

**Effect on the target.** For d >= 2 the group has genuine torsion, so F[H_{n,m}] has
zero divisors for trivial reasons and such members can never produce a 3-element
support witness in a torsion-free group; they are irrelevant to the residual
exclusion and must be excluded from any support census (this is exactly the
false-positive mechanism the earlier notes warned about).

## 6. Open targets, in order of expected value

1. **[open] Reducedness of R_{n,m} = K_t[Delta(2,3,n)]**, K = F(z), for n >= 7,
   gcd(n,m) = 1. By RED-LOC this closes the whole SL2~ slice. Attack surfaces:
   (i) the *surface-subgroup* structure (K_t[Gamma] is a domain for a torsion-free
   surface subgroup Gamma by the skew-Laurent/HNN route — currently a *derivation*
   in the log, not verified — but R is not finite over it); (ii) generic crossed
   product theory (Amitsur-type): the cocycle entries are distinct monomials in the
   transcendental z, so R is a *generic* twisted group algebra, and reducedness is a
   statement about the vanishing of finitely many polynomial identities in those
   parameters; (iii) an explicit normal form for K_t[Delta] using the (2,3,n)
   triangle presentation.
2. **[open] The converse torsion direction** gcd(n,m) = 1 => H_{n,m} torsion-free,
   currently a cited geometric input. A purely group-theoretic proof would let the
   whole family be handled without 3-manifold theory.
3. **[open] Existence gate, unchanged:** a non-left-orderable torsion-free quotient of
   T = <u,v | u^2 v^3> with finite abelianization. Note H_{n,m} with d >= 2 is *not*
   a member (TORS-GCD), so the existence question is about the coprime slice and about
   quotient hulls that are not Seifert at all.
4. **[owed, bookkeeping]** Append to `memory/by_type/verified_conclusion.md`:
   Lemma RED, TORS-GCD, and (still outstanding from the previous turn) Theorem LO and
   Theorem SLE. Reconcile as usual with `scratch/reconcile_verification.py`.
