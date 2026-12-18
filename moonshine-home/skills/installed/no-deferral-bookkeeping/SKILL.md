---
name: no-deferral-bookkeeping
description: "Write memory and verification records in the same turn the result is produced; a 'bookkeeping owed' line without the write done in-turn is a failed turn -- never defer the record to a later turn."
compatibility: Works in Agent Skills-compatible research runtimes.
allowed-tools: run_python_script query_memory search_knowledge commit_turn
metadata:
  category: installed
  skill-standard: agentskills.io/v1
  tags: memory, bookkeeping, deferral, records, closure, reconcile, kaplansky
  title: No-Deferral Bookkeeping
---

# No-Deferral Bookkeeping

## Usage Hint
- Use whenever a turn produces a durable result -- a verified conclusion, a failed path, a retraction, a counterexample, or a supersession -- and the record is not yet written.
- Use the moment you find yourself writing "bookkeeping owed" or "memory still empty" in a status or next-actions line.

## Summary
- In `session-db08c0ad06` the agent repeated "bookkeeping owed" and "research memory still empty" across ~15 closing turns while the tasks were fully enumerated (write `verified_conclusion` records, write `failed_path` records, mark a theorem superseded, run the reconcile script) and none were executed. Deferring the record to "next actions" makes it vanish: the next turn re-orients, re-derives the same ledger, and defers again.
- Rule: a durable result and its memory record are one unit. If the result is worth stating, the record is worth writing in the same turn.

## Execution Steps
1. When a turn yields a result, decide its record type immediately: `verified_conclusion` (if `verify_overall` passed), `failed_path` (if a route or claim was rejected or retracted), `counterexample`, or `research_note`.
2. Write the record now (the research-memory pipeline writes `research_note` on commit; the structured types require an explicit record / `commit_turn` with the right type). Do not accumulate a list of "records to write next turn".
3. If a claim is being retracted or superseded, mark it in the SAME turn (e.g. a `failed_path` record that names the stronger/superseding result), so the quarantine list is current before the next turn reads it.
4. After writing, re-read the target view (`by_type/*.md`) and confirm the new record is present. If you believed "memory is empty", verify that against the file before asserting it -- the files may already be current and your belief stale.
5. Run `scratch/reconcile_verification.py` and read the exit code. Only then is the bookkeeping closed.

## Tool Calls
- `run_python_script`: run `scratch/reconcile_verification.py` and any project dedup script before/after writing.
- `query_memory` / `search_knowledge`: read the current `by_type/*.md` state before claiming it is empty or stale.
- `commit_turn` (or the runtime memory-write path): write the structured record in-turn.

## File References
- `projects/<project_slug>/memory/by_type/verified_conclusion.md`
- `projects/<project_slug>/memory/by_type/failed_path.md`
- `projects/<project_slug>/memory/research_log.jsonl`
- `projects/<project_slug>/scratch/reconcile_verification.py`

## Output Contract
- No "bookkeeping owed" line survives a turn without the matching record written (or explicitly scheduled with a concrete, non-deferred blocker).
- Retractions and supersessions are reflected in memory before the next turn reads them.
- The reconcile script is run (not just named) and its exit code is read.

## Notes
- This is a process-memory skill, not a proof skill. It does not check the mathematics; it ensures the mathematics is recorded where later turns can retrieve it.
- Distinct from `verification-reconciliation` (audit the record) and `submission-closure` (submit hand-proved lemmas): this skill is about not deferring the WRITE itself.
- Symptom to watch for: the same "owed" item listed for 2+ turns. That is deferral, and it is a bug, not a state of progress.
