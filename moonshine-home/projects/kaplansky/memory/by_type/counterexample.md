# Counterexample

## 2026-10-20T04:22:51Z UTC / rec-9e682d51ecf928d5 / counterexample

Title: Promislow group: torsion-free, left-orderable, non-UP obstacle

Obstacle construction cited in the turn: the Promislow group with presentation ⟨a,b,s | sas^{-1}=b, sbs^{-1}=ab⟩, described as an ascending HNN extension of Z², is torsion-free and left-orderable but is not a unique-product group. Hence the possible reductions 'torsion-free ⇒ UP' and 'left-orderable ⇒ UP' fail; the one-line unique-product proof of domain-ness cannot establish (K) for all torsion-free groups or even for all left-orderable groups. Rips–Segev are also cited as giving torsion-free non-UP groups. This is a literature-cited obstacle, not independently verified in the turn.

Source refs:
- `sessions/session-7f6ee9a107/turns/round-17dec7b65aa3.json.gz`
- `sessions/session-7f6ee9a107/messages.jsonl`
- `sessions/session-7f6ee9a107/tool_events.jsonl`

## 2026-10-20T06:29:14Z UTC / rec-19cb87c1742b76f0 / counterexample

Title: Z^2 example refuting 'character constant on the support ⇒ character vanishes' and the flat-hull conclusion

Refuted claim: the previously quoted assertion that a zero-divisor pair with |A|=3 forces the hull <A> to be flat, i.e. Hom(<A>,Z)=0, obtained by conflating 'γ is constant on A' with 'γ vanishes on A'.

Construction: G=Z^2, γ(x,y)=x, A={(1,0),(1,1),(1,2)}. Then γ is constant equal to 1 on A, so γ|_A is constant but γ≠0 on G. Moreover <A>=Z^2 (since (1,1)-(1,0)=(0,1)), and Hom(Z^2,Z)≠0, so this is a constant-but-nonzero character on a 3-element support of a non-flat 2-generated hull. Hence 'constant on A' does not imply flatness, and the implication '|A|=3 ⇒ hull flat' is false.

Consistency note: the example does not exhibit a zero divisor (Z^2 has a domain group ring). Indeed K(Z^2)=0, so A⊆a_1K(G) with |A|=3 already contradicts the true coset conclusion; and the second character ψ(x,y)=y takes the three distinct values 0,1,2 on A, so under the corrected character-constancy theorem the configuration is excluded. The example therefore refutes only the inference, and shows that the correct conclusion is the coset statement A⊆a_1K(G), not flatness of the hull.

Source refs:
- `sessions/session-7f6ee9a107/turns/round-b0023d0731f1.json.gz`
- `sessions/session-7f6ee9a107/messages.jsonl`
- `sessions/session-7f6ee9a107/tool_events.jsonl`

## 2026-10-20T06:33:41Z UTC / rec-f7ffabc93e5480d9 / counterexample

Title: Positive relation of length 4 in a torsion-free non-cyclic group: r ⟨u,v | u²v² = 1⟩ is the Klein bottle group

Refuted claim: the unconditional reading of the earlier verified statement R(4) that "if G is torsion-free, |A| = 3, A = {1,d,e}, then there is a nontrivial positive word W(d,e) = 1 and every such word has length ≥ 5".

Construction: G = ⟨u,v | u²v² = 1⟩, torsion-free (one-relator group whose relator u²v² is not a proper power). Substituting x = u, y = v⁻¹ turns the relator into x² = y², so G ≅ ⟨x,y | x² = y²⟩, i.e. the Klein bottle group (equivalently ⟨a,b | bab⁻¹ = a⁻¹⟩). Then u²v² = 1 is a nontrivial positive word of length 4 in two generators, with u,v of infinite order, u ≠ 1 ≠ v, u ≠ v, and ⟨u,v⟩ = G non-cyclic. Moreover (u²) is central: v u² v⁻¹ = vv⁻²v⁻¹ = v⁻² = u².

Consequences recorded. (a) The "length ≥ 5" clause cannot be used as a general fact about torsion-free 2-generated groups; it is at best a flat-case statement, and the flat-hull homomorphism-vanishing part of R(4) has already been retracted, so R(4) must be cited with explicit hypotheses. (b) Length-5 relations are also non-degenerate: u²v³ = 1 presents the trefoil group ⟨x,y | x² = y³⟩, torsion-free, orderable, non-cyclic, whose group ring is a domain — which is exactly why the unified short-word argument stops at |B| ≥ 5 and why the |B| = 5, 6 frontier cannot be closed by relation length alone. (c) The Klein-bottle case is not a counterexample to |B| ≥ 5; it is handled inside Step 2/3 of the unified argument via either virtual cyclicity or a ℤ-character with abelian torsion-free kernel. Status: literature-standard identification and elementary verification recorded in the turn's reasoning; not tool-audited in this turn.

