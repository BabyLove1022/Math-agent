# Problem

## 2026-10-20T04:22:51Z UTC / rec-7be0fac546f3cfb0 / problem

Title: Kaplansky zero-divisor conjecture for torsion-free groups

Research object from the source note: for a torsion-free group G, prove or study that the complex group algebra C[G] has no nontrivial zero divisors, i.e. if a,b in C[G] and ab=0 then a=0 or b=0; equivalently C[G] is a domain. Recorded background: the statement holds for orderable groups and for unique-product (UP) groups, and is open for general torsion-free groups. The note's requested goals are to find feasible proof strategies and reductions, attempt counterexamples or obstacles (including torsion-free non-UP examples), refine structure and state conjectures, verify key propositions, and record failed paths, counterexamples, and obstructions. The general conjecture is treated as not directly attackable as a single theorem; the project targets self-contained structural partial results.

Source refs:
- `sessions/session-7f6ee9a107/turns/round-17dec7b65aa3.json.gz`
- `sessions/session-7f6ee9a107/messages.jsonl`
- `sessions/session-7f6ee9a107/tool_events.jsonl`

## 2026-10-20T04:22:51Z UTC / rec-64aab5afcb54e8b9 / problem

Title: Refined active program: bounded-support obstructions and reductions (P1–P6)

Active refined target registered with assess_problem_quality (set_as_active=true; quality review remained pending). Setting: G a group, F a field (later a domain), F[G] the group algebra, supp(a) the finite support, and for finite A,B subset G, AB={ab}. Conjecture (K): if G is torsion-free then F[G] is a domain. The program has six components. P1 coset-transfer obstruction: if H≤G and F[H] is a domain, then every nonzero a in F[G] with supp(a) contained in a single left coset gH is not a zero divisor in F[G]; consequently, in a torsion-free group no zero divisor has support inside a coset of a locally indicable, poly-Z, or orderable subgroup. P2 exact 2-support characterization: F[G] admits a zero-divisor pair with |supp(a)|=2 iff G has a nontrivial finite-order element, over any field and any characteristic; this pins (K) to supports of size at least 3. P3 finite-generation reduction ladder: if (K) holds for all k-generated torsion-free groups, then no zero-divisor pair in any torsion-free group satisfies min(|supp a|,|supp b|)≤k; the k=3 level reduces to (K) for 2-generated torsion-free groups. P4 Z-extension equivalence: for a surjection χ:G↠Z with kernel K, F[G] is a domain iff F[K] is a domain; consequences include poly-Z torsion-free groups and iterated extensions. P5 combinatorial necessary conditions and small-product testing: if ab=0 with A=supp a, B=supp b then AB has no uniquely represented product and |A||B|≥2|AB|; then test the Kemperman-type bound |AB|≥|A|+|B|−1 in free groups, BS(1,2), the Klein bottle group, and the Promislow group, and derive quantitative exclusions where justified. P6 k=3 frontier: either prove no zero-divisor pair in a torsion-free group has a 3-element support, or isolate the exact residual obstruction about 2-generated torsion-free groups. Non-goals: no claim of resolving (K) in general and no l^1 or von Neumann algebraic claims unless separately proved.

Source refs:
- `sessions/session-7f6ee9a107/turns/round-17dec7b65aa3.json.gz`
- `sessions/session-7f6ee9a107/messages.jsonl`
- `sessions/session-7f6ee9a107/tool_events.jsonl`

## 2026-10-20T06:11:52Z UTC / rec-93ae84999c88e704 / problem

Title: Revised active target: support-3 flat class / non-indicable wall

The turn decides to consolidate the |A|=3 branch as a theorem modulo the flat class and to reframe the active problem away from the original 'prove (K)' target. Proposed active target: eliminate or classify zero-divisor pairs with a 3-element support in a torsion-free group in the remaining flat case. After Theorem R, non-flat hulls are excluded; if Hom(<A>,Z) is nonzero while the support is flat, the coset/kernel step (Lemma Q in the turn) reduces the problem to K(<A>) while keeping the 3-element support. The residual case is a 2-generated torsion-free H=<A> with finite H^ab and a positive relation in its two generators of length at least 5, with |B|>=6 and, at |B|=6, surviving multiplicity profiles (t,s)=(2,6) or (0,9), where t is the number of size-3 blocks and s the number of size-2 blocks. The immediate action is to rewrite workspace/problem.md so this flat class / non-indicable wall is the active target, incorporating the current verified package R, P, Q, S and the consolidated statement, then run the single pending quality-gate re-review. This is a proposed revision/next action; (K) remains open and no final verification was passed.

Source refs:
- `sessions/session-7f6ee9a107/turns/round-7d6a6b65c230.json.gz`
- `sessions/session-7f6ee9a107/messages.jsonl`
- `sessions/session-7f6ee9a107/tool_events.jsonl`

## 2026-10-20T06:13:33Z UTC / rec-8125eac2fec4b200 / problem

Title: Rewritten active problem (F3): the flat / non-indicable class for 3-element supports

Supersedes the P1–P6 program (whose assess_problem_quality result was passed=false, review_status=pending, overall 0.63).

Setting and conventions. F a field, G a group, F[G] the group algebra; 0≠a=Σ_{x∈A}α_x x and 0≠b=Σ_{y∈B}β_y y with A=supp(a), B=supp(b) finite nonempty and all coefficients nonzero. μ_X=#{(x,y)∈A×B : xy=X} for X∈AB; m_A(d)=#{(x,x')∈A² : x≠x', x'^{-1}x=d}; m_B(d)=#{(y,y')∈B² : y≠y', y'=dy}; N=Σ_X μ_X(μ_X−1)=Σ_d m_A(d)m_B(d). For |A|=3 the 3|B| cells (i,j) are the edges of K_{3,|B|}, a block (a value X) is a matching of size μ_X, t and s are the numbers of size-3 and size-2 blocks with 3t+2s=3|B|, and k_p / k^B_q count blocks whose row / column set contains the pair p / q. K(H)=⋂_{ψ∈Hom(H,Z)} ker ψ, with the convention K(H)=H when Hom(H,Z)=0; q:F[H]→F[H^{ab}] is the abelianization map and ε the augmentation. (K) is: G torsion-free ⟹ F[G] a domain.

Active problem (F3). Determine whether the following set of configurations is empty: G torsion-free, F a field, 0≠a,b∈F[G], ab=0, |A|=3, and the hull H=⟨A⟩ flat, meaning H is 2-generated torsion-free, Hom(H,Z)=0 (equivalently H^{ab} finite), and H carries a positive word relation of length at least 5 in its two generators.

Ranked acceptable resolutions: (a) Exclusion — prove F[H] is a domain for every 2-generated torsion-free H with finite H^{ab} carrying a positive relation of length ≥5, or for every such H arising from a zero-divisor configuration; this closes support size 3 over every field and characteristic. (b) Construction — exhibit such an H with explicit a,b, ab=0, |A|=3; this is a counterexample to (K) with 3-element support. (c) Classification — prove every flat H arising from a zero-divisor configuration either has a domain group ring by an available device or falls into a strictly smaller explicitly described family.

Sharpest open sub-target: |B|=6 with multiplicity profile (t,s)∈{(2,6),(0,9)}, the only profiles surviving t≤|B|(|B|−4)/3 and 3t+2s=3|B| once |B|≤5 is closed.

Acceptance criteria: only complete standalone statements with all hypotheses explicit (field vs domain, finite nonempty support, nonzero coefficients, finite generation, characteristic restrictions), passing verify_overall(scope="intermediate"), and with the module side of every free-module argument correct (right coset representatives for the left F[K]-module structure, and conversely).

Non-goals: no claim of resolving (K); no use of the Kemperman-type bound |AB|≥|A|+|B|−1 except as an explicitly labelled conjecture; no Fourier/uncertainty conclusions without char F ∤ |H^{ab}|; no l² or von Neumann-algebraic claims.

Recorded failure modes constraining the work: duplicate (multiset) computational pools manufacture spurious small-product violations, so all supports and pools must be genuine sets; the claim that Z^m is not a finite union of proper subgroups is false, so generic-choice arguments must run over Q with cleared denominators; left cosets are not left-K-stable unless K is normal, so F[K]y_i spans K y_i and not y_iK; non-indicable cases must be excluded by exhibiting an explicit Z-quotient with domain kernel or a coset/cyclic structure, never by computing abelianizations of presentations; the case-split formulation of abelianization consequences was retired in favour of the decision-free Proposition S.

