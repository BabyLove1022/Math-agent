---
name: literature-first-discipline
description: Survey literature and prior memory BEFORE asserting or re-deriving a known-theorem-type fact; forbid re-deriving a classical statement from a naive one-line argument instead of checking.
compatibility: Works in Agent Skills-compatible research runtimes.
allowed-tools: search_knowledge query_memory read_runtime_file
metadata:
  title: Literature-First Discipline
  category: installed
  tags: literature,known-theorem,re-derivation,domain-criteria,kaplansky
  skill-standard: agentskills.io/v1
---

# Literature-First Discipline

## Usage Hint
- Use BEFORE asserting, relying on, or "re-proving" a statement of the form "for groups of class C, F[G] is a domain" (orderable / bi-orderable / left-orderable / locally indicable / elementary amenable / unique-product / Magnus / Boyer–Rolfsen–Wiest / Malcev–Neumann / Higman / KLM …).
- Use whenever a turn is about to derive a fact that the project has already touched, or that is a standard theorem in the group-ring / group-theory literature.

## Summary
- The most expensive single failure in this project was a 5–6-way flip on "does left-orderable imply F[G] is a domain?", all within one session, all from the SAME naive one-sided-order max-support argument, with zero literature check. The agent asserted it, retracted it, re-asserted it, and retracted it again, producing a pile of self-contradictory `failed_path` records.
- For a known-theorem-type fact, the answer is a retrieval problem, not a re-derivation problem. Survey first.

## Execution Steps
1. Classify the claim. If it is a named/classical theorem (a domain criterion, a group identification by a named result, a standard presentation fact), mark it as "known-theorem-shaped".
2. Survey before deriving. Run `search_knowledge` and `query_memory`, and read `projects/<slug>/references/index.jsonl` (via `read_runtime_file`). Ask explicitly: is this already known, and with which hypotheses (bi-orderable vs left-orderable vs indicable; char restriction)?
3. Do not re-derive a known theorem from a one-line argument. A naive leading-term / max-support argument for a one-sided order is exactly the kind of argument that has already produced a flip here. If no survey hit exists, attempt a proof only and mark it "unverified, literature-pending".
4. Never assert BOTH sides of a known theorem across turns without reconciliation. If you are about to write a conclusion that contradicts a prior record of the same fact, stop and run the reconciliation path (`conclusion-signature-dedup`), not a new record.
5. Record the source. A literature-backed conclusion carries the reference and its exact hypothesis; a self-derived conclusion carries "self-derived, unverified".

## Tool Calls
- `search_knowledge`: recover a stable stored conclusion before re-deriving it.
- `query_memory`: check whether the project has already touched this exact fact (and what it concluded).
- `read_runtime_file`: read the local reference index / notes.

## File References
- `projects/<project_slug>/references/index.jsonl`
- `projects/<project_slug>/memory/by_type/failed_path.md`
- `projects/<project_slug>/memory/research_log_index.sqlite`

## Output Contract
- A known-theorem-shaped claim is only used after a survey has been attempted and its source/hypothesis stated.
- A fact that was previously flip-flopped is never re-derived from a naive argument; it is resolved by literature or left explicitly open.

## Notes
- Canonical trap (2026-11-19): the "left-orderable ⇒ domain" flip, recorded as ≥6 contradictory `failed_path` entries. The correct resolution is a literature statement, not another leading-term attempt.
- "Known theorem" here means a standard result in the literature; a genuinely new lemma the project is proving for itself is NOT subject to the survey-first gate (it goes to the proof/verification gates instead).
