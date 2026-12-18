---
name: failed-path-retrieval
description: Before opening a new attack direction or sub-question, retrieve the relevant failed_path records and inject their "do not reuse" conclusions as negative constraints.
compatibility: Works in Agent Skills-compatible research runtimes.
allowed-tools: run_python_script query_memory
metadata:
  title: Failed-Path Retrieval
  category: installed
  tags: failed-path,retrieval,negative-constraints,reuse,kaplansky
  skill-standard: agentskills.io/v1
---

# Failed-Path Retrieval

## Usage Hint
- Use at the START of a new sub-question, branch, or "can we try X?" move, before doing the substantive work.
- Use when the direction resembles something the project has already tried (Dehn filling, orderability, a quotient-existence argument, a symmetry reduction, a census).

## Summary
- failed paths were written faithfully but not read back: the Dehn-filling intuition was recorded as "do not reuse" six times and still re-invoked. Writing a failure to memory only helps if it is retrieved at the moment it would otherwise be repeated.
- This skill turns the `failed_path` records into a negative checklist that is injected into context BEFORE a branch is opened.

## Execution Steps
1. Identify the direction's keywords (the object, device, or claim: e.g. "Dehn", "left-orderable", "quotient", "swapping u v", "multiset", "abelianization").
2. Run the helper: `run_python_script` on `projects/<slug>/scratch/retrieve_failed_paths.py <keywords...>` (no keywords = full checklist grouped by topic).
3. Read the `[DO-NOT-REUSE]` and `[log]` entries; treat every `DO-NOT-REUSE` conclusion as a forbidden move for the current branch.
4. If the direction you are about to take matches a `DO-NOT-REUSE` entry, stop and change method — do not re-derive it.
5. If you take a direction despite a related failure, say so explicitly and state why the new setting escapes the old failure.

## Tool Calls
- `run_python_script`: execute `scratch/retrieve_failed_paths.py` with direction keywords.
- `query_memory`: pull the full failed_path records when the one-line lesson is not enough.

## File References
- `projects/<project_slug>/scratch/retrieve_failed_paths.py`
- `projects/<project_slug>/memory/by_type/failed_path.md`
- `projects/<project_slug>/memory/research_log.jsonl`

## Output Contract
- A new branch is opened only after its direction has been checked against the failed_path checklist.
- A move matching a `DO-NOT-REUSE` conclusion is either abandoned or explicitly re-justified.

## Notes
- The single clearest case: "Dehn-filling intuition" was logged as never-reuse six times yet re-invoked. Retrieval at branch-start, not after the fact, is the fix.
- Retrieval is cheap and local; the cost of skipping it is re-walking a dead path for several turns.