Backing verified intermediate results: Theorem K (descent to F[⟨A⟩]); Theorem H (support-generation/coset criterion; support-2 zero divisors iff torsion); Theorem D (Z-extensions via skew Laurent); Theorem R (coset reduction, no unique extremum, flatness A⊆xK(⟨A⟩)); the position of the character kernel ([H,H]⊆K(H), H/K(H) free abelian of rank rk H^{ab}, and K(H)=H iff Hom(H,Z)=0 for finitely generated H); Proposition S (augmentation dichotomy, character covering by Z_a∪Z_b, class-sum vanishing with every met class of size ≥2); and the localization theorem (|A|=3 in a torsion-free group forces H=⟨A⟩ 2-generated torsion-free with Hom(H,Z)=0, H^{ab} finite, and a positive relation of length ≥5, hence no 3-element support for locally indicable G over any field). Provisional: Theorem L, Theorems M/N/O, Lemma Z, Corollary Z1, and the uncertainty bound under char F ∤ |H^{ab}|.

Note: the write to the canonical file workspace/problem.md was blocked by the runtime ('canonical research files are managed by Moonshine'); the statement was registered through the assess_problem_quality payload with set_as_active=true.

Source refs:
- `sessions/session-7f6ee9a107/turns/round-a86581042b0a.json.gz`
- `sessions/session-7f6ee9a107/messages.jsonl`
- `sessions/session-7f6ee9a107/tool_events.jsonl`

## 2026-10-20T06:14:50Z UTC / rec-c1d6814793d4e7e3 / problem

Title: Amended active target (F3), reduction-free: 3-element supports over flat hulls

Supersedes the (F3) registration that carried the 'canonical reduction to the flat class' as a claimed device. The question is unchanged in substance; the reduction claim is struck and replaced by explicitly listed necessary conditions.

Target. Let F be a field and H a flat group, meaning H is finitely generated and Hom(H,Z)=0 (equivalently H^ab is finite, with finite generation made part of the definition). Prove that F[H] admits no zero-divisor pair 0≠α,β with αβ=0 and |supp α|=3. Ranked acceptable resolutions retained: (a) exclusion for every flat torsion-free H; (b) construction of an explicit flat torsion-free H with a 3-element-support zero divisor (a counterexample to (K)); (c) classification of the flat hulls actually arising from a zero-divisor configuration into an explicitly described strictly smaller family via the permitted devices (support in a coset of a subgroup with domain group ring; skew Laurent extension of a domain; H cyclic/poly-Z; H locally indicable, orderable or unique-product).

Verified necessary conditions, to be used as conditions and not as reductions: (i) supp(a) lies in a single coset of K(H)=⋂_{ψ∈Hom(H,Z)} ker ψ inside H (Theorem R(3)); (ii) when |A|=3, every character of the hull has all three of its values on A equal (max and min each attained at least twice), hence A⊆a_1 ker φ for each φ (Lemma T); (iii) in the flat case H^ab is finite and there is a nontrivial positive word relation of length ≥5 in the two generators (localization theorem); (iv) Proposition S applies: augmentation dichotomy, character covering by Z_a∪Z_b with disjointness off Z_a, and class-sum vanishing with every met H^ab-class of size ≥2.

Sharpest sub-target unchanged: |B|=6 with multiplicity profile (t,s)∈{(2,6),(0,9)}, the only profiles surviving t≤|B|(|B|−4)/3 and 3t+2s=3|B| once |B|≤5 is closed.

Acceptance criteria and non-goals: only complete standalone statements with explicit hypotheses (field vs domain, finite nonempty support, nonzero coefficients, finite generation, characteristic restrictions) passing verify_overall(scope='intermediate'); no claim of resolving (K); no Kemperman-type bound except as a labelled conjecture; no Fourier/uncertainty conclusions without char F∤|H^ab|.

Bookkeeping: the previously recorded assess_problem_quality pass was obtained on the statement containing the retracted reduction; it stands for the flat-class question but must not be cited as endorsing that reduction. A fresh design-stage judgement on the amended wording is an option for a later turn.

Source refs:
- `sessions/session-7f6ee9a107/turns/round-04d070b594d5.json.gz`
- `sessions/session-7f6ee9a107/messages.jsonl`
- `sessions/session-7f6ee9a107/tool_events.jsonl`

## 2026-10-20T06:29:14Z UTC / rec-b43c045ac9877fdb / problem

Title: Active target revised again: the |A|=3 branch is not reduced to flat hulls; only K(G)-descent survives

Revision of the active scope for the 3-element-support branch, superseding the earlier (F3) registration whose target was '3-element supports over flat hulls' (H finitely generated, Hom(H,Z)=0). The turn withdraws the narrowing: the assertion 'if |A|=3 then the hull <A> is flat, i.e. Hom(<A>,Z)=0' is false as stated, so the |A|=3 problem is not equivalent to its flat class and the flat-class restriction was an unjustified narrowing rather than an honest residual.

Corrected honest scope after this turn: for torsion-free G, F a field, 0≠a,b∈F[G] with ab=0 and |A|=3, all that follows unconditionally from the character argument is that every homomorphism γ:G→Z is constant on A, equivalently A⊆a_1K(G) with K(G)=⋂_{γ∈Hom(G,Z)}ker γ; the witness then transfers to K(G) with support exactly 3, and K(G) has infinite index in G when Hom(G,Z)≠0. No argument is known that makes this descent terminate at a flat group, and the flat class remains the hardest cell rather than the canonical target.

Remaining unconditional exclusions for support size 3: (i) supports contained in a coset of a subgroup with domain group ring (Theorem H); (ii) |B|≤5 in torsion-free groups (Theorems M/N/O and the (3,5) residual closure, provisional); (iii) the block-algebra constraints of the verified Lemma C, with |B|=6 profiles (t,s)=(2,6),(0,9) still open. (K) remains open and no project-level result is claimed.

Next action recorded: submit the corrected character-constancy claim (see the separate record) for verify_overall(scope='intermediate'), since it is short and self-contained and repairs the mis-stated RED′.

Source refs:
- `sessions/session-7f6ee9a107/turns/round-b0023d0731f1.json.gz`
- `sessions/session-7f6ee9a107/messages.jsonl`
- `sessions/session-7f6ee9a107/tool_events.jsonl`

## 2026-10-20T07:06:54Z UTC / rec-42b49ddfdd8d6d48 / problem

Title: Open problem isolated at close: flat hull with a 3-element support

At the close of the line the residual open question is stated as: does there exist a finitely generated torsion-free group H with Hom(H,Z)=0 such that F[H] has a zero divisor with a 3-element support? The final ledger argues this is the honest residual because exact-support-preserving descent transfers a witness, with support size unchanged, into ker φ for any character φ when A⊆x0 ker φ; the flat class has no characters, and none of the available devices (orderability, heights, poly-Z strata, unique products, cyclic-coset exclusions) enters it. The turn explicitly states that Kaplansky's zero-divisor conjecture for torsion-free groups remains open and that the project resolves neither it nor the 3-element-support case. It also notes that character constancy on a 3-element support does not imply flatness of the hull.

Source refs:
- `sessions/session-7f6ee9a107/turns/round-1b47165cc3b6.json.gz`
- `sessions/session-7f6ee9a107/messages.jsonl`
- `sessions/session-7f6ee9a107/tool_events.jsonl`

## 2026-10-21T05:43:08Z UTC / rec-37cc75d9da72ec34 / problem

Title: Current active problem at log close: flat-hull 3-element-support zero divisor question

At the close of the recorded line (workspace/problem.md last update), the active residual question is whether there exists a finitely generated torsion-free group H with Hom(H,Z)=0 such that F[H] has a zero divisor with a 3-element support. The note records that exact-support-preserving descent transfers a witness, with support size unchanged, into ker φ for any character φ when A⊆x0 ker φ; the flat class has no characters, and none of the available devices (orderability, heights, poly-Z strata, unique products, cyclic-coset exclusions) enters it. It explicitly states that Kaplansky's zero-divisor conjecture for torsion-free groups remains open and that the project resolves neither it nor the 3-element-support case. It also notes that character constancy on a 3-element support does not imply flatness of the hull. Earlier P1–P6 and (F3) flat-class equivalence registrations were revised or retracted.

Source refs:
- `sessions/session-b31bfe382f/turns/round-a73cec58a063.json.gz`
- `sessions/session-b31bfe382f/messages.jsonl`
- `sessions/session-b31bfe382f/tool_events.jsonl`

## 2026-11-13T15:41:17Z UTC / rec-17c5cfcb32de1109 / problem

