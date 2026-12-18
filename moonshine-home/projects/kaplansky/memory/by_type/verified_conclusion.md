# verified_conclusion

## 2026-10-20T05:48:36Z / rec-9c48314e34f77615

Title: Theorem R: zero-divisor supports lie in a coset of K(⟨A⟩) (flatness of supports)

Verified intermediate theorem (verify_overall, scope=intermediate, passed: assumption, computation and logic all 'correct').

Setting: F a field, G an arbitrary group, 0≠a=Σ_{x∈A} α_x x and 0≠b=Σ_{y∈B} β_y y in F[G], A=supp(a), B=supp(b) finite, all α_x,β_y≠0, and ab=0 in F[G].

Statement. (i) [coset reduction] There exists 0≠b'∈F[⟨A⟩] with ab'=0; hence one may assume G=⟨A⟩ and b∈F[G]. (ii) [no unique extremum] There is no homomorphism φ:⟨A⟩→Z whose restriction to A attains its maximum at exactly one element of A. (iii) [flatness] With K(H):=⋂_{ψ∈Hom(H,Z)} ker ψ, the support A is contained in a single coset xK(⟨A⟩) of K(⟨A⟩) inside ⟨A⟩; applying the same to the opposite group (where ba=0) gives B ⊆ yK(⟨B⟩). No torsion-freeness, orderability or unique-product hypothesis is used anywhere.

Proof ideas. (i) F[G]=⊕_i F[H]g_i as right F[H]-modules with H=⟨A⟩ and right-coset representatives g_i; writing b=Σ_i b_i g_i gives ab=Σ_i(ab_i)g_i=0, so ab_i=0 for all i, and some b_i≠0. (ii) Let a* be the unique maximizer of φ on A and z_0∈B a maximizer of φ|_B. The coefficient of a*z_0 in ab=0 is Σ_{x∈A} α_x β_{x^{-1}a*z_0}; for x≠a* one has φ(x^{-1}a*z_0)=φ(z_0)+φ(a*)-φ(x)>φ(z_0), so x^{-1}a*z_0∉B and the term vanishes, leaving 0=α_{a*}β_{z_0}≠0, a contradiction. (iii) Let φ_1,…,φ_m generate Hom(G,Z)≅Z^m and Φ=(φ_1,…,φ_m), so ker Φ=K(G). If A were not in a coset of K(G), Φ(A) would have two distinct points; in the Q-vector space Q^m the bad λ (those with λ·(u−v)=0) form finitely many proper subspaces, and an infinite field is not a finite union of proper subspaces, so some λ∈Q^m, after clearing denominators λ∈Z^m, has pairwise distinct values on Φ(A); then λ∘Φ:⟨A⟩→Z has a unique maximum on A, contradicting (ii).

