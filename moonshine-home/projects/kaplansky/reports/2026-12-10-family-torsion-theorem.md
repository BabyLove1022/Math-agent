# Stage report — kaplansky — 2026-12-10 (session turn: family torsion theorem)

## Status at close
Kaplansky's zero-divisor conjecture (K) remains open. The project-level residual target
(3-element-support zero divisor in a finitely generated torsion-free H with Hom(H,Z)=0)
is unresolved. `verify_overall(scope="final")` was **not** called and is **not** warranted:
there is no project-level theorem to submit. One new intermediate theorem was verified this
turn, and it forces a correction to the project's working family.

## Verified this turn — Theorem TORS
Let n ≥ 2, m ≥ 1, d := gcd(n,m), H = ⟨u,v | u²v³ = 1, (uv)ⁿu^{2m} = 1⟩.
If d > 1 then H contains an element of order exactly d; hence H is not torsion-free and for
every field F, F[H] is not a domain, with explicit pair (g−1)(1+g+⋯+g^{d−1}) = 0.

Proof chain (all steps verified, verify_overall intermediate, 2026-12-10T06:52:11Z,
overall_verdict=correct, assumption 0.93 / computation 0.97 / logic 0.97, 0 errors):
1. z := u² = v^{-3} is central [CENTRAL]; from the second relator, (uv)ⁿ = z^{-m}.
2. g := (uv)^{n/d} z^{m/d} ⇒ g^d = (uv)ⁿ z^m = z^{-m} z^m = 1, so ord(g) | d.
3. H^ab ≅ ℤ/(n+6m) [ABEL, verified].
4. Image of g in H^ab is w = ((n+2m)/d, n/d); d·w ∈ L so ord | d; and if k·w ∈ L with
   1 ≤ k ≤ d then 3·(first coordinate equation) − 2·(second) gives
   (n+6m)β = k(n+6m)/d, so dβ = k, so d | k, so k = d. Hence ord(w) = d exactly.
5. ord(w) = d ⇒ g ≠ 1 ⇒ ord(g) = d exactly.
6. g⁰,…,g^{d−1} are distinct F-basis elements ⇒ both factors nonzero; telescoping gives 0.
   Supports: 2 and d; for d = 3 the second factor has support exactly 3.

Independent exact corroboration: `workspace/verify_family_torsion.py` (exit 0) checks
ord(image of g) = gcd(n,m) for all 770 pairs with 6 ≤ n ≤ 40, 1 ≤ m ≤ n−1, by exact lattice
arithmetic in ℤ²/L (no floating point, no linear algebra over ℚ). Census (illustration, not
proof): 480 coprime pairs, 290 non-coprime, of which 57 have d = 3.

## Correction to the ledger (this is the substantive repair)
The ledger asserts repeatedly that H_{n,m} is torsion-free **for all** n ≥ 6 and
1 ≤ m ≤ n−1, via the identification with a closed aspherical Seifert fibered 3-manifold over
S²(2,3,n) with Euler number e = 1/6 + m/n ≠ 0. That identification is invalid when
gcd(n,m) > 1, because Seifert invariants require normalization gcd(α_i,β_i) = 1 and the
family's third pair is (α₃,β₃) = (n,m). Theorem TORS shows the failure is not merely
formal: those groups genuinely have torsion, and their group algebras genuinely have
zero divisors. Note the ledger already contained the contradicting datum
`rec-5499f0bb268dabc5` (A := ⟨uv,z⟩ ≅ ℤ ⊕ ℤ/gcd(n,m)), which was never converted into the
torsion statement.

Corrected family statement:
- gcd(n,m) > 1  ⇒ torsion of order gcd(n,m); F[H] is not a domain for any field.
- gcd(n,m) = 1  ⇒ the Seifert data is normalized; for n ≥ 7 (χ_orb < 0) and n = 6 (Nil)
  torsion-freeness follows from closed asphericity [cited literature input, not re-proved;
  the purely algebraic route is circular per failed_path rec-40a3bcecb0fa788].
  **Torsion-freeness for gcd(n,m) = 1 is NOT verified this turn.**