Title: Registered active residual target: flat hulls with a 3-element-support zero divisor

The currently registered active target, as recorded in workspace/problem.md at the close of the logged line (last update 2026-10-21T05:43:08Z), is the residual flat-class question: does there exist a finitely generated torsion-free group H with Hom(H,Z)=0 (equivalently H^ab finite, with finite generation part of the definition) such that F[H], over a field F, has a zero-divisor pair 0 ≠ α,β with αβ=0 and |supp α|=3. The recorded justification for treating this as the residual is exact-support-preserving descent: for any character φ, if the 3-element support satisfies A ⊆ x0 ker φ, the witness transfers with support size unchanged into ker φ; the flat class has no characters, and none of the available devices (orderability, height/character methods, poly-Z strata, unique products, cyclic-coset exclusions) enters it. The note also records the caveat that character constancy on a 3-element support does not imply flatness of the hull. Earlier P1–P6 and the (F3) flat-class-equivalence registrations were revised or retracted. Kaplansky's zero-divisor conjecture (K) remains open, and the project resolves neither (K) nor the 3-element-support case. The registered ranked resolutions are: (a) exclusion for every flat torsion-free H (or every flat H arising from a zero-divisor configuration); (b) construction of an explicit flat torsion-free H with a 3-element-support zero divisor; (c) classification of the flat hulls arising from a zero-divisor configuration into a strictly smaller explicitly described family via the permitted devices (support in a coset of a subgroup with domain group ring; skew Laurent extension of a domain; cyclic/poly-Z; locally indicable, orderable, or unique-product). Sharpest sub-target remains |B|=6 with profiles (t,s)=(2,6) and (0,9).

Source refs:
- `sessions/session-dba4549a55/turns/round-bf807663fede.json.gz`
- `sessions/session-dba4549a55/messages.jsonl`
- `sessions/session-dba4549a55/tool_events.jsonl`

## 2026-11-13T16:04:29Z UTC / rec-4021cd58c5a24e27 / problem

Title: Active target narrowed to a proper flat 2-generated quotient of G_{uv^2uv}

The turn narrows the length-5 window of the |A|=3 support problem to a single quotient-existence question. Using BOTTOM, SUB(e) and ABSHADOW, the remaining target is: does there exist a 2-generated torsion-free group H with Hom(H,Z)=0 that is a proper quotient of the one-relator group G_w = <u,v | w>, where w=uv^2uv has content (2,3)? Equivalently, can a quotient kill the Z-character of G_w while staying 2-generated and torsion-free? Context: both content-(2,3) shapes u^2v^3 and uv^2uv have G_w^ab ≅ Z, and G_w is torsion-free by Magnus because the relator has length 5 and is not a proper power. The adjacent shape u^3v^2 additionally forces z=u^2 central infinite cyclic, H^ab ≅ Z/n with n odd, and H a central extension of an infinite quotient Q of C_2*C_3. This is a problem revision and an active target, not a verified result; (K) remains open.

Source refs:
- `sessions/session-dba4549a55/turns/round-a1b39e5f6d44.json.gz`
- `sessions/session-dba4549a55/messages.jsonl`
- `sessions/session-dba4549a55/tool_events.jsonl`

## 2026-11-19T04:33:27Z UTC / rec-79c171a4e8c6f905 / problem

Title: Active target after 2026-11-19 reconciliation: flat-class 3-element-support question

Re-orientation read of the canonical files confirms that the registered active target remains the flat-class 3-element-support question. Setting: F a field, H a finitely generated torsion-free group with Hom(H,Z)=0, equivalently H^ab finite, with finite generation part of the definition. Target: prove that F[H] admits no zero-divisor pair 0 != alpha, beta with alpha beta = 0 and |supp(alpha)| = 3. Ranked acceptable resolutions are: (a) exclusion for every flat torsion-free H, or for every flat H arising from a zero-divisor configuration; (b) construction of an explicit flat torsion-free H with a 3-element-support zero divisor, giving a counterexample to (K); (c) classification of the flat hulls actually arising from a zero-divisor configuration into a strictly smaller explicitly described family via the permitted devices: support in a coset of a subgroup with domain group ring; skew Laurent extension of a domain; H cyclic or poly-Z; H locally indicable, orderable, or unique-product. The sharpest registered sub-target remains |B|=6 with multiplicity profiles (t,s)=(2,6) and (0,9), where t counts size-3 blocks and s counts size-2 blocks. The surrounding ledger records that (K), the Kaplansky zero-divisor conjecture for torsion-free groups, remains open and that no project-level result exists. Additional open gaps at k=5, content (2,3): the adjacent shape w=u^2 v^3 is reduced by CENTRAL to a central-extension existence question, while the separated shape w=u v^2 u v is the honest remaining gap; both are quotient-existence questions for 2-generated torsion-free H with Hom(H,Z)=0 that is a proper quotient of G_w = <u,v | w>, where G_w^ab is isomorphic to Z and G_w is torsion-free by Magnus because the relator has length 5 and is not a proper power. The adjacent shape u^3 v^2 additionally forces z=u^2 central infinite cyclic, H^ab isomorphic to Z/n with n odd, and H a central extension of an infinite quotient Q of C_2 * C_3.

Source refs:
- `sessions/session-d0d59343da/turns/round-ea57ffbfc924.json.gz`
- `sessions/session-d0d59343da/messages.jsonl`
- `sessions/session-d0d59343da/tool_events.jsonl`

## 2026-11-19T05:01:06Z UTC / rec-371b71731c185ff7 / problem

Title: Residual k=5 content-(2,3) target narrowed to quotients of the trefoil group ⟨u,v | u²v³⟩

Refined residual target for the 3-element-support branch after this turn's classification. Setting: F a field with char F ≠ 2, G torsion-free, 0≠a,b∈F[G] with ab=0, |supp(a)|=3, and the residual shape in which the support lies in a length-5 relation of content (2,3) (two letters of one kind, three of the other), so that H=⟨supp a⟩ is a quotient of a two-generator one-relator group ⟨u,v | w⟩ with w of length 5 and content (2,3). By the verified relator classification, w is conjugate to exactly one of u²v³ or uv²uv; the second gives H a quotient of ℤ, hence H is ℤ or finite cyclic, and neither can support the witness (the first has nonzero characters, the second is not torsion-free unless trivial). Therefore the residual cell is exactly one group: H a quotient of B₃ = ⟨u,v | u²v³⟩ (trefoil group, also ⟨x,y | x²=y³⟩) with z := u² = v⁻³ central of infinite order in the nontrivial torsion-free case, and Q = H/⟨z⟩ infinite, generated by elements of order exactly 2 and 3 (so Q is a quotient of C₂*C₃ = PSL₂(ℤ)). The sharpest open question recorded in the turn: does ⟨u,v | u²v³⟩ admit a torsion-free quotient H ≠ 1 with H^ab finite (equivalently Hom(H,ℤ)=0, for H finitely generated) that carries a zero-divisor pair with a 3-element support? The turn states plainly that no project-level result is obtained, that Kaplansky's conjecture (K) remains open, and that verify_overall(scope="final") is not applicable.

Source refs:
- `sessions/session-d0d59343da/turns/round-0d7a140c35f9.json.gz`
- `sessions/session-d0d59343da/messages.jsonl`
- `sessions/session-d0d59343da/tool_events.jsonl`

## 2026-11-19T05:14:19Z UTC / rec-c8992aede1a848a4 / problem

Title: Revised residual target: domain-ness of F[H] for closed aspherical Seifert fibered 3-manifold groups over S²(2,3,n)

Active target revised after the Seifert construction. The residual cell for a 3-element support cannot be closed by a group-theoretic emptiness argument. Given earlier verified SEP (⟨u,v|uv²uv⟩≅Z) and the k=5 content-(2,3) relator classification (a positive word w is conjugate to exactly one of u²v³ and uv²uv), the separated branch is retired and any residual hull H must be a quotient of T=⟨u,v|u²v³⟩. The sharpened target is: determine whether F[H] is a domain for H a closed aspherical Seifert fibered 3-manifold group over S²(2,3,n), n≥6, with Euler number e≠0 (equivalently H=H_{n,m} or a quotient in the same Seifert class). This is a group-algebra domain-ness question for an infinite torsion-free group with finite abelianization, not a question of existence of such H. Background: H_{n,m} exists for all n≥6, 1≤m≤n−1, with H^ab≅Z/(n+6m), so the class is nonempty. Kaplansky's conjecture (K) remains open; the 3-element-support case remains open.

