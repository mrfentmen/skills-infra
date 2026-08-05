#!/usr/bin/env python3
"""
Rebuild trigger_eval_review_with_data.html from trigger_eval_queries.json.

Usage:  python3 evals-infra/legacy/rebuild_trigger_review.py

Source of truth is trigger_eval_queries.json; the _with_data HTML is a
rendering of it. This script also fails loudly if the description recorded
for haiku in the JSON has drifted from haiku/SKILL.md's frontmatter, so the
two stay in sync (the JSON records the description at eval time).

NOTE: descriptions are duplicated between the JSON and each skill's
SKILL.md frontmatter BY DESIGN (the JSON snapshot is what the trigger evals
were scored against). Keep them in sync, or run this script to be told.
"""
import json
import re
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent.parent  # .../skills
LEGACY = BASE / "evals-infra" / "legacy"
TEMPLATE = LEGACY / "trigger_eval_review.html"
OUTPUT = LEGACY / "trigger_eval_review_with_data.html"
DATA = LEGACY / "trigger_eval_queries.json"


def extract_frontmatter_description(skill: str) -> str:
    text = (BASE / skill / "SKILL.md").read_text()
    m = re.search(r"^---\s*\n(.*?)\n---", text, re.DOTALL)
    assert m, f"{skill}/SKILL.md has no frontmatter"
    fm = m.group(1)
    dm = re.search(r"description:\s*>(?:-)?\s*\n\s*(.+)", fm, re.DOTALL)
    assert dm, f"{skill}/SKILL.md frontmatter has no folded description"
    return " ".join(dm.group(1).split())


def main() -> None:
    data = json.loads(DATA.read_text())
    skills = data["skills"]

    # Sync check: the poetic forms' recorded descriptions must match SKILL.md.
    # (The 16 original skills' JSON descriptions are historical snapshots and
    # are deliberately NOT checked.)
    poetic = ("haiku", "tanka", "senryu", "lunes", "katauta", "sedoka",
              "haibun", "gogyohka")
    for skill in poetic:
        if skill not in skills:
            print(f"WARN: {skill} not in trigger-eval set (add it before it drifts)")
            continue
        recorded = " ".join(skills[skill]["description"].split())
        current = extract_frontmatter_description(skill)
        if recorded != current:
            raise SystemExit(
                f"DRIFT: {skill} description in {DATA.name} differs from "
                f"{skill}/SKILL.md frontmatter.\n  JSON:     {recorded[:80]}...\n"
                f"  SKILL.md: {current[:80]}...\n"
                f"Update one of them so they match, then re-run."
            )
        print(f"sync OK: {skill} description matches SKILL.md")

    # Rebuild the HTML from the template.
    tpl = TEMPLATE.read_text()
    assert "__EVAL_DATA_PLACEHOLDER__" in tpl, "template placeholder missing"
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    OUTPUT.write_text(tpl.replace("__EVAL_DATA_PLACEHOLDER__", payload))

    n_skills = len(skills)
    n_queries = sum(len(s["eval_queries"]) for s in skills.values())
    print(f"Rebuilt {OUTPUT.name}: {n_skills} skills, {n_queries} queries")


if __name__ == "__main__":
    main()
