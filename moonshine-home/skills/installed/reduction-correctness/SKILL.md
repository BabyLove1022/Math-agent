---
name: reduction-correctness
description: Correctness of reduction, descent, and WLOG steps: state exactly what the transfer preserves, require a well-founded measure, check for vacuity in the target case, and do not conflate a preservation statement with a bound on the other factor.
compatibility: Works in Agent Skills-compatible research runtimes.
allowed-tools: verify_correctness_logic query_memory search_knowledge
metadata:
  title: Reduction Correctness
  category: installed
  tags: reduction,descent,induction,wlog,kaplansky
  skill-standard: agentskills.io/v1
---

# Reduction Correctness

## Usage Hint
- Use this skill whenever the argument claims a "reduction", "descent", "WLOG", or "it suffices to consider the case ..." step.
- Use it before relying on such a step to move the problem to a smaller or special case.

## Summary
- Several claimed reductions collapsed because they asserted more than the transfer lemma actually delivered, or because their mechanism was unavailable in exactly the target case.
- Apply the gates below to every reduction before it is submitted or reused.

## Execution Steps
1. State what is preserved, exactly. A coset / kernel transfer typically preserves the support size EXACTLY (|supp| unchanged); it gives NO bound on the annihilator's support. Do not infer a bound like |supp β| ≤ 2 from a free-module coordinate of b — that coordinate's support can be arbitrarily large.
2. Require a well-founded measure. A descent / induction needs an explicit well-founded measure. Finitely generated groups admit infinite strictly descending chains of subgroups, and the rank of H^ab need not decrease along character kernels K(·). "Descend along kernels until it terminates" is invalid without a stated measure.
3. Check for vacuity. If the reduction's mechanism (e.g. a character φ) does not exist in the target case — Hom(H,Z) = 0 forces K(H) = H — then the reduction is vacuous there and proves nothing. A reduction whose mechanism is unavailable in the hardest cell is NOT a reduction to that cell; it is a restatement.
4. Quotients do not inherit. A subgroup H = <A> obtained from a presentation is only a QUOTIENT of the presented group <X | R>; properties of the presented group (domain group ring, virtually cyclic, orderable, unique-product) do not descend to H. Do not transfer conclusions from the presentation to the hull.
5. Necessary condition ≠ reduction. Character constancy A ⊆ a_1 K(G) is a necessary condition on any witness, not an equivalence to the flat class Hom(<A>, Z) = 0. Label necessary conditions as conditions, not as canonical targets, unless an equivalence is actually proved.

## Tool Calls
- `verify_correctness_logic`: Check the transfer / preservation step in isolation, with the exact conclusion stated.
- `query_memory`: Recall prior retracted reductions and the exact content of the transfer lemma being reused.
- `search_knowledge`: Confirm whether a claimed well-founded measure or quotient-control device is available.

## File References
- `projects/<project_slug>/memory/by_type/failed_path.md`
- `projects/<project_slug>/memory/by_type/verified_conclusion.md`
- `projects/<project_slug>/workspace/problem.md`

## Output Contract
- A reduction is accepted only with (a) the exact preservation statement, (b) an explicit well-founded measure if iterated, (c) a vacuity check in the target case, and (d) a quotient-inheritance check, each passing verification.
- Free-text "the problem reduces to ..." without these is not a reduction and must not be reused as one.

## Notes
- Canonical traps already retracted here: the "flat-class equivalence" (necessary condition misread as an equivalence), the ≤2 support bound inferred from a transfer that preserves support size exactly, and the iterated character descent that had no well-founded measure and was vacuous in the flat case.
- The single most useful discipline: write the transfer lemma's conclusion verbatim before drawing any consequence from it.