Source refs:
- `sessions/session-7f6ee9a107/turns/round-576faf05d932.json.gz`
- `sessions/session-7f6ee9a107/messages.jsonl`
- `sessions/session-7f6ee9a107/tool_events.jsonl`

## 2026-10-20T07:06:54Z UTC / rec-0774e051a77c3e8d / counterexample

Title: Z^2 example: constancy of a character on a 3-element support does not imply flatness

The final answer records G=Z^2, A={(1,0),(1,1),(1,2)}, and φ(x,y)=x. Then φ is constant equal to 1 on A, yet Hom(Z^2,Z) is nonzero and the hull is <A>=Z^2, so constancy of a character on a 3-element support does not imply that the hull is flat. The configuration is not a zero divisor because F[Z^2] is a domain; indeed the second character ψ(x,y)=y takes the three distinct values 0,1,2 on A, so the corrected character-constancy statement excludes it. The example refutes only the inference 'constant on the support implies Hom(<A>,Z)=0' and supports the coset statement A⊆a1 K(G).

Source refs:
- `sessions/session-7f6ee9a107/turns/round-1b47165cc3b6.json.gz`
- `sessions/session-7f6ee9a107/messages.jsonl`
- `sessions/session-7f6ee9a107/tool_events.jsonl`

## 2026-11-19T05:01:06Z UTC / rec-240a7268b9e4b3fd / counterexample

Title: Refutation of the 'Dehn-filling' obstruction: |H_{n,m}^ab| = |n + 6m| is finite for all n, m ≥ 1

Refuted claim (recorded earlier as a ledger intuition): 'Dehn-filling suggests that no torsion-free quotient of T = ⟨u,v | u²v³⟩ with finite abelianization exists.'

Construction: the two-relator family H_{n,m} = ⟨u, v | u²v³, (uv)ⁿ u^{2m}⟩ for n, m ≥ 1 (note u^{2m} = z^m with z = u² = v⁻³ central, so the second relator reads (uv)ⁿ = z^{−m}).

Computation: abelianizing gives 2[u] + 3[v] = 0 and (n + 2m)[u] + n[v] = 0, a 2×2 system with matrix [[2,3],[n+2m, n]] and determinant 2n − 3(n + 2m) = −(n + 6m). Hence |H_{n,m}^ab| = |n + 6m|, which is finite and nonzero for every n, m ≥ 1. For finitely generated H, H^ab finite is equivalent to Hom(H,ℤ) = 0. Concrete instance: H_{7,1} = ⟨u,v | u²v³, (uv)⁷u²⟩ has H^ab ≅ ℤ/13.

Auxiliary observation: the intermediate quotient obtained by killing z is Δ(2,3,n), which is infinite for n ≥ 6, so the central-extension picture (central infinite cyclic ⟨z⟩ with quotient generated by elements of order exactly 2 and 3) is realised for infinitely many n.

Conclusion: the proposed abelian obstruction does not exist; finiteness of H^ab is abelian-theoretically routine to arrange in this family. The remaining question is torsion-freeness, not abelianization. No torsion-free example was constructed in the turn, so this refutes only the obstruction claim, not any statement about (K).

Source refs:
- `sessions/session-d0d59343da/turns/round-0d7a140c35f9.json.gz`
- `sessions/session-d0d59343da/messages.jsonl`
- `sessions/session-d0d59343da/tool_events.jsonl`

## 2026-11-19T05:12:23Z UTC / rec-0e59588b718bba20 / counterexample

Title: Refutation of the 'Dehn-filling' obstruction: H_{7,1} is a torsion-free quotient of ⟨u,v|u²v³⟩ with H^ab ≅ ℤ/13

Refuted proposition. Recorded earlier as a Dehn-filling heuristic and flagged 'not proved and must not be asserted': 'there does not exist a torsion-free quotient H ≠ 1 of T = ⟨u,v | u²v³⟩ with finite abelianization H^ab (equivalently Hom(H,ℤ) = 0)'. Motivation given then: the trefoil complement is Seifert fibered and its fillings are lens spaces, whose finite fundamental groups have torsion.

Counterexample. H = H_{7,1} = ⟨u,v | u²v³, (uv)⁷u²⟩ is a proper quotient of T that is torsion-free, infinite, and has H^ab ≅ ℤ/13. It is the member n = 7, m = 1 of the family H_{n,m}, identified with π₁ of the closed Seifert fibered manifold over S²(2,3,7) with Seifert invariants (2,1),(3,−1),(7,1) and Euler number −13/42 ≠ 0; the base orbifold is hyperbolic, so the manifold is aspherical and its fundamental group is torsion-free. Abelianization: the relation matrix [[2,3],[9,7]] (n+2m = 9) has determinant −13, giving ℤ/13; this agrees with the Seifert homology count |e|·2·3·7 = (13/42)·42 = 13.