Source refs:
- `sessions/session-d0d59343da/turns/round-4df52cdc5b02.json.gz`
- `sessions/session-d0d59343da/messages.jsonl`
- `sessions/session-d0d59343da/tool_events.jsonl`

## 2026-11-19T05:15:59Z UTC / rec-e6ff516da6ab0515 / problem

Title: Residual target: group algebra of Seifert fibered 3-manifold groups over S²(2,3,n)

Residual target in final form. After the relator classification and the failed Dehn-filling obstruction, no group-theoretic emptiness argument is available for the k=5 content-(2,3) cell. The remaining question is a group-algebra statement: for H a closed aspherical Seifert fibered 3-manifold group over S²(2,3,n) with n≥6 and e≠0 — equivalently H=H_{n,m} as above, with H torsion-free, H^ab finite, Hom(H,ℤ)=0, and H/⟨z⟩=Δ(2,3,n) — is F[H] a domain? Equivalently, does F[H_{n,m}] admit 0≠α,β with αβ=0 and |supp α|=3? The positive-relation lemma gives no contradiction here because H_{n,m} is defined by the positive relations u²v³ and (uv)ⁿu^{2m}; and since Hom(H,ℤ)=0, the character-constancy machinery degenerates (K(G)=G). Thus every former device (coset decomposition, skew-Laurent normal forms, indicability, orderability) must be re-aimed at the group algebra itself or retired. This is a revision of the active target, not a claim of resolution; Kaplansky's conjecture remains open.

Source refs:
- `sessions/session-d0d59343da/turns/round-43f7a9dac301.json.gz`
- `sessions/session-d0d59343da/messages.jsonl`
- `sessions/session-d0d59343da/tool_events.jsonl`

## 2026-11-19T05:16:51Z UTC / rec-5396e2a913a17787 / problem

Title: Residual target (final form): domain-ness of group algebras of Seifert fibered 3-manifold groups over S²(2,3,n)

Refined active target after the 3-element-support programme is pushed to its residual cell. Setting: closed aspherical Seifert fibered 3-manifolds M_{n,m} over S²(2,3,n) with orbifold Euler characteristic χ_orb = −1/6 + 1/n ≤ 0 for n ≥ 6, Euler number e ≠ 0, and group presentations H_{n,m} = ⟨u, v | u²v³ = 1, (uv)ⁿu^{2m} = 1⟩, n ≥ 6, 1 ≤ m ≤ n−1. Residual question, stated purely as a group-algebra problem: is F[H] a domain for such H, i.e. does F[H_{n,m}] admit 0 ≠ α, β with αβ = 0 and |supp α| = 3? Equivalently: is there a zero-divisor pair with a 3-element support in F[H_{n,m}] over a field F? Prior reductions fixing the scope: the k = 5, content-(2,3) separated branch is retired by the verified relator classification and the SEP computation, so the only surviving cell consists of quotients of T = ⟨u, v | u²v³⟩ of the above Seifert-fibered form. The positive-relation lemma gives no contradiction here because H_{n,m} is defined by positive relations, and the character-constancy/height machinery degenerates because H_{n,m}^ab ≅ ℤ/(n+6m) is finite, hence Hom(H_{n,m}, ℤ) = 0. The turn states explicitly that no group-theoretic emptiness argument can close this branch; every device formerly aimed at emptiness (coset decomposition, skew-Laurent normal forms, indicability, orderability) must be re-aimed at the group algebra or retired. Kaplansky's conjecture (K) remains open; this is a narrowed active sub-target, not a project-level result.

Source refs:
- `sessions/session-d0d59343da/turns/round-54ef356ec841.json.gz`
- `sessions/session-d0d59343da/messages.jsonl`
- `sessions/session-d0d59343da/tool_events.jsonl`

## 2026-11-19T05:18:50Z UTC / rec-65d5836ad0fea662 / problem

Title: Sharpened residual target: domain-ness of F[H_{n,m}] for n ≥ 7

Amended active sub-target recorded after the existence of H_{n,m}. For n ≥ 7 and 1 ≤ m ≤ n−1, determine whether F[H_{n,m}] is a domain, where H_{n,m} = ⟨u,v | u²v³ = 1, (uv)ⁿu^{2m} = 1⟩. Equivalently: does F[H_{n,m}] admit nonzero α,β with αβ = 0? The project's sharper probe is whether such a zero-divisor pair can be chosen with |supp α| = 3. The support bound is now secondary: if F[H_{n,m}] is a domain there is nothing to find, and if it is not a domain, a witness need not a priori have support 3. The positive-relation lemma gives nothing here because the defining relations are positive, and character-constancy degenerates because Hom(H,ℤ) = 0, so K(G) = G. The honest open problem is therefore domain-ness at n ≥ 7, with support 3 as the sharper probe. Kaplansky's conjecture remains open; this is a sub-target, not a project-level result.

Source refs:
- `sessions/session-d0d59343da/turns/round-2c97bba5709c.json.gz`
- `sessions/session-d0d59343da/messages.jsonl`
- `sessions/session-d0d59343da/tool_events.jsonl`

## 2026-11-19T05:20:19Z UTC / rec-5e309cfed54ae659 / problem

Title: Reformulated residual target: domain group algebras for SL₂~ Seifert groups over S²(2,3,n), n ≥ 7, e ≠ 0

The residual cell of the project has been reformulated ring-theoretically. Target question: for n ≥ 7 and 1 ≤ m ≤ n−1, is F[H_{n,m}] a domain, where H_{n,m} = ⟨u,v | u²v³, (uv)ⁿu^{2m}⟩ is the torsion-free Seifert fibered group over S²(2,3,n) (χ_orb = −1/6+1/n < 0, Euler number e = 1/6+m/n ≠ 0, SL₂~ geometry, H_{n,m}^ab ≅ Z/(n+6m) finite, hence not indicable)? Equivalent framing: H_{n,m} virtually contains H' = π₁ of an orientable circle bundle over a closed surface Σ_g with nonzero Euler number, 1 → Z → H' → π₁(Σ_g) → 1.

Acceptable resolutions, ranked: (a) prove F[H_{n,m}] is a domain for every such (n,m) (this would show the trefoil-quotient residual class carries no zero divisors); (b) exhibit explicit F, n, m and explicit nonzero a,b ∈ F[H_{n,m}] with ab = 0, which would be a counterexample to Kaplansky's conjecture for a torsion-free group; (c) reduce the class to a strictly smaller explicitly described family by a proved and verified device.

Disallowed inferences, recorded as constraints: drawing conclusions from quotienting to Δ(2,3,n) (has torsion), from left-orderability alone (no bi-order, no indicability), from flat-manifold/Bieberbach input at n = 6 (Nil, not E³), or from finite-index transfer in the wrong direction.

Status: this is a revised research target, not a result. Kaplansky's zero-divisor conjecture for torsion-free groups remains open, the earlier |A|=3 support-analysis branch is untouched by this reformulation, and no final verification has been run.

Source refs:
- `sessions/session-d0d59343da/turns/round-8e469bcc6686.json.gz`
- `sessions/session-d0d59343da/messages.jsonl`
- `sessions/session-d0d59343da/tool_events.jsonl`

## 2026-11-19T05:22:13Z UTC / rec-7816adf301a5d6cc / problem

Title: Sharpened residual target: non-left-orderable torsion-free quotient of the trefoil with finite abelianization

Revision of the active residual target after Corollary O (left-orderable implies domain). Since any left-orderable H has F[H] a domain and therefore no zero divisor of any support size, the residual support-3 witness must be non-left-orderable. The revised target is therefore:

Find or exclude H satisfying: H torsion-free; H^{ab} finite; H is a quotient of T = ⟨u,v | u²v³⟩; H is not left-orderable; and there exist 0 ≠ α, β ∈ F[H] with αβ = 0 and |supp α| = 3.

Equivalent negative form: prove that every torsion-free quotient H of T with finite abelianization that could carry such a zero divisor is left-orderable (or otherwise has a domain group ring).

The problem splits into two explicit sub-questions:
1. Existence gate: do non-left-orderable torsion-free quotients of T with finite abelianization exist at all? This is a purely group-theoretic question and is now the operative bottleneck.
2. Ring question: if such H exist, does any of them admit a zero-divisor pair 0 ≠ α, β with αβ = 0 and |supp α| = 3?

Recorded notes: T itself is left-orderable (it is a knot group, b₁ = 1), but quotients of left-orderable groups need not be left-orderable, so the class in question is not obviously empty. The previously studied explicit family H_{n,m} is now excluded as a source of witnesses (n = 6 unconditionally via elementary amenability; n ≥ 7 conditionally via Boyer–Rolfsen–Wiest left-orderability). Kaplansky's conjecture remains open and this revision is not a project-level result.