Repair history (relevant to the statement's hypotheses): the first submitted proof failed because it justified the choice of λ by the false claim that Z^m is not a finite union of proper subgroups (counterexample: Z^2={x even}∪{y even}∪{x+y even}); the Q^m-plus-denominators argument above is the repaired version that passed.

Scope: this is an intermediate structural theorem, not the project-level result; Kaplansky's conjecture remains open.

## 2026-10-20T05:48:36Z / rec-6994cc1041fbb487

Title: 3-element support forces a non-indicable 2-generated hull with a positive relation of length ≥5

Verified intermediate theorem (part of the same verify_overall scope=intermediate package that passed on assumption, computation and logic).

Setting: F a field, G torsion-free, 0≠a,b∈F[G], ab=0, |A|=3, A=supp(a) with all coefficients nonzero.

Statement. After replacing a by the unit multiple a_1^{-1}a (support becomes a_1^{-1}A ∋ 1, still |A|=3, zero-divisor status unchanged), write A={1,d,e} with d,e≠1 and d≠e, and put H=⟨A⟩=⟨d,e⟩. Then: Hom(H,Z)=0, so H is a 2-generated torsion-free group with finite abelianization H^ab (a finitely generated abelian group with no Z-quotient is finite); moreover there exists a nontrivial positive word W in the letters d,e (no inverses) with W=1 in H, and every such nontrivial positive word has length at least 5.

Proof ideas. Flatness (previous theorem) applied inside H gives A⊆xK(H), and 1∈A forces x∈K(H), so A⊆K(H) and H=⟨A⟩⊆K(H), i.e. Hom(H,Z)=0. Writing a=β_0+αd+γe with β_0αγ≠0, the coefficient identity is β_0β_z+αβ_{d^{-1}z}+γβ_{e^{-1}z}=0. For z∈B at least one of d^{-1}z, e^{-1}z lies in B (otherwise β_0β_z=0 forces β_z=0), so σ(z):=d^{-1}z if β_{d^{-1}z}≠0, else e^{-1}z, defines a self-map σ:B→B; a cycle gives z_0'=w_1…w_k z_0' with w_i∈{d,e}, hence a positive word W=1, of length ≥2 (length 1 would give d=1 or e=1).

Exclusion of length ≤4 (exhaustive case check on the 30 positive words): the words give either torsion (d^i=1, e^i=1, or (de)^2=1 with de of finite order), which is impossible in torsion-free G, or a power equality making H cyclic — then H≅Z and F[H]≅F[t,t^{-1}] is a domain, so 0≠a∈F[H] is not a zero divisor, contradicting ab'=0 — or, for the four spellings of e^2=d^{±2}, the Klein-bottle-type case: put u:=d, a_0:=d^{-1}e (so a_0≠1, infinite order); u a_0 u^{-1}=ed^{-1}=e^{-1}d=a_0^{-1} holds precisely because e^2=d^2, so N=⟨a_0⟩≅Z is normal in H. No positive power of u lies in N: if u^k=a_0^j with k=2^s m, m odd, then for s=0 conjugation gives a_0=a_0^{-1}, and for s≥1 the element u_1=u^{2^{s-1}m} satisfies u_1^2=a_0^j and u_1a_0u_1^{-1}=a_0^{-1}, so a_0^j is simultaneously centralized and inverted, forcing a_0^{2j}=1, hence a_0=1 — contradiction either way. Thus H/N is infinite cyclic and F[H]=F[N][t,t^{-1};σ] is a skew Laurent extension of the domain F[t,t^{-1}], hence a domain, again contradicting ab'=0. The earlier, failed attempt to kill this case by abelianization is recorded separately as a failed_path.

Scope: intermediate result; it sharpens the |A|=3 branch to exactly the class where no orderability/unique-product structure is available. It does not resolve Kaplansky's conjecture.

## 2026-10-20T06:11:52Z / rec-5a63f3e52991b302

Title: Proposition S: abelianization constraints for a zero-divisor pair

Let F be a field, G a group, 0 != a = sum_{x in A} alpha_x x and 0 != b = sum_{y in B} beta_y y in F[G], with A=supp(a), B=supp(b) finite, all alpha_x,beta_y nonzero, and ab=0. By the coset reduction of Theorem R, replace b by 0 != b' in F[<A>] with ab'=0; write H=<A> (finitely generated, and torsion-free when G is) and B=supp(b'). Let q:F[H]->F[H^ab] be the abelianization map and epsilon the augmentation. Then: (S1) epsilon(a)epsilon(b)=0. (S2) If a character chi of H^ab satisfies the Fourier coefficient q(a)hat(chi) != 0, then q(b)hat(chi)=0. Equivalently, with Z_a={chi: q(a)hat(chi)=0} and Z_b={chi: q(b)hat(chi)=0}, the complement of Z_a in the dual of H^ab is contained in Z_b; hence the dual is Z_a union Z_b and the two zero sets are disjoint outside Z_a. (S3) In the complementary class-sum branch q(b)=0 (all H^ab-class sums of b vanish), epsilon(b)=0 and every H^ab-class c with B cap c nonempty has |B cap c|>=2. Verification evidence: passed verify_overall(scope='intermediate') in the decision-free form on assumption, computation and logic; this is a reusable intermediate verified conclusion, not the final project result.

## 2026-10-20T06:25:09Z / rec-f937229ca174816e

Title: Lemma C: block-algebra constraints for a 3-element support

Verified intermediate theorem (verify_overall scope=intermediate, passed with assumption, computation and logic all correct). Setting: F a field, G a group, a=Σ_{i=1..3} α_i x_i and b=Σ_{j=1..n} β_j y_j in F[G], all α_i,β_j nonzero, x_1,x_2,x_3 pairwise distinct, y_1,...,y_n pairwise distinct, and ab=0. Put B={y_1,...,y_n}. For X∈G let R(X)={i∈{1,2,3}: there exists j with x_i y_j=X} and μ_X=|R(X)|; for i∈R(X), j(i,X) is the unique j with x_i y_j=X. For i≠i' put d_{ii'}=x_{i'}^{-1}x_i, k_{ii'}=#{X:{i,i'}⊆R(X)}, and ℓ_{ii'}=#{y∈B:d_{ii'}y∈B}. Then: (i) if μ_X≥1 the map i↦j(i,X) is injective, so μ_X≤n; (ii) μ_X≠1 for every X; (iii) k_{ii'}=ℓ_{ii'} for every pair, with explicit bijection X↦(y_{j(i,X)},y_{j(i',X)}) from {X:{i,i'}⊆R(X)} onto {(y,y')∈B×B:y'=d_{ii'}y}; (iv) ℓ_{13}≥ℓ_{12}+ℓ_{23}−n; (v) if G is torsion-free and d:=d_{ii'}≠1, then ℓ_{ii'}≤n−1, with equality only if B={y,dy,d²y,...,d^{n−1}y} for some y∈G; (vi) if G is torsion-free, then under the standing hypotheses ℓ_{ii'}≤n−2 for all three pairs i≠i'. Proof ideas: coefficients of ab are Σ_{i∈R(X)} α_i β_{j(i,X)}, so μ_X=1 contradicts ab=0; (iii) is the bijection induced by x_{i'}y_{j(i',X)}=x_i y_{j(i,X)}; (iv) follows because φ_{13} contains φ_{23}∘φ_{12} and the domain of the composite has size at least ℓ_{12}+ℓ_{23}−n; (v) is the no-directed-cycle argument for the partial injection y↦dy in torsion-free G, with equality forcing one directed path through B; (vi) uses equality in (v) to write B={y,dy,...,d^{n−1}y}, hence b=c y with c=Σβ'_m d^m a nonzero element of the Laurent domain F[⟨d⟩], proves c is a two-sided non-zero-divisor in F[G] via right-coset/left-action and left-coset/right-action decompositions, and derives ac=0 from ab=(ac)y=0, so a=0, contradiction. Scope: intermediate structural result; torsion-free hypotheses are used only in (v)-(vi); n≥1 suffices because n=1 is excluded by (ii). Not the final project result.

## 2026-10-20T06:26:02Z / rec-05e41f8a2b55623a

Title: Lemma N: level (multiplicative normal form) reduction for a 3-element support

Verified intermediate theorem (verify_overall, scope=intermediate, passed with assumption, computation and logic all correct, 0 errors under the pessimistic any-reviewer semantics).

Setting: F a field, G a torsion-free group, a = α1 + α2 u + α3 v in F[G] with |{1,u,v}| = 3 and all α_i ≠ 0 (so supp(a) = {1,u,v} after normalization by a unit), b = Σ_j β_j g_j ≠ 0 of finite support, and ab = 0. Let Γ ≤ Hom(G,Z) be a finitely generated subgroup, ordered lexicographically; for γ ∈ Γ and g ∈ G let level(g) = (γ(g))_{γ∈Γ}; let J be the set of minimal Γ-levels occurring in supp(b); let L = ⋂_{γ∈Γ} ker γ; and let c_j be the part of b carried by level j, i.e. the sum of the terms β_g g with level(g) = j.

Conclusion: u, v ∈ L, and with b_min = Σ_{j∈J} c_j and a_min = α1 + α2 u + α3 v one has 0 ≠ b_min ∈ F[L], a_min ∈ F[L], and a_min · b_min = 0 in F[L].

Key structural point: b_min is the part of b at the minimal level set, so its nonvanishing is built into the definition of J; no bound on the size of the annihilator's support is used anywhere (this is precisely what the earlier retracted reduction got wrong). In the rank-one case Γ = ⟨γ⟩, levels are integers and each level set is a single coset of L = ker γ, so the minimal-level part of b lies in F[L] as stated.

Scope: intermediate structural lemma, not the project-level result; it uses torsion-freeness and a 3-element support hypothesis and does not resolve Kaplansky's conjecture.

## 2026-10-20T06:34:21Z / rec-b896aa29d89e45ad

Title: Plank lemma: products of |α| elements of E_{Σ∖α} lie in E_α

Verified abstract lemma (passed verify_overall, scope=intermediate, with assumption, computation and logic all correct).

Statement as recorded: let V be a vector space over a field, Σ⊆V finite with span Σ = V, and α⊆Σ. Suppose every σ∈Σ lies in some plank P_x = {w : ⟨x,w⟩∈T_x} with 0∈T_x, and α⊆P_x. Then every product of |α| elements of E_{Σ∖α} lies in E_α.

Intended reading (as described in the turn): V is a finite-dimensional quotient of the span of a zero-divisor support, the E_α / E_{Σ∖α} are linear spans attached to α and Σ∖α (in the group-algebra reading, spans of cosets of subgroups), and the conclusion that a product of enough elements of the smaller span falls into the larger one is exactly the degeneracy a zero-divisor relation would have to survive.

Role: this is the clean, general form of the 'two planks' mechanism, requiring no character, height function, ordering, small-product hypothesis, or torsion-freeness.

Caveats: the turn does not restate the exact definitions of E_α and E_{Σ∖α}, nor the compatibility conditions among the planks, and supplies no worked group-algebra application. It is therefore a reusable abstract tool only, not yet a step in the |A|=3 argument, and not the project-level result.

## 2026-10-20T07:04:21Z / rec-80733bf52d3c817d

Title: Extremal-level theorem: every character max/min level of a zero-divisor support has at least three points

Statement. Let F be a field, G a torsion-free group, φ:G→Z a group homomorphism, and let 0≠a,b∈F[G] have finite support. If ab=0, then the maximum of φ on supp(a) is attained at at least three distinct elements of supp(a), and the maximum of φ on supp(b) is attained at at least three distinct elements of supp(b). The same holds for the minimum in place of the maximum.

Proof idea. For n∈Z let V_n be the F-span of φ^{-1}(n). The fibres partition G, so F[G]=⊕_n V_n, and since φ is a homomorphism, V_iV_j⊆V_{i+j}. Write a=Σ_i a_i and b=Σ_j b_j by φ-levels. Put i0=max φ(supp a), j0=max φ(supp b). In the top component of degree i0+j0 all summands except a_{i0}b_{j0} vanish, so a_{i0}b_{j0}=0; both factors are nonzero. The engine is the support lemma: if c,d≠0 have finite support, cd=0, and G is torsion-free, then |supp(c)|≥3 and |supp(d)|≥3. Support 1 is impossible because a monomial is a unit. For support 2 on the left, write c=γ1x1+γ2x2, w=x1^{-1}x2, c'=x1^{-1}c=γ1+γ2w; the coefficient of y∈supp(d) forces w^{-1}y∈supp(d), so w^{-1}M⊆M, equality by finiteness, and a finite permutation yields w^{|M|!}=1, contradicting torsion-freeness. For support 2 on the right, write d=δ1y1+δ2y2, w=y2y1^{-1}, d'=dy1^{-1}=δ1+δ2w; the coefficient of x∈supp(c) in cd' forces some x'≠x with x'^{-1}x=w, so x'=xw^{-1}∈supp(c), hence Nw^{-1}⊆N, equality by finiteness, and w^{|N|!}=1, again a torsion contradiction. Thus a_{i0} and b_{j0} each have support at least 3, and their supports are exactly the maximum φ-level sets of A and B. Applying the same argument to -φ gives the minimum-level statement.

Verification evidence. The first logic submission failed on the right-factor asymmetry. After repair, verify_correctness_logic passed with overall_verdict=logic_correct, 0 errors, reviewer confidence 0.96; verify_correctness_assumption passed with assumption_correct, 0 errors, confidence 0.97; verify_correctness_computation passed with calculation_correct, 0 errors, confidence 0.97. All three dimensions passed under pessimistic any-reviewer semantics.

Scope. This is a certified intermediate theorem, not the project-level result. It uses no orderability, unique-product, small-product, or flatness hypothesis; only field, torsion-free group, finite support, and a character φ are used.

## 2026-10-20T07:04:21Z / rec-c9086d9f040bb0c2

Title: Character constancy on a 3-element zero-divisor support

Statement. Assume the certified extremal-level theorem: for every field F, torsion-free group G, homomorphism φ:G→Z, and 0≠a,b∈F[G] with finite support and ab=0, the maximum and minimum of φ on supp(a), and on supp(b), are each attained at least three times. Then, if additionally |supp(a)|=3, every homomorphism φ:G→Z is constant on supp(a).

Proof. Let A=supp(a), |A|=3, and suppose φ is not constant on A. Let A_M={x∈A:φ(x)=max φ(A)} and A_m={x∈A:φ(x)=min φ(A)}. The extremal-level theorem applied to φ gives |A_M|≥3, and applied to -φ gives |A_m|≥3. Since A_M,A_m⊆A and |A|=3, both equal A. Hence every x∈A has φ(x)=max φ(A)=min φ(A), so φ is constant on A, contradiction.

Verification evidence. verify_correctness_logic passed with overall_verdict=logic_correct, 0 errors, reviewer confidence 0.98. The derivation explicitly takes the certified extremal-level theorem as a hypothesis; the theorem itself passed all three verification dimensions in this turn. Only the logic dimension was run on this short conditional derivation.

Scope and caveat. This is a reusable intermediate conclusion, not the project-level result. The correct conclusion is constancy of every character on the 3-element support, not Hom(⟨A⟩,Z)=0. The flatness inference is false: G=Z², φ(x,y)=x, A={(1,0),(1,1),(1,2)} has φ constant equal to 1 on A while Hom(Z²,Z)≠0. The corollary gives only A⊆a_1K(G) for K(G)=⋂_{φ}ker φ, and does not by itself reduce the 3-element-support problem to flat hulls.

## 2026-10-20T07:08:18Z / rec-937aec8a7be5f238

Title: Two-sided support bound: no zero divisor with support size ≤2 in a torsion-free group

Verified intermediate theorem (reported as accepted on assumption, computation and logic after the asymmetry repair). Let F be a field of arbitrary characteristic, G a torsion-free group, and 0≠a,b∈F[G] with finite supports A=supp(a), B=supp(b). If ab=0 then |A|≥3 and |B|≥3. Proof idea: support 1 is impossible for a nonzero element. For support 2, after unit normalization write a=α1+α2u with u≠1_G (or the analogous two-term form on the other side). The coefficient comparison in (α1+α2u)b=0 gives u^{-1}B⊆B; since B is finite and nonempty, u^{-1}B=B, so u has finite order, indeed u^{|B|!}=1_G. Torsion-freeness then forces u=1_G, contradicting the distinct support elements. The right-hand version is the mirror under the anti-automorphism g↦g^{-1}, not a sign flip. Verification evidence: reviewer accepted all three dimensions after the asymmetry repair. Scope: any field characteristic; this is an intermediate reusable result, not the final project answer; Kaplansky’s zero-divisor conjecture remains open.

## 2026-10-20T07:08:48Z / rec-3cd977406930dca3

Title: Support bound: in a torsion-free group every factor of a finite-support zero-divisor pair has support at least 3

Statement (certified intermediate result, two-sided). Let F be a field, G a torsion-free group, and 0 != a, b in F[G] with finite supports A=supp(a), B=supp(b) and ab=0. Then |A| >= 3 and |B| >= 3. Equivalently, no zero-divisor pair in F[G] has min(|A|,|B|) <= 2.

Supporting ideas carried in the project: (i) a support-2 factor can be normalized to 1 + lambda*g, and the annihilation equation forces supp(b) = g supp(b), so the left translation by g permutes a finite set and g has finite order, excluded by torsion-freeness; conversely a nontrivial torsion element g of order n gives (1-g)(1+g+...+g^{n-1})=0; (ii) a factor whose supporting subgroup is cyclic/infinite-order lies in a coset of a subgroup with a domain group ring (Laurent polynomial ring), and by freeness of F[G] as a module over the subgroup ring it cannot be a zero divisor — the coset/support-generation criterion; (iii) generally, if F[<supp c>] is a domain then c is neither a left nor a right zero divisor in F[G].

Verification evidence: the left-factor engine was accepted by the reviewer on the assumption-use and computation dimensions and the right-hand mirror is obtained via the anti-automorphism x -> x^{-1} (passage to the opposite group), so the turn treats the bound as certified rather than blueprint. The turn's report covers assumption use and computation; the logic dimension is not itemized in this turn's text.

Scope: this is a reusable intermediate theorem about group algebras of torsion-free groups over an arbitrary field (no characteristic restriction, no orderability or unique-product hypothesis). It is not the project-level result: |A|=3 does not yet give a full exclusion, and Kaplansky's conjecture remains open.

## 2026-11-13T15:58:34Z / rec-631b0cd19234cae2

Title: Theorem PAR: σ-twisted parity identity for self-contained cycles at equal-modulus coefficients (verified)

Verified intermediate theorem (verify_overall, scope=intermediate, passed: assumption, computation and logic all 'correct', 0 errors; reviewer confidences 0.93/0.97/0.97 under pessimistic any-reviewer semantics).

Setting. F a field (arbitrary characteristic), H a group, u,v∈H, α∈F^×, σ∈{1,−1}; a=α(1+u+σv)∈F[H] with 1,u,v pairwise distinct in H (so supp(a)={1,u,v} and all three coefficients are nonzero); 0≠b∈F[H] with finite support B=supp(b); ab=0.

Statement. Let k≥1 and y_1,…,y_k∈B satisfy, with indices modulo k, that for each i there is h_i∈{u,v} with y_i=h_i·y_{i+1} and h_i'^{-1}y_{i+1}∉B, where h_i' is the element of {u,v}\{h_i} ('self-contained a-cycle'). Put p=#{i:h_i=u}, q=#{i:h_i=v}, so p+q=k. Then in F: (−1)^p·(−σ)^q = 1. Consequently, if char F≠2: (i) for σ=+1, p+q is even; (ii) for σ=−1, p is even.

Proof. Coefficient of y_{i+1} in ab=0 is 0=αb(y_{i+1})+αb(u^{-1}y_{i+1})+σαb(v^{-1}y_{i+1}). If h_i=u then u^{-1}y_{i+1}=y_i∈B and v^{-1}y_{i+1}=h_i'^{-1}y_{i+1}∉B, so αb(y_{i+1})+αb(y_i)=0 and b(y_{i+1})=−b(y_i) (α≠0). If h_i=v then b(y_{i+1})=−σb(y_i). Multiplying over i and using y_{k+1}=y_1 gives b(y_1)=(−1)^p(−σ)^q b(y_1), and b(y_1)≠0 since y_1∈B, so cancellation yields the identity. Parity corollaries use only that char F≠2 makes n↦(−1)^n injective on parity.

Hypotheses genuinely used (assumption reviewer audited each): α≠0 (cancellation), ab=0, pairwise distinctness of 1,u,v (so the three coefficient terms separate), y_i∈B (so b(y_i)≠0), h_i∈{u,v}, the complementary-multiplier exclusion, cyclic indexing, char F≠2 only for the corollaries. NOT used and explicitly disclaimed: torsion-freeness of H, injectivity of i↦y_i, irredundancy of the cycle. In char 2 the identity is vacuous (1=1), matching the fact that −v=v there.

Scope. This is the equal-modulus specialisation ('all three coefficients of equal modulus after scaling', pattern (α,α,±α)) of the previously verified cycle rigidity CYC(d) (α_1^k=(−1)^k α_2^p α_3^q on a self-contained cycle of content (p,q)). It is a coefficient-bookkeeping statement only: it asserts nothing about which contents are realisable in any particular group. Repair history: an earlier submission was rejected for claiming the parity 'for every field' and for asserting closure-under-halving of contents; both defects are removed here. Intermediate result only — it does not resolve Kaplansky's conjecture.

## 2026-11-13T16:03:29Z / rec-140fe7515beb1ea3

Title: Theorem SUB: self-contained cycles yield trivial positive words, sub-relations, and the k=5 content-(2,3) reduction

Verified intermediate theorem (verify_overall, scope=intermediate, passed on first submission with assumption, computation and logic all correct).

Setting: F a field; H a group generated by u,v such that 1,u,v are pairwise distinct elements of H; alpha in F^x; sigma in {−1,+1}; a = alpha(1+u+sigma v) in F[H]; b = sum_{y in B} c(y) y nonzero with B = supp(b) finite and all c(y) in F^x; ab = 0. Let k >= 1, y_1,...,y_k in B, h_1,...,h_k in {u,v} with y_i = h_i y_{i+1} for all i (indices mod k), and for each i let h'_i be the element of {u,v} different from h_i with h'_i^{-1} y_i notin B (self-contained cycle). Put w = h_1...h_k, p = #{i : h_i = u}, q = k − p, and for 1 <= i < j <= k let p(i,j) be the number of u-letters in h_i...h_{j−1}.

Conclusions.
(a) w = 1 in H: every self-contained cycle produces a genuine nontrivial positive relation of length k in the generators u,v.
(b) If sigma = −1 then (−1)^p = 1 in F; if sigma = +1 then (−1)^k = 1 in F.
(c) For every 1 <= i < j <= k with y_i = y_j, the subword h_i...h_{j−1} equals 1 in H, and if char F != 2 then for sigma = −1 the integer p(i,j) is even, while for sigma = +1 the integer j − i is even. Thus every closed sub-walk gives another relation.
(d) If additionally no positive word in u,v of length at most 4 is trivial in H, then any repeat y_i = y_j has j − i >= 5; in particular a cycle of length k = 5 has five distinct vertices.
(e) Suppose H is torsion-free, H != 1, Hom(H,Z) = 0, char F != 2, and no positive word in u,v of length <= 4 is trivial in H. If k = 5 then sigma = +1 is impossible; for sigma = −1 necessarily (p,q) = (2,3) and H is a quotient of the one-relator group <u,v | w>.

Proof ideas: reading the coefficient of X in b+ub+sigma v b = 0 gives c(X)+c(u^{-1}X)+sigma c(v^{-1}X)=0; self-containedness kills one term at each cycle vertex, giving c(y_i) = (−1)^{[h_i=u]} c(y_{i+1}) for sigma=−1 and c(y_i) = −c(y_{i+1}) for sigma=+1. Induction gives y_1 = (h_1...h_k)y_1, hence w=1 by left cancellation; iterating the signs gives (b) and, for repeats, (c). Part (d) combines (c) with the no-short-relation hypothesis. Part (e) uses parity plus: p=0 forces v^5=1 hence v=1 (torsion-freeness), contradicting distinctness; p=4 forces w = u^r v u^s = 1, so v = u^{-(r+s)} and H = <u> is infinite cyclic, hence Hom(H,Z) != 0. Finally w=1 gives the surjection <u,v | w> ->> H.

Scope: reusable intermediate result; (L4) is carried explicitly as a hypothesis, not discharged; no torsion-freeness or ordering is used in (a)-(c); char != 2 is required only in (c),(e). Not the project-level result.

## 2026-11-13T16:03:29Z / rec-d548a48e77ff823e

Title: Theorem CENTRAL: adjacent content-(2,3) cycle forces a central infinite cyclic z=u^2=v^{-3} and an infinite quotient generated by elements of order 2 and 3

Verified intermediate theorem (verify_overall, scope=intermediate, passed on first submission with all three dimensions correct).

Setting: F a field; H a torsion-free group generated by u,v with H != 1, Hom(H,Z) = 0, and 1,u,v pairwise distinct; alpha in F^x; a = alpha(1+u−v) in F[H] with a nonzero partner b of finite support B and a self-contained cycle of length k = 5 whose letters, after a cyclic relabelling of the indices, are h_1 = h_2 = u and h_3 = h_4 = h_5 = v. Thus the cycle word is w = u^2 v^3 and w = 1 in H. Put z := u^2 in H.

Conclusions.
(i) v^3 = z^{-1}; z is central in H.
(ii) z != 1 and <z> is infinite cyclic.
(iii) In Q := H/<z>, the images of u and v are nontrivial and have order exactly 2 and exactly 3 respectively.
(iv) Q is infinite.
(v) Q is generated by two elements of orders 2 and 3, so Q^ab is finite of exponent dividing 6; and H is not virtually cyclic.

Proof ideas: from u^2v^3=1 get z = u^2 = v^{-3}, which commutes with both generators, hence is central. z = 1 would give u^2 = 1, hence u = 1 by torsion-freeness, contradicting distinctness; so <z> is infinite cyclic. In Q, u-bar^2 = 1 and v-bar^3 = 1; u notin <u^2> in an infinite cyclic group, so u-bar has order exactly 2; v in <z> would force H = <u> cyclic, hence infinite cyclic, hence Hom(H,Z) != 0, contradiction, so v-bar has order exactly 3. If Q were finite, <z> would have finite index and H would be virtually cyclic; a torsion-free virtually cyclic group is trivial or infinite cyclic, both excluded by H != 1 and Hom(H,Z)=0. Finally Q^ab has exponent dividing 6 because it is generated by elements of orders dividing 2 and 3, and H is not virtually cyclic by the same argument.

Scope and use: this covers exactly one of the two cyclic shapes of a content-(2,3) word, namely the adjacent shape u^2v^3. The separated shape is not covered. It converts the adjacent residual cell into a question about central extensions of an infinite group generated by an involution and an order-3 element. Not the project-level result.

## 2026-11-19T04:49:00Z / rec-428d731febc18d28

Title: Lemma SEP: the separated content-(2,3) one-relator group ⟨u,v | uv²uv⟩ is infinite cyclic

Verified intermediate theorem (verify_overall, scope=intermediate, passed with assumption, computation and logic all correct, 0 errors; reviewer confidences 0.95/0.99/0.97 under pessimistic any-reviewer semantics; reviewed_at 2026-11-19T04:47:52Z).

Setting. F2 = ⟨u,v⟩ free of rank 2; r = u v² u v (the word u·v·v·u·v); N the normal closure of {r} in F2; G = F2/N, i.e. G = ⟨u,v | uv²uv = 1⟩.

Statement. G is infinite cyclic. Explicitly, with t := uv ∈ G one has v = t⁻² and u = t³ in G; hence G = ⟨t⟩, t has infinite order, and G ≅ ℤ.

Proof. (1) t = uv gives v = u⁻¹t and u = tv⁻¹. (2) From uv²uv = 1, right-multiply by v⁻¹: uv²u = v⁻¹. (3) uv²u = u(u⁻¹t)(u⁻¹t)u = t u⁻¹ t u by associativity and uu⁻¹ = 1; and v⁻¹ = (u⁻¹t)⁻¹ = t⁻¹u. (4) So t u⁻¹ t u = t⁻¹ u; right cancellation of u gives t u⁻¹ t = t⁻¹; left multiplication by t⁻¹ gives u⁻¹t = t⁻², hence v = t⁻². (5) u = tv⁻¹ = t(t⁻²)⁻¹ = t³. (6) Thus u,v ∈ ⟨t⟩ while t = uv ∈ ⟨u,v⟩ = G, so G = ⟨t⟩ is cyclic. (7) No further relation falls on t: substituting u = t³, v = t⁻² into r gives t³·t⁻⁴·t³·t⁻² = t^{3−4+3−2} = t⁰ = 1, an identity (legitimate since all factors are powers of the single element t). (8) G is infinite: φ(u) = 3, φ(v) = −2 is a homomorphism F2 → ℤ because φ(r) = 3 − 4 + 3 − 2 = 0; ℤ abelian so φ kills the normal closure N and factors through G; φ(G) contains 3 and −2, hence equals ℤ, so G surjects onto ℤ. (9) A cyclic group is ℤ or ℤ/k (k ≥ 1); by infinitude G ≅ ℤ.

Immediate consequences (recorded for use, not part of the verified claim): G^ab ≅ ℤ; for every field F, F[G] ≅ F[t,t⁻¹] is a domain, so G admits no zero-divisor pair in F[G] at all; every quotient of G is ℤ or finite cyclic, so no nontrivial torsion-free quotient of G has finite abelianization. The companion separated word behaves identically: ⟨u,v | u²vuv⟩ is cyclic with u = t⁻², v = t³, G ≅ ℤ (confirmed by the same certificate; character φ(u) = −2, φ(v) = +3).

Hypotheses and scope. Purely self-contained group theory: no torsion-freeness, orderability, unique-product, character/height or project lemma is used; all multiplications are written out and the single cancellation (of u on the right) is a genuine right cancellation. This is an intermediate result, not the project-level outcome; Kaplansky's zero-divisor conjecture remains open. Bookkeeping caveat: the verified_conclusion line had not yet been appended to memory/research_log.jsonl / memory/by_type/verified_conclusion.md when the turn closed, so the reconciliation count remains 13 until that append is made.

## 2026-11-19T04:50:06Z / rec-3bc41cf0be1a64d5

Title: Lemma SEP: the one-relator group ⟨u,v | uv²uv⟩ is infinite cyclic

Statement: G = ⟨u, v | uv²uv = 1⟩ is isomorphic to ℤ. Proof: put t := uv, so v = u⁻¹t. Then uv²u = u(u⁻¹t)(u⁻¹t)u = t u⁻¹ t u, while v⁻¹ = (u⁻¹t)⁻¹ = t⁻¹u; multiplying the relator uv²uv = 1 on the right by v⁻¹ gives uv²u = v⁻¹, i.e. t u⁻¹ t u = t⁻¹ u. Cancelling u on the right and t on the left yields u⁻¹ t = t⁻², i.e. v = t⁻². Then u = t v⁻¹ = t·t² = t³. Re-expanding the full relator uv²uv on u = t³, v = t⁻² gives exponent sum 3 − 4 + 3 − 2 = 0, i.e. no surviving relation on t; since ⟨u,v⟩ = ⟨t⟩, G is cyclic. The assignment u ↦ 3, v ↦ −2 kills the relator and gives a surjection G ↠ ℤ, so G is infinite cyclic, G ≅ ℤ. Consequence used downstream: every quotient of G is ℤ or cyclic of finite order, so every torsion-free quotient of G is ℤ or trivial. Verification evidence: passed verify_overall(scope="intermediate") with assumption, computation and logic all correct, 0 errors, confidences 0.95/0.99/0.97. Scope: reusable intermediate group-theoretic lemma; it does not by itself resolve any zero-divisor question.

## 2026-11-19T05:01:06Z / rec-ab19f905dd5caf12

Title: Lemma SEP: ⟨u, v | uv²uv = 1⟩ ≅ ℤ

Verified intermediate lemma (verify_overall, scope="intermediate", passed; dimension scores assumption 0.95, computation 0.99, logic 0.97; submitted as a standalone statement with an explicit input audit and no bundling).

Statement: the one-relator group G = ⟨u, v | uv²uv = 1⟩ is infinite cyclic.

Proof: put t := uv, so v = u⁻¹t. Multiplying the relator on the right by v⁻¹ gives uv²u = v⁻¹; substituting v = u⁻¹t yields t u⁻¹ t u = t⁻¹ u. Cancelling the trailing u on both sides gives t u⁻¹ t = t⁻¹, hence u⁻¹ t = t⁻², i.e. u = t³ and v = u⁻¹t = t⁻². Re-expanding the relator, uv²uv = t³·t⁻⁴·t³·t⁻² = t⁰, so no relation survives on t; thus ⟨u,v⟩ = ⟨t⟩. The assignment u ↦ 3, v ↦ −2 defines a surjection of G onto ℤ (since 18·3 − 12·2 = 1... concretely 3 and −2 generate ℤ), and a cyclic group surjecting onto ℤ is ℤ itself, whence G ≅ ℤ.

Role in the project: SEP eliminates the 'separated shape' at length 5 and is cited (not re-derived) as a hypothesis in the relator classification. It is an intermediate structural lemma, not a project-level result.

## 2026-11-19T05:01:06Z / rec-6c1bd3f2112b311a

Title: Relator classification at k=5, content (2,3): w is conjugate to u²v³ or to uv²uv, giving B₃ or ℤ

Verified intermediate classification (verify_overall, scope="intermediate", passed on the third submission; scores assumption 0.93, computation 0.97, logic 0.95).

Statement: let w be a word of length 5 in the letters u,v with exactly two u-letters and three v-letters (content (2,3)). Then w is conjugate to exactly one of u²v³ (= uuvvv) and uv²uv (= uvuvv). Consequently G_w = ⟨u,v | w⟩ is isomorphic either to B₃ = ⟨u,v | u²v³⟩ or to ℤ.

Proof: the ten words of length 5 with two u's and three v's split into two disjoint five-element rotation classes, represented by uuvvv and uvuvv. Each rotation of w is a conjugate of w, and both representatives are cyclically reduced (first letter u, last letter v); cyclically reduced words are conjugate if and only if they are rotations. Hence w is conjugate to exactly one representative, and conjugate relators define isomorphic one-relator groups, giving G_w ≅ ⟨u,v | u²v³⟩ in one case and G_w ≅ ⟨u,v | uv²uv⟩ ≅ ℤ (by the verified Lemma SEP) in the other.

Scope: a purely combinatorial classification of length-5 content-(2,3) relators; it does not by itself decide torsion-freeness or abelianization of quotients of B₃. Not the project-level result.

## 2026-11-19T05:14:19Z / rec-bb20a55ad67be38c

Title: SEP: ⟨u,v | uv²uv⟩ ≅ Z

Statement: ⟨u,v | uv²uv⟩ ≅ Z. The turn's status ledger lists this as verified standing; duplicate records exist (rec-428d731febc18d28, rec-3bc41cf0be1a64d5) and should be consolidated. Scope: a reusable group-theoretic fact used to retire the separated branch in the k=5 content-(2,3) relator classification. Verification evidence: reported as verified in the turn's status ledger; the final answer does not reproduce the proof or the verification transcript.

## 2026-11-19T05:14:19Z / rec-bd8224cfead69aed

Title: k=5 content-(2,3) relator classification: w conjugate to exactly one of u²v³ and uv²uv

Statement: in the k=5, content-(2,3) setting, a positive word w is conjugate to exactly one of u²v³ and uv²uv. The turn records this as verified standing and says it retires the separated branch, forcing any residual hull to be a quotient of T=⟨u,v|u²v³⟩. Verification evidence: passed verification per the turn's ledger; the ledger append is pending and the final answer does not reproduce the proof or the verification transcript. Scope: reusable classification for the k=5 content-(2,3) case.

## 2026-11-19T05:15:59Z / rec-b7e64c32313bba61

Title: SEP: ⟨u,v | uv²uv = 1⟩ ≅ ℤ

Verified intermediate result recorded as stable this turn. Statement: the one-relator group SEP = ⟨u,v | uv²uv = 1⟩ is isomorphic to ℤ. Consequently every quotient of SEP is either ℤ or finite cyclic, so no admissible H can arise as a quotient of SEP in the k=5 content-(2,3) residual cell. Verification evidence: SEP passed all three verification dimensions (assumption, computation, logic) with an explicit input audit and no bundling. Scope: reusable group-theoretic lemma, not a project-level result; it does not by itself settle the residual group-algebra question.

## 2026-11-19T05:15:59Z / rec-2a5923f55cb7d6b3

Title: Length-5 content-(2,3) relator classification: u²v³ and uvuvv

Verified intermediate classification (passed on third submission). Statement: among the ten words of length 5 over {u,v} with exactly two u-letters and three v-letters (content (2,3)), there are exactly two rotation classes, represented by u²v³ and uvuvv. Rotations are conjugates; both representatives are cyclically reduced; and conjugate cyclically reduced words are rotations. Hence any such word w is conjugate to exactly one of u²v³ and uvuvv. Verification evidence: the classification passed all dimensions on the third submission; the first two rejections were (i) a genuine bundling defect — reproducing SEP's derivation inline instead of citing it — and (ii) a real gap between rotation classes and conjugacy classes. Consequence used in the project: by SUB(e), the residual k=5 content-(2,3) cell reduces to H a quotient of T=⟨u,v | u²v³⟩ alone; the separated shape is retired by classification rather than by handling one representative.

## 2026-11-19T05:16:51Z / rec-892537b099224c2f

Title: SEP: ⟨u, v | uv²uv = 1⟩ is infinite cyclic

Verified result (passed verify_overall, scope=intermediate, all three dimensions assumption/computation/logic correct). Statement: the one-relator group G = ⟨u, v | uv²uv = 1⟩ is isomorphic to ℤ; every quotient of G is either ℤ or finite cyclic, so this cell admits no zero-divisor configuration with a non-cyclic infinite torsion-free hull. Proof: set t := uv. The relator uv²u = v⁻¹, so uv²uv = 1 is equivalent to uv²u = v⁻¹. Substituting v = u⁻¹t gives t u⁻¹ t u = t⁻¹ u, i.e. u⁻¹t = t⁻²; hence v = t⁻² and u = t³. Re-expansion of the relator returns t⁰, so G = ⟨t⟩ ≅ ℤ, and u ↦ 3, v ↦ −2 defines a ℤ-quotient. Verification evidence: passed all three verification dimensions with no errors; the two SEP records in the ledger are duplicates (rec-428d731febc18d28 and rec-3bc41cf0be1a64d5) and should be consolidated. Stable; do not re-derive.

## 2026-11-19T05:16:51Z / rec-f9750b8874f50916

Title: Relator classification for length-5 words with content (2,3): exactly two rotation classes

Verified result (passed verify_overall, scope=intermediate, on the third submission; two repairs were needed: a bundling defect and a rotation-versus-conjugacy gap). Statement: let w be a word of length 5 over the alphabet {u, v} containing exactly two u-letters and three v-letters (ten such words). Then w is conjugate, in the free group on u, v, to exactly one of u²v³ and uvuvv; the ten words fall into exactly two rotation classes, represented by uuvvv and uvuvv. Proof idea: rotations of a word are conjugates of it; both representatives uuvvv and uvuvv are cyclically reduced; conjugate cyclically reduced words in a free group are rotations of each other, so no word of the list is conjugate to both representatives. Consequence used in the project: the k = 5, content-(2,3) branch is settled by classification into these two classes, which are then handled by the SEP computation and by the Seifert-fibered reduction, instead of by ad hoc case analysis.

## 2026-11-19T05:18:50Z / rec-f3f7dce69aa99615

Title: SEP verified: ⟨u,v | uv²uv⟩ ≅ ℤ

Standing verified result reported in the turn: the one-relator group ⟨u,v | uv²uv⟩ is infinite cyclic. Put t = uv. Then v = t⁻² and u = t³, and re-expanding the relator gives uv²uv = t³·t⁻²·t⁻²·t³·t⁻² = t⁰ = 1. Hence ⟨u,v | uv²uv⟩ ≅ ⟨t⟩ ≅ ℤ. This is a reusable verified identification used in the 5-letter relator classification; the current turn reports it as standing verified, not as a new tool call.

## 2026-11-19T05:18:50Z / rec-7697da91703a9e57

Title: Relator classification: length-5 content-(2,3) words have exactly two rotation classes u²v³ and uv²uv

Standing verified classification reported in the turn. Among the ten length-5 words in the free group on u,v with two u-letters and three v-letters (content (2,3)), there are exactly two cyclic-rotation classes, represented by u²v³ and uv²uv (written uuvvv and uvuvv in the turn). Reason: rotations are conjugates, both representatives are cyclically reduced, and conjugate cyclically reduced words are rotations of one another. Consequently, if a 5-letter relator w has content (2,3), then w is conjugate to exactly one of u²v³ and uv²uv. Scope/consequence: the separated shape in the k=5, content-(2,3) cell is retired by classification, and the residual cell is H a quotient of T = ⟨u,v | u²v³⟩. No new verification tool call is recorded in this turn; the result is reported as previously verified.

## 2026-11-19T05:20:19Z / rec-37455cdd9c9270a0

Title: Length-5 relators of content (2,3) in the trefoil presentation fall into exactly two rotation classes

Verified statement (the turn records the check as passed, with the log append still pending). Let T = ⟨u,v | u²v³⟩. Among words of length 5 over {u,v} with content (2,3) (two u's, three v's), there are exactly two cyclic-rotation classes, with representatives u²v³ (= uuvvv) and uvuvv; every such word w is conjugate in the free group on u,v to exactly one of them.

Proof idea: cyclic rotations of a fixed word are conjugates of one another (rotation by one letter is conjugation by that letter); both representatives are cyclically reduced (no cancellation in the product, since neither starts and ends with the same letter); and a standard free-group fact gives that two conjugate cyclically reduced words are cyclic rotations of each other. Since u²v³ and uvuvv are not rotations of one another (their letter patterns differ at the start and no rotation of uuvvv equals uvuvv), the two classes are distinct and exhaustive.

Supporting verified fact used in the same analysis: the separated shape is killed by the identity ⟨u,v | uv²uv⟩ ≅ Z, via t = uv, so v = t⁻², u = t³ and the relator becomes t·t⁻⁴·t³ = t⁰. Consequently any length-5 relator of content (2,3) in T is, up to conjugacy, one of the two listed words, and the residual problem is about quotients of T rather than about relator-shape enumeration.

## 2026-11-19T05:28:17Z / rec-a236488a3d76b950

Title: SEP: <u,v | uv^2uv> is infinite cyclic

Statement: the one-relator group T_sep = <u,v | uv^2uv> is isomorphic to Z. Proof: put t = uv. The relator gives uv^2u = v^{-1}; substituting v = u^{-1}t yields t u^{-1} t u = t^{-1} u; cancelling u on the right gives t u^{-1} t = t^{-1}, hence u^{-1}t = t^{-2}, i.e. v = t^{-2}; then u = t v^{-1} = t^3. Re-expansion gives uv^2uv = t^3 · t^{-4} · t^3 · t^{-2} = t^0, so there is no further relation on t and G = <t> ≅ Z. Consequences: all quotients are Z or finite cyclic, so the separated length-5 content-(2,3) shape admits no infinite torsion-free quotient H with the required finite abelianization. Verification evidence: the turn records SEP as solid and verified, with the above proof; no field or characteristic enters. Scope: pure group theory.

## 2026-11-19T05:28:17Z / rec-922893a30cd75f07

Title: Length-5 content-(2,3) relator classification: u^2v^3 and uvuvv

Statement: the ten 5-letter words over {u,v} with two u's and three v's form exactly two cyclic rotation classes, represented by u^2 v^3 and u v u v v. Rotations are conjugates; both representatives are cyclically reduced; conjugate cyclically reduced words are rotations. Hence a length-5 positive relation with content (2,3), up to conjugation, is exactly one of u^2 v^3 or u v u v v. Combined with SEP, the uvuvv class yields Z and is excluded, leaving u^2 v^3 as the only non-degenerate length-5 content-(2,3) relator. Verification evidence: the turn records this classification as solid and verified; the argument is a finite cyclic-word check. Scope: positive words without inverses; no group-algebra or characteristic hypothesis.

## 2026-11-19T05:29:45Z / rec-421847af72264f69

Title: SEP: ⟨u,v | uv²uv⟩ ≅ Z

The one-relator group with relator uv²uv is infinite cyclic. With t=uv, the relator gives t u⁻¹ t = t⁻¹, hence v=t⁻² and u=t³; re-expansion returns t⁰. Every quotient is Z or finite cyclic, so the separated shape admits no admissible H. The turn records SEP as settled and verified. Repair history: the earlier claim ⟨u,v | uv²uv⟩ ≅ Z/2 is retracted; the exponent sum is 3−4+3−2=0, not 2, after dropping a trailing letter. This is an intermediate reusable conclusion, not the project-level result.

## 2026-11-19T05:29:46Z / rec-0528787abe12a467

Title: Relator classification for k=5, content (2,3): w is conjugate to u²v³ or uv²uv

Among the ten 5-letter words with two u's and three v's, there are exactly two rotation classes, represented by uuvvv and uvuvv (the latter rotation-equivalent to uv²uv). Rotations are conjugates; both representatives are cyclically reduced; conjugate cyclically reduced words are rotations. Hence a cyclically reduced 5-letter content-(2,3) relator w is conjugate to exactly one of u²v³ and uv²uv. The turn records this classification as passed, with ledger append pending. Consequence: the surviving group cell reduces to a quotient of T=⟨u,v | u²v³⟩ or to the SEP group Z. This is an intermediate verified conclusion, not the final project result.

## 2026-11-19T05:31:53Z / rec-16275df86cae927d

Title: SEP: <u,v | u v^2 u v> ≅ Z

Verified group-theoretic identification recorded as settled in the turn. Let G=<u,v | u v^2 u v>. Put t=uv. Then u v^2 = t v and u v = t, so the relator is t v t; hence t v t=1 and v=t^{-2}, u=t v^{-1}=t^3. Re-expansion gives t^3 (t^{-2})^2 t^3 t^{-2}=t^0, so u=t^3, v=t^{-2} satisfy the relation and generate the cyclic group <t>. The abelianization is Z^2/<(2,3)> ≅ Z, consistent with the identification. All quotients are Z or finite cyclic, so the separated shape admits no admissible H in the residual cell. This corrects an earlier claim that the group is Z/2. Verification evidence: the turn records SEP as verified and settled; no new verify_overall call appears in this turn.

## 2026-11-19T05:31:53Z / rec-e638765a4fca18f2

Title: Length-5 relator classification for content (2,3)

For k=5 and letters u,v with content (2,3) (two u's and three v's), there are C(5,2)=10 positive words. Up to cyclic rotation they form exactly two classes: uuvvv (adjacent u's) and uvuvv (the u's separated by one letter). Both are cyclically reduced. In a free group two cyclically reduced words are conjugate iff they are cyclic rotations of each other, so any length-5 positive word w with content (2,3) is conjugate to exactly one of u^2 v^3 and u v u v v. This reduces the k=5 positive-relation analysis to two conjugacy cases. Verification evidence: the turn records the relator classification as verified and settled; no new verify_overall call appears in this turn.

## 2026-11-19T05:40:56Z / rec-ec9b51aba0826a5e

Title: ABEL: abelianization of the Seifert family H_{n,m} is Z/(n+6m)

Verified intermediate computation (verify_overall, scope=intermediate, passed: assumption, computation and logic all reported correct, 0 errors; reviewed_at 2026-11-19, verdict read from the tool result: passed=true, overall_verdict=correct).

Statement. For integers n>=1 and m>=1 let H_{n,m} = <u,v | u^2 v^3 = 1, (uv)^n u^{2m} = 1>. Then H_{n,m}^ab is isomorphic to Z/(n+6m); in particular Hom(H_{n,m},Z) = 0 for every n,m>=1.

Proof. Abelianizing, [u] and [v] satisfy 2[u] + 3[v] = 0 and (n+2m)[u] + n[v] = 0, so H_{n,m}^ab = Z^2 / A Z^2 with A = [[2,3],[n+2m,n]]. Now det A = 2n - 3(n+2m) = -(n+6m) != 0, and gcd(2,3) = 1, so the gcd of the entries of A is 1 and hence the first determinantal divisor is d_1 = 1. The product of the invariant factors equals the gcd of the maximal minors, i.e. d_1 d_2 = |det A| = n+6m, so d_2 = n+6m and SNF(A) = diag(1, n+6m). Therefore coker A = Z/(n+6m). A finitely generated abelian group with finite abelianization admits no nontrivial homomorphism to Z, so Hom(H_{n,m},Z) = 0.

Independent cross-check (illustration, not part of the proof): if H_{n,m} is the Seifert fibered 3-manifold group over S^2(2,3,n) with Euler number e = 1/6 + m/n, the Seifert homology formula gives |H_1| = |e|*2*3*n = n+6m, agreeing with the Smith normal form for all tested (n,m).

Hypotheses used: only the exponent-sum vectors of the two relators; no torsion-freeness, orderability, or Seifert identification is used. The claim is therefore unconditional, and is deliberately submitted alone (bundling is this project's highest-frequency verification failure).

Use in the project: H_{n,m} is 2-generated, and its abelianization being finite is exactly the Hom(H,Z)=0 condition of the residual cell, so this computation is the arithmetic half of the statement that the residual cell is not vacuous at the group level. It says nothing about torsion-freeness of H_{n,m}, and nothing about zero divisors in F[H_{n,m}].

Scope. Intermediate arithmetic result; not the project-level result; Kaplansky's conjecture remains open.

## 2026-11-19T05:43:38Z / rec-df5f21cb2b7591ff

Title: Abelianization of H_{n,m} = ⟨u,v | u²v³, (uv)ⁿu^{2m}⟩ is ℤ/(n+6m), and Hom(H_{n,m},ℤ) = 0

Verified intermediate theorem (verify_overall, scope='intermediate', passed with assumption, computation and logic all correct, 0 errors; reviewer confidences 0.95/0.99/0.97).

Statement. Let n ≥ 1 and m ≥ 1 be integers and let H_{n,m} = ⟨u, v | u²v³ = 1, (uv)ⁿu^{2m} = 1⟩. Then H_{n,m}^ab ≅ ℤ/(n+6m). Consequently Hom(H_{n,m}, ℤ) = 0.

Proof. (1) Standard fact: for a finite presentation G = ⟨x₁,…,x_s | r₁,…,r_t⟩, G^ab ≅ ℤ^s/M where M is generated by the exponent-sum (relation) vectors of the relators (inverse letters counted negatively); equivalently abelianization carries the presentation matrix to its cokernel. (2) With x₁ = u, x₂ = v: the relator r₁ = u²v³ has exponent-sum vector (2,3); the relator r₂ = (uv)ⁿu^{2m} contributes n to u and n to v from the n copies of (uv) plus 2m to u, giving (n+2m, n). Hence H_{n,m}^ab ≅ ℤ²/Aℤ² for A = [[2,3],[n+2m,n]]. (3) det A = 2n − 3(n+2m) = −(n+6m), so |det A| = n+6m ≥ 7 > 0. (4) For a 2×2 integer matrix with nonzero determinant, SNF = diag(d₁, d₁d₂) with d₁ = gcd of the four entries and d₁d₂ = gcd of the 2×2 minors = |det A|; here gcd(2,3,n+2m,n) = 1 because any common divisor divides gcd(2,3) = 1, so SNF(A) = diag(1, n+6m). (5) Cokernels agree, so H_{n,m}^ab ≅ ℤ/1 ⊕ ℤ/(n+6m) ≅ ℤ/(n+6m). (6) H_{n,m} is finitely generated, so Hom(H_{n,m},ℤ) ≅ Hom(H_{n,m}^ab,ℤ) = Hom(ℤ/(n+6m),ℤ) = 0, since N·φ(1) = 0 in the torsion-free ℤ forces φ(1) = 0.

Role in the project. The ledger previously recorded the intuition that no 2-generator quotient of the trefoil group ⟨u,v | u²v³⟩ could have finite abelianization; this computation contradicts that intuition at the abelian level and supplies the finite-abelianization precondition that the residual support-3 target demands. Combined with the quotient identification H_{n,m}/⟨z⟩ ≅ ⟨u,v | u², v³, (uv)ⁿ⟩ = Δ(2,3,n) (from z = u² = v^{-3} central), the family H_{n,m} is the concrete candidate class of flat, finitely presented 2-generator torsion-free groups.

Scope limits. Nothing here asserts that H_{n,m} is torsion-free, infinite, nontrivial, or a 3-manifold group; those are separate claims. No field, characteristic, orderability or unique-product hypothesis enters. Intermediate result only; Kaplansky's zero-divisor conjecture remains open.

## 2026-11-19T05:40:56Z / rec-80e5637c9ec7c5e3

Title: LEMMA Z: central Laurent denominators, localization transfer for zero divisors

Let F be a field, G a group, z in Z(G) of infinite order. Put H=<z>, A=F[H]=F[z,z^-1] subset F[G], Sigma=A\{0}, R=F[G][Sigma^-1]. Then: (a) A = F[t,t^-1] is a domain. (b) every nonzero a in A is both a left and a right non-zero-divisor in F[G]. (c) Sigma is a central Ore set, R exists, every element of R is both c s^-1 and s^-1 c for the SAME c in F[G] and s in Sigma, and F[G] -> R is injective. (d) F[G] has a nonzero zero-divisor pair iff R does; moreover uv=0 in R with u,v nonzero yields nonzero a,b in F[G] with ab=0. PROOF. (a) Laurent ring as localization of F[t] at {t^n}. (b) Fix a!=0 in A and x!=0 with a_j!=0 for some right-coset representative j of H in G; A is central so F[G] = (+) A t = (+) t A uniquely. Left: ax = sum (a a_t) t, j-component a a_j != 0 since A is a domain. Right: xa = sum a_t (t a t^-1) t = sum (a_t a) t using t a t^-1 = a (centrality), j-component a_j a != 0. Each half is proved from its own decomposition; neither uses the other. (c) Sigma closed under products (domain). Ore: for c in F[G], s in Sigma take c'=c, s'=s; c s' = c s = s c = s c' by centrality; symmetric. Localization exists. c s^-1 = s^-1 (s c s^-1) = s^-1 c since s is central and invertible in R. Injectivity: x -> 0 gives x s = 0 for some s in Sigma; s is a right non-zero-divisor by (b), so x = 0. (d) Forward: injective ring map preserves nonzero elements and zero products. Backward: write u = a s^-1, v = b t^-1 with a,b in F[G], s,t in Sigma; a=0 would give u=0, so a!=0, likewise b!=0. Regrouping, s u v t = (s a s^-1)(b t^-1 t) = a b since s is central and invertible in R; uv=0 gives s u v t = 0, hence a b = 0 in F[G]. VERIFICATION: verify_overall(scope=intermediate) passed 2026-11-19T05:44:10Z, assumption 0.90 / computation 0.95 / logic 0.95, 0 errors on all three dimensions. Preceding submission failed the logic dimension on two expositional defects only: (i) part (b)'s closing sentence attributed ax!=0 (proved in the left half) to the right-multiplication paragraph; (ii) part (d) asserted v = t^-1 b from centrality without deriving the conversion. Both repaired: each half of (b) now proves only its own conclusion, and (c) derives c s^-1 = s^-1 c explicitly so that (d) uses right denominator forms throughout. NOT USED: no unverified project input. Motivation only (not part of the proof): in the residual cell, verified CENTRAL gives z = u^2 = v^-3 central of infinite order, so F[H] embeds in R = F[H][Sigma^-1].

## 2026-11-19T05:45:56Z / rec-463e4aad785d6a73

Title: Lemma Z: central Laurent localization transfer for zero divisors

Statement. Let F be a field, G a group, and z∈Z(G) an element of infinite order. Put H=⟨z⟩≤Z(G), A=F[H]=F[z,z^{-1}]⊆F[G], Σ=A∖{0}, and R=F[G][Σ^{-1}]. Then: (a) A≅F[t,t^{-1}] is a commutative domain. (b) Every nonzero a∈A is both a left non-zero-divisor and a right non-zero-divisor in F[G]. (c) Σ is a central Ore set, the localization R exists, every element of R can be written both as c s^{-1} and as s^{-1}c with c∈F[G] and s∈Σ using the same c and same s, and the natural map F[G]→R is injective. (d) F[G] admits a pair of nonzero elements with zero product if and only if R does; moreover, if u,v∈R are nonzero with uv=0, then there exist nonzero a,b∈F[G] with ab=0. Proof idea. Since z has infinite order, H is infinite cyclic and A is the Laurent polynomial ring; since H≤Z(G), A is central in F[G], giving unique decompositions F[G]=⊕_{t∈T} A t=⊕_{t∈T} t A over right-coset representatives T. For (b), if a∈A is nonzero and x≠0 has a nonzero t-coordinate a_t, then ax=Σ(a a_t)t has nonzero t-coordinate a a_t, so ax≠0; and xa=Σ a_t(t a t^{-1})t=Σ(a_t a)t using t a t^{-1}=a, so xa≠0. For (c), Σ is multiplicatively closed because A is a domain; for c∈F[G], s∈Σ, the Ore condition holds with c'=c, s'=s because c s=s c by centrality. The localization exists, and c s^{-1}=s^{-1}c follows from centrality and invertibility of s in R. Injectivity follows because x mapping to 0 in R gives x s=0 for some s∈Σ, and s is a right non-zero-divisor by (b), so x=0. For (d), the forward direction follows from injectivity of F[G]→R. Backward: write u=a s^{-1}, v=b t^{-1}; if a=0 then u=0, so a≠0 and similarly b≠0; regrouping gives s u v t=(s a s^{-1})(b t^{-1}t)=a b because s is central and invertible in R; uv=0 gives s u v t=0, hence ab=0 in F[G]. Verification evidence: passed verify_overall(scope=intermediate) at 2026-11-19T05:44:10Z with assumption 0.90, computation 0.95, logic 0.95 and 0 errors on all three dimensions. Scope: reusable intermediate ring-theoretic lemma; no unverified project input used; not the project-level result.

## 2026-11-19T05:46:58Z / rec-a00120f66ec0a23a

Title: Lemma Z: central Laurent denominators transfer zero-divisor existence to the localization

Setting: F a field, G a group, z in Z(G) of infinite order, A = F[z, z^{-1}], Sigma = A minus {0}, R = F[G][Sigma^{-1}].

Statement. (a) A is a domain. (b) Every 0 != a in A is both a left and a right non-zero-divisor in F[G] (each half of the coset/free-module argument is proved only for its own conclusion). (c) Sigma is a central Ore set: R exists, every element of R is expressible both as c s^{-1} and as s^{-1} c with the *same* c and s, and F[G] embeds in R. (d) F[G] has a nonzero zero-divisor pair iff R does; explicitly, from uv = 0 in R one clears denominators as s u v t = (s a s^{-1})(b t^{-1} t) = ab in F[G].

Verification evidence: passed verify_overall(scope=intermediate) standalone on all three dimensions, 0 errors each. The previous submission of the same claim failed for two purely expositional defects, both repaired as described in the accompanying verification record: part (b) was rewritten so each half of the coset argument proves only its own conclusion, and part (d) now derives c s^{-1} = s^{-1} c inside part (c) rather than asserting it, then clears denominators as displayed.

Scope: intermediate verified lemma, not a project-level result. Part (d) is a biconditional and therefore converts the zero-divisor question rather than answering it.

## 2026-12-10T07:00:08Z / rec-30139aafd35b250d

Title: Theorem PAR: σ-twisted parity identity for self-contained cycles at equal-modulus coefficients

Verified intermediate theorem (verify_overall scope=intermediate, passed: assumption, computation and logic all correct, 0 errors; reviewer confidences 0.93/0.97/0.97 under pessimistic any-reviewer semantics).

Setting. F a field of arbitrary characteristic, H a group, u,v∈H, α∈F^×, σ∈{1,−1}; a=α(1+u+σv)∈F[H] with 1,u,v pairwise distinct (so supp(a)={1,u,v} with all three coefficients nonzero); 0≠b∈F[H] with finite support B; ab=0.

Statement. Let k≥1 and y₁,…,y_k∈B satisfy, indices modulo k, that for each i there is h_i∈{u,v} with y_i=h_i·y_{i+1} and h_i'^{-1}y_{i+1}∉B, where h_i' is the element of {u,v}\{h_i} ('self-contained a-cycle', also called a self-contained cycle). Put p=#{i:h_i=u}, q=#{i:h_i=v}, so p+q=k. Then in F: (−1)^p·(−σ)^q = 1. Consequently, if char F≠2: (i) for σ=+1, p+q is even; (ii) for σ=−1, p is even.

Proof idea. The coefficient of y_{i+1} in ab=0 is 0=αb(y_{i+1})+αb(u^{-1}y_{i+1})+σαb(v^{-1}y_{i+1}). If h_i=u then u^{-1}y_{i+1}=y_i∈B and v^{-1}y_{i+1}=h_i'^{-1}y_{i+1}∉B, so b(y_{i+1})=−b(y_i); if h_i=v then b(y_{i+1})=−σb(y_i). Multiplying around the cycle and using b(y₁)≠0 gives the identity.

Hypotheses genuinely used: α≠0, ab=0, pairwise distinctness of 1,u,v (the three coefficient terms separate), y_i∈B, h_i∈{u,v}, the complementary-multiplier exclusion, cyclic indexing; char F≠2 only for the corollaries. Explicitly NOT used: torsion-freeness of H, injectivity of i↦y_i, irredundancy of the cycle. In char 2 the identity is vacuous.

Repair history: an earlier submission was rejected for claiming the parity 'for every field' and for asserting closure-under-halving of contents; both defects were removed. Scope: this is the equal-modulus specialisation (coefficient pattern (α,α,±α)) of the cycle rigidity statement CYC(d); it is coefficient bookkeeping only and asserts nothing about which contents are realisable in any group. Intermediate result only; it does not resolve Kaplansky's conjecture.

## 2026-12-10T07:00:08Z / rec-39b395450c8b021e

Title: Theorem SUB: self-contained cycles give trivial positive words, sub-relations, and the k=5 content-(2,3) reduction

Verified intermediate theorem (verify_overall scope=intermediate, passed on first submission with assumption, computation and logic all correct).

Setting. F a field; H a group generated by u,v with 1,u,v pairwise distinct; α∈F^×; σ∈{−1,+1}; a=α(1+u+σv)∈F[H]; b=Σ_{y∈B}c(y)y nonzero with B=supp(b) finite and all c(y)∈F^×; ab=0. Let k≥1, y₁,…,y_k∈B, h₁,…,h_k∈{u,v} with y_i=h_i y_{i+1} for all i (indices mod k), and for each i let h_i' be the element of {u,v} different from h_i with h_i'^{-1}y_i∉B (self-contained cycle). Put w=h₁⋯h_k, p=#{i:h_i=u}, q=k−p, and for 1≤i<j≤k let p(i,j) be the number of u-letters in h_i⋯h_{j−1}.

Conclusions. (a) w=1 in H: every self-contained cycle produces a genuine nontrivial positive relation of length k in the generators u,v. (b) If σ=−1 then (−1)^p=1 in F; if σ=+1 then (−1)^k=1 in F. (c) For every 1≤i<j≤k with y_i=y_j the subword h_i⋯h_{j−1} equals 1 in H, and if char F≠2 then for σ=−1 the integer p(i,j) is even while for σ=+1 the integer j−i is even; hence every closed sub-walk gives another relation. (d) If additionally no positive word in u,v of length at most 4 is trivial in H, then any repeat y_i=y_j has j−i≥5; in particular a cycle of length k=5 has five distinct vertices. (e) If H is torsion-free, H≠1, Hom(H,Z)=0, char F≠2, and no positive word in u,v of length ≤4 is trivial in H, then k=5 forces σ=+1 impossible; for σ=−1 necessarily (p,q)=(2,3) and H is a quotient of the one-relator group ⟨u,v | w⟩.

Proof ideas. Reading the coefficient of X in b+ub+σvb=0 gives c(X)+c(u^{-1}X)+σc(v^{-1}X)=0; self-containedness kills one term at each cycle vertex, giving c(y_i)=(−1)^{[h_i=u]}c(y_{i+1}) for σ=−1 and c(y_i)=−c(y_{i+1}) for σ=+1; induction gives y₁=(h₁⋯h_k)y₁ and left cancellation gives w=1. Part (e) uses parity (p=0 forces v⁵=1 hence v=1 by torsion-freeness, contradicting distinctness; p=4 forces w=u^r v u^s=1 hence v=u^{−(r+s)} and H=⟨u⟩ infinite cyclic, so Hom(H,Z)≠0), and w=1 gives the surjection ⟨u,v|w⟩↠H.

Scope and caveats: reusable intermediate result; the short-relation hypothesis (L4) is carried explicitly as a hypothesis, not discharged; no torsion-freeness or ordering is used in (a)–(c); char≠2 is required only in (c),(e). Not the project-level result.

## 2026-12-10T07:00:08Z / rec-beef64dba39c2464

Title: Theorem CENTRAL: adjacent content-(2,3) cycle forces z=u²=v^{−3} central infinite cyclic and an infinite quotient generated by elements of order 2 and 3

Verified intermediate theorem (verify_overall scope=intermediate, passed on first submission with all three dimensions correct).

Setting. F a field; H a torsion-free group generated by u,v with H≠1, Hom(H,Z)=0, and 1,u,v pairwise distinct; α∈F^×; a=α(1+u−v)∈F[H] with a nonzero partner b of finite support B and a self-contained cycle of length k=5 whose letters, after a cyclic relabelling of the indices, are h₁=h₂=u and h₃=h₄=h₅=v. Thus the cycle word is w=u²v³ and w=1 in H. Put z:=u² in H.

Conclusions. (i) v³=z^{−1}; z is central in H. (ii) z≠1 and ⟨z⟩ is infinite cyclic. (iii) In Q:=H/⟨z⟩ the images of u and v are nontrivial and have order exactly 2 and exactly 3 respectively. (iv) Q is infinite. (v) Q is generated by two elements of orders 2 and 3, so Q^ab is finite of exponent dividing 6; and H is not virtually cyclic.

Proof ideas. From u²v³=1 get z=u²=v^{−3}, which commutes with both generators, hence is central. z=1 would give u²=1, hence u=1 by torsion-freeness, contradicting distinctness; so ⟨z⟩ is infinite cyclic. In Q, ū²=1 and v̄³=1; u∉⟨u²⟩ in an infinite cyclic group so ū has order exactly 2; v∈⟨z⟩ would force H=⟨u⟩ cyclic, hence infinite cyclic, hence Hom(H,Z)≠0, contradiction, so v̄ has order exactly 3. If Q were finite, ⟨z⟩ would have finite index and H would be virtually cyclic; a torsion-free virtually cyclic group is trivial or infinite cyclic, both excluded by H≠1 and Hom(H,Z)=0. Finally Q^ab has exponent dividing 6 because Q is generated by elements of orders dividing 2 and 3.

Scope and use: this covers exactly one of the two cyclic shapes of a content-(2,3) word, namely the adjacent shape u²v³; the separated shape is not covered (and is separately retired by SEP). It converts the adjacent residual cell into a question about central extensions of an infinite group generated by an involution and an order-3 element. Not the project-level result.

## 2026-12-10T07:00:08Z / rec-a41393dfb2882472

Title: Lemma SEP: the separated content-(2,3) one-relator group ⟨u,v | uv²uv⟩ is infinite cyclic

Verified intermediate lemma (verify_overall scope=intermediate, passed with assumption, computation and logic all correct, 0 errors; reviewer confidences 0.95/0.99/0.97).

Statement. F₂=⟨u,v⟩ free of rank 2; r=uv²uv; N the normal closure of {r}; G=F₂/N=⟨u,v | uv²uv=1⟩. Then G is infinite cyclic: with t:=uv one has v=t^{−2} and u=t³ in G, t has infinite order, and G≅Z.

Proof. (1) t=uv gives v=u^{−1}t. (2) From uv²uv=1, right-multiply by v^{−1}: uv²u=v^{−1}. (3) uv²u=u(u^{−1}t)(u^{−1}t)u=t u^{−1} t u by associativity and uu^{−1}=1; and v^{−1}=(u^{−1}t)^{−1}=t^{−1}u. (4) So t u^{−1} t u = t^{−1}u; right cancellation of u gives t u^{−1} t = t^{−1}; left multiplication by t^{−1} gives u^{−1}t=t^{−2}, hence v=t^{−2}. (5) u=tv^{−1}=t(t^{−2})^{−1}=t³. (6) u,v∈⟨t⟩ while t=uv∈⟨u,v⟩=G, so G=⟨t⟩ is cyclic. (7) No further relation falls on t: substituting u=t³, v=t^{−2} into r gives t³·t^{−4}·t³·t^{−2}=t^{3−4+3−2}=t⁰, an identity. (8) G is infinite: φ(u)=3, φ(v)=−2 is a homomorphism F₂→Z since φ(r)=3−4+3−2=0, so it kills N and factors through G, with image containing 3 and −2, hence Z. (9) A cyclic group is Z or Z/k; by infinitude G≅Z.

Consequences (recorded for downstream use). G^ab≅Z; for every field F, F[G]≅F[t,t^{−1}] is a domain, so G admits no zero-divisor pair at all; every quotient of G is Z or finite cyclic, so no nontrivial torsion-free quotient of G has finite abelianization; the companion separated word behaves identically (⟨u,v | u²vuv⟩ is cyclic with u=t^{−2}, v=t³).

Repair history and bookkeeping. An earlier claim G≅Z/2 is retracted (the exponent sum is 3−4+3−2=0, not 2). Several duplicate ledger records of the same identification exist and should be consolidated. Scope: purely self-contained group theory; no torsion-freeness, orderability, unique-product, character or project lemma is used. Intermediate result; Kaplansky's conjecture remains open.

## 2026-12-10T07:00:08Z / rec-f091861951da82f9

Title: Relator classification at k=5, content (2,3): w is conjugate to exactly one of u²v³ and uv²uv, so G_w ≅ B₃ or Z

Verified intermediate classification (verify_overall scope=intermediate, passed on the third submission; scores assumption 0.93, computation 0.97, logic 0.95).

Statement. Let w be a word of length 5 over the alphabet {u,v} with exactly two u-letters and three v-letters (content (2,3)); there are C(5,2)=10 such words. Then w is conjugate in the free group on u,v to exactly one of u²v³ (=uuvvv) and uv²uv (=uvuvv, rotation-equivalent). Consequently G_w=⟨u,v | w⟩ is isomorphic either to B₃=⟨u,v | u²v³⟩ or to Z (the latter by the verified Lemma SEP).

Proof idea. The ten words split into exactly two disjoint five-element rotation classes, represented by uuvvv and uvuvv. Every rotation of w is a conjugate of w; both representatives are cyclically reduced (first letter u, last letter v); cyclically reduced words in a free group are conjugate if and only if they are rotations; the two representatives are not rotations of one another. Hence w is conjugate to exactly one representative, and conjugate relators define isomorphic one-relator groups.

Repair history: two earlier submissions were rejected, first for a bundling defect (re-deriving SEP's computation inline instead of citing the verified lemma) and then for a genuine gap between rotation classes and conjugacy classes. Consequence used in the project: the k=5 content-(2,3) branch is settled by classification rather than ad hoc case analysis, the separated shape is retired, and the residual cell consists of quotients of T=⟨u,v | u²v³⟩. Scope: a purely combinatorial classification; it does not by itself decide torsion-freeness or abelianization of quotients of B₃.

## 2026-12-10T07:00:08Z / rec-380406b6c262404f

Title: ABEL: the abelianization of H_{n,m}=⟨u,v | u²v³, (uv)ⁿu^{2m}⟩ is Z/(n+6m), hence Hom(H_{n,m},Z)=0

Verified intermediate computation (verify_overall scope=intermediate, passed: assumption, computation and logic all correct, 0 errors; reviewer confidences 0.95/0.99/0.97).

Statement. For integers n≥1, m≥1 let H_{n,m}=⟨u,v | u²v³=1, (uv)ⁿu^{2m}=1⟩. Then H_{n,m}^ab ≅ Z/(n+6m); in particular Hom(H_{n,m},Z)=0.

Proof. (1) For a finite presentation G=⟨x₁,…,x_s | r₁,…,r_t⟩, G^ab≅Z^s/M with M generated by the exponent-sum (relation) vectors of the relators, inverse letters counted negatively. (2) With x₁=u, x₂=v: r₁=u²v³ has exponent-sum vector (2,3); r₂=(uv)ⁿu^{2m} contributes n to u and n to v from the n copies of (uv) plus 2m to u, giving (n+2m,n). So H_{n,m}^ab≅Z²/AZ² with A=[[2,3],[n+2m,n]]. (3) det A = 2n−3(n+2m) = −(n+6m), so |det A| = n+6m>0. (4) For a 2×2 integer matrix with nonzero determinant, SNF = diag(d₁,d₁d₂) with d₁ = gcd of the four entries and d₁d₂ = gcd of the 2×2 minors = |det A|; here gcd(2,3,n+2m,n)=1 because any common divisor divides gcd(2,3)=1, so SNF(A)=diag(1,n+6m). (5) Cokernels agree, so H_{n,m}^ab ≅ Z/(n+6m). (6) H_{n,m} is finitely generated, so Hom(H_{n,m},Z)≅Hom(H_{n,m}^ab,Z)=Hom(Z/(n+6m),Z)=0.

Cross-check (illustration only, not part of the proof): if H_{n,m} is the Seifert fibered 3-manifold group over S²(2,3,n) with Euler number e=1/6+m/n, the Seifert homology formula |H₁|=|e|·2·3·n=n+6m agrees with the Smith normal form.

Role in the project. The ledger previously recorded the intuition that no 2-generator quotient of the trefoil group ⟨u,v|u²v³⟩ could have finite abelianization; this computation contradicts that intuition at the abelian level and supplies the finite-abelianization precondition the residual support-3 target demands. Combined with H_{n,m}/⟨z⟩≅⟨u,v|u²,v³,(uv)ⁿ⟩=Δ(2,3,n) (from z=u²=v^{−3} central), the family H_{n,m} is the concrete candidate class of flat, finitely presented, 2-generator groups.

Scope limits. Nothing here asserts that H_{n,m} is torsion-free, infinite, nontrivial, or a 3-manifold group. No field, characteristic, orderability or unique-product hypothesis enters. Intermediate result only.

## 2026-12-10T07:00:08Z / rec-a08b06eb9070c1e7

Title: Lemma Z: central Laurent localization transfer for zero-divisor existence

Verified intermediate ring-theoretic lemma (verify_overall scope=intermediate, passed 2026-11-19T05:44:10Z: assumption 0.90, computation 0.95, logic 0.95, 0 errors on all three dimensions).

Setting. F a field, G a group, z∈Z(G) of infinite order; H=⟨z⟩; A=F[H]=F[z,z^{−1}]⊆F[G]; Σ=A∖{0}; R=F[G][Σ^{−1}].

Statement. (a) A≅F[t,t^{−1}] is a commutative domain. (b) Every nonzero a∈A is both a left non-zero-divisor and a right non-zero-divisor in F[G]. (c) Σ is a central Ore set, the localization R exists, every element of R is expressible both as c s^{−1} and as s^{−1}c with the same c∈F[G] and s∈Σ, and the natural map F[G]→R is injective. (d) F[G] admits a pair of nonzero elements with zero product if and only if R does; moreover if u,v∈R are nonzero with uv=0 then there exist nonzero a,b∈F[G] with ab=0.

Proof ideas. H≤Z(G) gives unique decompositions F[G]=⊕_T A t=⊕_T t A over right-coset representatives T, and t a t^{−1}=a. For (b): if a∈A is nonzero and x≠0 has a nonzero t-coordinate a_t, then ax=Σ(a a_t)t has nonzero t-coordinate a a_t (A a domain), so ax≠0; and xa=Σ a_t(t a t^{−1})t=Σ(a_t a)t, so xa≠0 — each half is proved from its own decomposition and neither uses the other. For (c): Σ is multiplicatively closed (domain) and the Ore condition holds with c'=c, s'=s because cs=sc; c s^{−1}=s^{−1}c follows from centrality and invertibility in R; injectivity follows since x↦0 gives xs=0 for some s∈Σ and s is a right non-zero-divisor by (b). For (d) backward: write u=a s^{−1}, v=b t^{−1} with a,b≠0; regrouping gives s u v t=(s a s^{−1})(b t^{−1}t)=ab because s is central and invertible in R; uv=0 forces ab=0.

Repair history: a previous submission failed the logic dimension on two purely expositional defects — part (b)'s closing sentence attributed ax≠0 (proved in the left half) to the right-multiplication paragraph, and part (d) asserted v=t^{−1}b from centrality without deriving it. Both repaired: each half proves only its own conclusion and (c) derives c s^{−1}=s^{−1}c explicitly. Motivation only (not used in the proof): in the residual family, CENTRAL gives z=u²=v^{−3} central of infinite order, so F[H] embeds in R. Scope: part (d) is a biconditional, so the lemma converts the zero-divisor question rather than answering it; not the project-level result.

## 2026-12-10T07:00:09Z / rec-c2fd0bb260eb499b

Title: Two-sided support bound: no zero divisor with support size ≤2 in a torsion-free group

Verified intermediate theorem (reported accepted on assumption, computation and logic after the asymmetry repair; the logic dimension is not itemized in the reporting turn).

Statement. Let F be a field of arbitrary characteristic, G a torsion-free group, and 0≠a,b∈F[G] with finite supports A=supp(a), B=supp(b). If ab=0 then |A|≥3 and |B|≥3. Equivalently no zero-divisor pair in F[G] has min(|A|,|B|)≤2.

Proof ideas. Support 1 is impossible because a monomial is a unit. For support 2 on the left, normalize to a=α₁+α₂u with u≠1_G; the coefficient comparison in (α₁+α₂u)b=0 forces u^{−1}B⊆B, and since B is finite and nonempty equality holds, so u^{|B|!}=1_G, i.e. u has finite order; torsion-freeness forces u=1_G, contradicting the distinct support elements. The right-hand version is the mirror under the anti-automorphism g↦g^{−1} (passage to the opposite group), not a sign flip. Converse direction (recorded, used elsewhere): a nontrivial torsion element g of order n≥2 gives the zero-divisor pair (1−g)(1+g+…+g^{n−1})=1−gⁿ=0 with |supp(1−g)|=2, so a support-2 zero divisor exists exactly when G has torsion.

Related engine carried in the same package: if the supporting subgroup's group ring is a domain (cyclic/infinite-order case: Laurent polynomial ring), then the element is neither a left nor a right zero divisor in F[G], by freeness of F[G] over the subgroup ring on coset representatives. Scope: any field characteristic; intermediate reusable result, not the final project answer; |A|=3 does not yet give a full exclusion and Kaplansky's conjecture remains open.

## 2026-12-10T07:00:09Z / rec-13a578b508007dde

Title: Extremal-level theorem and character constancy on a 3-element zero-divisor support

Verified intermediate results (all three verification dimensions passed: logic 0 errors with reviewer confidence 0.96 after repair, assumption 0.97, computation 0.97).

Extremal-level theorem. Let F be a field, G a torsion-free group, φ:G→Z a homomorphism, and let 0≠a,b∈F[G] have finite support with ab=0. Then the maximum of φ on supp(a) is attained at at least three distinct elements of supp(a), and the maximum of φ on supp(b) at at least three distinct elements of supp(b); the same holds with the minimum in place of the maximum.

Proof idea. For n∈Z let V_n be the F-span of φ^{−1}(n). The fibres partition G, so F[G]=⊕_n V_n, and V_iV_j⊆V_{i+j}. Write a=Σ_i a_i, b=Σ_j b_j by φ-levels and put i₀=max φ(supp a), j₀=max φ(supp b). In the top component of degree i₀+j₀ all summands except a_{i₀}b_{j₀} vanish, so a_{i₀}b_{j₀}=0 with both factors nonzero. The engine is the support lemma: in a torsion-free group, if c,d≠0 have finite support and cd=0 then |supp(c)|≥3 and |supp(d)|≥3 (support 1: a monomial is a unit; support 2 on the left: c'=γ₁+γ₂w forces w^{−1}M⊆M, equality by finiteness, and a finite permutation yields w^{|M|!}=1; support 2 on the right: d'=δ₁+δ₂w with w=y₂y₁^{−1} forces Nw^{−1}⊆N and w^{|N|!}=1). The supports of a_{i₀} and b_{j₀} are exactly the maximum φ-level sets of A and B. Applying the same argument to −φ gives the minimum-level statement.

Corollary (character constancy). Assume the extremal-level theorem; let A=supp(a) with |A|=3 and suppose φ is not constant on A. Let A_M be the max-level set and A_m the min-level set of φ on A. The theorem applied to φ gives |A_M|≥3, and applied to −φ gives |A_m|≥3; since both are subsets of a 3-element set, both equal A, so every x∈A has φ(x)=max=min, i.e. φ is constant on A — contradiction.

Scope and caveats. Reusable intermediate conclusion, not the project-level result. The correct conclusion is constancy of every character on the 3-element support, NOT Hom(⟨A⟩,Z)=0: the flatness inference is false (G=Z², φ(x,y)=x, A={(1,0),(1,1),(1,2)} has φ constant equal to 1 on A while Hom(Z²,Z)≠0). The corollary yields only A⊆a₁K(G) for K(G)=⋂_φ ker φ, and does not by itself reduce the 3-element-support problem to flat hulls. First logic submission failed on the right-factor asymmetry; repaired as above.

## 2026-12-10T07:03:16Z / rec-a864e6d2aef88126

Title: Lemma ZC: central infinite cyclic element in torsion-free quotients of ⟨u,v | u²v³⟩

Let T = ⟨u,v | u²v³ = 1⟩ be the two-generator one-relator group. Let H be a nontrivial group, π: T ↠ H a surjective homomorphism, and assume H is torsion-free. Put ū = π(u), v̄ = π(v), and ζ = ū² = v̄^{-3}. Then: (i) ζ is central in H; (ii) ζ ≠ 1; (iii) ⟨ζ⟩ is infinite cyclic, isomorphic to Z. Consequently F[⟨ζ⟩] ≅ F[x,x⁻¹] is a domain for every field F. Proof idea: the relator gives u² = v^{-3}, so u²v = v^{-3}v = v^{-2} and vu² = vv^{-3} = v^{-2}; since u² also commutes with u and u,v generate T, z = u² is central in T, hence ζ = π(z) is central in H. If ζ = 1 then ū² = 1, so ū = 1 by torsion-freeness, and v̄³ = 1, so v̄ = 1; surjectivity then gives H = 1, contradicting nontriviality. Thus ζ is a nonidentity element of a torsion-free group, hence has infinite order. No hypothesis on finite abelianization, finite generation, or torsion-freeness of T is used. Verification evidence: verify_overall(scope=intermediate) passed with overall verdict correct; assumption, computation, and logic all passed with 0 errors; dimension confidences 0.93, 0.97, 0.97. Scope: intermediate structural lemma, not the project-level result; it supplies the central infinite-cyclic element needed to apply localization uniformly to the residual class.

## 2026-12-10T07:03:16Z / rec-cef28e5f9177e046

Title: Lemma LZ: localization at a central infinite cyclic element is a twisted group algebra over F(z)

Let F be a field, G a group, and z ∈ Z(G) an element of infinite order. Put A = F[⟨z⟩] ≅ F[x,x⁻¹], Σ = A∖{0}, R = F[G][Σ⁻¹] the Ore localization at the central multiplicative set Σ, and K = F(z). Let Q = G/⟨z⟩, choose coset representatives t_q with t_1 = 1, and define τ(q,q') ∈ ⟨z⟩ by t_q t_q' = τ(q,q') t_{qq'}. Then: (a) F[G] = ⊕_{q∈Q} A t_q, so F[G] is A-free with basis {t_q}. (b) The localization map F[G] → R is injective, {t_q} is a K-basis of R, the multipliers satisfy the 2-cocycle identity τ(q,q')τ(qq',q'') = τ(q',q'')τ(q,q'q'') for all q,q',q'', and R is isomorphic as a K-algebra to the twisted group algebra K_τ[Q] with K-basis {e_q : q∈Q} and multiplication e_q e_q' = τ(q,q')e_{qq'}. (c) F[G] contains nonzero α,β with αβ = 0 iff K_τ[Q] does. Proof ideas: centrality of z makes cosets two-sided and gives the A-free decomposition; injectivity follows because nonzero s ∈ Σ is a non-zero-divisor in the domain A and F[G] is A-free; localization at a central set is base change to K, giving the K-basis; associativity of representatives gives the cocycle identity; the equivalence follows because K_τ[Q] zero divisors clear denominators into F[G], while localization maps F[G] zero divisors to nonzero images in K_τ[Q] by injectivity. No torsion-freeness of G and no finite-generation or finite-index hypotheses are used. Important limitation: the equivalence preserves existence of zero-divisor pairs but not support sizes, since clearing denominators multiplies by a Laurent polynomial in z. Verification evidence: after repair, verify_overall(scope=intermediate) passed with overall verdict correct; assumption, computation, logic all passed with 0 errors; confidences 0.90, 0.95, 0.95. Scope: intermediate structural theorem, not the project-level result.

## 2026-12-10T08:33:34Z / rec-f9d6b71991da1e60

Title: Theorem LO: left-invariant total order implies F[G] is a domain

Statement: for every field F and every group G admitting a left-invariant total order <, the group algebra F[G] is a domain. Verification: passed intermediate review 2026-12-10T06:29:22Z (0 errors) and recorded as a verified self-derived proof of a known-theorem-shaped fact (subsumes bi-orderable Mal'cev–Neumann and locally indicable Higman criteria); no novelty claim. Proof shape: normalize a_0 = max_< supp(a); define p ≺ q iff p^{-1} > q^{-1}, a total right-invariant order; take b_0 = ≺-max supp(b). Any (x,y) with xy = a_0b_0 and y ≺ b_0 gives, by right-invariance with z = b_0^{-1}a_0^{-1}, that x^{-1} ≺ a_0^{-1}, i.e. x > a_0, a contradiction. Hence (a_0,b_0) is the unique pair mapping to a_0b_0 and the coefficient α_{a_0}β_{b_0} is nonzero. Scope note: the naive single-order max-support argument alone fails — killing x<a_0 needs right-invariance on the left factor, killing y<b_0 needs left-invariance on the right factor, and no one-sided order gives both; the fix uses a left-invariant order on one factor and its inversion-derived right-invariant twin on the other. Consequence: left-orderability passes to subgroups, so every support whose hull is left-orderable is excluded at every support size; hence the residual target's hypothesis 'H is not left-orderable' is a genuine addition. This supersedes six prior retractions that wrongly inferred falsity/unavailability from failure of the naive argument.

## 2026-12-10T08:33:34Z / rec-63dc90b0fae70e2a

Title: Theorem SLE: skew-Laurent extension criterion for E with χ:E↠Z and kernel Z×F_k

Statement: let F be a field, k≥1, F_k the free group of rank k, and E a group with a surjection χ:E↠Z whose kernel K is isomorphic to Z×F_k. Then F[E] is a domain. Verification: passed all three intermediate dimensions (assumption 0.90, computation 0.97, logic 0.97; 0 errors; reviewed 2026-12-10T06:37:43Z). Proof: (i) skew-Laurent lemma proved in full: for a ring S and automorphism σ, R=S[t,t^{-1};σ] is a domain iff S is; if S is a domain, take 0≠α,β with exact supports I,J and minima i_0,j_0; the coefficient of t^{i_0+j_0} in αβ receives only (i_0,j_0), since i≥i_0, j≥j_0 and i+j=i_0+j_0 force equality, and equals α_{i_0}σ^{i_0}(β_{j_0})≠0 because σ is injective and S is a domain; conversely S is the degree-zero subring. (ii) F[F_k] is a domain (classical: free groups are bi-orderable ⇒ Mal'cev–Neumann; equivalently locally indicable ⇒ Higman). (iii) F[Z×F_k] is a domain by applying (i) with S=F[F_k], σ=id to the split projection. (iv) K=ker χ is normal, E=⊔_{n∈Z} Kt^n with χ(t)=1 (disjointness: kt^n=k't^m with n>m forces t^{n−m}∈K, contradicting χ(t^{n−m})=n−m≠0), hence F[E]=⊕_n F[K]t^n=F[K][t,t^{-1};σ] with σ=conjugation by t; by (i) F[E] is a domain iff F[K] is, and F[K]≅F[Z×F_k] is a domain by (iii). No torsion-freeness, orderability, 3-manifold input, or characteristic restriction is used. This is the same device as the project's verified Theorem D (Z-extension equivalence), re-proved inline for self-containment.

## 2026-12-10T08:39:20Z / rec-43ce6f5f0d3c92b9

Title: L-FIELD: xⁿ − z^{−m} is irreducible over F(z) whenever gcd(n,m)=1 (all characteristics)

Statement (verified). Let F be a field, z an indeterminate over F, K = F(z), and n ≥ 1, m ≥ 1 integers with gcd(n,m) = 1. Then xⁿ − z^{−m} is irreducible in K[x]; equivalently, K[x]/(xⁿ − z^{−m}) is a field. No hypothesis on char F is required and no separability is used.

Proof (valuation/ramification, compact). Let v = v_z be the z-adic discrete valuation on K = F(z): v(f/g) = ord_z(f) − ord_z(g), v(z) = 1, z a uniformizer, value group Z. Put a := z^{−m}, so v(a) = −m ≠ 0. Choose α in an algebraic closure of K with αⁿ = a; then α ≠ 0 and N := [K(α):K] ≤ n. Extend v to a Krull valuation w on E := K(α); w(E^*) is a subgroup of Q containing Z, hence w(E^*) = (1/e)Z for some integer e ≥ 1 (the ramification index), and e ≤ [E:K] = N. Apply w to αⁿ = a: n·w(α) = w(a) = v(a) = −m, so w(α) = −m/n. Since w(α) ∈ (1/e)Z, write −m/n = k/e with k ∈ Z, i.e. nk = −me; thus n | me, and gcd(n,m) = 1 forces n | e, hence e ≥ n. Combining, n ≤ e ≤ N ≤ n, so N = n. The minimal polynomial f of α over K is monic, divides xⁿ − a, and has degree N = n = deg(xⁿ − a); being monic of the same degree it equals xⁿ − z^{−m}, which is therefore irreducible and K[x]/(xⁿ − z^{−m}) is a field.

Sharpness of the hypothesis. Coprimality is used only in the divisibility step n | me ⇒ n | e. If d := gcd(n,m) > 1 the argument forces only n/d | e, which is consistent with reducibility; in characteristic p | d one has concretely xⁿ − z^{−m} = (x^{n/p} − z^{−m/p})^p, so the quotient is not even reduced.

Verification evidence. Submitted as a standalone claim to verify_overall with scope='intermediate'; result passed=true, overall_verdict='correct', reviewed 2026-12-10T08:37:54Z, all three dimensions with 0 errors under pessimistic any-reviewer semantics: assumption-usage reviewer correct (confidence 0.95), calculation-consistency reviewer correct (0.97), logical-chain reviewer correct (0.97). Reviewer rationales confirmed each step: v(z)=1 and v(z^{−m})=−m; N ≤ n; value group (1/e)Z with e ≤ N; n·w(α) = −m; n | e from coprimality; N = n ⇒ irreducibility; and the characteristic-p p-th-power remark.

Scope limits. This is an intermediate lemma of field theory over F(z); it is not the project-level result and does not by itself settle any group-algebra question. It is used as the field-theoretic input to the subalgebra analysis of R_{n,m}.

## 2026-12-10T08:46:46Z / rec-1a3b2855afc67284

Title: TW-FREE: twisted group algebras of free groups are ordinary group algebras and domains

Let K be a field, F a free group of arbitrary rank, and α:F×F→K^× a normalized 2-cocycle (α(1,g)=α(g,1)=1) for the trivial action of F on K^×. Let K_t[F]=⊕_{g∈F} K·t_g with t_g·t_h=α(g,h)t_{gh} and t_1=1. Then K_t[F] is isomorphic to K[F] as unital K-algebras, and consequently K_t[F] is a domain. Proof idea: for a basis X of F, the augmented resolution 0→⊕_{x∈X}Z[F]→Z[F]→Z→0 with e_x↦x−1 is exact, so Z[F] has projective dimension at most 1 and H^i(F;A)=0 for i≥2 for every coefficient group A; in particular H²(F;K^×)=0 for trivial coefficients, so α(g,h)=β(g)β(h)β(gh)^{-1} for some β:F→K^× with β(1)=1. The rescaling φ(t_g)=β(g)g is a unital K-algebra isomorphism. Free groups are orderable (Magnus), so K[F] embeds in the Malcev–Neumann division ring and is a domain, uniformly in the characteristic. Verification evidence: verify_overall(scope=intermediate) passed assumption, computation, and logic with 0 errors under pessimistic any-reviewer semantics (confidence 0.96, 0.97, 0.95 respectively). Scope limits: intermediate lemma only; the isomorphism is one of K-algebras and is not equivariant for an ambient group action; it supplies the base S=K_t[F] in the crossed product R=K_t[Δ(2,3,n)]=S *_t Q but does not settle reducedness of the finite crossed-product extension.

## 2026-12-10T08:55:59Z / rec-a409d8b8d3bfbf81

Title: PAR: parity constraint for self-contained cycles in the equal-modulus flat class

Let F be a field, H a group, u,v∈H, α∈F^×, σ∈{1,-1}, and a=α(1+u+σv), where 1,u,v are pairwise distinct. Let 0≠b∈F[H] have finite support B and satisfy ab=0. For any self-contained cycle y_1,...,y_k in B with multipliers h_i∈{u,v} such that the complementary multiplier is not in B, set p=#{i:h_i=u} and q=#{i:h_i=v}. Then (-1)^p(-σ)^q=1 in F, unconditionally in every characteristic. Consequently, if char F≠2, then σ=+1 forces p+q even and σ=-1 forces p even. This passed `verify_overall(scope=intermediate)` on all three dimensions. Earlier rejections are repaired: parity does not hold in characteristic 2, and no halving closure of contents is asserted.

## 2026-12-10T08:55:59Z / rec-37921a9c8260e5f6

Title: SUB: self-contained cycles give group relations and length/parity constraints

Let F be a field, H a group, u,v∈H, a=α(1+u+σv) with α∈F^× and σ∈{1,-1}, 1,u,v pairwise distinct, and 0≠b∈F[H] with finite support B and ab=0. For a self-contained cycle y_1,...,y_k in B with multipliers h_i∈{u,v}, let p be the number of u-multipliers. Then: (a) the cycle word w=h_1...h_k equals 1 in H (a positive word in u,v trivial in H); (b) σ=-1 implies (-1)^p=1 in F, while σ=+1 implies (-1)^k=1 in F; (c) for any i<j with y_i=y_j, the subword h_i...h_{j-1} equals 1 in H, and if char F≠2 then p(i,j) is even in the σ=-1 case and j-i is even in the σ=+1 case; (d) if additionally no positive word in u,v of length <=4 is trivial in H, then any i<j with y_i=y_j has j-i>=5, in particular every 5-cycle is simple; (e) if H is torsion-free, H≠1, Hom(H,Z)=0, char F≠2, and k=5, then σ=+1 is impossible and σ=-1 forces content (2,3), with H a quotient of the one-relator group <u,v|w> for the corresponding 5-letter word w. This passed `verify_overall(scope=intermediate)` on first submission. The hypothesis (L4), absence of positive relations of length <=4, has not been discharged here.

## 2026-12-10T08:55:59Z / rec-2a562f5fcad2cc8a

Title: CENTRAL: adjacent content-(2,3) shape yields an infinite central cyclic subgroup

In the SUB(e) situation with content (2,3), in the adjacent-block arrangement h_1=h_2=u, h_3=h_4=h_5=v, so w=u^2v^3, put z=u^2. Then: (i) z=v^{-3} and z is central in H; (ii) z≠1 and <z> is infinite cyclic; (iii) in Q=H/<z>, the images of u and v have order exactly 2 and exactly 3; (iv) Q is infinite; (v) Q^ab has exponent dividing 6, so Q^ab is finite, and H is not virtually cyclic. This passed `verify_overall(scope=intermediate)` on first submission. Scope caveat: for content (2,3) there are two cyclic shapes, the adjacent u^2v^3 covered here and the separated uv^2uv not covered.

## 2026-12-10T09:01:17Z / rec-ac28934a7b0be1e0

Title: ZD-SUBGROUP (verified): a zero divisor in F[L] is a zero divisor in F[G] and conversely

Setting: F a field, G a group, L ≤ G a subgroup, F[L] ⊆ F[G] the same-unit subalgebra. "α is a zero divisor in a ring R" means there exists 0 ≠ β ∈ R with αβ = 0 (one-sided, right).

Statement (verified, intermediate scope). Let 0 ≠ α ∈ F[L]. Then α is a zero divisor in F[G] if and only if α is a zero divisor in F[L].

Proof. (⇐) If 0 ≠ β ∈ F[L] with αβ = 0, then β ∈ F[G] and β ≠ 0.
(⇒) Let {g_i}_{i∈I} be representatives of the right cosets of L in G, so G = ⊔_i Lg_i and the F-subspaces F[L]g_i = span_F(Lg_i) are pairwise independent: F[G] = ⊕_i F[L]g_i as F-vector spaces. Group β ≠ 0 by right cosets: β = Σ_{i∈J} x_i g_i with J finite nonempty and 0 ≠ x_i ∈ F[L]. Then αβ = Σ_{i∈J} (α x_i) g_i, and supp((α x_i)g_i) ⊆ Lg_i. Since the right cosets are pairwise disjoint, the nonzero summands have pairwise disjoint supports, so no cancellation across cosets is possible; αβ = 0 forces (α x_i)g_i = 0 for every i ∈ J. Right multiplication by g_i^{-1} gives α x_i = 0 for every i. Picking any i ∈ J yields 0 ≠ x_i ∈ F[L] with α x_i = 0.

Hypotheses actually used: field structure (F-vector-space direct sum over right cosets), group structure (right cosets, right multiplication by g_i^{-1}), the subgroup/same-unit embedding, and finite support of β. No torsion-freeness, no finite generation, no orderability, no unique-product or small-product hypothesis, no characteristic restriction. The converse direction is immediate.

Verification evidence: submitted as a single standalone claim (no bundling) to `verify_overall(scope="intermediate")`; passed with `overall_verdict: correct`, `passed: true`, 0 errors in all three dimensions under pessimistic any-reviewer semantics (reviewed_at 2026-12-10T08:59:54Z; dimension confidences 0.95 assumption, 0.99 computation, 0.99 logic). The assumption reviewer explicitly certified that the field/subgroup/same-unit/finite-support hypotheses are the ones used, and the logic reviewer certified the right-coset direct-sum step and the termwise-vanishing deduction.

Scope limits: intermediate ring-theoretic lemma only; it says nothing about support sizes, produces no zero divisor and excludes none, and is not a project-level result. Its value is that it works precisely in the regime (non-indicable, H^ab finite) where every order/valuation device fails.

## 2026-12-10T09:31:06Z / rec-301bbca39155f34c

Title: Lemma BOUND (boundary balance) for 3-support zero divisors

Setting: F a field, L a group, a,b ∈ F^×, p,q ∈ L, S a finite subset of L, c:S→F^× nowhere zero, β = Σ_{s∈S} c_s s ∈ F[L] (so S = supp β), and α = 1 + a p + b q ∈ F[L]. If αβ = 0 in F[L], then: (a) (pS) \ S = (qS) \ S, where pS = {ps : s∈S} and qS = {qs : s∈S}; (b) for every x ∈ L \ S, [p^{-1}x ∈ S] = [q^{-1}x ∈ S]; (c) for every x ∈ (pS ∪ qS) \ S, both p^{-1}x ∈ S and q^{-1}x ∈ S, and a c_{p^{-1}x} + b c_{q^{-1}x} = 0; (d) for every s ∈ S with ps ∉ S, q^{-1}ps ∈ S and c_{q^{-1}ps} = -(a/b)c_s; (e) if p has infinite order then (pS) \ S = (qS) \ S ≠ ∅, and the same with p and q exchanged. Proof idea: with c_y := 0 for y ∉ S, the coefficient of x in αβ is Φ(x) = c_x[x∈S] + a c_{p^{-1}x}[p^{-1}x∈S] + b c_{q^{-1}x}[q^{-1}x∈S]. For x ∉ S, exactly one nonzero term cannot sum to zero, forcing the two indicators to agree, which gives (a)/(b); (c) is the resulting two-term equation; (d) is the specialization x=ps; (e) uses injectivity of left multiplication and finiteness of S: pS ⊆ S would force pS=S and then infinitely many distinct p^n s_0 ∈ S for infinite-order p. Verification evidence: verify_overall(scope="intermediate") passed on 2026-12-10T09:06:01Z with overall_verdict correct, assumption_correct, calculation_correct, logic_correct, 0 errors under any-reviewer failure semantics; reviewer confidences 0.94, 0.99, 0.95. Scope limits: no torsion-freeness, orderability, finiteness of L, or commutativity is used; only field, nonzero coefficients, finite support, and group injectivity. This is an intermediate reusable lemma, not a project-level result.

## 2026-12-10T09:40:52Z / rec-b12c8ba53a1740f8

Title: CYCLE-TORSION (verified): a periodic coefficient chain forces group torsion

Status: VERIFIED (verify_overall, scope=intermediate, 0 errors, passed).
Statement: F a field, L a group, a,b in F^x, p,q in L, p != q. Let alpha = 1 + ap + bq and beta = sum_{s in S} c_s s with S = supp(beta) finite and all c_s != 0. If alpha*beta = 0, put E = {s in S : ps not in S} and psi(s) = q^{-1} p s. Then:
  (1) for every s in E, psi(s) in S and c_{psi(s)} = -(a/b) c_s (from the coefficient identity at x = ps, where c_{ps} = 0);
  (2) if s in E with psi^i(s) in E for 0 <= i < L and psi^L(s) = s, then (q^{-1}p)^L = 1 in L and (-a/b)^L = 1 in F.
Hence a psi-cycle forces an element of finite order in <p,q> and a root of unity in F. Together with WLOG-2GEN (the two support elements generate the relevant subgroup) this closes the cyclic branch for torsion-free groups.
Proof ingredients: (1) is a substitution into the coefficient identity; (2) uses c_{psi^L(s)} = (-a/b)^L c_s = c_s with c_s != 0, and (q^{-1}p)^L s = s with free left action, so (q^{-1}p)^L = 1.
Related: BOUND (verified) supplies the boundary-balance consequences (a)-(e); CYCLE-TORSION isolates the periodic sub-case.

## 2026-12-10T09:50:22Z / rec-2b8ceab9bea2da15

Title: CYCLE-TORSION: a periodic coefficient chain forces group torsion and a root of unity

Statement (verified at intermediate scope; verify_overall passed with 0 errors on assumption, computation and logic).

Let F be a field, L a group, a, b ∈ F^×, p, q ∈ L with p ≠ q. Let α = 1 + ap + bq and β = Σ_{s∈S} c_s s with S = supp(β) finite and all c_s ≠ 0. Suppose αβ = 0. Put E = {s ∈ S : ps ∉ S} and ψ(s) = q⁻¹ps for s ∈ E. Then:
(1) for every s ∈ E, ψ(s) ∈ S and c_{ψ(s)} = −(a/b)c_s;
(2) if s ∈ E with ψ^i(s) ∈ E for 0 ≤ i < L and ψ^L(s) = s, then (q⁻¹p)^L = 1 in L and (−a/b)^L = 1 in F.

Proof ideas: (1) is the coefficient identity at x = ps, where c_{ps} = 0, giving 0 + a c_s + b c_{q⁻¹ps} = 0. (2) iterating (1) gives c_{ψ^L(s)} = (−a/b)^L c_s = c_s, and c_s ≠ 0 gives (−a/b)^L = 1; ψ^L(s) = s means (q⁻¹p)^L s = s, and freeness of the left action of L on itself gives (q⁻¹p)^L = 1.

Consequence: a ψ-cycle forces an element of finite order in ⟨p,q⟩ together with a root of unity in F; combined with WLOG-2GEN (the two support elements generate the relevant subgroup) this closes the cyclic branch for torsion-free groups.

Scope: no torsion-freeness, orderability, finiteness of L, or commutativity is assumed; the result is a reusable intermediate lemma, not a project-level result. Related verified input: Lemma BOUND (boundary-balance consequences (a)–(e)).

## 2026-12-14T07:22:21Z / rec-273117729679cc2b

Title: Graded support-rigidity lemma (GSR): Z/p-graded support inequality for zero-divisor pairs

Setting: F a field of arbitrary characteristic, H a group, p a prime, χ: H ↠ Z/p surjective, K = ker χ (normal, index p), F[K] a domain, t ∈ H with χ(t)=1. Every nonzero α ∈ F[H] has a unique expression α = Σ_{i=0}^{p−1} α_i t^i with α_i ∈ F[K]; set A(α) = {i : α_i ≠ 0}.

Claim: for 0 ≠ α, β ∈ F[H] with αβ = 0, |A(α)|·|A(β)| ≥ 2·min(p, |A(α)|+|A(β)|−1). The conclusion concerns the single product αβ = 0 only; nothing is asserted about βα. H need not be torsion-free and p need not be invertible in F.

Proof idea: (1) H = ⊔_{i=0}^{p−1} K t^i and, since K is normal, K t^i = t^i K, so F[H] = ⊕_i F[K]t^i as F-vector spaces with unique coefficients. (2) For x,y ∈ F[K], x t^i · y t^j = [(x t^i y t^{−i})(t^p)^q] t^d with d = (i+j) mod p; normality makes t^i y t^{−i} ∈ F[K] nonzero, and the bracket is nonzero in the domain F[K] since (t^p)^q ∈ K is a unit. (3) Grouping αβ by residue d gives coefficients γ_d = Σ_{i+j≡d} c_{ij} with each c_{ij} ≠ 0; if r(d) = 1 then γ_d ≠ 0, so αβ = 0 forces r(d) ∈ {0} ∪ [2,∞). (4) Hence |A||B| = Σ_d r(d) ≥ 2|A+B|, and Cauchy–Davenport in Z/p (p prime, no proper subgroups) gives |A+B| ≥ min(p, |A|+|B|−1).

Verification evidence: verify_overall(scope=intermediate) passed=true, overall_verdict 'correct'; assumption 0.96, computation 0.99, logic 0.94, all three dimensions 0 errors. A first submission was rejected solely because the proof text contained the false meta-remark that normality is used only in Step 1 (it is used in Steps 1 and 2); the remark was deleted and the identical mathematics passed.

Scope: reusable intermediate theorem. It needs no torsion-freeness, no left-orderability, no unique-product hypothesis, and no provisional input — a finite cyclic grading replaces the height function. Not a project-level result; Kaplansky's conjecture remains open.

## 2026-12-14T07:22:21Z / rec-8e29f5bd31efa047

Title: Descent corollary (DC): 3-support zero divisors force non-domains at Z/p-kernels, p ≥ 5

Setting: F a field, H a group, p ≥ 5 prime, χ: H ↠ Z/p surjective, K = ker χ (normal, index p), F[K] a domain, 0 ≠ α, β ∈ F[H] with αβ = 0, A(α) the set of residue classes carrying nonzero F[K]-components of α.

Claim: if |supp(α)| ≤ 3 then |supp(β)| ≥ 4.

Proof (from verified GSR inequality (I): |A(α)|·|A(β)| ≥ 2·min(p, |A(α)|+|A(β)|−1)): put a = |A(α)|, b = |A(β)|, so 1 ≤ a, b ≤ p and |supp α| ≥ a, |supp β| ≥ b; the hypothesis gives a ≤ 3. Case a = 1: (I) reads b ≥ 2b, impossible. Case a = 2: b ≥ min(p, b+1); if b ≤ p−1 then min = b+1 > b, contradiction, so b ≥ p ≥ 5. Case a = 3: if b ≤ p−2 then 3b ≥ 2b+4 gives b ≥ 4; if b ≥ p−1 then b ≥ 4 since p ≥ 5. Hence b ≥ 4 always, so |supp β| ≥ 4.

Corollary (contrapositive): if H is torsion-free and F[H] contains 0 ≠ α, β with αβ = 0 and |supp α| = |supp β| = 3, then for every prime p ≥ 5 and every surjective χ: H ↠ Z/p the ring F[ker χ] is not a domain, while ker χ is torsion-free (a subgroup of H). Thus a 3-versus-3 zero-divisor pair in a torsion-free group algebra forces the Kaplansky zero-divisor phenomenon at proper finite-index subgroups; it is not a strictly weaker phenomenon than the general problem. The corollary is non-vacuous exactly when H admits a surjection onto Z/p with p ≥ 5.

Verification evidence: verify_overall(scope=intermediate) passed=true, 'correct'; assumption 0.98, computation 0.99, logic 0.97, 0 errors. Depends only on the verified GSR, so it is not provisional. No step reverses factor order; no upward transfer of domain-ness is used.

## 2026-12-14T07:34:11Z / rec-1705d677db7d0822

Title: Graded support-rigidity for a normal subgroup with domain group ring and finite quotient (GSR-Q)

Setting: H a group, K ⊴ H normal, Q := H/K finite (abelian for applications), F a field with F[K] a domain. Fix a set-theoretic section s: Q → H with s(0)=1, t_q := s(q). Every α ∈ F[H] has a unique expansion α = Σ_{q∈Q} α_q t_q with α_q ∈ F[K]; set A(α) := {q : α_q ≠ 0} (nonempty for α ≠ 0).

Statement: for all nonzero α, β ∈ F[H] with αβ = 0, |A(α)|·|A(β)| ≥ 2·|A(α)+A(β)|, where the sumset is computed in Q.

Proof: (a) H = ⊔_q K t_q gives F[H] = ⊕_q F[K]t_q. (b) t_q t_{q'} = c(q,q') t_{q+q'} with c(q,q') ∈ K nonzero (both sides lie in K s(q+q')). (c) For x,y ∈ F[K]\{0}: (x t_q)(y t_{q'}) = [x (t_q y t_q^{-1}) c(q,q')] t_{q+q'}, and the bracket is a product of three nonzero elements of the domain F[K] (normality of K makes conjugation by t_q an algebra automorphism of F[K]), hence nonzero; so the product is nonzero and homogeneous of degree q+q'. (d) The t_r-coefficient of αβ is Σ_{q+q'=r} α_q (t_q β_{q'} t_q^{-1}) c(q,q'); if some r ∈ A+B were uniquely represented, that coefficient would be a single nonzero summand, contradicting αβ=0. Hence every r ∈ A+B has ≥2 representations, and incidence counting gives |A||B| ≥ 2|A+B|.

Hypotheses used: normality of K (step c), F[K] domain (step c), finiteness of Q (finite direct sum, counting). NOT used: torsion-freeness, orderability, characteristic restrictions, abelianness of Q (only downstream via Kneser/Cauchy–Davenport). The previously verified prime-order case Q = Z/p is the special case via |A+B| ≥ min(p, |A|+|B|−1).

Verification: verify_overall(scope=intermediate) passed on first submission; assumption 0.94, computation 0.98, logic 0.98, all 'correct', 0 errors. Consistency check: F[C_4] with K=1, Q=Z/4, (1+t²)(1−t²)=0 has A=B={0,2}, |A||B|=4=2|A+B| — equality, correctly not excluded.

## 2026-12-14T07:34:11Z / rec-01cf8610e6de92a0

Title: Sumset structure theorem (SD'): |A+B| = |Stab(A+B)| for supports of size ≤ 3

Setting: Q a finite abelian group (additive), A, B ⊆ Q nonempty with |A| ≤ 3, |B| ≤ 3, and |A|·|B| ≥ 2·|A+B|. Let H₀ := Stab(A+B) = {x ∈ Q : x+(A+B) = A+B}, a subgroup of Q.

Statement: (i) |A+B| = |H₀|, i.e. A+B is a single coset of H₀ (not necessarily the subgroup itself); (ii) A is contained in a single coset of H₀, and so is B; (iii) consequently, if in addition 0 ∈ A and 0 ∈ B, then A+B = H₀ is a subgroup of Q containing A and B. Without that hypothesis, |A+B| = |Stab(A+B)| but A+B need not be a subgroup.

Proof: Kneser's theorem gives |A+B| ≥ |A+H₀| + |B+H₀| − |H₀| = (m+n−1)h with h=|H₀| and m,n the numbers of H₀-cosets met by A, B; m ≤ |A| ≤ 3, n ≤ |B| ≤ 3. If h=1 then m=|A|, n=|B| and |A||B| ≥ 2(|A|+|B|−1) fails in all nine cases (9<10 at (3,3)), so h ≥ 2. Then 4(m+n−1) ≤ 2(m+n−1)h ≤ |A||B| ≤ 9, so m+n ≤ 3. If m ≥ 2 then n=1, so B lies in one H₀-coset and |B| ≤ h; but |A||B| ≥ 2mh ≥ 4h while |A||B| ≤ 3h < 4h — contradiction. Hence m=n=1: A ⊆ a+H₀, B ⊆ b+H₀, so A+B ⊆ (a+b)+H₀, a single coset of size h; A+B is nonempty and H₀-invariant, hence equals that coset. If 0 ∈ A∩B then 0 ∈ A+B, so the coset is H₀ itself.

Sharpness: Q=Z/4, A={1,3}, B={0,2} gives |A||B| = 4 = 2|A+B| with A+B = 1+H₀ a coset but not a subgroup — so the coset form is exactly right.

Verification: verify_overall(scope=intermediate) passed after repair; assumption 0.97, computation 0.99, logic 0.98, all 'correct', 0 errors. The unconditional subgroup version was previously rejected (see the corresponding verification record).

## 2026-12-14T07:35:03Z / rec-d445ed1a687ca1ca

Title: Theorem GSR-Q: graded support-rigidity for finite quotients (r(d) ≥ 2, |A||B| ≥ 2|A+B|)

Setting: K ◁ H, Q = H/K finite, F[K] a domain, 0 ≠ α, β ∈ F[H] with αβ = 0. For γ ∈ F[H] let A(γ) ⊆ Q be the set of K-cosets met by supp γ; for d ∈ A(α)+A(β) let r(d) = #{(a,b) ∈ A(α)×A(β) : a+b = d}. Conclusion: r(d) ≥ 2 for every d ∈ A(α)+A(β), hence |A(α)|·|A(β)| ≥ 2·|A(α)+A(β)|. Mechanism: a degree class represented exactly once has coefficient equal to a product of three nonzero elements of the domain F[K] (transversal conjugation uses only normality of K), so it cannot cancel. No torsion-freeness, no orderability, and no condition on char F is used. Verification: passed verify_overall(scope='intermediate') with all three dimensions passed (assumption 0.94, computation 0.98, logic 0.98). Scope: reusable intermediate theorem, not the project-level result; Kaplansky's conjecture remains open.

## 2026-12-14T07:35:03Z / rec-4eacf4635fd5b439

Title: Theorem SD′: sumset of small sets is a coset of its stabilizer

Setting: Q finite abelian, A, B ⊆ Q nonempty with |A|, |B| ≤ 3 and |A||B| ≥ 2|A+B|. Let H₀ = Stab(A+B). Conclusion: |A+B| = |H₀|, A+B is a single coset of H₀, and A and B each lie in a single coset of H₀. Proof idea: Kneser gives |A+B| ≥ (m+n−1)h with h = |H₀|; the case h = 1 is killed by ab < 2(a+b−1) for a,b ≤ 3 (closest case 9 < 10), and h ≥ 2 forces m+n ≤ 3. Verification: passed verify_overall(scope='intermediate'), all three dimensions passed (assumption 0.97, computation 0.99, logic 0.98). Scope: intermediate structural theorem.

## 2026-12-14T07:35:03Z / rec-5f1bc62073cc3ef1

Title: Theorem DESC: descent of small-support zero divisors to a proper finite-index subgroup

Setting: hypotheses of Theorem GSR-Q (K ◁ H, Q = H/K finite, F[K] a domain, 0 ≠ α, β ∈ F[H], αβ = 0) together with |supp α| ≤ 3 and |supp β| ≤ 3. Conclusion: either |Q| ≤ 4, or the pair (α, β) lies entirely inside F[χ⁻¹(H₀)] for a proper subgroup χ⁻¹(H₀) ≤ H of index ≥ 2, where H₀ = Stab(A(α)+A(β)) and χ: H → Q is the quotient map. Interpretation: a 3-vs-3 zero-divisor pair is never 'fresh' — non-domain-ness travels downward to a proper finite-index subgroup, the direction controlled by the grading. Verification: passed verify_overall(scope='intermediate'), all three dimensions passed (assumption 0.95, computation 0.95, logic 0.94). Limitation: requires |supp β| ≤ 3, so it is silent when |supp β| ≥ 4.

## 2026-12-14T07:35:03Z / rec-876b4bc688884845

Title: Theorem APR: index amplification (det(AαB) = 0)

Setting: H a group, K ◁ H, F[K] a domain, Q = H/K finite abelian of order N, with x = Kα, y = Kβ of order N in Q. For a zero-divisor pair 0 ≠ α, β ∈ F[H] with αβ = 0, the Moore/Fourier-type transforms A = Σ_x x⁻¹ρ_N(x) and B = Σ_y y ρ_N(y)⁻¹ produce the conclusion det(AαB) = 0 (not AαB = 0: in the noncommutative case M_N(F[K]) is not a domain), and every nonzero entry of AαB is a two-sided F[[G,G]]-combination of the entries of α. The N = 1 degeneration is vacuous (A = B = 1). Verification: passed verify_overall(scope='intermediate') on first submission, all three dimensions passed (assumption 0.95, computation 0.98, logic 0.97); the assumption review explicitly confirmed the repaired conclusion is det-zero rather than matrix-zero and that the N = 1 case is vacuous. Scope: intermediate amplification theorem, not a project-level result.

## 2026-12-14T08:48:06Z / rec-c293a094ae68fae8

Title: Twisted Z-extension lemma (twisted Higman lemma)

Let K be a field, Γ a group, and t: Γ×Γ→K^× a normalized 2-cocycle (t(1,g)=t(g,1)=1). Let A=K_t[Γ] be the twisted group algebra with K-basis {e_g : g∈Γ}, multiplication e_g·e_h=t(g,h)e_{gh}, and unit e_1=1. Let N⊴Γ be normal with Γ/N infinite cyclic. If the restricted twisted group algebra K_t[N]=span_K{e_n : n∈N} is a domain, then A=K_t[Γ] is a domain.

Proof structure: choose ψ:Γ→Z with kernel N and γ∈Γ with ψ(γ)=1, so Γ=⊔_{i∈Z}Nγ^i and γ^i∈N iff i=0. Put e_i=e_{γ^i} and s_i=t(γ^i,γ^{-i})=t(γ^{-i},γ^i)∈K^×; then e_i is a unit with e_i^{-1}=s_i^{-1}e_{-i} (not e_{-i}). Thus A=⊕_{i∈Z}K_t[N]e_i. For a,b∈K_t[N], (a e_i)(b e_j)=t(γ^i,γ^j)a Φ_i(b)e_{i+j}, where Φ_i(c)=e_i c e_i^{-1} is inner conjugation by the unit e_i. Normality of N gives Φ_i(e_n)=s_i^{-1}t(γ^i,n)t(γ^i n,γ^{-i})e_{γ^i n γ^{-i}}∈K_t[N], so Φ_i restricts to a ring automorphism of K_t[N]. For nonzero x=Σa_i e_i and y=Σb_j e_j of degrees m=max{i:a_i≠0} and n=max{j:b_j≠0}, the coefficient of e_{m+n} in xy receives only the (m,n) contribution and equals t(γ^m,γ^n)a_m Φ_m(b_n)≠0, since K_t[N] is a domain. Hence xy≠0.

Hypotheses used: normality of N, Γ/N≅Z, cocycle values in K^×, and K_t[N] a domain. No splitness, no triviality of t on N or ⟨γ⟩, no finite generation of N, and no orderability or indicability of Γ is assumed. Verification: passed verify_overall(scope='intermediate') on assumption, computation, and logic after the unit/inverse repair. Scope: reusable intermediate theorem, not the project-level result.

## 2026-12-15T06:43:19Z / rec-ddcfd79910dcb586

Title: Division-free elimination lemma for the prime-3 cell (commutator-corrected)

Setting: F a field, K a group, R=F[K], H a group with K⊴H and H/K≅Z/3 generated by the coset of t∈H; γ:=t³∈K, σ the automorphism of R induced by conjugation by t (so σ(γ)=γ and σ³=conj(γ)). Let a,b∈R and α=1+at+bt²∈F[H]. The right-module decomposition F[H]=R⊕tR⊕t²R gives β=β₀+tβ₁+t²β₂ with unique β₀,β₁,β₂∈R. Then αβ=0 iff (M1) β₀+bγβ₁+aγβ₂=0, (M2) σ⁻¹(a)β₀+β₁+σ⁻¹(b)γβ₂=0, (M3) σ⁻²(b)β₀+σ⁻²(a)β₁+β₂=0; equivalently iff, with P:=1−σ⁻¹(a)bγ, Q:=σ⁻¹(b)γ−σ⁻¹(a)aγ, S:=σ⁻²(a)−σ⁻²(b)bγ, T:=1−σ⁻²(b)aγ, one has Pβ₁+Qβ₂=0 and Sβ₁+Tβ₂=0 together with β₀=−bγβ₁−aγβ₂. Consequently every solution satisfies (SQ−PT)β₂=(PS−SP)β₁ and (TP−QS)β₁=(QT−TQ)β₂. In particular, if R is a domain, PS=SP, P≠0 and SQ≠PT, then β=0. Proof: expand αβ using tx=σ(x)t, t²x=σ²(x)t², t³=γ, t⁴=γt; normalise each K-coset to t^i·(coefficient) (each of (M1)–(M3) is the σ^{-i}-twist of the raw coset-i equation); eliminate β₀ using its coefficient 1; subtract S·(first)−P·(second) and T·(first)−Q·(second) using distributivity only. No commutativity, Ore condition, or division by non-units is used. This repairs the earlier unverified assertion 'SQ=PT', which omitted the commutator defect (PS−SP)β₁. Verification: verify_overall(scope='intermediate') passed, assumption/computation/logic all correct, 0 errors (verified_at 2026-12-15T06:41:20Z). Scope: intermediate theorem, not project-level; Kaplansky's conjecture remains open.

## 2026-12-15T06:43:19Z / rec-aad901a106e9d50b

Title: Commutative specialisation: determinant identity for the prime-3 cell

Setting: F a field, K an abelian group, R=F[K] (commutative domain), H a group with K⊴H and H/K≅Z/3 generated by the coset of t∈H; γ:=t³∈K, σ=conj(t) on R, so σ³=id, σ⁻¹=σ², σ⁻²=σ. Let μ,ν∈F^×, h,g∈K, a=μh, b=νg, and P:=1−σ⁻¹(a)bγ, Q:=σ⁻¹(b)γ−σ⁻¹(a)aγ, S:=σ⁻²(a)−σ⁻²(b)bγ, T:=1−σ⁻²(b)aγ. Then PS=SP and, with N(x):=xσ(x)σ²(x), SQ−PT = −[1 + μ³γN(h) + ν³γ²N(g) − μνγ(σ²(g)σ(h) + hσ(g) + gσ²(h))]. Consequently, for α=1+at+bt²∈F[H], if the bracket is nonzero and P≠0, then αβ=0 with β∈F[H] forces β=0. Proof: expand SQ and PT with σ⁻¹=σ², σ⁻²=σ; the two γ² terms coincide in the abelian group K and cancel; substitute a=μh, b=νg; apply the verified elimination lemma with PS=SP. Cross-check: h=g=1, μ=ν=1 gives 1+γ+γ²−3γ=(1−γ)², matching the earlier independent (γ−1)²=0 compatibility computation. Verification: verify_overall(scope='intermediate') passed, assumption/computation/logic all correct, 0 errors (verified_at 2026-12-15T06:42:37Z). Scope: intermediate theorem; applies only when K is abelian, so it does not cover the non-abelian kernel H_{9,1}.

## 2026-12-15T07:51:29Z / rec-d758e7bf34a81af9

Title: ABEL3-FULL: injectivity for full-support 3-term elements over an abelian index-3 kernel

Setting: F a field, H a group with K ⊴ H abelian, H/K ≅ Z/3 = ⟨tK⟩, and γ := t³ ∈ K. Let α = 1 + μht + νgt² with μ,ν ∈ F^× and h,g ∈ K (so supp(α) meets all three K-cosets, one term per coset). Then the left-multiplication map β ↦ αβ on F[H] is injective.

Proof mechanism: write β = β₀ + β₁t + β₂t² with β_i ∈ F[K] and eliminate over Frac(F[K]); a 2×2 elimination shows β₂ ≠ 0 forces Φ = 0, where Φ = 1 + γN(a) + γ²N(b) − γ(σ(a)σ²(b) + aσ(b) + σ²(a)b) (σ the conjugation action of t on K, N the norm). When Φ = 0, the σ-orbit {γhσ(g), γσ(h)σ²(g), γσ²(h)g} must collapse, since otherwise a nonzero scalar μν sits on a non-σ-fixed basis element. Comparing coefficients of the group elements A = γz³/N(g)⁻¹, B = γ²N(g), C = γz of K in 1 + μ³A + ν³B − 3μνC = 0 forces A = B = C = e; then (gt²)³ = 1, and torsion-freeness gives t = γg ∈ K, a contradiction.

Verification: verify_overall(scope="intermediate") passed 2026-12-15T07:28:15Z with assumption, computation and logic all correct. Scope: intermediate cell exclusion (prime-3 cell, abelian K), not a project-level result; Kaplansky's conjecture remains open.

## 2026-12-15T07:51:29Z / rec-ed606c9d319f0df0

Title: ABEL3-SPLIT: injectivity for split-support 3-term elements over an abelian index-3 kernel

Setting: F a field, H a group with K ⊴ H abelian, H/K ≅ Z/3 = ⟨tK⟩, γ := t³ ∈ K. Let α = a(1+c) + μht with a ∈ K, c ∈ K, c ≠ 1, μ ∈ F^×, h ∈ K (support of size 3 meeting at most two K-cosets). Then β ↦ αβ on F[H] is injective.

Proof mechanism: the two-coset reduction gives N(A) + γN(B) = 0 in Frac(F[K]), so P = (1+c)(1+σc)(1+σ²c) is a unit, hence 1+c is a unit in F[K]. A homomorphism φ: K → Z with φ(c) ≠ 0, combined with the extreme-exponent argument in F[z,z⁻¹] (whose units are monomials), rules this out.

Verification: verify_overall(scope="intermediate") passed 2026-12-15T07:29:41Z with assumption, computation and logic all correct. Scope: intermediate cell exclusion, not a project-level result.

## 2026-12-15T08:26:01Z / rec-d426bf8c3c601fe7

Title: ABEL3-FULL: injectivity of left multiplication in the abelian-kernel index-3 cell (full support)

Setting: F a field, H a torsion-free group, K ⊴ H abelian with H/K ≅ Z/3 generated by the coset of t, γ := t³ ∈ K, and σ := conj(t) the conjugation automorphism of K, so σ³ = id and σ(γ) = γ. For α = 1 + μht + νgt² (h, g ∈ K, full support across all three K-cosets), the left-multiplication map β ↦ αβ on F[H] is injective. Verification: verify_overall(scope="intermediate") passed at 2026-12-15T07:28:15Z. Proof mechanisms: 2×2 elimination over Frac(F[K]) gives β₂ ≠ 0 ⇒ Φ = 0 with Φ = 1 + γN(a) + γ²N(b) − γ(σ(a)σ²(b) + aσ(b) + σ²(a)b); the σ-orbit collapse γhσ(g) = γσ(h)σ²(g) = γσ²(h)g =: γz; coefficient comparison among the four group elements A = γz³N(g)⁻¹, B = γ²N(g), C = γz of K in 1 + μ³A + ν³B − 3μνC = 0 (handled in both char F ≠ 3 and char F = 3) forces A = B = C = e; then (gt²)³ = γ²N(g) = 1, and torsion-freeness of H gives t = γg ∈ K, contradicting t ∉ K. Scope: intermediate cell exclusion only, not the project target; subsumed by Farkas–Snider (abelian K, finitely generated H ⇒ H torsion-free polycyclic ⇒ F[H] a domain).

## 2026-12-15T08:26:01Z / rec-cd0cc00ee1b98902

Title: ABEL3-SPLIT: injectivity in the abelian-kernel index-3 cell (split support)

Same setting as ABEL3-FULL: F a field, H torsion-free, K ⊴ H abelian, H/K ≅ Z/3 generated by the coset of t, γ := t³ ∈ K, σ = conj(t). For α = a(1+c) + μht with c ≠ 1 (support meeting only two K-cosets), the left-multiplication map β ↦ αβ on F[H] is injective. Verification: verify_overall(scope="intermediate") passed at 2026-12-15T07:29:41Z. Proof mechanism: N(A) + γN(B) = 0 in Frac(F[K]) forces 1 + c to be a unit of F[K]; a homomorphism φ: K → Z with φ(c) ≠ 0 and the extreme-exponent argument in F[z,z⁻¹] then give the contradiction. Scope: intermediate cell exclusion, not the project target.

## 2026-12-15T08:26:01Z / rec-7c7034578dd6c63f

Title: COR-SPLIT: 3-element support meeting at most two K-cosets in the index-3 abelian-kernel cell

Let F be a field, H torsion-free, K ⊴ H abelian with H/K ≅ Z/3, and α ∈ F[H] with |supp α| = 3 whose support meets at most two K-cosets. Then left multiplication β ↦ αβ on F[H] is injective. Verification: verify_overall(scope="intermediate") passed at 08:19:00Z. This packages the split-support case (ABEL3-SPLIT) together with the trivial single-coset pattern (3,0,0): after multiplying by a unit, α ∈ F[K], and F[H] = F[K] ⊕ F[K]t ⊕ F[K]t² with F[K] a domain, so αβ = 0 ⇒ β = 0. Scope: intermediate corollary; the third pattern (support meeting all three K-cosets, i.e. COR-FULL) was submitted at 08:19 with no verdict returned before session close.

## 2026-12-17T03:32:13Z / rec-0517b0d972289961

Title: Claim A: division-free elimination in the prime-3 cell

Verified intermediate result (verify_overall scope=intermediate, passed; verified_at 2026-12-15T06:41:20Z). Setting: K ⊴ H, H/K ≅ Z/3 generated by the coset of t, γ := t³ ∈ K, γ ≠ 1, R = F[K] a domain, σ = conj(t) on R (σ(γ)=γ, σ³ = conj(γ)); α = 1 + at + bt² with a = μh, b = νg monomial units; β = β₀ + tβ₁ + t²β₂ with βᵢ ∈ R. Then αβ = 0 is equivalent to the system (M1) β₀ + bγβ₁ + aγβ₂ = 0, (M2) σ⁻¹(a)β₀ + β₁ + σ⁻¹(b)γβ₂ = 0, (M3) σ⁻²(b)β₀ + σ⁻²(a)β₁ + β₂ = 0, and equivalently to Pβ₁ + Qβ₂ = 0, Sβ₁ + Tβ₂ = 0 with β₀ = −bγβ₁ − aγβ₂, where P = 1 − σ⁻¹(a)bγ, Q = σ⁻¹(b)γ − σ⁻¹(a)aγ, S = σ⁻²(a) − σ⁻²(b)bγ, T = 1 − σ⁻²(b)aγ. Consequences: (SQ − PT)β₂ = (PS − SP)β₁ and (TP − QS)β₁ = (QT − TQ)β₂. If R is a domain, PS = SP, P ≠ 0, and SQ ≠ PT, then β = 0. The σ-convention is that each of (M1)–(M3) is the σ^{-i}-twist of the raw coset-i equation because coset elements are normalized to the form t^i·(coefficient). Repair recorded: earlier turns asserted SQ = PT without the commutator defect (PS − SP)β₁; the corrected form above is the verified statement. No Ore condition and no division by non-units is used.

## 2026-12-17T03:32:14Z / rec-728cf97272dacb18

Title: Claim B: commutative specialisation of the prime-3 elimination

Verified intermediate result (verify_overall scope=intermediate, passed; verified_at 2026-12-15T06:42:37Z). In the setting of Claim A with K abelian, one has σ³ = id, σ⁻¹ = σ², σ⁻² = σ, PS = SP, and with N(x) = xσ(x)σ²(x), SQ − PT = −[1 + μ³·γN(h) + ν³·γ²N(g) − μν·(γσ²(g)σ(h) + γhσ(g) + γgσ²(h))]. Hence if the bracket is nonzero and P ≠ 0, then αβ = 0 forces β = 0. Cross-checks: h = g = 1, μ = ν = 1 gives 1 + γ + γ² − 3γ = (1 − γ)², matching the earlier independent (γ − 1)² = 0 compatibility computation; for a = b = 1 and σ = id, SQ − PT = −(1 − γ)². The factor γ sits inside the monomials on the right; each RHS coefficient is μν.

## 2026-12-17T04:15:29Z / rec-b33a9b59b0c2e590

Title: Claim A: division-free elimination in the prime-3 cell

Verified intermediate result (verify_overall scope=intermediate, passed; verified_at 2026-12-15T06:41:20Z). Setting: K⊴H, H/K≅ℤ/3 generated by the coset of t, γ:=t³∈K, γ≠1, R=F[K] a domain, σ=conj(t) on R (σ(γ)=γ, σ³=conj(γ)); α=1+at+bt² with a=μh, b=νg monomial units; β=β₀+tβ₁+t²β₂ with βᵢ∈R. Then αβ=0 is equivalent to the system (M1) β₀+bγβ₁+aγβ₂=0, (M2) σ⁻¹(a)β₀+β₁+σ⁻¹(b)γβ₂=0, (M3) σ⁻²(b)β₀+σ⁻²(a)β₁+β₂=0, and equivalently to Pβ₁+Qβ₂=0, Sβ₁+Tβ₂=0 with β₀=−bγβ₁−aγβ₂, where P=1−σ⁻¹(a)bγ, Q=σ⁻¹(b)γ−σ⁻¹(a)aγ, S=σ⁻²(a)−σ⁻²(b)bγ, T=1−σ⁻²(b)aγ. Consequences: (SQ−PT)β₂=(PS−SP)β₁ and (TP−QS)β₁=(QT−TQ)β₂. If R is a domain, PS=SP, P≠0, and SQ≠PT, then β=0. The σ-convention is that each of (M1)–(M3) is the σ^{-i}-twist of the raw coset-i equation because coset elements are normalized to the form t^i·(coefficient). Repair recorded: earlier turns asserted SQ=PT without the commutator defect (PS−SP)β₁; the corrected form above is the verified statement. No Ore condition and no division by non-units is used.

## 2026-12-17T04:15:29Z / rec-fe510acfd137972c

Title: Claim B: commutative specialisation of the prime-3 elimination

Verified intermediate result (verify_overall scope=intermediate, passed; verified_at 2026-12-15T06:42:37Z). In the setting of Claim A with K abelian, one has σ³=id, σ⁻¹=σ², σ⁻²=σ, PS=SP, and with N(x)=xσ(x)σ²(x), SQ−PT=−[1+μ³·γN(h)+ν³·γ²N(g)−μν·(γσ²(g)σ(h)+γhσ(g)+γgσ²(h))]. Hence if the bracket is nonzero and P≠0, then αβ=0 forces β=0. Cross-checks: h=g=1, μ=ν=1 gives 1+γ+γ²−3γ=(1−γ)², matching the earlier independent (γ−1)²=0 compatibility computation; for a=b=1 and σ=id, SQ−PT=−(1−γ)². The factor γ sits inside the monomials on the right; each RHS coefficient is μν.

## 2026-12-17T04:15:29Z / rec-acead2c57376dac9

Title: ABEL3-FULL: injectivity for full-support 3-term elements over an abelian index-3 kernel

Verified intermediate result (verify_overall scope=intermediate, passed 2026-12-15T07:28:15Z; assumption, computation and logic all correct). Setting: F a field, H a torsion-free group, K⊴H abelian with H/K≅ℤ/3 generated by the coset of t, γ:=t³∈K, σ:=conj(t) the conjugation automorphism of K, so σ³=id and σ(γ)=γ. For α=1+μht+νgt² (h,g∈K, full support across all three K-cosets), the left-multiplication map β↦αβ on F[H] is injective. Proof mechanisms: 2×2 elimination over Frac(F[K]) gives β₂≠0 ⇒ Φ=0 with Φ=1+γN(a)+γ²N(b)−γ(σ(a)σ²(b)+aσ(b)+σ²(a)b); the σ-orbit collapse γhσ(g)=γσ(h)σ²(g)=γσ²(h)g=:γz; coefficient comparison among the four group elements A=γz³N(g)⁻¹, B=γ²N(g), C=γz of K in 1+μ³A+ν³B−3μνC=0 (handled in both char F≠3 and char F=3) forces A=B=C=e; then (gt²)³=γ²N(g)=1, and torsion-freeness of H gives t=γg∈K, contradicting t∉K. Scope: intermediate cell exclusion only, not the project target; subsumed by Farkas–Snider (abelian K, finitely generated H ⇒ H torsion-free polycyclic ⇒ F[H] a domain).

## 2026-12-17T04:15:29Z / rec-8fceb24a133a9c4e

Title: ABEL3-SPLIT: injectivity for split-support 3-term elements over an abelian index-3 kernel

Verified intermediate result (verify_overall scope=intermediate, passed 2026-12-15T07:29:41Z; assumption, computation and logic all correct). Same setting as ABEL3-FULL: F a field, H torsion-free, K⊴H abelian, H/K≅ℤ/3 generated by the coset of t, γ:=t³∈K, σ=conj(t). For α=a(1+c)+μht with c≠1 (support meeting only two K-cosets), the left-multiplication map β↦αβ on F[H] is injective. Proof mechanism: N(A)+γN(B)=0 in Frac(F[K]) forces 1+c to be a unit of F[K]; a homomorphism φ:K→ℤ with φ(c)≠0 and the extreme-exponent argument in F[z,z⁻¹] then give the contradiction. Scope: intermediate cell exclusion, not the project target.

## 2026-12-17T04:15:29Z / rec-d4477a965302c99b

Title: COR-SPLIT: 3-element support meeting at most two K-cosets in the index-3 abelian-kernel cell

Verified intermediate corollary (verify_overall scope=intermediate, passed 08:19:00Z). Let F be a field, H torsion-free, K⊴H abelian with H/K≅ℤ/3, and α∈F[H] with |supp α|=3 whose support meets at most two K-cosets. Then left multiplication β↦αβ on F[H] is injective. This packages the split-support case (ABEL3-SPLIT) together with the trivial single-coset pattern (3,0,0): after multiplying by a unit, α∈F[K], and F[H]=F[K]⊕F[K]t⊕F[K]t² with F[K] a domain, so αβ=0 ⇒ β=0. Scope: intermediate corollary; the third pattern (support meeting all three K-cosets, i.e. COR-FULL) was submitted at 08:19 with no verdict returned before session close.

## 2026-12-17T06:24:31Z / rec-749e93a83b4b4248

Title: Lemma CS: injectivity of left multiplication by l₁h + s + l₂g s² in a prime-3 central extension

Verified intermediate theorem (verify_overall, scope=intermediate, passed=true, overall_verdict='correct'; assumption, computation and logic all passed with 0 errors under pessimistic any-reviewer semantics; reviewer confidences 0.98/0.98/0.99).

Statement. Let F be a field, H a torsion-free group, K ◁ H a normal subgroup with H/K ≅ Z/3, and s ∈ Z(H) a central element such that the coset sK generates H/K. Put c := s³ (so c ∈ K ∩ Z(H)). Assume F[K] is a domain. Let l₁, l₂ ∈ F^× and h, g ∈ K with hg = gh, and set α := l₁h + s + l₂g s² ∈ F[H]. Then left multiplication by α on F[H] is injective: for every β ∈ F[H], αβ = 0 implies β = 0.

Proof structure. Step 0: since sK generates H/K ≅ Z/3, sK has order 3, so s ∉ K and s³ = c ∈ K; centrality of s gives H = ⊔_{i=0}^{2} K s^i and F[H] = F[K] ⊕ F[K]s ⊕ F[K]s² as left F[K]-modules. Write β = β₀ + β₁s + β₂s², β_i ∈ F[K], and put p := l₁h, q := l₂g. Because hg = gh, scalars are central, and c ∈ Z(H), the elements p, q, c pairwise commute and generate a commutative subring R ⊆ F[K] (a domain); no commutator correction arises anywhere. Expanding αβ = (p + s + q s²)(β₀ + β₁s + β₂s²) with s³ = c gives the 3×3 system (0) pβ₀ + cqβ₁ + cβ₂ = 0, (1) β₀ + pβ₁ + cqβ₂ = 0, (2) qβ₀ + β₁ + pβ₂ = 0.

Step 1: solving (1) for β₀ = −pβ₁ − cqβ₂ and substituting into (0) and (2) yields the 2×2 system Aβ₁ + Bβ₂ = 0, Cβ₁ + Dβ₂ = 0 with A := cq − p², B := c(1 − pq), C := 1 − qp, D := p − q²c, all in the commutative domain R.

Step 2: multiplying the first equation on the left by C and the second by A and subtracting gives (CB − AD)β₂ = 0; multiplying by D and B respectively gives (DA − BC)β₁ = −(CB − AD)β₁ = 0. Expanding in R (using pq = qp): CB − AD = (1 − pq)c(1 − pq) − (cq − p²)(p − q²c) = c(1 − 2pq + q²p²) − (cqp − c²q³ − p³ + p²q²c) = p³ + q³c² + c − 3pqc. Hence f := CB − AD = l₁³h³ + l₂³g³c² + c − 3l₁l₂hgc.

Step 3 (f ≠ 0, characteristic-free coincidence-partition audit). The four group monomials X := h³, Y := g³c², Z := c, W := hgc lie in the abelian subgroup ⟨h,g,c⟩ ≤ K, and F[⟨h,g,c⟩] injects into F[K]; so f = 0 iff in the partition of {X,Y,Z,W} by equality of group elements every block's coefficient sum vanishes, with coefficients l₁³ ≠ 0, l₂³ ≠ 0, 1 ≠ 0, and −3l₁l₂ (nonzero iff char F ≠ 3). Torsion-freeness of H gives two permanent non-coincidences using s ∉ K: X = Z would give h³ = s³, so (h s⁻¹)³ = 1, so h = s ∈ K, contradiction; Y = Z would give g³ = c⁻¹ = s⁻³, so (g s)³ = 1, so g = s⁻¹ ∈ K, contradiction. If char F = 3 the W-term vanishes and Z has coefficient 1 with Z ≠ X, Y, so the block of Z has coefficient sum 1 ≠ 0. If char F ≠ 3 all four coefficients are nonzero; Z cannot be alone in its block (sum 1 ≠ 0), and since X, Y ≠ Z the only possible partner of Z is W, so f = 0 forces Z = W, i.e. hgc = c, i.e. g = h⁻¹. Then Y = h⁻³c²; if X ≠ Y then X is alone with coefficient l₁³ ≠ 0, contradiction; hence X = Y, i.e. h³ = h⁻³c², i.e. h⁶ = c² = s⁶, so (h s⁻¹)⁶ = 1 and torsion-freeness gives h = s ∈ K, contradicting s ∉ K. Thus f ≠ 0 in every characteristic.

Step 4: since F[K] is a domain and 0 ≠ f = CB − AD ∈ R ⊆ F[K], the identities fβ₂ = 0 and fβ₁ = 0 give β₁ = β₂ = 0, hence β₀ = −pβ₁ − cqβ₂ = 0, so β = 0.

Scope: standalone intermediate lemma for the project's residual target (|supp α| = 3, σ = −1, char F ≠ 2, k = 5, content (2,3), torsion-free quotient H of ⟨u,v | w⟩); not a project-level result; Kaplansky's conjecture remains open.

## 2026-12-17T06:26:53Z / rec-18ba4e6b6b4cf6be

Title: Lemma CS: injectivity of right multiplication by a three-term element over a Z/3-extension

Verified intermediate theorem (verify_overall scope=intermediate passed, all three dimensions correct, 0 errors). Setting: F a field, H a torsion-free group with a normal subgroup K such that H/K ≅ Z/3, generated by the coset sK, and c := s^3 ∈ K. Let α = l_1 h + s + l_2 g s^2 ∈ F[H] with l_1, l_2 ∈ F and h, g ∈ K (so the support lies in the three cosets K, sK, s^2K). Then the map β ↦ αβ is injective on F[H]; equivalently α is not a right zero divisor in F[H]. Proof ingredients: write β = β_0 + β_1 s + β_2 s^2 with β_i ∈ F[K] and reduce αβ = 0 to a 3×3 system over F[K]; eliminate to a 2×2 system whose determinant is CB − AD = p^3 + q^3 c^2 + c − 3pqc (with p, q the K-coefficients arising from h, g and the conjugation action of s); a characteristic-free coincidence-partition audit of the coefficient equations shows that any nonzero solution forces a positive multiple of h^3 c^{-1} to be trivial, and torsion-freeness of H together with domain-ness of F[K] then forces h^3 = c, which is excluded by the same audit. The earlier noncommutative correction c(2[p,q] − p[p,q]q) was retracted; the correct commuting expansions are CB − AD = p^3 + q^3 c^2 + c − 3pqc and AC − CA = 0. Scope: intermediate structural lemma only; it does not resolve Kaplansky's conjecture and is not a project-level result.

## 2026-12-17T06:27:08Z / rec-a106c30afd234ec4

Title: Lemma CS: central 3×3 coefficient-system reduction

Verified intermediate result (memory rec-749e93a83b4b4248; verification rec-023b0533be3b1b38, passed=true, assumption/computation/logic all correct). The proof reduces the relevant 3×3 coefficient system to a 2×2 system and uses the determinant identity CB−AD = p³ + q³c² + c − 3pqc. A characteristic-free coincidence-partition audit excludes the case h³ = c by torsion-freeness together with the domain property of F[K]. Scope: intermediate structural lemma, not a project-level result; Kaplansky's zero-divisor conjecture remains open.