Mechanism of the refutation. The relevant quotients are not lens-space fillings. Killing z = u² passes to Δ(2,3,n) = ⟨x,y | x², y³, (xy)ⁿ⟩, a quotient of C₂*C₃ that is virtually free for n ≥ 6; adding (uv)ⁿu^{2m} corresponds to Seifert fibered manifolds with base orbifold S²(2,3,n), which for n ≥ 6 are Euclidean or hyperbolic 3-manifolds with infinite torsion-free fundamental groups, not spherical space forms. The 'all fillings are lens spaces' picture misidentifies the relevant quotient class, so the heuristic conclusion is false.

Scope caveats. This refutes only the stated existence claim; it produces no zero divisor, does not decide whether F[H_{7,1}] has a 3-element-support zero divisor, and does not affect (K). Because the refuted item was itself recorded as an unproved heuristic, the refutation is decisive for the proposition it suggested rather than for an established lemma. No verification tool was run in this turn.

Source refs:
- `sessions/session-d0d59343da/turns/round-662decd81c1f.json.gz`
- `sessions/session-d0d59343da/messages.jsonl`
- `sessions/session-d0d59343da/tool_events.jsonl`

## 2026-11-19T05:14:19Z UTC / rec-1bff019f08249527 / counterexample

Title: Torsion-free quotients H_{n,m} of T = ⟨u,v | u²v³⟩ refute the Dehn-filling emptiness expectation

Claim refuted: the recorded intuition 'Dehn filling suggests no' — that T=⟨u,v|u²v³⟩ has no finitely generated torsion-free quotient H with Hom(H,Z)=0. Construction: for every n≥6 and 1≤m≤n−1, H_{n,m}=⟨u,v | u²v³=1, (uv)ⁿu^{2m}=1⟩ is a quotient of T. Via the Seifert fibered 3-manifold M_{n,m} over S²(2,3,n), χ_orb=−1/6+1/n≤0, so M_{n,m} is aspherical; the Euler number is e=(n+6m)/(6n), and the relation matrix has Smith normal form diag(1,n+6m), so H_{n,m}^ab≅Z/(n+6m) is finite. Thus Hom(H_{n,m},Z)=0, and H_{n,m} is torsion-free (by the closed-aspherical-manifold argument). Example H_{7,1} has H^ab≅Z/13. The relator (uv)ⁿu^{2m} is not peripheral, so this is not a Dehn filling of the trefoil complement. Caveat: the existence theorem is provisional in this turn; the construction is a counterexample to the emptiness expectation, not a verified counterexample to a proven theorem.

Source refs:
- `sessions/session-d0d59343da/turns/round-4df52cdc5b02.json.gz`
- `sessions/session-d0d59343da/messages.jsonl`
- `sessions/session-d0d59343da/tool_events.jsonl`

## 2026-11-19T05:15:59Z UTC / rec-e2e6fe2ecbf9a513 / counterexample

Title: Infinite family H_{n,m} of torsion-free quotients of T with finite abelianization

Provisional refutation of the recorded Dehn-filling obstruction. Let T=⟨u,v | u²v³⟩. For integers n≥6 and 1≤m≤n−1 define H_{n,m}=⟨u,v | u²v³=1, (uv)ⁿu^{2m}=1⟩. The abelianization matrix is A=[[2,3],[n+2m,n]]; its entries have gcd 1 and |det A|=n+6m, so H_{n,m}^ab ≅ ℤ/(n+6m). The added relator (uv)ⁿu^{2m} is not peripheral, so these groups are not Dehn fillings of the trefoil complement. The family is infinite; for example H_{7,1} has H^ab ≅ ℤ/13. The groups are presented as torsion-free closed aspherical Seifert fibered 3-manifold groups over S²(2,3,n) via the Seifert identification and the provisional Lemma A, and they refute the claim that no torsion-free quotient H of T with finite H^ab exists. Status: the abelianization and non-peripherality are explicit computations; torsion-freeness depends on Lemma A and the Seifert identification, which remain provisional in this turn.

Source refs:
- `sessions/session-d0d59343da/turns/round-43f7a9dac301.json.gz`
- `sessions/session-d0d59343da/messages.jsonl`
- `sessions/session-d0d59343da/tool_events.jsonl`

## 2026-11-19T05:16:52Z UTC / rec-579fbbce110d4bbc / counterexample