Source refs:
- `sessions/session-d0d59343da/turns/round-c518434d75c3.json.gz`
- `sessions/session-d0d59343da/messages.jsonl`
- `sessions/session-d0d59343da/tool_events.jsonl`

## 2026-11-19T05:28:17Z UTC / rec-882be08c80232d8f / problem

Title: Active residual target after H_{n,m} construction: is F[H_{7,1}] a domain?

The current active target is the surviving 3-element-support cell: determine whether the explicit torsion-free group H_{7,1} = <u,v | u^2 v^3 = 1, (uv)^7 u^2 = 1> has a domain group algebra over a field, equivalently whether F[H_{7,1}] admits a zero-divisor pair with |supp alpha| = 3. H_{7,1} is the n=7, m=1 member of H_{n,m} = <u,v | u^2 v^3 = 1, (uv)^n u^{2m} = 1> (n >= 6, 1 <= m <= n-1), which is finitely generated, torsion-free, has Hom(H_{n,m},Z)=0 (H_{n,m}^ab ≅ Z/(n+6m), so H_{7,1}^ab ≅ Z/13), and is a quotient of T = <u,v | u^2 v^3>. Thus the residual cell is non-vacuous at group level. H_{6,m} is separately cleared by KLM, so n >= 7 remains. An assess_problem_quality review of the amended statement is still owed. Kaplansky's conjecture (K) remains open; no final verification has passed.

Source refs:
- `sessions/session-d0d59343da/turns/round-3a9a582f8e2e.json.gz`
- `sessions/session-d0d59343da/messages.jsonl`
- `sessions/session-d0d59343da/tool_events.jsonl`

## 2026-11-19T05:29:45Z UTC / rec-b283937bdec8f620 / problem

Title: Sharpened residual target: torsion-free quotients of the trefoil group and the family H_{n,m}

After consolidation, the active 3-element-support cell is: F a field, G torsion-free, 0≠a,b∈F[G], ab=0, |supp(a)|=3, and the residual hull H=⟨supp(a)⟩ is a torsion-free quotient of T=⟨u,v | u²v³⟩ with H^ab finite (equivalently Hom(H,Z)=0). The concrete family is H_{n,m}=π₁(M_{n,m}) for n≥6, 1≤m≤n−1, with H_{n,m}^ab ≅ Z/(n+6m) and Hom(H_{n,m},Z)=0; the canonical test case is H_{7,1}, with H_{7,1}^ab ≅ Z/13. Main question: is F[H_{n,m}] a domain, and can the residual cell contain a 3-element-support zero divisor? The turn does not resolve this. Non-goals: no claim of resolving Kaplansky's conjecture; no use of an unverified Atiyah-conjecture route until checked against the literature.

Source refs:
- `sessions/session-d0d59343da/turns/round-2e98d0dd9498.json.gz`
- `sessions/session-d0d59343da/messages.jsonl`
- `sessions/session-d0d59343da/tool_events.jsonl`

## 2026-11-19T05:31:53Z UTC / rec-6055f1a6ec7a7d65 / problem

Title: Residual 3-support cell localized to F[H_{7,1}]

The project remains on Kaplansky's zero-divisor conjecture for torsion-free groups: (K) is open and no project-level theorem is available; verify_overall(scope='final') is explicitly not called. Using the standing verified package PAR/SUB/CENTRAL and the turn's settled SEP and length-5 relator classification, the |A|=3 branch is localized as follows. The residual group shape is H torsion-free, finitely generated, H^ab finite, and H a quotient of T=<u,v | u^2 v^3>. The blocking question is whether F[H_{7,1}] is a domain, where H_{7,1}=<u,v | u^2 v^3, (uv)^7 u^2> (so n=7, m=1 in H_{n,m}); provisionally H_{7,1} is torsion-free with H_{7,1}^ab ≅ Z/13. A zero-divisor pair 0≠α,β in F[H_{7,1}] with |supp α|=3 would be a counterexample to (K); a proof that F[H_{7,1}] is a domain would close the residual 3-support cell. Acceptance is a standalone theorem or an explicit witness; no final result is claimed.

Source refs:
- `sessions/session-d0d59343da/turns/round-3af3da831062.json.gz`
- `sessions/session-d0d59343da/messages.jsonl`
- `sessions/session-d0d59343da/tool_events.jsonl`

## 2026-12-10T07:00:08Z UTC / rec-6dc9057d74327720 / problem

Title: Registered active target: flat-class 3-element-support question, refined to the H_{n,m} family (canonical probe H_{7,1})

Active target as it stands in the canonical problem file (re-orientation read this turn; supersedes the P1–P6 program and both (F3) registrations, which were revised or retracted).

Setting. F a field; H a finitely generated torsion-free group with Hom(H,Z)=0, equivalently H^ab finite, with finite generation explicitly part of the definition. Target: prove that F[H] admits no zero-divisor pair 0≠α,β with αβ=0 and |supp α|=3.

Ranked acceptable resolutions. (a) Exclusion for every flat torsion-free H, or for every flat H arising from a zero-divisor configuration. (b) Construction of an explicit flat torsion-free H with a 3-element-support zero divisor (a counterexample to (K)). (c) Classification of the flat hulls actually arising from a zero-divisor configuration into a strictly smaller explicit family via the permitted devices only: support in a coset of a subgroup with domain group ring; skew Laurent extension of a domain; H cyclic or poly-Z; H locally indicable, orderable, or unique-product.

Refinement recorded in the same file. The k=5 content-(2,3) relator classification retires the separated shape (w=uv²uv gives G_w ≅ Z), so every residual hull is a quotient of T=⟨u,v | u²v³⟩. Since no group-theoretic emptiness argument survives ('no Dehn-filling obstruction'), the question becomes a group-algebra domain-ness statement for the explicit family H_{n,m}=⟨u,v | u²v³=1, (uv)ⁿu^{2m}=1⟩, n≥6, 1≤m≤n−1, the closed aspherical Seifert fibered group over S²(2,3,n) with χ_orb=−1/6+1/n≤0, Euler number e≠0, H_{n,m}^ab ≅ Z/(n+6m) (so Hom=0). n=6 is cleared unconditionally (Nil geometry, virtually nilpotent/elementary amenable, KLM); n≥7 is open; the canonical test case is H_{7,1} with H_{7,1}^ab ≅ Z/13. Support 3 is now the sharper probe rather than the primary question.

Disallowed inferences recorded as constraints: no conclusion from quotienting to Δ(2,3,n) (which has torsion); none from left-orderability alone framed as bi-orderability or indicability; none from flat-manifold/Bieberbach input at n=6 (Nil, not E³); none from finite-index transfer in the wrong direction.

Status: (K), Kaplansky's zero-divisor conjecture for torsion-free groups, remains open; the project resolves neither (K) nor the 3-element-support case; no project-level result exists. An assess_problem_quality review of the amended statement is still owed.

Source refs:
- `sessions/session-a4f722aac8/turns/round-23109000f3c8.json.gz`
- `sessions/session-a4f722aac8/messages.jsonl`
- `sessions/session-a4f722aac8/tool_events.jsonl`

## 2026-12-10T08:24:37Z UTC / rec-6a6a5fee84ddb16c / problem

Title: Current active target: domain-ness of F[H_{n,m}] and the 3-element-support probe

