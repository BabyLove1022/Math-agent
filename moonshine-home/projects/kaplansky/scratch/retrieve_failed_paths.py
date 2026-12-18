"""retrieve_failed_paths.py -- surface the "never reuse" negative conclusions (C8).

Why this exists: failed paths were written faithfully, but were not read back
before a new branch re-used the same dead move. The clearest case is the
Dehn-filling intuition, recorded as "do not reuse" six times yet still re-invoked.

This script turns the failed_path records into a compact negative checklist,
grouped by topic, so it can be injected into context BEFORE starting a new
attack direction. Each entry carries the one-line lesson; a "do not reuse /
retired / retracted / superseded / dead" marker makes the prohibition explicit.

Read-only: prints to stdout, writes nothing.

Usage (from projects/kaplansky/):
    py scratch/retrieve_failed_paths.py [keyword ...]
        no args      -> full checklist grouped by topic
        keyword ...  -> only failed paths whose title/content match any keyword

Exit code: 0.
"""
from __future__ import annotations

import json
import re
import sys
from collections import defaultdict
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[1]
LOG = PROJECT / "memory" / "research_log.jsonl"

# Topics -> regex on the lowercased title+content. Order matters (first hit wins).
TOPICS = [
    ("left-orderable / orderability", r"left[- ]orderable|orderability|bi[- ]order|indicable"),
    ("Dehn-filling / quotient-existence", r"dehn|filling|peripheral|torsion-free quotient|finite abelianiz"),
    ("symmetry / WLOG / parity", r"swapping|wlog|symmetry|halving|parity|closure|complement"),
    ("descent / coset / kernel", r"descent|coset|kernel|character|flat class|subgroup"),
    ("noncommutative left/right", r"sign[- ]flip|mirror|left factor|right factor|anti[- ]automorphism|factor order"),
    ("computation / enumeration", r"multiset|pool|m[oö]bius|census|enumeration|generator|self-contained cycle|necklace|keyerror"),
    ("group identification / relator", r"relator|isomorphic|≅|z/2|cyclic|dropping a letter|truncated|exponent"),
    ("quotient / domain descent", r"quotient|domain.*descend|descend.*quotient|skew laurent"),
]


def load_failed_paths():
    rows = []
    with open(LOG, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            rec = json.loads(line)
            if rec.get("type") == "failed_path":
                rows.append(rec)
    return rows


def lesson_of(rec):
    """Extract the 'Lesson:' / 'Why it failed' sentence if present, else a truncation."""
    blob = rec.get("content", "") or ""
    m = re.search(r"Lesson[^.:]{0,3}[:.]\s*(.{0,400})", blob, re.S)
    if m:
        return m.group(1).strip().split("\n")[0].strip()
    m = re.search(r"Precise (?:failure|obstruction|error)[^:]{0,3}[:.]\s*(.{0,300})", blob, re.S)
    if m:
        return m.group(1).strip().split("\n")[0].strip()
    return blob[:200]


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

    recs = load_failed_paths()
    keywords = sys.argv[1:]

    if keywords:
        pat = re.compile("|".join(re.escape(k.lower()) for k in keywords))
        recs = [r for r in recs
                if pat.search((r.get("title", "") + " " + r.get("content", "")).lower())]

    # Group by topic; a record can appear in multiple topics.
    grouped = defaultdict(list)
    for rec in recs:
        blob = (rec.get("title", "") + " " + rec.get("content", "")).lower()
        for topic, pat in TOPICS:
            if re.search(pat, blob):
                grouped[topic].append(rec)
                break
        else:
            grouped["other"].append(rec)

    print("failed_path records: %d" % len(recs))
    print("grouped into %d topics" % len(grouped))
    print()
    for topic, members in sorted(grouped.items()):
        print("## %s  (%d)" % (topic, len(members)))
        for rec in members:
            blob = (rec.get("title", "") + " " + rec.get("content", "")).lower()
            ban = ("DO-NOT-REUSE" if re.search(
                r"do not reuse|never reuse|retired|retracted|superseded|dead|withdrawn|prohibited|not to be reused",
                blob) else "log")
            print("  [%s] %s" % (ban, rec.get("title", "")))
            print("        lesson: %s" % lesson_of(rec))
        print()


if __name__ == "__main__":
    main()