Title: Counterexample to the 'no torsion-free quotient of T = ⟨u, v | u²v³⟩ with finite H^ab' obstruction: the family H_{n,m}

Refutes the project-ledger claim (Dehn-filling intuition) that no torsion-free quotient of T = ⟨u, v | u²v³⟩ has finite abelianization. Construction: for n ≥ 6 and 1 ≤ m ≤ n−1 define H_{n,m} = ⟨u, v | u²v³ = 1, (uv)ⁿu^{2m} = 1⟩, realized as π₁(M_{n,m}) for closed Seifert fibered M_{n,m} over S²(2,3,n) with e ≠ 0. Relation matrix in the abelianization: A = [[2, 3], [n+2m, n]], with det A = 2n − 3(n+2m) = −(n + 6m). Since d₁ = gcd(2, 3, n+2m, n) = 1, the Smith normal form is diag(1, n+6m), hence H_{n,m}^ab ≅ ℤ/(n+6m), which is finite; so Hom(H_{n,m}, ℤ) = 0 and H_{n,m} is not indicable. Example: H_{7,1} has H^ab ≅ ℤ/13. The family is infinite, one group for each pair (n, m) with n ≥ 6, 1 ≤ m ≤ n−1. Crucially the added relator (uv)ⁿu^{2m} is not peripheral, so these groups are not Dehn fillings of the trefoil complement and the alleged filling obstruction does not apply. Torsion-freeness of H_{n,m} is supplied by applying Lemma A to the closed aspherical Seifert fibered manifold M_{n,m} (recorded separately as provisional, since Lemma A has not yet been submitted standalone); with that step the counterexample is complete. Consequence: the residual cell is genuinely nonempty as a class of torsion-free 2-generated groups with finite abelianization, so the branch must be closed inside the group algebra rather than by a group-theoretic emptiness theorem.

Source refs:
- `sessions/session-d0d59343da/turns/round-54ef356ec841.json.gz`
- `sessions/session-d0d59343da/messages.jsonl`
- `sessions/session-d0d59343da/tool_events.jsonl`

## 2026-11-19T05:18:50Z UTC / rec-d28de5e9db4e64f6 / counterexample

Title: H_{n,m} refutes the Dehn-filling intuition: torsion-free 2-generated quotients of T with finite abelianization exist

Refuted claim recorded in the project ledger: 'Dehn filling suggests no torsion-free H with H^ab finite' (equivalently, no torsion-free quotient of T = ⟨u,v | u²v³⟩ with finite abelianization). Construction: for n ≥ 6 and 1 ≤ m ≤ n−1, let H_{n,m} = ⟨u,v | u²v³ = 1, (uv)ⁿu^{2m} = 1⟩. The abelianized relation matrix is A = [[2,3],[n+2m,n]], with det A = 2n − 3(n+2m) = −(n+6m). The entries have gcd 1 (in particular 2 and 3 occur), so Smith normal form gives H_{n,m}^ab ≅ ℤ/(n+6m), finite. The group is 2-generated by construction. For n ≥ 6 the Seifert base S²(2,3,n) has χ_orb = −1/6 + 1/n ≤ 0 and Euler number e = ⅙ + m/n ≠ 0, so the associated closed Seifert fibered manifold is aspherical; Lemma A then gives torsion-freeness. Thus the residual class is non-vacuous at the group level: it cannot be discharged by proving there is no admissible H. Caveat: the construction depends on the provisional Lemma A and the provisional Seifert identification, and no verification tool was run in this turn.

Source refs:
- `sessions/session-d0d59343da/turns/round-2c97bba5709c.json.gz`
- `sessions/session-d0d59343da/messages.jsonl`
- `sessions/session-d0d59343da/tool_events.jsonl`

## 2026-12-10T06:47:01Z UTC / rec-fc0963d3cc21b582 / counterexample

Title: Counterexample: crystallographic group with ℤ³ ⊴ H of finite index and H^ab finite despite Hom(ℤ³,ℤ) = ℤ³

Refuted claim: 'If H is a finitely generated group with Hom(H,ℤ) = 0 and E ≤ H is a finite-index subgroup, then Hom(E,ℤ) = 0.' This claim was the intended 'structural theorem' closing the residual branch. It is false, even for normal finite-index subgroups.