The canonical problem file registers the current active target after earlier P1–P6 and (F3) formulations were revised or retracted. General setting: F is a field; H is a finitely generated torsion-free group with Hom(H,Z)=0, equivalently H^ab finite, with finite generation explicitly part of the definition. The flat-class formulation asks whether F[H] admits a zero-divisor pair 0≠α,β with αβ=0 and |supp α|=3. Ranked acceptable resolutions: (a) exclusion for every flat torsion-free H, or every flat H arising from a zero-divisor configuration; (b) construction of an explicit flat torsion-free H with a 3-element-support zero divisor, giving a counterexample to Kaplansky's conjecture (K); (c) classification of flat hulls arising from a zero-divisor configuration into a strictly smaller explicit family using only permitted devices: support in a coset of a subgroup with domain group ring; skew Laurent extension of a domain; H cyclic or poly-Z; H locally indicable, orderable, or unique-product. The problem file then records a refinement: the k=5 content-(2,3) relator classification retires the separated shape w=uv²uv because G_w≅Z, so every residual hull is a quotient of T=⟨u,v | u²v³⟩. Since no group-theoretic emptiness argument survives, the question becomes a group-algebra domain-ness statement for the explicit family H_{n,m}=⟨u,v | u²v³=1, (uv)^n u^{2m}=1⟩, n≥6, 1≤m≤n−1, the closed aspherical Seifert fibered group over S²(2,3,n), with χ_orb=−1/6+1/n≤0, Euler number e≠0, and H_{n,m}^ab≅Z/(n+6m), hence Hom(H_{n,m},Z)=0. The case n=6 is cleared unconditionally via Nil geometry, virtual nilpotency/elementary amenability, and KLM; n≥7 is open; the canonical test case is H_{7,1}=⟨u,v | u²v³=1, (uv)^7u²=1⟩ with H_{7,1}^ab≅Z/13. Support size 3 is now the sharper probe rather than the primary question. Disallowed inferences recorded: no conclusion from quotienting to Δ(2,3,n), which has torsion; none from left-orderability alone framed as bi-orderability or indicability; none from flat-manifold/Bieberbach input at n=6, since the geometry is Nil rather than E³; none from finite-index transfer in the wrong direction. Status: (K), the Kaplansky zero-divisor conjecture for torsion-free groups, remains open; the project resolves neither (K) nor the 3-element-support case; no project-level result exists; an assess_problem_quality review of the amended statement is still owed.

Source refs:
- `sessions/session-25fbe08923/turns/round-384f7794c163.json.gz`
- `sessions/session-25fbe08923/messages.jsonl`
- `sessions/session-25fbe08923/tool_events.jsonl`

## 2026-12-10T08:33:34Z UTC / rec-f8e434c4dadac1dd / problem

Title: Active target: 3-element-support branch and residual Seifert-fibered class

Kaplansky's zero-divisor conjecture (K) for torsion-free groups remains open; no project-level result exists and verify_overall(scope='final') is not warranted. The active sub-target is the 3-element-support branch: F a field, G torsion-free, 0≠a,b∈F[G] with ab=0, |supp(a)|=3, all coefficients nonzero. After the k=5 content-(2,3) relator classification, the separated shape w=uv²uv gives G_w≅Z and is retired, so every residual hull H=⟨supp a⟩ is a quotient of T=⟨u,v | u²v³⟩ (trefoil group, also ⟨x,y | x²=y³⟩). The concrete family is H_{n,m}=⟨u,v | u²v³=1, (uv)^n u^{2m}=1⟩, n≥6, 1≤m≤n−1, the closed aspherical Seifert fibered group over S²(2,3,n) with χ_orb=−1/6+1/n≤0, Euler number e≠0, and H_{n,m}^ab≅Z/(n+6m), so Hom(H_{n,m},Z)=0. The case n=6 is cleared unconditionally (Nil geometry, virtually nilpotent/elementary amenable, KLM); n≥7 is open; canonical test case H_{7,1}=⟨u,v | u²v³=1, (uv)^7u²=1⟩ with H_{7,1}^ab≅Z/13. After Theorem LO, the residual class is: H finitely generated torsion-free, H^ab finite, not left-orderable, a quotient of T=⟨u,v | u²v³⟩, carrying a positive relation of length ≥5, with F[H] admitting 0≠α,β, αβ=0, |supp α|=3. Ranked resolutions: (a) exclusion for every flat/non-left-orderable H; (b) construction of an explicit counterexample to (K); (c) classification into a strictly smaller explicit family. Disallowed inferences: no conclusion from quotienting to Δ(2,3,n) (which has torsion); none from left-orderability alone framed as bi-orderability/indicability; none from flat-manifold/Bieberbach input at n=6 (Nil, not E³); none from finite-index transfer in the wrong direction.

Source refs:
- `sessions/session-25fbe08923/turns/round-a89b54a1de18.json.gz`
- `sessions/session-25fbe08923/messages.jsonl`
- `sessions/session-25fbe08923/tool_events.jsonl`

## 2026-12-10T08:39:20Z UTC / rec-fe56dc53c3e0d616 / problem

Title: Residual support-3 target: reducedness of R_{n,m}=K*Δ(2,3,n) for the (2,3,n) central extension

Concrete setting for the residual 3-support cell of the Kaplansky zero-divisor problem (conjecture (K): G torsion-free ⇒ F[G] a domain; still open; no final project result).

Objects. F a field, z an indeterminate over F, K = F(z).
H = H_{n,m} = ⟨u, v | u²v³, (uv)ⁿ u^{2m}⟩, with the relators read as u²v³ = 1 and (uv)ⁿ u^{2m} = 1.
z := u² = v^{−3}; in H, z is central (u² = v^{−3} is a power of v, hence commutes with v, and obviously with u).
Δ(2,3,n) = ⟨u, v | u² = v³ = (uv)ⁿ = 1⟩ (the (2,3,n) triangle group; Fuchsian/hyperbolic for n ≥ 7).
Σ = ⟨z⟩; R_{n,m} := F[H][Σ^{−1}] ≅ K * Δ(2,3,n), a crossed product with coefficient field K = F(z), trivial action on K, and 2-cocycle given by the central extension 1 → ⟨z⟩ → H → Δ(2,3,n) → 1 (the cocycle depends on m through the extra relation).
Inside R: u² = z, v³ = z^{−1}, and t := uv satisfies tⁿ = z^{−m}.

Target. For n ≥ 7 and gcd(n,m) = 1 — the torsion-free regime, since by the previously verified TORS-GCD the group H has an element of order exactly gcd(n,m) — decide whether R_{n,m} is reduced. By RED-LOC (Lemma RED: prime + reduced ⇔ domain) together with Lemma Z (F[G] embeds in F[G][Σ^{−1}] for central infinite-order Σ) and Connell's primeness theorem, this is equivalent to deciding whether F[H] is a domain. Acceptable outcomes: (a) reducedness/exclusion for all coprime (n,m); (b) an explicit zero-divisor pair in some F[H_{n,m}] (a counterexample to (K) with 3-element support); (c) classification of the surviving hulls into a strictly smaller explicit family.

