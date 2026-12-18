---
name: verification-submission-discipline
description: Gate before calling verify_overall — submit the smallest standalone lemma, never bundle, mark the result provisional when an unverified input is used, and check the quarantine list before reuse.
compatibility: Works in Agent Skills-compatible research runtimes.
allowed-tools: query_memory search_knowledge verify_overall
metadata:
  title: Verification Submission Discipline
  category: installed
  tags: verification,submission,bundling,provisional,quarantine,lifecycle,kaplansky
  skill-standard: agentskills.io/v1
---

# Verification Submission Discipline

## Usage Hint
- Use immediately BEFORE every `verify_overall` call (or a bundled verify-correctness submission).
- Use when a lemma depends on any prior claim whose status is uncertain.

## Summary
- One rejected bundle sinks every claim inside it. On 2026-11-13 the EXCL+RANK+LEQ bundle was rejected on a single sign slip in LEQ, discarding two otherwise sound statements.
- A result that uses an unverified input is itself provisional and must not be typed `verified_conclusion`.

## Execution Steps
1. Smallest standalone claim. Submit exactly one self-contained lemma per `verify_overall` call. Split bundles; if a claim is "obvious given X", verify X separately first.
2. Audit hypotheses and inputs. For each input lemma/identity used, confirm it is in `verified_conclusion.md`. If any input is provisional, mark the current claim provisional and state that in the submission text.
3. Quarantine check. `query_memory` for the retraction/quarantine list; if the claim or any input matches a retracted item, stop and re-derive rather than reusing it.
4. Read the verdict, not just the pass flag. A rejection may be self-contradictory or may reproduce the author's own error; read the assumption/computation/logic dimensions and either repair or rebut with a concrete counterpoint.
5. Track lifecycle. Record the claim as draft → submitted → passed / rejected / retracted, and update the notes ledger to match.

## Tool Calls
- `query_memory`: retrieve the verified_conclusion set and the quarantine/retraction list.
- `search_knowledge`: check whether the claim or a variant was already rejected.
- `verify_overall`: run the single standalone claim (scope=intermediate) only after the gate passes.

## File References
- `projects/<project_slug>/memory/by_type/verified_conclusion.md`
- `projects/<project_slug>/memory/by_type/verification.md`
- `projects/<project_slug>/memory/by_type/failed_path.md`
- `projects/<project_slug>/notes/kaplansky_content_ledger.md`

## Output Contract
- Every `verify_overall` submission is one standalone lemma with all hypotheses explicit.
- The submission text names any provisional input and downgrades the result accordingly.
- A rejection is acted on (repair or rebut), never silently re-bundled.

## Notes
- Bundling is the single highest-frequency process failure observed in this project.
- A verifier can reproduce the author's error; "passed" and "rejected" are evidence to be read, not tallies to be counted.