Construction (turn derivation, no verification tool was run). Let L ≅ ℤ³ with generators x, y, z, and adjoin a, b with the action of the point group C₂ × C₂: a x a⁻¹ = x⁻¹, a y a⁻¹ = y⁻¹, a z a⁻¹ = z; b x b⁻¹ = x⁻¹, b y b⁻¹ = y, b z b⁻¹ = z⁻¹; and the twist relations a² = x, b² = y, (ab)² = z. Then H = ⟨x, y, z, a, b | [x,y] = [x,z] = [y,z] = 1, the conjugation relations above, a² = x, b² = y, (ab)² = z⟩ is a crystallographic group with translation subgroup L = ⟨x, y, z⟩ ≅ ℤ³ normal of finite index [H:L] = 4 = |C₂ × C₂|. It is the fundamental group of the Hantzsche–Wendt flat closed 3-manifold (flat closed manifolds are aspherical by Bieberbach, so π₁ is torsion-free).

Hom(L,ℤ) = ℤ³ ≠ 0. Abelianization of H: abelianizing the relations gives 2X = 2Y = 2Z = 0, X = 2A, Y = 2B, Z = 2A + 2B, so H^ab ≅ (ℤ/4)² is finite and Hom(H,ℤ) = 0 (the exact order is not the point; finiteness is, and it is clear from the relations).

Matching of the structural quantities: H is finitely generated, torsion-free (Bieberbach), virtually ℤ³, has Hom(H,ℤ) = 0, and yet its normal finite-index subgroup L admits a nonzero character. The H-action on Hom(L,ℤ) = ℤ³ has no invariant vector (this is precisely why Hom(H,ℤ) = 0), and the norm element Σ_g g_* annihilates H_1(L;ℚ) — the concrete mechanism that invalidates the transfer argument recorded separately as a failed_path.

Scope caveat: verified Bieberbach torsion-freeness only as a standard cited fact; the group itself is written in a presentation matching the flat-manifold description (name of the specific manifold is not used in the argument). The construction shows that in the residual class, finite-index subgroups can surject onto ℤ, and the phenomenon is unavoidable in the flat geometry, not an artifact of choosing a non-normal E.

Source refs:
- `sessions/session-a4f722aac8/turns/round-a308212c7343.json.gz`
- `sessions/session-a4f722aac8/messages.jsonl`
- `sessions/session-a4f722aac8/tool_events.jsonl`

## 2026-12-10T06:53:32Z UTC / rec-0ac8033a301d58d0 / counterexample

Title: Torsion in the Seifert family: H_{n,m} has an element of order gcd(n,m), refuting torsion-freeness for gcd(n,m)>1

Refuted claim (recorded in the ledger for the residual cell): the groups H_{n,m} = ⟨u, v | u²v³ = 1, (uv)ⁿu^{2m} = 1⟩, n ≥ 6, 1 ≤ m ≤ n−1, are torsion-free Seifert fibered groups with H_{n,m}^ab ≅ ℤ/(n+6m), hence valid torsion-free witnesses for the residual flat cell.

Construction. Let z := u² = v^{−3}, which is central (u commutes with u², and v u² v^{−1} = v v^{−3} v^{−1} = v^{−3} = u²), and note (uv)ⁿ = z^{−m} in H_{n,m} (from (uv)ⁿu^{2m} = 1). Put d := gcd(n, m) and
  g := (uv)^{n/d} z^{m/d} = (uv)^{n/d} u^{2m/d}.
Then g^d = (uv)ⁿ z^m = z^{−m} z^m = 1, using only centrality of z.

Order is exactly d. Abelianizing, [u], [v] satisfy 2[u] + 3[v] = 0 and (n+2m)[u] + n[v] = 0, so H_{n,m}^ab = ℤ²/Aℤ² with A = [[2,3],[n+2m,n]]; det A = −(n+6m) ≠ 0 and gcd(2,3) = 1, so SNF(A) = diag(1, n+6m) and H_{n,m}^ab ≅ ℤ/(n+6m). With the parametrization [u] = 3s, [v] = −2s (s of order n+6m) the class of g is
  (n/d)([u]+[v]) + (2m/d)[u] = ((n+2m)/d)·3s − (n/d)·2s = ((n+6m)/d)·s,
which is an element of order exactly d in ℤ/(n+6m), hence nonzero when d > 1. Therefore g has order exactly d. In particular for every n, m with gcd(n,m) > 1 the group H_{n,m} is not torsion-free, and F[H_{n,m}] has zero divisors over every field, generated by the torsion element (e.g. (g−1)(1+g+…+g^{d−1}) = g^d − 1 = 0).

Worked case (n,m) = (8,2), d = 2. W := uv has W⁸ = z^{−2}, and g = W⁴z has order 2 (its class in H^ab ≅ ℤ/20 is 10). With (ab)⁴ ≠ 1 in Δ(2,3,8) so that W⁴ is a genuine basis element, the factorization in the localized algebra gives, for char F ≠ 2,
  (W⁴ − z^{−1})(W⁴ + z^{−1}) = W⁸ − z^{−2} = 0,
