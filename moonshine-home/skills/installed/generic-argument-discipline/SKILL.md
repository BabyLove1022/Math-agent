---
name: generic-argument-discipline
description: Correctness of generic-choice, covering, and field-characteristic arguments: lift over Z to Q or R, avoid the false "Z^m is not a finite union of proper subgroups", and check small-characteristic degeneracies before claiming properness.
compatibility: Works in Agent Skills-compatible research runtimes.
allowed-tools: verify_correctness_logic verify_correctness_computation query_memory search_knowledge
metadata:
  title: Generic Argument Discipline
  category: installed
  tags: generic,covering,characteristic,field,algebra,kaplansky
  skill-standard: agentskills.io/v1
---

# Generic Argument Discipline

## Usage Hint
- Use this skill when a proof chooses a "generic" integer vector or coefficient, argues "for all coefficients outside a proper closed subset", or depends on the field characteristic.
- Use it before trusting any "avoid finitely many hyperplanes" or "finite union of proper closed sets" step.

## Summary
- Generic-argument proofs fail in two recurring ways: choosing a generic vector over Z, and assuming a family of equations fails on a nonempty open set without checking degeneracies (especially small characteristic).
- The two concrete false facts behind these failures are recorded below with their correct replacements.

## Execution Steps
1. Do not use the false fact. "Z^m is not a finite union of proper subgroups" is FALSE: Z^2 = {x even} ∪ {y even} ∪ {x+y even}. A free abelian group CAN be covered by finitely many proper subgroups. Never invoke it to avoid finitely many hyperplanes.
2. Correct covering argument. Work in the Q-vector space Q^m (or R^m). For a finite family of conditions u ≠ v, the bad vectors are finitely many PROPER LINEAR SUBSPACES, and an infinite field is not a finite union of proper subspaces, so a good λ ∈ Q^m exists; then clear denominators to land in Z^m. State the lift-to-Q step explicitly.
3. Proper-closed-subset arguments. To claim "coefficients outside a proper closed subset of P^2 / P^n", first enumerate the degeneracies: a cycle condition can be a trivially satisfied monomial (all exponents 0) with sign (-1)^k, which is vacuous in characteristic 2 and inconsistent in characteristic ≠ 2. Rule out every trivial-monomial and small-characteristic colouring BEFORE asserting the closed set is proper.
4. State the characteristic. Record every restriction (char F ∤ m, char F ≠ 2, ...) explicitly in the claim. An exclusion that collapses in characteristic 2 is not a uniform proof and must not be stated as one.
5. Distinguish "generic" from "universal". A statement proved only off a proper closed subset is a generic result, not a theorem for all coefficients; label it accordingly and do not cite it as an exclusion of all cases.

## Tool Calls
- `verify_correctness_logic`: Check the generic-choice / covering step in isolation.
- `verify_correctness_computation`: Check any finite enumeration of trivial-monomial or small-characteristic cases.
- `query_memory`: Recall prior retracted generic arguments and the correct Q^m replacement.
- `search_knowledge`: Confirm algebraic facts about finite unions of subspaces over infinite fields.

## File References
- `projects/<project_slug>/memory/by_type/failed_path.md`
- `projects/<project_slug>/memory/research_log_index.sqlite`

## Output Contract
- A generic/covering step is accepted only when it states the base field of the covering argument (Q or R), lists the degeneracies checked, and passes the relevant verification dimension.
- Free-text discussion is not a substitute for the explicit Q^m lift and the characteristic audit.

## Notes
- Canonical traps already retracted here: the "Z^m is not a finite union of proper subgroups" step (replaced by Q^m + clearing denominators), and the generic-coefficient exclusion of a (0,9) profile that was never established because the trivial-monomial and characteristic-2 degeneracies were not enumerated.
- A finite-union-of-proper-closed-sets claim is only as strong as the list of degeneracies you have actually checked.
