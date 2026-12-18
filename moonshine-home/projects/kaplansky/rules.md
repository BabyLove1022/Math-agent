# Project Rules: kaplansky

## Active Mathematical Target
- Residual target: does there exist a finitely generated torsion-free H with Hom(H,Z)=0 (equivalently H^ab finite) such that F[H], over a field F, has 0≠α,β with αβ=0 and |supp α|=3? The global Kaplansky conjecture (K) remains open and is not the immediate target.
- Sharpest sub-target: |A|=3, σ=−1, char F≠2, k=5, content (2,3), H a torsion-free quotient of ⟨u,v|w⟩. Adjacent w=u²v³ (CENTRAL); separated w=uv²uv (honest open gap).

## Local Constraints (verification discipline)
- Verification status has ONE source of truth: `memory/by_type/verified_conclusion.md` (research_log type `verified_conclusion`). Run `scratch/reconcile_verification.py` before citing anything as "verified"; exit 1 means drift.
- Never bundle independent claims in one `verify_overall`; submit the smallest standalone lemma (a bundling defect sank EXCL/RANK/LEQ on 2026-11-13).
- A result that uses an unverified/provisional input is itself provisional and must NOT be typed `verified_conclusion`.
- Read verdicts, don't just count them; rebut self-contradictory reviewer output (precedent in `verification.md`).
- Track each conclusion's lifecycle (draft → submitted → passed/rejected → retracted); check the quarantine list before reuse.
- Computational scripts state their DOMAIN (control/indicable vs flat class); census numbers are illustration, not proof.
- Write a stage report to `reports/` at the end of each session even when `verify_overall(scope="final")` is not warranted.

## Research Process Gates (added 2026-11-19)

- **Literature first.** For a known-theorem-type fact (a domain criterion for orderable / bi-orderable / left-orderable / indicable / amenable groups, or a named group identification), survey `references/` and `search_knowledge` before asserting or re-deriving it. Never re-derive a classical statement from a naive one-line argument (the "left-orderable ⇒ domain" flip was recorded 6+ times in one session). Skill: `literature-first-discipline`.
- **Conclusion dedup + contradiction.** Before writing a `research_note` / `failed_path` / `verified_conclusion` record, run `py scratch/conclusion_dedup.py` and read the report: consolidate near-duplicate conclusions and reconcile CONFLICT lines (opposite conclusions) before appending another record. Skill: `conclusion-signature-dedup`.
- **Failed-path retrieval.** Before opening a new sub-question or attack direction, run `py scratch/retrieve_failed_paths.py <keywords>` and treat every `[DO-NOT-REUSE]` entry as a forbidden move for that direction. Skill: `failed-path-retrieval`.
- **Group-identification invariant.** Every group identification / isomorphism (`G = ⟨X|R⟩ ≅ Y`, finite/infinite order, "cyclic/torsion-free") must carry a computed invariant cross-check (abelianization, order, Euler characteristic, relator completeness, not-a-proper-power). A dropped letter produced the false `⟨u,v|uv²uv⟩ ≅ ℤ/2`; abelianization catches it. Skill: `group-identification-invariant`.
- **Target scope.** Every substantive revision of the active target re-runs `assess_problem_quality` on the NEW wording and keeps `workspace/problem.md` in sync; cap per-session revisions at 3, then consolidate and name the narrowing. Skill: `target-scope-discipline`.

## Working Priorities
- Separated shape w=uv²uv (second relation uvu=v⁻², hand-proved, unverified): seek an invariant/proper-power element or a filling argument.
- Adjacent shape: decide whether ⟨u,v|u²v³⟩ has a torsion-free quotient with finite abelianization.
- Owed: rerun `assess_problem_quality` on the amended statement; resubmit EXCL/RANK/LEQ individually; discharge hypothesis (L4).