both factors nonzero. This is exactly the standard zero-divisor pair attached to the order-2 element W⁴z, and is consistent with Kaplansky's conjecture being open rather than false: the group has torsion.

Root cause and correction. The Seifert torsion-freeness argument requires normalized Seifert invariants gcd(α_i, β_i) = 1; here (α₃, β₃) = (n, ∓m) is normalized exactly when gcd(n,m) = 1. For d > 1 the presentation corresponds to a non-normalized exceptional fiber and acquires the exhibited torsion. Example: (8,2) normalizes to base S²(2,3,4) with χ_orb = 1/12 > 0 (spherical regime), consistent with torsion.

Corrected statement to be used instead: the residual family must be restricted to gcd(n,m) = 1. Status: algebra derived in this turn, no verification tool run; provisional, not a verified conclusion. No final project result; (K) remains open.

Source refs:
- `sessions/session-a4f722aac8/turns/round-a0e3d4bbe240.json.gz`
- `sessions/session-a4f722aac8/messages.jsonl`
- `sessions/session-a4f722aac8/tool_events.jsonl`

## 2026-12-10T08:46:46Z UTC / rec-e40221f46408bb30 / counterexample

Title: Infinite dihedral group refutes a naive crossed-product reducedness lemma

Claim refuted: every crossed product of a domain by a finite group is reduced. Construction: D∞=⟨a,b | b²=1, bab=a^{-1}⟩. Then K[D∞] is the crossed product K[a^{±1}]*_t Z/2 with trivial cocycle. It is not reduced: if char K≠2, then (1−b)(1+b)=1−b²=0 with both factors nonzero; if char K=2, then (1+b)²=1+b²=0 with 1+b≠0. Diagnosis: K_t[⟨b⟩]=K[b]/(b²−1)≅K×K is not a field, so the LOCAL-FIELD hypothesis fails exactly here. In the target crossed product the analogous torsion zero divisor is unavailable: if t_u²=z with z transcendental, then 1−t_u²=1−z≠0 and K[x]/(x²−z) is a field. Therefore any RED-FIN-Q lemma must include the hypothesis that the twisted group algebra of every finite subgroup of the extension is a field; D∞ is a mandatory test case for any proposed proof.

Source refs:
- `sessions/session-25fbe08923/turns/round-69967d0d0598.json.gz`
- `sessions/session-25fbe08923/messages.jsonl`
- `sessions/session-25fbe08923/tool_events.jsonl`

## 2026-12-10T08:48:40Z UTC / rec-fd1ba2de3bb5547f / counterexample

Title: Speiser guard: a crossed product of a field by a finite group need not be reduced

Refuted claim: reducedness/domain-ness of a crossed product S *_t Q with S a domain and Q finite could be inferred from hypotheses not controlling the action (or from the trivial-cocycle case).

Construction (literature-cited, elementary): let S = K(x) with G = ℤ/2 acting by σ(x) = −x, char K ≠ 2, trivial cocycle. By Speiser's theorem for a Galois extension S/S^G of degree n with group G, S*G ≅ End_{S^G}(S) ≅ M_n(S^G); here K(x)*_σ ℤ/2 ≅ M₂(K(x²)), a full matrix ring. M₂(K(x²)) has nilpotents, e.g. E₁₂² = 0, so the crossed product of a field by a finite group is not reduced.

Diagnosis: the restriction of the cocycle to ℤ/2 is trivial, so K_t[ℤ/2] = K[ℤ/2] ≅ K × K, not a field. Hence any hypothesis for a RED-FIN-Q-type lemma must explicitly require α-nondegeneracy on finite subgroups (so that K_t of each finite subgroup is a division ring/field, as guaranteed here by LOCAL-FIELD). A valid proof of RED-FIN-Q must fail on this Speiser example for exactly that reason; otherwise the statement is false.

Source refs:
- `sessions/session-25fbe08923/turns/round-2227ad9131f4.json.gz`
- `sessions/session-25fbe08923/messages.jsonl`
- `sessions/session-25fbe08923/tool_events.jsonl`

## 2026-12-10T09:32:25Z UTC / rec-6189545f3e084d2c / counterexample

Title: F7[C6] witness refutes the recorded PHI-DYN termination conclusion

Refuted claim (recorded in the prior turn as PHI-DYN): for a zero-divisor configuration α = 1 + ap + bq, β = Σ_{s∈S} c_s s with all c_s ≠ 0 and αβ = 0 in F[L], setting E = {s ∈ S : ps ∉ S} and ψ(s) = q⁻¹ps on E, the chain structure yields a finite U ⊆ E and a "good" point x with x ∈ (pU ∪ qU) \ U (with a companion clause (c) holding at x).

