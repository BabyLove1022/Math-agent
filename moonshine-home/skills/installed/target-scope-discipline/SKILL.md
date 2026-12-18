---
name: target-scope-discipline
description: Discipline for the active research target: re-run the quality gate on every substantive revision, keep the canonical problem file in sync, and cap per-session revision count to stop scope drift.
compatibility: Works in Agent Skills-compatible research runtimes.
allowed-tools: assess_problem_quality query_memory read_runtime_file
metadata:
  title: Target Scope Discipline
  category: installed
  tags: target,scope,assess-problem-quality,drift,kaplansky
  skill-standard: agentskills.io/v1
---

# Target Scope Discipline

## Usage Hint
- Use whenever the active target is revised, narrowed, reworded, or reframed.
- Use when a session has revised the target more than a couple of times, or when the canonical problem file and the registered target appear to disagree.

## Summary
- The active target was revised ~15 times across the line; `assess_problem_quality` was owed for three sessions; and the canonical `workspace/problem.md` write was once blocked by the runtime, so the target was registered through a side channel and drifted from the file.
- Two failures compound: (a) the quality gate is not re-run when the statement changes, and (b) the target can drift indefinitely within a session without anyone noticing that the work is re-narrowing rather than advancing.

## Execution Steps
1. Every substantive revision of the active target requires a fresh `assess_problem_quality` on the NEW wording; never carry a pass obtained on a retracted formulation.
2. Keep the canonical file in sync: write the amended target to `projects/<slug>/workspace/problem.md` (or its canonical equivalent). If the runtime blocks the canonical write, record the block explicitly and re-register so the registered target and the file do not diverge.
3. Count revisions per session. If the active target has been revised ≥3 times in one session, stop solving and consolidate: restate the (current) target, what narrowed and why, and whether the latest revision is a genuine refinement or drift.
4. Distinguish "narrowing" from "advancing". A revision that shrinks the residual class is progress only if it is accompanied by a verified reduction; otherwise report it as a re-narrowing, not a result.

## Tool Calls
- `assess_problem_quality`: re-run the gate on the amended statement.
- `query_memory`: check the registered target against prior problem records.
- `read_runtime_file`: read the canonical `workspace/problem.md` to confirm it matches the registered target.

## File References
- `projects/<project_slug>/workspace/problem.md`
- `projects/<project_slug>/memory/by_type/problem.md`
- `projects/<project_slug>/memory/research_log.jsonl`

## Output Contract
- The active target is gated by `assess_problem_quality` on its current wording.
- The canonical problem file and the registered target agree.
- A session that revises the target ≥3 times consolidates and reports narrowing vs advancing explicitly.

## Notes
- Canonical trap: the (F3) "flat-class equivalence" was registered with a pass obtained on a retracted reduction; the pass stood for the flat-class question but was wrongly read as endorsing the reduction.
- Scope drift is silent: it looks like productive work. The revision cap forces it to be named.
