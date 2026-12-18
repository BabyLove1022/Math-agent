---
name: noncommutative-algebra-correctness
description: Correctness discipline for proofs in noncommutative rings and group algebras: left/right asymmetry (no sign-flip mirrors), module-side conventions, character kernels, and non-descent of domain-ness to quotients.
compatibility: Works in Agent Skills-compatible research runtimes.
allowed-tools: verify_overall verify_correctness_logic query_memory search_knowledge
metadata:
  title: Noncommutative Algebra Correctness
  category: installed
  tags: algebra,group-algebra,noncommutative,correctness,kaplansky
  skill-standard: agentskills.io/v1
---

# Noncommutative Algebra Correctness

## Usage Hint
- Use this skill whenever a proof in F[G] or another noncommutative ring moves between left and right factors, uses a coset / free-module decomposition, invokes characters or abelianization, or concludes that a quotient has a domain group ring.
- Use it before submitting any step of this kind for verification; it encodes the exact failure modes this project has already hit and retracted.

## Summary
- Group algebras and general noncommutative rings break the left/right symmetries that commutative intuition takes for granted, and most verification failures in this line of research came from that asymmetry.
- Apply the checklist below as hard gates, not suggestions, for any argument that reverses factor order, transfers between factors, decomposes over a subgroup, or uses characters.

## Execution Steps
1. Left/right asymmetry. `ab = 0` does NOT imply `ba = 0`. Never use a "sign flip" `(-b)(-a) = ba` or any step that reverses the order of factors. To bound the second factor, either prove it directly by the same coefficient computation, or pass to the opposite ring via the anti-automorphism `g -> g^{-1}` (which identifies F[G] with F[G]^op), never via `(-b)(-a)`.
2. Prove each side separately. Support / zero-divisor bounds must be established independently for the left factor and the right factor; there is no WLOG "swap the two factors" in a noncommutative algebra.
3. Module side must match the decomposition. When writing F[G] = direct sum over H of F[H] g_i, choose representatives matching the module structure actually used: right coset representatives `t` give `F[G] = ⊕_t F[H] t` as a LEFT F[H]-module; left coset reps give the RIGHT structure. Left cosets gH are NOT stable under left F[H]-multiplication unless H is normal: the span of a left coset y is `F[H] y`, i.e. `K·y`, not `y·K`.
4. Character-kernel facts. For H finitely generated, K(H) = ∩_{ψ∈Hom(H,Z)} ker ψ satisfies `[H,H] ⊆ K(H)`, `H/K(H)` is free abelian of rank `rk H^ab`, and `K(H) = H` iff `Hom(H,Z) = 0`.
5. Domain-ness does not descend to quotients. F[G] a domain does NOT imply F[Q] is a domain for a quotient Q of G: the Klein-bottle group has a domain group ring (skew-Laurent criterion) but surjects onto Z/2, whose group ring is not a domain. Never transfer a domain / coset / skew-Laurent conclusion from a presented group <X | R> to a quotient of it.
6. Exclude non-indicable cases by structure, not by abelianization. To handle a case where Hom(H,Z) = 0 is already known, exhibit an explicit Z-quotient with a domain kernel (skew-Laurent criterion) or a coset / cyclic structure. Computing the abelianization of a presentation is insufficient: quotients of Z ⊕ Z/2 can be finite, so no nonzero integer character need survive.
7. State characteristic restrictions. Any Fourier or uncertainty-principle argument over the abelianization requires `char F ∤ |H^ab|`; record it in the claim rather than assuming it.

## Tool Calls
- `verify_overall`: Run the full three-dimension check on any step that moves across a left/right or module-side boundary.
- `verify_correctness_logic`: Check a single left/right or quotient-transition step in isolation.
- `query_memory`: Recall which named lemmas are verified and their exact hypotheses before citing them.
- `search_knowledge`: Confirm the statement of a reusable conclusion (e.g. skew-Laurent criterion, coset lemma).

## File References
- `projects/<project_slug>/memory/by_type/failed_path.md`
- `projects/<project_slug>/memory/by_type/verified_conclusion.md`
- `projects/<project_slug>/memory/research_log_index.sqlite`

## Output Contract
- A proof step involving factor order, module side, characters, or quotients is only accepted when it passes the corresponding gate above and the relevant `verify_overall` / `verify_correctness_logic` result.
- Free-text discussion is not a substitute for a passed verification on these boundary steps.

## Notes
- Canonical traps already retracted in this line: the "sign-flip mirror" in the support-2 argument, and the abelianization-of-the-Klein-bottle-case exclusion. Treat both as prohibited patterns.
- The anti-automorphism `g -> g^{-1}` is the ONLY legitimate way to transport a one-sided conclusion to the other side; it changes F[G] into F[G]^op, so verify the transported statement in that opposite ring.