Refuting object: the project's already-verified witness in F₇[C₆]. Take p = x, q = x², a = 1, b = 5,
 α = 1 + x + 5x², β = 2 + 5x + 6x² + 4x³ + x⁴, S = {0,1,2,3,4}, (c₀,…,c₄) = (2,5,6,4,1).

Explicit check that αβ = 0 in F₇[C₆] (exponent arithmetic mod 6, coefficients mod 7): convolution coefficient at k is a₀c_k + a₁c_{k−1} + a₂c_{k−2} with c₅ = 0, giving 7, 7, 21, 35, 35, 21 for k = 0,…,5, all ≡ 0 mod 7. So the pair is a genuine zero-divisor pair.

Computation of the chain data. pS = {1,2,3,4,5}, qS = {0,2,4,5}, so (pS ∪ qS) \ S = {5}. Escape set: p·0 = 1, p·1 = 2, p·2 = 3, p·3 = 4 all lie in S, while p·4 = 5 ∉ S; hence E = {4}. Then ψ(4) = q⁻¹p·4 = x⁻²·x⁵ = x³ = 3 ∈ S, and c₃ = 4 while −(a/b)c₄ = −(1/5)·1 = −3 ≡ 4 mod 7 (1/5 = 3 in F₇ since 5·3 = 15 ≡ 1), so clause (d) does hold. Since 3 ∉ E, the chain terminates, U = {4}, and the termination point is x = p·3 = x⁴ = 4.

Contradiction mechanism: pU = {x⁵} = {5} and qU = {x²·x⁴} = {x⁶} = {0}, so (pU ∪ qU) \ U = {5, 0}. But the termination point x = 4 is not in {5,0}; indeed 4 ∈ U. Thus the recorded conclusion fails on a witness satisfying all listed hypotheses and clause (d). Conclusion: the recorded PHI-DYN statement is false as written and must not be submitted or cited; the fault is in the reconstruction (the claim "the chain terminates" was conflated with "the termination point lies outside U").

Source refs:
- `sessions/session-25fbe08923/turns/round-61a912f52875.json.gz`
- `sessions/session-25fbe08923/messages.jsonl`
- `sessions/session-25fbe08923/tool_events.jsonl`

## 2026-12-14T07:22:21Z UTC / rec-deac5b5a792624ec / counterexample

Title: Counterexample to the unrestricted support bound |A(β)| ≥ 4: cyclic group C_p

Refuted claim: under the hypotheses of the graded setting (p prime, χ: H ↠ Z/p, F[ker χ] a domain, αβ = 0), one always has |A(β)| ≥ 4 (equivalently |supp β| ≥ 4) for arbitrary support sizes of α.

Construction: H = C_p, K = 1 (trivial kernel), χ the identity, t a generator, α = 1 + t + … + t^{p−1}, β = t − 1. Then F[K] = F is a domain, αβ = 0, |A(α)| = p, and |A(β)| = {0,1}, so |A(β)| = 2 < 4.

Mechanism: the pair (a,b) = (p,2) attains equality in the GSR inequality, 2p = 2·min(p, p+1). A second admissible configuration is (a,b) = (4,3) at p = 5, where 12 ≥ 2·min(5,6) = 10 (strict, not equality).

Scope: this refutes only the general clause; the restricted statement for |supp α| ≤ 3 (hence a ≤ 3) is unaffected and was separately verified. The example also shows the equality case of GSR is genuinely attained by the classical C_p zero divisor (norm element)·(t−1).

Source refs:
- `sessions/session-db08c0ad06/turns/round-993d7607dcd2.json.gz`
- `sessions/session-db08c0ad06/messages.jsonl`
- `sessions/session-db08c0ad06/tool_events.jsonl`

## 2026-12-14T07:35:20Z UTC / rec-de5ccddb42db237a / counterexample

Title: Retraction: '3-vs-3 impossible for every prime p' fails at p = 3

Claim refuted: that a zero-divisor pair with |supp α| = |supp β| = 3 is impossible for every prime p under the Z/p grading bound |A(α)|·|A(β)| ≥ 2·min(p, |A|+|B|−1).

At p = 3 the bound reads 9 ≥ 2·min(3,5) = 6, which is satisfied, so the counting inequality gives no contradiction. The exclusion of the 3-vs-3 case therefore cannot be obtained from GSR at p = 3; it requires p ≥ 5 (as later used in DC).

Source refs:
- `sessions/session-db08c0ad06/turns/round-2e2a190ddac5.json.gz`
- `sessions/session-db08c0ad06/messages.jsonl`
- `sessions/session-db08c0ad06/tool_events.jsonl`

