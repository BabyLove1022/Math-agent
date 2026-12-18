---
name: group-identification-invariant
description: Before relying on any group identification or isomorphism claim, attach a cheap invariant cross-check (abelianization, order, Euler characteristic, relator completeness, not-a-proper-power) and verify it.
compatibility: Works in Agent Skills-compatible research runtimes.
allowed-tools: run_python_script verify_correctness_computation query_memory
metadata:
  title: Group Identification Invariant
  category: installed
  tags: group-identification,isomorphism,abelianization,invariant,cross-check,kaplansky
  skill-standard: agentskills.io/v1
---

# Group Identification Invariant

## Usage Hint
- Use BEFORE asserting "G = ⟨X | R⟩ is isomorphic to Y", "u has finite/infinite order", "this presentation is cyclic / torsion-free / finite", or any relator-derived identity.
- Use before using such an identification downstream (to conclude domain-ness, torsion, or a quotient structure).

## Summary
- A one-letter slip in a relator produced the false claim ⟨u,v | uv²uv⟩ ≅ ℤ/2 (the trailing v was dropped, so exponent sums were computed on the truncated word). It was recorded and retracted three times. A one-line abelianization check — ℤ²/((2,3)) ≅ ℤ since gcd(2,3)=1 — catches it immediately.
- Every group identification must be cross-checked against a cheap invariant before it is trusted or reused.

## Execution Steps
1. State the identification and the relators verbatim (complete words, no truncated prefix).
2. Run a cheap invariant cross-check before use:
   - abelianization via Smith normal form of the exponent-sum matrix (det / gcd), or
   - the order / Euler characteristic / rank where applicable, or
   - for one-relator groups, check the relator is cyclically reduced and not a proper power (Magnus ⇒ torsion-free).
3. Check the relator is COMPLETE: substitute every letter, expand the full word, compute the full exponent vector. A dropped trailing letter manufactures spurious torsion.
4. Run the check in a script (`run_python_script`) and keep the certificate (e.g. the free-group reduction, the SNF matrix).
5. Reconcile against the known geometry/topology data (e.g. χ_orb = 0 does NOT imply flat; the Euler number e ≠ 0 changes Nil vs E³).

## Tool Calls
- `run_python_script`: compute the abelianization / free-group reduction / exponent-sum certificate.
- `verify_correctness_computation`: check the invariant arithmetic.
- `query_memory`: confirm the identification against prior verified records (SEP, CENTRAL, ABEL) before re-deriving.

## File References
- `projects/<project_slug>/scratch/*.py` (free-group / SNF certificates)
- `projects/<project_slug>/memory/by_type/verified_conclusion.md`
- `projects/<project_slug>/memory/by_type/failed_path.md`

## Output Contract
- A group identification is used downstream only with a computed invariant cross-check attached.
- A relator-derived identity is accepted only after the COMPLETE word has been substituted and its full exponent vector checked.

## Notes
- Canonical traps: ⟨u,v|uv²uv⟩ ≅ ℤ/2 (dropped letter; caught by abelianization), and n=6 labelled flat E³ when it is Nil (χ_orb = 0 but e ≠ 0; the Euler number must be checked separately).
- The cross-check is cheap and mechanical; it is not a substitute for `verify_overall`, but it blocks the most common silent errors before they propagate.
