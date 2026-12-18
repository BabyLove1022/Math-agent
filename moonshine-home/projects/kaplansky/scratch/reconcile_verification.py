"""reconcile_verification.py -- audit verification-status bookkeeping for the kaplansky project.

Single source of truth: memory/research_log.jsonl records of type "verified_conclusion"
(a record is only written to this type when a verify_overall pass succeeded).

This script cross-checks the names claimed as "Verified" in
notes/kaplansky_content_ledger.md against that authoritative set and reports drift.

Usage (from projects/kaplansky/):
    py scratch/reconcile_verification.py

Exit code: 0 = no drift; 1 = drift detected (fix the ledger before citing it).
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[1]


def load_verified_titles():
    log = PROJECT / "memory" / "research_log.jsonl"
    titles = []
    with open(log, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            rec = json.loads(line)
            if rec.get("type") == "verified_conclusion":
                titles.append(rec.get("title", ""))
    return titles


def load_claimed_verified_names():
    ledger = PROJECT / "notes" / "kaplansky_content_ledger.md"
    text = ledger.read_text(encoding="utf-8")
    # Only the section headed "## Verified ..." counts as a claim of verification.
    m = re.search(r"## Verified.*?\n(.*?)(?=\n## |\Z)", text, re.S)
    if not m:
        return []
    block = m.group(1)
    names = re.findall(r"^\*\*([A-Z][A-Z]+)(?:\s+\([^)]*\))?\.", block, re.M)
    return names


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass
    verified = load_verified_titles()
    claimed = load_claimed_verified_names()
    claimed_sorted = sorted(claimed)

    print("Authoritative verified_conclusion records (%d):" % len(verified))
    for t in verified:
        print("  -", t)
    print()
    print("Names claimed as 'Verified' in content ledger:", claimed_sorted)
    print()

    drift = []
    for name in claimed_sorted:
        hit = any(re.search(rf"\b{re.escape(name)}\b", t) for t in verified)
        if not hit:
            drift.append(name)
            print("DRIFT: '%s' claimed Verified but has NO verified_conclusion record" % name)

    if drift:
        print("\n%d drift(s) detected." % len(drift))
        return 1
    print("No drift: every claimed name has a verified_conclusion record.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
