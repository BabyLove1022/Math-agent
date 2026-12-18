---
name: conclusion-signature-dedup
description: Before writing a memory record, deduplicate by conclusion signature (named lemma / stated conclusion), not by prose similarity; and reconcile contradictory records instead of appending another.
compatibility: Works in Agent Skills-compatible research runtimes.
allowed-tools: run_python_script query_memory search_knowledge
metadata:
  title: Conclusion-Signature Dedup
  category: installed
  tags: memory,dedup,contradiction,conclusion-signature,reconcile,kaplansky
  skill-standard: agentskills.io/v1
---

# Conclusion-Signature Dedup

## Usage Hint
- Use BEFORE writing any `research_note` / `failed_path` / `verified_conclusion` record whose conclusion may already exist.
- Use when a claim looks like one the project has made before (same named lemma, same relator, same group, same theorem).

## Summary
- A first dedup attempt clustered records by Jaccard similarity over title+content tokens; it found nothing because proof prose dominates the token set and the short identifying titles carried no weight. The correct key is the *conclusion* (the named lemma, the relator, the group, the stated theorem), not the prose.
- This project accumulated ~11 SEP records, ~11 relator-classification records, ~6 Dehn-filling records, and two self-contradictory left-orderable positions. Consolidate by conclusion, and reconcile contradictions rather than adding more records.

## Execution Steps
1. Run the dedup script: `run_python_script` on `projects/<slug>/scratch/conclusion_dedup.py`. A nonzero exit means at least one CONFLICT (two records assert opposite conclusions).
2. Read the report (stdout and `scratch/conclusion_dedup_report.txt`). For each family with >1 record, decide: is this one conclusion recorded several times, or genuinely distinct turns? If one conclusion, keep one record and mark the rest superseded.
3. For each CONFLICT line (e.g. "Z/2 vs infinite-cyclic", "lo-implies-domain vs lo-not-domain"), resolve the contradiction by marking the superseded side explicitly, then rerun the script expecting the conflict to disappear.
4. Do not write a new record for a conclusion that already has a live record; update the existing one instead.
5. Before writing, also check the quarantine/retraction list so a retracted conclusion is not silently re-recorded as live.

## Tool Calls
- `run_python_script`: execute `scratch/conclusion_dedup.py`; capture exit code and conflicts.
- `query_memory`: retrieve existing records with the same conclusion signature.
- `search_knowledge`: check whether a stable conclusion already covers the claim.

## File References
- `projects/<project_slug>/scratch/conclusion_dedup.py`
- `projects/<project_slug>/scratch/conclusion_dedup_report.txt`
- `projects/<project_slug>/memory/research_log.jsonl`
- `projects/<project_slug>/memory/by_type/failed_path.md`

## Output Contract
- A conclusion is recorded once per conclusion signature; near-duplicates are consolidated, not re-appended.
- Two records that assert opposite conclusions are flagged as a CONFLICT and reconciled before either is cited.
- The dedup script is run before a "conclusion-shaped" record is written.

## Notes
- "Conclusion signature" = the named lemma / relator / group / stated theorem. It is NOT the title+content token bag (that was the failed approach).
- The known flips this skill targets: SEP `⟨u,v|uv²uv⟩ ≅ ℤ/2` vs `≅ ℤ`; left-orderable ⇒ domain vs ⇏; n=6 flat E³ vs Nil; CENTRAL "dihedral-like/virtually cyclic" vs "not virtually cyclic".
