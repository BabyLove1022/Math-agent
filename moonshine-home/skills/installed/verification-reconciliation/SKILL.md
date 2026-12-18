---
name: verification-reconciliation
description: Reconcile verification-status bookkeeping against the single source of truth (memory/by_type/verified_conclusion.md) before citing anything as verified; run the reconcile script and downgrade drift.
compatibility: Works in Agent Skills-compatible research runtimes.
allowed-tools: run_python_script query_memory search_knowledge
metadata:
  title: Verification Reconciliation
  category: installed
  tags: verification,bookkeeping,reconciliation,single-source-of-truth,kaplansky
  skill-standard: agentskills.io/v1
---

# Verification Reconciliation

## Usage Hint
- Use BEFORE citing any claim as "verified", "passed verify_overall", or before writing a `verified_conclusion` record.
- Use whenever a notes file, ledger, or a carried-forward list labels an item "Verified".

## Summary
- Verification status has exactly ONE source of truth: `projects/<slug>/memory/by_type/verified_conclusion.md` (the records of type `verified_conclusion` in `research_log.jsonl`).
- A prose ledger or a "carried in ledger" list can drift. On 2026-11-13 the content ledger listed EXCL/RANK/LEQ/BOTTOM under "Verified (passed=true)" while no passing `verify_overall` record existed for any of them.

## Execution Steps
1. Run the reconciliation script if present: `run_python_script` on `projects/<slug>/scratch/reconcile_verification.py`. A nonzero exit means drift; read the DRIFT lines.
2. If no script exists, derive the verified set directly: read `memory/by_type/verified_conclusion.md` and collect every Title; treat only those as verified.
3. For each name claimed as "Verified" in a notes/ledger file, require a matching `verified_conclusion` record (exact name token, e.g. `Theorem PAR`). No match ⇒ the item is provisional/rejected, not verified.
4. Downgrade drift in place: move the item to a "Provisional / not yet verified" section, state the missing passing record, and add a dated reconciliation banner.
5. When a result uses a provisional/unverified input, mark the result provisional too (hand off to `verification-submission-discipline`).

## Tool Calls
- `run_python_script`: execute the reconcile script; capture the exit code and the drift list.
- `query_memory`: read the verified_conclusion records and the quarantine/retraction list.
- `search_knowledge`: avoid re-asserting a conclusion that was already rejected or retracted.

## File References
- `projects/<project_slug>/scratch/reconcile_verification.py`
- `projects/<project_slug>/memory/by_type/verified_conclusion.md`
- `projects/<project_slug>/memory/research_log.jsonl`
- `projects/<project_slug>/notes/kaplansky_content_ledger.md`

## Output Contract
- A claim is labelled "verified" only if a `verified_conclusion` record exists for it.
- Any ledger item without such a record is reported as "provisional" or "rejected", never "verified".
- The reconcile script must exit 0 before a "verified" label is trusted.

## Notes
- This is a bookkeeping skill, not a proof skill: it verifies the *record* of verification, not the mathematics itself.
- Most common drift: a carried-forward ledger lists an item as verified that was actually rejected as a bundle, or that depends on an unverified input.
