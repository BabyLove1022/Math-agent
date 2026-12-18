# Stage report — kaplansky — support-3 branch after Theorem LO

## 0. Status headline

- Kaplansky's zero-divisor conjecture (K) remains **open**. No project-level result.
- `verify_overall(scope="final")` **not** called and **not** warranted.
- New verified item this turn: **Theorem SLE** (skew-Laurent extension criterion),
  passed all three dimensions (assumption 0.90 / computation 0.97 / logic 0.97,
  0 errors, reviewed 2026-12-10T06:37:43Z). Scope = intermediate.
- Quality gate re-run on the amended active target: **passed** (overall 0.68;
  impact 0.72, feasibility 0.55, novelty 0.70, richness 0.78), with five required
  refinements; refinement (2) is discharged by Theorem SLE below.

## 1. Theorem LO (verified 2026-12-10T06:29:22Z, previous turn) — ledger append still pending

Statement: for every field F and every group G admitting a left-invariant total
order `<`, F[G] is a domain.

Proof shape: normalize a_0 = max_< supp(a); define `p ≺ q iff p^{-1} > q^{-1}`,
a total **right**-invariant order; take b_0 = ≺-max supp(b); any (x,y) with
xy = a_0 b_0 and y ≺ b_0 gives, by right-invariance with z = b_0^{-1}a_0^{-1},
that x^{-1} ≺ a_0^{-1}, i.e. x > a_0, contradiction. So (a_0,b_0) is the unique
pair mapping to a_0 b_0 and the coefficient is α_{a_0}β_{b_0} ≠ 0.

Reconciliation (this is the fact the ledger flip-flopped on six times):
the **naive** single-order max-support argument does fail — killing x < a_0 needs
right-invariance on the left factor, killing y < b_0 needs left-invariance on the
right factor, and no one-sided order gives both. What the six retractions
(`rec-bf4e5c994b2ca81e`, `rec-997d1c616136dfa4`, `rec-1ab30cf0fa73c361`, …) got
wrong is the *inference from that failure to the falsity/unavailability of the
theorem*. Using a left-invariant order on one factor and its inversion-derived
right-invariant twin on the other factor closes it. The retraction records must be
**superseded**, not extended: the correct residue is "the naive argument is
invalid", not "the theorem is unavailable".
Status caveat: this is almost certainly a known theorem (it subsumes the
bi-orderable Malcev–Neumann and locally indicable Higman criteria); the project has
no literature index (`references/index.jsonl` empty) and no web access, so it is
recorded as a **verified self-derived proof of a known-theorem-shaped fact**, not
as a novelty claim.

Consequences carried forward: left-orderability passes to subgroups, so every
support whose hull is left-orderable is excluded **at every support size**; hence
the amended residual target's hypothesis "H is not left-orderable" is a genuine
addition.

## 2. Theorem SLE (new, verified this turn)

Statement. Let F be a field, k ≥ 1, F_k the free group of rank k, and E a group with
a surjection χ: E ↠ Z whose kernel K is isomorphic to Z × F_k. Then F[E] is a
domain.

Proof. (i) *Skew Laurent lemma, proved in full:* for a ring S and an automorphism σ,
R = S[t,t^{-1};σ] is a domain iff S is a domain. If S is a domain, take 0 ≠ α, β ∈ R
with exact supports I, J and minima i_0, j_0; the coefficient of t^{i_0+j_0} in αβ
receives only the pair (i_0,j_0) (since i ≥ i_0, j ≥ j_0 and i+j = i_0+j_0 force
equality) and equals α_{i_0}σ^{i_0}(β_{j_0}) ≠ 0, because σ is injective and S is a
domain. Conversely S is the degree-zero subring.
(ii) F[F_k] is a domain — cited classical input (free groups are bi-orderable ⇒
Malcev–Neumann; equivalently locally indicable ⇒ Higman).
(iii) F[Z × F_k] is a domain: apply (i) with S = F[F_k] and σ = id to the split
projection Z × F_k ↠ Z.
(iv) K = ker χ is normal, E = ⊔_{n∈Z} K t^n with χ(t) = 1 (disjointness: k t^n = k' t^m
with n > m forces t^{n−m} ∈ K, contradicting χ(t^{n−m}) = n − m ≠ 0), hence
F[E] = ⊕_n F[K]t^n = F[K][t,t^{-1};σ] with σ = conj by t. By (i) F[E] is a domain iff
F[K] is, and F[K] ≅ F[Z × F_k] is a domain by (iii). ∎

Notes. No torsion-freeness, orderability, 3-manifold input, or characteristic
restriction is used. This is the same device as the project's verified "Theorem D"
(Z-extension equivalence), re-proved inline so the claim is self-contained.

## 3. Ledger repair: the "Δ(2,3,n) is virtually free ⇒ E ≅ Z × F_k" route (rec-b4473381b9104962)

Two defects, one of them substantive:

- **False premise.** Δ(2,3,n) is *not* virtually free for n ≥ 7. χ_orb = 1/2 + 1/3 + 1/n − 1
  = −1/6 + 1/n < 0, so a finite-index torsion-free subgroup Γ is a torsion-free
  cocompact Fuchsian group, i.e. a closed surface group of genus g ≥ 2 (area
  formula 2 − 2g = [Δ:Γ]·χ_orb). Surface groups of genus ≥ 2 are not free
  (H_2(Σ_g;Z) = Z ≠ 0), so Δ(2,3,n) contains no free finite-index subgroup and is not
  virtually free. It *is* virtually a surface group.
- **Repaired domain route.** The correct structure is: E = preimage of Γ in H_{n,m}
  satisfies 1 → Z → E → Γ → 1 (central), and since b₁(Γ) = 2g ≥ 4, Γ ↠ Z with
  finitely generated free kernel, so E ↠ Z with kernel isomorphic to Z × F_m
  (the Z-extension splits because cd(F_m) ≤ 1 and the action is trivial).
  **Theorem SLE then gives F[E] is a domain** — i.e. the ledger's *conclusion*
  survives its broken *argument*.

Conditional corollary (not verified as such; depends on standard 3-manifold input):
if H_{n,m} is torsion-free and possesses such a finite-index subgroup E, then
F[E] is a domain, and the question "is F[H_{n,m}] a domain" reduces to exactly one
named gap:

**GAP-COMM.** For a torsion-free group G with a finite-index subgroup K, does
F[K] a domain imply F[G] a domain?

This is not proved here and is not to be assumed. It is scoped (per quality-gate
refinement 3) to the single commensurator that actually arises: K = E ≤ G = H_{n,m}.
Two independent routes to F[H_{n,m}] a domain remain available and are *not* used:
(a) left-orderability of H_{n,m} (cited Boyer–Rolfsen–Wiest; unverifiable in-project)
plus Theorem LO; (b) GAP-COMM applied to E.

## 4. Failed paths recorded this turn (do not reuse)

1. **"w² = u² ⇒ w = ±u in a torsion-free group"** — FALSE, and with centrality even:
   ⟨a,b | a²b^{−2}⟩ is torsion-free (relator is not a proper power, Magnus), has
   a² = b² central, and a ≠ b. The tempting direct proof that the adjacent
   u²v³ cell forces u,v to commute — hence H abelian — therefore collapses. This
   also explains why the localization R = F[H][Σ^{−1}] analysis (Lemma Z setting)
   cannot be shortcut by "conjugation by v normalizes ⟨u⟩".
2. **"Torsion-free virtually nilpotent + finite abelianization ⇒ trivial"** — FALSE.
   The invalid step was inferring N^ab finite from "the image of N in G^ab is finite";
   [G,G] ∩ N can strictly contain [N,N]. Concrete consistency check: π₁ of a closed
   Seifert manifold over S²(2,3,6) with e ≠ 0 is virtually a lattice in Nil (hence
   virtually nilpotent, elementary amenable — the KLM clearance of n = 6 stands)
   while H^ab ≅ Z/(6+6m) is finite. Do not cite the false implication.

## 5. Correct current state of the residual target

Residual class (after Theorem LO): H finitely generated, torsion-free, H^ab finite,
**not left-orderable**, a quotient of T = ⟨u,v | u²v³⟩, carrying a positive relation
of length ≥ 5, and F[H] admitting 0 ≠ α, β with αβ = 0 and |supp α| = 3.

Load-bearing verified results by branch (refinement 4):
- EXCLUDE branch: Theorem LO (left-orderability), Theorem D (Z-extensions via skew
  Laurent), Theorem SLE (this turn), Theorem H (coset/support-generation), KLM (cited)
  for elementary amenability, Higman/Malcev–Neumann (cited classical).
- CONSTRUCT branch: Theorem R, Lemma C, Lemma N, Theorem PAR, Theorem SUB,
  Theorem CENTRAL, Lemma SEP, the k=5 content-(2,3) relator classification, Lemma Z.
- CLASSIFY branch: localization theorem + Theorem R(3) + Proposition S.
Provisional, non-load-bearing: EXCL, RANK, LEQ, BOTTOM, ABSHADOW, (L4).

Existence gate (refinement 1, still open, now with a stated fallback per refinement 5):
the class is non-empty at group level only if a **non-left-orderable** torsion-free
quotient of T with finite abelianization exists. If it does not, the class is empty
for structural reasons and support size 3 is closed for the whole k=5 content-(2,3)
cell — that is itself a valid resolution (a), so the fallback is a real target, not
a failure mode. Nothing in-project currently decides it.

## 6. Bookkeeping owed (runtime-managed files; cannot be written from the tool layer)

- Append the Theorem LO `verified_conclusion` record; **supersede** the six
  2026-11-19 left-orderability retractions rather than adding a seventh flip.
- Append the Theorem SLE `verified_conclusion` record.
- Record the two §4 failed paths and the Δ(2,3,n) correction in `by_type/`.
- Run `scratch/reconcile_verification.py` and expect a `CONFLICT` line on the
  lo-implies-domain family until the supersession is written.
- Next mathematical step: attack GAP-COMM in the scoped form (E ≤ H_{n,m}), or
  attempt left-orderability of H_{n,m} directly; alternatively settle the existence
  gate by exhibiting a non-left-orderable torsion-free quotient of T with finite
  abelianization (that would immediately create a live witness class for (b)).