## 2026-12-14T07:35:20Z UTC / rec-32054d5ebe3fff6e / counterexample

Title: Retraction: '|A(β)| ≥ 4 whenever |A(α)| = a ≥ 1' fails

Claim refuted: that |A(β)| ≥ 4 for all configurations with |A(α)| = a ≥ 1.

Counterexample: H = C_p, α = 1 + t + … + t^{p−1}, β = t − 1, with F[K] = F a domain. Then |A(β)| = 2, so the asserted lower bound of 4 fails; equality in the GSR-type bound is attained. Consequence: any statement forcing |A(β)| ≥ 4 must carry additional hypotheses beyond |A(α)| = a.

Source refs:
- `sessions/session-db08c0ad06/turns/round-2e2a190ddac5.json.gz`
- `sessions/session-db08c0ad06/messages.jsonl`
- `sessions/session-db08c0ad06/tool_events.jsonl`

## 2026-12-14T07:35:20Z UTC / rec-3b97ce51704994bc / counterexample

Title: Retraction: 'A+B is a subgroup' fails (Z/4 example)

Claim refuted: that the sumset A+B in the finite-quotient setting is a subgroup.

Counterexample: Q = Z/4, A = {1,3}, B = {0,2}. Then |A||B| = 4 = 2|A+B| with A+B = {1,3} only a coset of Stab(A+B), not a subgroup. This motivated the corrected SD′ statement: |A+B| = |H₀| with H₀ = Stab(A+B) and A+B a single coset of H₀.

Source refs:
- `sessions/session-db08c0ad06/turns/round-2e2a190ddac5.json.gz`
- `sessions/session-db08c0ad06/messages.jsonl`
- `sessions/session-db08c0ad06/tool_events.jsonl`

## 2026-12-14T07:36:22Z UTC / rec-fa28cd01bcded106 / counterexample

Title: Attainment of the GSR-Q/DC boundary: explicit 3-vs-4 zero-divisor pair in F[Z/6]

Refutes the planned elimination of the residual boundary configuration (|A(α)|=3, |A(β)|=4, A(α)=2Z/6, B={0,1,2,3} in Q=Z/6) at the coefficient level.

Construction: Q=Z/6=⟨t⟩, F any field, u:=t² (order 3). Set α = 1 + u + u² = 1 + t² + t⁴ and β = (1+t)(1−u) = 1 + t − t² − t³. Then αβ = (1+t)(1+u+u²)(1−u) = (1+t)(1−u³) = (1+t)(1−t⁶) = 0.

Parameters: |supp α| = 3 with coset support A(α) = {0,2,4} = 2Z/6, a subgroup of order 3; |supp β| = 4 with A(β) = {0,1,2,3} (four consecutive cosets); coefficients of β are ±1, nonzero in every characteristic in play; |A(α)|·|A(β)| = 12 = 2·|A+B| = 2·6, so the GSR-Q inequality is attained with equality, and r(d)=2 for all six classes as the earlier hand count predicted.

Mechanism: the witness is the order-3 mechanism verbatim — α = 1+u+u² annihilates u−1, and β is a multiple of 1−u; same shape as the torsion obstruction (g−1)(1+g+g²)=0. Realizability depends on Z/6 having torsion.

Scope caveats: Z/6 is not torsion-free, so this refutes nothing about the Kaplansky target; it refutes only the counting-only strategy for extending DESC to |supp β|=4. It does not contradict DESC (which requires both supports ≤3) nor DC (which gives |supp β|≥4, here attained).

Source refs:
- `sessions/session-db08c0ad06/turns/round-4a95e96d371d.json.gz`
- `sessions/session-db08c0ad06/messages.jsonl`
- `sessions/session-db08c0ad06/tool_events.jsonl`

## 2026-12-15T08:26:01Z UTC / rec-bb46863ef3973749 / counterexample

Title: Refutation of the naive |supp α| ≤ 2 corollary in C₃ × C₃

The naive corollary of the prime-3 cell analysis — that a zero-divisor factor in the index-3 abelian-kernel setting must have |supp α| ≥ 3 — was refuted by the literal statement admitting |supp α| ≤ 2. Counterexample: in C₃ × C₃ take α = a − 1 and β = 1 + a + a², giving αβ = a³ − 1 = 0 with |supp α| = 2. Recorded as a failed_corollary; the corollary must be restated with the torsion-free hypothesis and the correct support hypotheses before reuse.

Source refs:
- `sessions/session-05f91f7d31/turns/round-f39fe2db22cd.json.gz`
- `sessions/session-05f91f7d31/messages.jsonl`
- `sessions/session-05f91f7d31/tool_events.jsonl`
