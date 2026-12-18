"""conclusion_dedup.py -- cluster memory records by *conclusion*, not prose (B7).

Why this exists: dedup_report.py clustered records by Jaccard similarity over
title+content token sets. That failed -- proof prose dominates the token union,
so two records stating the SAME conclusion (or the OPPOSITE conclusion) do not
collide, and the SEP / relator / left-orderable / geometry flips were never
surfaced. The correct similarity key is the *stated conclusion*, which the
record TITLE captures far more reliably than the proof body.

This script:
  1. assigns each record to a conclusion family by its TITLE (e.g. everything
     about the separated relator uv²uv is one family);
  2. reports families that have been recorded more than once (near-duplicates);
  3. inside a family, classifies each record's *claimed answer* and flags a
     CONFLICT when two DIFFERENT records assert opposite answers (e.g. one says
     "Z/2", another "infinite cyclic"; one "left-orderable => domain", another
     "not enough").

Non-destructive: writes only scratch/conclusion_dedup_report.txt, changes no
record, deletes nothing. A CONFLICT line is a request to reconcile (mark the
superseded side), not a merge.

Usage (from projects/kaplansky/):
    py scratch/conclusion_dedup.py
Exit code: 0 = no conflict; 1 = at least one conflict (reconcile before reusing).
"""
from __future__ import annotations

import json
import re
import sys
from collections import defaultdict
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[1]
LOG = PROJECT / "memory" / "research_log.jsonl"
REPORT = PROJECT / "scratch" / "conclusion_dedup_report.txt"

# Conclusion families, keyed on the (lowercased) TITLE. Order matters: first
# match wins, so put the more specific families first.
FAMILIES = [
    ("sep (separated relator uv²uv)", r"uv\s*²\s*uv|uv\^2uv|uv2uv|lemma sep|\bsep\b"),
    ("relator classification (length-5)", r"relator classification|length[- ]?5"),
    ("dehn-filling", r"\bdehn\b"),
    ("left-orderable => domain?", r"left[- ]orderable|left[- ]orderability|orderability"),
    ("seifert / H_{n,m} family", r"seifert|h_?\{?n|h_?\{?7|h_?\{?6"),
    ("geometry n=6 (flat vs Nil)", r"\bnil\b|flat geometry|flat manifold|closed flat|\be\s*³\b|virtually\s*(?:ℤ|z)\s*³|bieberbach"),
    ("central / adjacent shape", r"\bcentral\b|adjacent"),
    ("par / sub cycle theorems", r"\bpar\b|\bsub\b"),
]


def load_records():
    rows = []
    with open(LOG, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            rows.append(json.loads(line))
    return rows


def family_of(title):
    t = (title or "").lower()
    for name, pat in FAMILIES:
        if re.search(pat, t):
            return name
    return None


def answer_side(blob):
    """Classify which side of a known flip this ONE record's body asserts."""
    sides = set()
    # sep relator: finite order-2 vs infinite cyclic.
    if re.search(r"ℤ\s*/\s*2|\bz\s*/\s*2\b|cyclic of order 2|\border 2\b", blob):
        sides.add("Z/2")
    if re.search(r"infinite cyclic|≅\s*(?:ℤ|\bz\b)|isomorphic to (?:ℤ|\bz\b)", blob):
        sides.add("infinite-cyclic")
    # left-orderable flip.
    if re.search(r"left[- ]orderable", blob):
        if re.search(r"implies domain|⇒\s*domain|→\s*domain|gives? (?:a )?domain|is a domain|have domain group|no zero[- ]divisor", blob) \
                and not re.search(r"withdrawn|retract|does not|not a domain|insufficient|not established|open case|only bi|one-sided", blob):
            sides.add("lo-implies-domain")
        if re.search(r"does not (?:give|make|imply|yield)|not a domain|insufficient|not established|open case|only bi|one-sided|withdrawn|retract", blob):
            sides.add("lo-not-domain")
    # geometry flip.
    if re.search(r"closed flat|flat geometry|flat manifold|virtually\s*(?:ℤ|z)\s*³|\be\s*³\b|bieberbach", blob):
        sides.add("flat/E³")
    if re.search(r"\bnil\b", blob):
        sides.add("Nil")
    return sides


# Pairs of answers that are mutually contradictory (asserted by DIFFERENT records).
CONFLICT_PAIRS = [
    ({"Z/2"}, {"infinite-cyclic"}),
    ({"lo-implies-domain"}, {"lo-not-domain"}),
    ({"flat/E³"}, {"Nil"}),
]


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

    records = load_records()
    by_family = defaultdict(list)
    for rec in records:
        fam = family_of(rec.get("title"))
        if fam:
            by_family[fam].append(rec)

    side_of = {}
    for rec in records:
        blob = (rec.get("title", "") + " " + rec.get("content", "")).lower()
        side_of[rec.get("id")] = answer_side(blob)

    lines = []
    lines.append("conclusion_dedup report (by conclusion family, not prose)")
    lines.append("records scanned: %d" % len(records))
    lines.append("families with >=1 record: %d" % len(by_family))
    lines.append("")
    conflict_count = 0
    dup_families = 0

    for fam in sorted(by_family):
        members = by_family[fam]
        lines.append("=" * 78)
        lines.append("FAMILY %-28s  %d record(s)" % (fam, len(members)))
        if len(members) > 1:
            dup_families += 1
            lines.append("  NEAR-DUPLICATE RISK: %d records in this family; if they state one conclusion, keep one and mark the rest superseded" % len(members))

        for rec in members:
            sides = side_of[rec.get("id")]
            tag = "+".join(sorted(sides)) if sides else "—"
            lines.append("  [%-18s] %-22s %s" % (tag, rec.get("type", "?"), rec.get("title", "")[:64]))

        for a, b in CONFLICT_PAIRS:
            a_only = any(a <= side_of[m.get("id")] and not (b <= side_of[m.get("id")]) for m in members)
            b_only = any(b <= side_of[m.get("id")] and not (a <= side_of[m.get("id")]) for m in members)
            if a_only and b_only:
                conflict_count += 1
                lines.append("  *** CONFLICT: two records assert %s vs %s -- reconcile before reuse ***"
                             % (sorted(a), sorted(b)))
        lines.append("")

    lines.append("duplicate-candidate families: %d" % dup_families)
    lines.append("conflict groups: %d" % conflict_count)

    with open(REPORT, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

    print("\n".join(lines))
    return 1 if conflict_count else 0


if __name__ == "__main__":
    sys.exit(main())
