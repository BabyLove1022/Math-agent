---
name: submission-closure
description: "Close out hand-proved lemmas in the same turn: submit every lemma you label 'hand-proved' to verify_overall, or explicitly mark it a conjecture -- never let a ledger item sit unsubmitted across turns."
compatibility: Works in Agent Skills-compatible research runtimes.
allowed-tools: query_memory search_knowledge verify_overall run_python_script
metadata:
  category: installed
  skill-standard: agentskills.io/v1
  tags: verification, submission, closure, hand-proved, ledger, lifecycle, kaplansky
  title: Submission Closure
---

# Submission Closure

## Usage Hint
- Use at the END of any turn in which you state or list a lemma as "hand-proved", "proved but unsubmitted", "to be submitted", or "owed".
- Use whenever a session ledger, closing synthesis, or "next actions" list carries a lemma that has no `verified_conclusion` record yet.

## Summary
- A lemma proved in the turn text but never submitted to `verify_overall` is invisible downstream: it cannot be cited as verified, cannot be retrieved as a verified conclusion, and degrades into a repeated "bookkeeping owed" line. In `session-db08c0ad06` five hand-proved results (NR, GR, the 2-support computation, SPREAD, the counting proposition) were listed across ~15 closing turns and never submitted once.
- The fix is a hard closure rule: a lemma you describe as proved must, in the SAME turn, either be submitted to `verify_overall` (scope=intermediate) or be explicitly labelled a conjecture with the missing step named. "List and defer" is not a valid end state.

## Execution Steps
1. Collect every claim the turn labels "hand-proved", "proved", "unsubmitted", "to be verified", or "owed" in a ledger or next-actions list.
2. For each, check `verified_conclusion.md` (via `query_memory` / `search_knowledge`): if it already has a passing record, link to it and drop the "owed" line.
3. If it has no record, submit it NOW with `verify_overall` (scope=intermediate, single standalone statement; hand off to `verification-submission-discipline` for the no-bundling gate).
4. If you cannot submit it (it depends on an unverified input, or is only partial/conditional), downgrade it in the same turn: label it `conjecture` or `provisional` and state the exact missing hypothesis or step.
5. Do not write "bookkeeping owed: submit X, Y, Z" as a next action without doing step 3 or 4 in the same turn. A next action may only carry tasks that genuinely require a later turn (e.g. a fresh branch), not submissions you can make now.

## Tool Calls
- `verify_overall`: submit each standalone hand-proved lemma (scope=intermediate).
- `query_memory` / `search_knowledge`: confirm whether the lemma already has a verified record.
- `run_python_script`: run `scratch/reconcile_verification.py` after submission to confirm the new record landed and no drift remains.

## File References
- `projects/<project_slug>/memory/by_type/verified_conclusion.md`
- `projects/<project_slug>/memory/research_log.jsonl`
- `projects/<project_slug>/scratch/reconcile_verification.py`

## Output Contract
- Every lemma the turn presents as proved is either (a) submitted to `verify_overall` in that turn, or (b) explicitly labelled conjecture/provisional with the missing step named.
- No "submit X next" line remains for a claim that could have been submitted this turn.
- The reconcile script exits 0 (or any drift is downgraded) before the turn closes.

## Notes
- This is the "act, don't defer" counterpart to `verification-submission-discipline` (gates a single submission) and `verification-reconciliation` (audits the record of verification). Closure is about not leaving proved results in limbo across turns.
- The tell-tale symptom: the same lemma appears in "next actions" for 2+ consecutive turns. That is a closure failure, not a mathematics failure.