Why the target is hard: H^ab is finite for every coprime pair (see the abelianization record), so H is not indicable, and the classical criteria (left-orderability/Malcev–Neumann, Higman's locally indicable theorem, unique-product, Kropholler–Linnell–Moody elementary amenability) are unavailable as decisive tools on this group. Prior reductions (support ≥ 3 verified; support-2 ⇒ torsion; coset/free-module and character/level exclusions) have localized the residual obstruction exactly to this family.

Relationship to earlier statement: this refines the earlier (F3) 'flat class' formulation. Note that the equation of the support-3 problem with the flat class was earlier retracted (character constancy on a support does not imply vanishing on it), so this record is a narrowing of the research target, not a claim that the whole 3-support problem is equivalent to it.

Source refs:
- `sessions/session-25fbe08923/turns/round-9ddf2747e6f4.json.gz`
- `sessions/session-25fbe08923/messages.jsonl`
- `sessions/session-25fbe08923/tool_events.jsonl`

## 2026-12-10T08:41:00Z UTC / rec-6c369f4e7fd9ee02 / problem

Title: Residual target in the SL2~ branch: |A|=3, σ=−1, char F≠2, k=5, content (2,3)

The turn restates the current research target for the Kaplansky zero-divisor conjecture as a delimited residual case, not the general conjecture.

Residual target as recorded: ambient parameters |A| = 3, σ = −1, char F ≠ 2, k = 5, content (2,3); the hull H is a torsion-free quotient of the one-relator-type group ⟨u, v | w⟩ where w = uv²uv is the separated relator. This quotient question, rather than domain-ness of the presented group itself, is identified as the honest remaining gap, because domain-ness of a group ring does not descend to quotients.

Scope and status: Kaplansky's conjecture (K) remains open; no project-level result exists; `verify_overall(scope='final')` was not called and the turn explicitly states it must not be called yet. The SL2~ slice of the argument is reported as reduced to two named sub-targets, TW-FREE and RED-FIN-Q, defined in the companion research note. No claim from this turn may be cited as verified until the two `verify_overall(scope='intermediate')` calls are run.

Source refs:
- `sessions/session-25fbe08923/turns/round-ed8818c9e290.json.gz`
- `sessions/session-25fbe08923/messages.jsonl`
- `sessions/session-25fbe08923/tool_events.jsonl`

## 2026-12-10T08:48:40Z UTC / rec-4ee90bcc050f2eae / problem

Title: Revised active target after the retraction: surface-group crossed product (RED-SURF, RED-FIN-Q) and the twisted zero-divisor question for Δ

The reduction target is restated, replacing the invalid virtually-free reduction.

New structural setting: let Γ ⊴ Δ(2,3,n) be torsion-free of finite index (a closed surface group of genus g ≥ 2, torsion-free locally indicable with cd = 2, and with H₁(Γ) = ℤ^{2g}), S := K_t[Γ] the restricted twisted group algebra, Q := Δ/Γ finite. Then R = K_t[Δ] = S *_t Q is a crossed product, free of rank |Q| over S.

Targets now standing between us and reducedness of R (equivalently domain-ness of the relevant F[H]):

1. RED-SURF: is K_t[Γ_g] a domain for the restricted cocycle α|_Γ? Concrete obstruction recorded: by the universal coefficient sequence with K^× divisible and H₁ = ℤ^{2g}, Ext¹(ℤ^{2g},·) = 0, so H²(Γ_g, K^×) ≅ Hom(H₂(Γ_g,Z), K^×) = Hom(Z, K^×) = K^× ≠ 0. Hence α|_Γ need not be a coboundary and the TW-FREE trivialization strategy is unavailable. The untwisted case is classical (surface groups are torsion-free locally indicable, so Brodskii gives an Ore domain K[Γ]); whether the Brodskii-type theorem extends to crossed products must be surveyed, not assumed.
2. RED-FIN-Q: reducedness of a crossed product of a domain by a finite group Q, under the hypothesis that every finite subgroup of the ambient group has α-nondegenerate restriction (LOCAL-FIELD: cyclic finite subgroups, K[x]/(x^d − z^c) a field). This hypothesis is essential, per the Speiser counterexample K(x)*_σ ℤ/2 ≅ M₂(K(x²)).

Honest reframing: what remains is exactly the twisted zero-divisor question for the Fuchsian group Δ. It is sharply posed and its local theory is fully settled (all finite subgroups give fields), but it is an instance of the twisted conjecture, not obviously easier than the untwisted one, and it does not by itself yield the residual support-3 statement.

Unchanged status of the main target: Kaplansky's zero-divisor conjecture (K) remains open; no project-level result; no `verify_overall(scope='final')` call is warranted. The residual support-3 target is untouched by this branch: |A| = 3, σ = −1, char F ≠ 2, k = 5, content (2,3), separated relator w = uv²uv.

Bookkeeping to carry forward: the previous `assess_problem_quality` pass was obtained on a statement containing now-retracted material (the flatness equivalence), so the amended problem statement must be re-registered before being relied on.

Source refs:
- `sessions/session-25fbe08923/turns/round-2227ad9131f4.json.gz`
- `sessions/session-25fbe08923/messages.jsonl`
- `sessions/session-25fbe08923/tool_events.jsonl`

## 2026-12-10T08:55:59Z UTC / rec-712d19ad36ae2334 / problem

Title: Ledger residual target: k=5 content-(2,3) one-relator quotient

The content ledger identifies the residual cell as: σ=-1, char F≠2, k=5, content (2,3), with H a torsion-free quotient of a one-relator group <u,v|w> where w is a 5-letter positive word of content (2,3). There are two arrangements. (1) Adjacent, w=u^2v^3. By CENTRAL, H is a central extension of Q by infinite cyclic <z>, where Q is infinite, generated by elements of order exactly 2 and exactly 3, and Q^ab has exponent dividing 6. Since w=1 gives u^2=v^{-3}=z, the extension is pinned. The concrete open question is whether there exists a torsion-free quotient H of T=<u,v|u^2v^3> with H^ab finite. Dehn-filling intuition suggests no, but this is not proved and must not be asserted. An earlier claim that H/<c> is infinite dihedral-like or has an index-2 Z-by-Z subgroup is superseded: CENTRAL only says Q is infinite and generated by elements of order 2 and 3, not that Q is virtually cyclic. (2) Separated, w=uv^2uv, giving relation u v^2 u = v^{-1}. No central element is visible; this arrangement is untouched and is the honest remaining gap. Honest scope: PAR constrains only equal-modulus patterns (α,α,±α); in general coefficients the constraint is a1^k=(-1)^k a2^p a3^q, not a parity condition, so the content-(3,2) trefoil cell with arbitrary coefficients is not killed. The L4 hypothesis is still undischarged.

Source refs:
- `sessions/session-25fbe08923/turns/round-dea43fff0f88.json.gz`
- `sessions/session-25fbe08923/messages.jsonl`
- `sessions/session-25fbe08923/tool_events.jsonl`

## 2026-12-10T08:55:59Z UTC / rec-c68c4ef46e0248c6 / problem

Title: Problem.md restatement: finite-index surface subgroup and crossed-product targets

The latest update in `workspace/problem.md` restates the reduction target, replacing the invalid virtually-free reduction. New structural setting: let Γ⊴Δ(2,3,n) be torsion-free of finite index (a closed surface group of genus g≥2, torsion-free locally indicable with cd=2 and H_1(Γ)=Z^{2g}), S:=K_t[Γ] the restricted twisted group algebra, and Q:=Δ/Γ finite. Then R=K_t[Δ]=S *_t Q is a crossed product, free of rank |Q| over S. Two targets stand between this setting and reducedness of R: RED-SURF asks whether K_t[Γ_g] is a domain for the restricted cocycle α|_Γ; the untwisted case is classical via Brodskii (surface groups are torsion-free locally indicable, so K[Γ] is an Ore domain), but extension to crossed products must be surveyed, not assumed. RED-FIN-Q asks for reducedness of a crossed product of a domain by a finite group Q under the hypothesis that every finite subgroup of the ambient group has α-nondegenerate restriction (LOCAL-FIELD: cyclic finite subgroups give K[x]/(x^d-z^c) a field); this hypothesis is essential by the Speiser counterexample K(x)*_σ Z/2 ≅ M_2(K(x^2)). Honest reframing: what remains is the twisted zero-divisor question for the Fuchsian group Δ; its local theory is settled, but it is an instance of the twisted conjecture and does not by itself yield the residual support-3 statement. The residual support-3 target is recorded as untouched by this branch: |A|=3, σ=-1, char F≠2, k=5, content (2,3), separated relator w=uv^2uv. Bookkeeping: the previous `assess_problem_quality` pass was obtained on a statement containing now-retracted flatness-equivalence material, so the amended problem statement must be re-registered before being relied on. Kaplansky’s conjecture remains open; no project-level result.

Source refs:
- `sessions/session-25fbe08923/turns/round-dea43fff0f88.json.gz`
- `sessions/session-25fbe08923/messages.jsonl`
- `sessions/session-25fbe08923/tool_events.jsonl`

## 2026-12-10T08:57:48Z UTC / rec-2757fc2006fd4770 / problem

Title: Revised target: support/content side after closing the Seifert domain-ness branch

Kaplansky's zero-divisor conjecture (K) for torsion-free groups remains open; no project-level final result is claimed, and verify_overall(scope='final') was not called or warranted. The previous SL2~ domain-ness branch is closed. The residual target is now stated in support/content form: H is a torsion-free quotient H=T/<<r_1,...,r_s>> of the trefoil group T=<u,v | u^2v^3> with finite abelianization; by the content-(2,3) enumeration, the forced positive relation is exactly the adjacent word w=u^2v^3. The target is to decide whether F[H] admits a zero-divisor pair with |supp alpha|=3, equivalently to test the self-contained-cycle criterion against the verified |supp alpha|>=3 bound over cycle words of content (2,3). Retained verified machinery: PAR, SUB, CENTRAL, the |supp alpha|>=3 bound, and the self-contained-cycle criterion. FREI-ORDER is load-bearing for the positive case: u and v have infinite order and generate the domain Laurent subalgebras F[u^{±1}] and F[v^{±1}] inside F[H] for both relators. Domain-ness of F[H_{n,m}] is no longer treated as a project-provable lemma. Next technical target: a bounded computation over cycle words of content (2,3), where the 3-support pair must live or provably not live.

Source refs:
- `sessions/session-25fbe08923/turns/round-ac700c33886c.json.gz`
- `sessions/session-25fbe08923/messages.jsonl`
- `sessions/session-25fbe08923/tool_events.jsonl`

## 2026-12-15T06:23:35Z UTC / rec-4c5cea7bccd598fe / problem

Title: Active residual target: flat-class 3-element-support question and Seifert-fibered family H_{n,m}

The project studies Kaplansky's zero-divisor conjecture (K): for a torsion-free group G and a field F, F[G] is a domain. (K) remains open and no project-level result exists. The active residual target is the 3-element-support branch: F a field, G torsion-free, 0≠a,b∈F[G] with ab=0, |supp(a)|=3, all coefficients nonzero. After the k=5 content-(2,3) relator classification, the separated shape w=uv²uv gives G_w≅Z and is retired, so every residual hull H=⟨supp a⟩ is a quotient of T=⟨u,v | u²v³⟩ (trefoil group, also ⟨x,y | x²=y³⟩). The concrete family is H_{n,m}=⟨u,v | u²v³=1, (uv)ⁿu^{2m}=1⟩, n≥6, 1≤m≤n−1, the closed aspherical Seifert fibered group over S²(2,3,n) with χ_orb=−1/6+1/n≤0, Euler number e≠0, and H_{n,m}^ab≅Z/(n+6m), so Hom(H_{n,m},Z)=0. The case n=6 is cleared unconditionally (Nil geometry, virtually nilpotent/elementary amenable, KLM); n≥7 is open; the canonical test case is H_{7,1}=⟨u,v | u²v³=1, (uv)^7u²=1⟩ with H_{7,1}^ab≅Z/13. Support size 3 is now the sharper probe rather than the primary question. Disallowed inferences recorded: no conclusion from quotienting to Δ(2,3,n) (which has torsion); none from left-orderability alone framed as bi-orderability/indicability; none from flat-manifold/Bieberbach input at n=6 (Nil, not E³); none from finite-index transfer in the wrong direction. An assess_problem_quality review of the amended statement is still owed.

Source refs:
- `sessions/session-05f91f7d31/turns/round-027b8ab375a5.json.gz`
- `sessions/session-05f91f7d31/messages.jsonl`
- `sessions/session-05f91f7d31/tool_events.jsonl`

## 2026-12-15T09:20:05Z UTC / rec-3a24cf8e12449ec5 / problem

Title: Active target status: f.g. torsion-free H with finite abelianization and 3-element support

The active target remains: for a finitely generated torsion-free group H with H^ab finite, a field F, and nonzero α,β ∈ F[H] with αβ = 0, decide whether |supp α| = 3 is possible. The target remains open; no project-level result was obtained and verify_overall(scope="final") is not warranted. The abelian-kernel prime-3 cell is closed modulo the unread COR-FULL verdict; the non-abelian branch and the |Q| = 6 Type II doubly-uniform system (A = {0,1,2}, B = {0,1,3,4}) remain open.

Source refs:
- `sessions/session-05f91f7d31/turns/round-332ab49783d0.json.gz`
- `sessions/session-05f91f7d31/messages.jsonl`
- `sessions/session-05f91f7d31/tool_events.jsonl`

## 2026-12-17T03:32:13Z UTC / rec-93381fe82e695b8e / problem

Title: Active residual target: 3-element-support zero divisors in flat torsion-free groups

The project studies Kaplansky's zero-divisor conjecture (K): for a torsion-free group G and a field F, F[G] is a domain. (K) remains open and no project-level result exists. The active residual target is the 3-element-support branch: F a field, G torsion-free, 0≠a,b∈F[G] with ab=0, |supp(a)|=3, all coefficients nonzero. After the k=5 content-(2,3) relator classification, the separated shape w=uv²uv gives G_w≅Z and is retired, so every residual hull H=⟨supp a⟩ is a quotient of T=⟨u,v | u²v³⟩ (trefoil group, also ⟨x,y | x²=y³⟩). The concrete family is H_{n,m}=⟨u,v | u²v³=1, (uv)ⁿu^{2m}=1⟩, n≥6, 1≤m≤n−1, the closed aspherical Seifert fibered group over S²(2,3,n) with χ_orb=−1/6+1/n≤0, Euler number e≠0, and H_{n,m}^ab≅Z/(n+6m), so Hom(H_{n,m},Z)=0. The case n=6 is cleared unconditionally (Nil geometry, virtually nilpotent/elementary amenable, KLM); n≥7 is open; the canonical test case is H_{7,1}=⟨u,v | u²v³=1, (uv)^7u²=1⟩ with H_{7,1}^ab≅Z/13. Support size 3 is now the sharper probe rather than the primary question. Disallowed inferences recorded: no conclusion from quotienting to Δ(2,3,n) (which has torsion); none from left-orderability alone framed as bi-orderability/indicability; none from flat-manifold/Bieberbach input at n=6 (Nil, not E³); none from finite-index transfer in the wrong direction. An assess_problem_quality review of the amended statement is still owed.

Source refs:
- `sessions/session-3d50ae949c/turns/round-c949e6ff4bf5.json.gz`
- `sessions/session-3d50ae949c/messages.jsonl`
- `sessions/session-3d50ae949c/tool_events.jsonl`

## 2026-12-17T03:32:13Z UTC / rec-7fc9a5f8db385ea9 / problem

Title: Prime-3 cell formulation for the residual 3-support problem

Cell under study: K ⊴ H, H/K ≅ Z/3 generated by the coset of t, γ := t³ ∈ K with γ ≠ 1 (torsion-freeness), R = F[K] a domain, σ = conj(t) on R (so σ(γ)=γ and σ³ = conj(γ)). Write α = 1 + at + bt² with a = μh, b = νg monomial units (μ,ν ∈ F^×, h,g ∈ K), and β = β₀ + tβ₁ + t²β₂, βᵢ ∈ R, from the right-module decomposition F[H] = R ⊕ tR ⊕ t²R. The cell question is whether αβ = 0 forces β = 0. The abelian-kernel prime-3 cell is closed modulo the unread COR-FULL verdict; the non-abelian branch and the |Q|=6 Type II doubly-uniform system (A={0,1,2}, B={0,1,3,4}) remain open. The active target remains: for a finitely generated torsion-free group H with H^ab finite, a field F, and nonzero α,β ∈ F[H] with αβ = 0, decide whether |supp α| = 3 is possible. The target remains open; no project-level result was obtained and verify_overall(scope="final") is not warranted.

Source refs:
- `sessions/session-3d50ae949c/turns/round-c949e6ff4bf5.json.gz`
- `sessions/session-3d50ae949c/messages.jsonl`
- `sessions/session-3d50ae949c/tool_events.jsonl`

## 2026-12-17T04:15:29Z UTC / rec-1947a8ed2c6d9c96 / problem

Title: Active residual target: 3-element-support zero divisors in the prime-3 abelian-kernel cell

Kaplansky's zero-divisor conjecture (K) for torsion-free groups remains open; no project-level result exists and verify_overall(scope='final') is not warranted. The active residual target is the 3-element-support branch: F a field, G torsion-free, 0≠a,b∈F[G] with ab=0 and |supp(a)|=3, all coefficients nonzero. After the k=5 content-(2,3) relator classification (verified: a length-5 positive word of content (2,3) is conjugate to exactly one of u²v³ and uv²uv, and ⟨u,v|uv²uv⟩≅ℤ by SEP), the separated shape is retired and every residual hull H=⟨supp a⟩ is a quotient of T=⟨u,v|u²v³⟩. The concrete family is H_{n,m}=⟨u,v|u²v³=1,(uv)ⁿu^{2m}=1⟩, n≥6, 1≤m≤n−1, with H_{n,m}^ab≅ℤ/(n+6m) (verified ABEL), hence Hom(H_{n,m},ℤ)=0; n=6 is cleared unconditionally (Nil geometry, virtually nilpotent/elementary amenable, KLM), n≥7 is open, canonical test case H_{7,1} with H_{7,1}^ab≅ℤ/13. The cell currently under study is the index-3 abelian-kernel cell: K⊴H with H/K≅ℤ/3 generated by the coset of t, γ:=t³∈K with γ≠1 (torsion-freeness), R=F[K] a domain, σ=conj(t) on R (σ(γ)=γ, σ³=conj(γ)); α=1+at+bt² with a=μh, b=νg monomial units (μ,ν∈F^×, h,g∈K), β=β₀+tβ₁+t²β₂∈R⊕tR⊕t²R. The cell question is whether αβ=0 forces β=0. The abelian-kernel prime-3 cell is closed modulo the unread COR-FULL verdict; the non-abelian branch and the |Q|=6 Type II doubly-uniform system (A={0,1,2}, B={0,1,3,4}) remain open. Disallowed inferences: no conclusion from quotienting to Δ(2,3,n) (has torsion), none from left-orderability alone framed as bi-orderability/indicability, none from flat-manifold/Bieberbach input at n=6 (Nil, not E³), none from finite-index transfer in the wrong direction.

Source refs:
- `sessions/session-16848e1087/turns/round-92a8ff1d9f9c.json.gz`
- `sessions/session-16848e1087/messages.jsonl`
- `sessions/session-16848e1087/tool_events.jsonl`