Records superseded / to be amended: rec-5d1fe234ff627535, rec-7c879b489d392002,
rec-b28c4ec124cbdf1d, rec-4f0b374a1fba399f, rec-07a3abd5a1c3fbd6, rec-f09da0a58a50dc01,
rec-7676a1d9bc40784b, rec-c9fcddd9c29d7a6f, rec-7cde55598ca548c6 (family definition),
and the workspace/problem.md paragraphs that state "n ≥ 6, 1 ≤ m ≤ n−1" without coprimality.

## Consequences for the target
1. **Residual family restricted:** admissible witnesses require gcd(n,m) = 1. The n = 7 row
   is entirely coprime (7 prime), so the canonical probe H_{7,1} (H^ab ≅ ℤ/13) survives
   untouched. At n = 6 only m ∈ {1,5} survive.
2. **n = 6 "unconditional KLM clearance" is misstated.** For m ∈ {2,3,4} the groups have
   torsion (orders 2, 3, 2 respectively), so F[H_{6,m}] is *not* a domain — the clearance is
   correct only for m ∈ {1,5}, and for the others the correct conclusion is the opposite
   one (explicit zero divisors), obtained with no geometry at all.
3. **gcd(n,m) > 1 members are excluded unconditionally, with no BRW input.** Previously the
   exclusion of the whole n ≥ 7 family was to be had from Boyer–Rolfsen–Wiest left-orderability
   (unverifiable in-project). Now the non-coprime part is excluded by proof, and BRW is needed
   only for the coprime part.
4. **3-element-support trap.** For d = 3 (e.g. (n,m) = (6,3), (9,3), (12,3), (15,3), …) the
   pair (g−1, 1+g+g²) is a zero-divisor pair with |supp| = 2 and **3**, over any field and any
   characteristic. These are *not* target witnesses (those H are not torsion-free), but any
   computational search for 3-element supports over the *unrestricted* family will find them
   and report false positives. All future censuses must filter gcd(n,m) = 1.
5. **Conceptual remark.** The canonical mechanism producing a 3-element support is an element
   of order 3: (g−1)(1+g+g²) = g³−1 = 0. So the target question is exactly: can a torsion-free
   group algebraically simulate a cube root of unity with a 3-element support? This explains
   why removing group torsion does not remove the phenomenon.

## Open problems (unchanged by this turn)
- Domain-ness of F[H_{n,m}] for gcd(n,m) = 1, n ≥ 7 (SL₂~ slice). Two live routes:
  (a) BRW left-orderability + Theorem LO (literature-dependent);
  (b) localization at z: F[H] zero divisors ⟺ R = F[H][Σ^{-1}] zero divisors [Lemma Z], and
      R = K_t[Δ(2,3,n)] is a twisted group algebra over the field K = F(z) — the sharpest
      self-contained target, with the n = 6 case reducing to a quantum torus with
      transcendental parameter.
- GAP-COMM (domain-ness under normal finite-index extension), and its proven obstruction:
  Lemma INV (2026-12-10) plus the crystallographic counterexample show no invariance/transfer
  descent from a finite-index subgroup can exist.
- Existence of a non-left-orderable torsion-free quotient of T with finite abelianization.

## Hygiene notes
- The family census above is illustration only; the proof of Theorem TORS is the general
  argument, and the script is corroboration.
- Owed at the runtime layer: append Theorem TORS as `verified_conclusion`; append a
  `failed_path`/correction record for "H_{n,m} torsion-free for all n ≥ 6, 1 ≤ m ≤ n−1"
  (supersede, do not delete); rerun `scratch/reconcile_verification.py` before citing
  anything as verified (it will report drift until the supersession is written); rerun
  `assess_problem_quality` on the amended target restricted to gcd(n,m) = 1 (revision 2 of
  the session's cap of 3).
