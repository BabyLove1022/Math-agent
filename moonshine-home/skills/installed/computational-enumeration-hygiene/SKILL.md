---
name: computational-enumeration-hygiene
description: Hygiene for computational searches and combinatorial enumerations: genuine sets not multisets, independently validated generators, WLOG reductions that preserve the hypothesis, and no trusting a census without an independent check.
compatibility: Works in Agent Skills-compatible research runtimes.
allowed-tools: run_python_script verify_correctness_computation query_memory
metadata:
  title: Computational Enumeration Hygiene
  category: installed
  tags: enumeration,computation,sets,wlog,search,kaplansky
  skill-standard: agentskills.io/v1
---

# Computational Enumeration Hygiene

## Usage Hint
- Use this skill before reporting ANY number produced by a search or enumeration: a bound, an exclusion, a census count, or an apparent counterexample.
- Use it whenever the argument rests on a generated list of configurations, cycles, necklaces, or graphs.

## Summary
- Several false "counterexamples" and false "exclusions" in this line had no mathematical defect at all; the only error was bookkeeping in the search or generator.
- Apply the gates below so a reported number is a fact about genuine objects, not an artifact of sampling or of an unvalidated generator.

## Execution Steps
1. Sets, not multisets. Every support and every search pool must be a genuine set before any count (|AB|, slack, multiplicity, profile) is trusted. `random.sample` samples positions, not distinct elements; duplicated pool entries manufacture spurious small-product violations. De-duplicate pools and enforce set semantics inside the counting functions (prod/slack), not just at input.
2. Validate the generator independently. Before trusting a census, confirm the generator emits only valid objects. A "fundamental-cycle walk" that produces a repeated consecutive vertex is a degenerate edge, not a valid configuration; a crash such as a `KeyError` on a degenerate tuple is evidence the generator is unvalidated, not evidence that a class is empty.
3. Counts must descend from a verified lemma. Every incidence / minor / multiplicity conclusion must follow from a verified identity (e.g. `k_{ii'} = l_{ii'}`), never from hand bookkeeping. A count that was never checked is a conjecture, not a result.
4. WLOG must preserve the hypothesis. A reduction must be an operation on the equation itself. Cyclic rotation of a word is valid (`XY = 1` implies `YX = X^{-1}X = 1`); exchanging two letters `u <-> v` is NOT (it does not preserve `W(u,v) = 1`). Each case in a case list must be discharged on its own terms, not by an assumed symmetry.
5. Watch for case explosion. If the number of cases grows exponentially (e.g. ~2^n/2n alternating words) while the per-case device stays fixed, the enumeration is not the productive path: record the obstruction and stop escalating instead of continuing the census.

## Tool Calls
- `run_python_script`: Run and re-run the generator; add an independent assertion that every emitted object is valid and every pool is a set.
- `verify_correctness_computation`: Check that a reported count follows from the (set-valued) data and the verified identities.
- `query_memory`: Retrieve the exact definition of the objects being counted and any prior retracted bookkeeping.

## File References
- `projects/<project_slug>/experiments/*.py`
- `projects/<project_slug>/memory/by_type/failed_path.md`

## Output Contract
- A reported number is accepted only with (a) set-valued inputs and pools, (b) a generator whose output is validated by an independent assertion, and (c) a derivation of the count from a verified lemma.
- An enumeration that fails these gates is reported as "unvalidated" or "provisional", never as a theorem or counterexample.

## Notes
- Canonical traps already retracted here: the duplicate-pool multiset artifact (ball(1)+ball(2)[:40] producing repeated elements), the n6_t0_enum `KeyError (3,3)` from a degenerate edge, and the (t,s)=(2,6) prism/incidence bookkeeping that was never checked.
- A validated generator plus set semantics is the difference between "the computation proves the class empty" and "the computation crashed on an invalid object".
