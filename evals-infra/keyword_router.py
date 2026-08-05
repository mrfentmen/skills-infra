#!/usr/bin/env python3
"""Mechanical keyword-route scorer for the blind eval sheets.

A DETERMINISTIC, independent scorer used through the pipelines' --scorer
mode. It has no access to any ground truth: it reads only the blind sheet
(text on stdin/file arg) and routes purely by counting trigger-vocabulary
word hits (TRIGGER_TERMS from trigger_overlap_check.py) inside each prompt.

It is NOT an LLM - it is the naive baseline every semantic router should
beat. Comparing it against a model's score measures how much the
descriptions' meaning carries beyond keyword matching.

Usage (invoked by the pipelines):
    python3 evals-infra/keyword_router.py <sheet.md> <instructions.md>
    -> prints a decisions JSON object on stdout
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
# The baseline is only meaningful while TRIGGER_TERMS stays aligned with the
# descriptions - which the overlap check + CI gate continuously enforce.
from trigger_overlap_check import TRIGGER_TERMS  # noqa: E402

ROUTING_HEADER = "Out-of-Set Cross-Skill Routing Sheet"
REAL_HEADER = "Real Trigger-Eval Scoring Sheet"


def term_hits(query: str, terms) -> list:
    lower = query.lower()
    return [t for t in terms
            if re.search(r"(?<![a-z0-9])" + re.escape(t.lower())
                         + r"(?![a-z0-9])", lower)]


def score_routing(sheet_text: str) -> dict:
    """Sheet: 24 descriptions then numbered prompts. Pick best-hit skill."""
    prompts_section = sheet_text.split("## Prompts", 1)[-1]
    decisions = {}
    for line in prompts_section.splitlines():
        m = re.match(r"^\s*(\d+)\.\s+(.*)$", line)
        if not m:
            continue
        pos, query = int(m.group(1)), m.group(2)
        best, best_n = None, 0
        for skill in sorted(TRIGGER_TERMS):
            n = len(term_hits(query, TRIGGER_TERMS[skill]))
            if n > best_n:
                best, best_n = skill, n
        decisions[str(pos)] = best if best_n > 0 else "none"
    return decisions


def score_real(sheet_text: str) -> dict:
    """Sheet: per-skill sections with numbered queries. YES if own-term hit."""
    decisions = {}
    sections = re.split(r"^## ", sheet_text, flags=re.MULTILINE)
    for sec in sections:
        name = sec.split("\n", 1)[0].strip()
        if name not in TRIGGER_TERMS:
            continue
        body = sec.split("\n", 1)[1] if "\n" in sec else ""
        per = {}
        for line in body.splitlines():
            m = re.match(r"^\s*(\d+)\.\s+(.*)$", line)
            if m:
                per[str(int(m.group(1)))] = \
                    1 if term_hits(m.group(2), TRIGGER_TERMS[name]) else 0
        if per:
            # compact 0/1 string, one char per sheet position 1..n; the
            # pipeline's validate_decisions requires len == source count,
            # so a missed/wrapped query line fails loudly (good)
            n = max(int(k) for k in per)
            decisions[name] = "".join(str(per.get(str(i), 0))
                                      for i in range(1, n + 1))
    return decisions


def main() -> int:
    if len(sys.argv) < 2:
        sys.exit("usage: keyword_router.py <sheet.md> [instructions.md]")
    text = open(sys.argv[1], encoding="utf-8", errors="ignore").read()
    if REAL_HEADER in text:
        decisions = score_real(text)
    elif ROUTING_HEADER in text:
        decisions = score_routing(text)
    else:
        sys.exit(f"unrecognized sheet: {sys.argv[1]}")
    print(json.dumps(decisions))
    return 0


if __name__ == "__main__":
    sys.exit(main())
