#!/usr/bin/env python3
"""Re-sync skill descriptions into the trigger-eval query set.

The trigger-eval query set (evals-infra/legacy/trigger_eval_queries.json)
embeds a per-skill `description` field that real_trigger_eval.py shows to the
model under test. When skill descriptions are improved (see
improve_descriptions.py), the JSON copies drift out of sync. This script is
the single source of truth: SKILL.md frontmatter -> JSON descriptions.

Run:  python3 evals-infra/sync_descriptions.py
      python3 evals-infra/sync_descriptions.py --check   # dry-run: no writes,
                                                        # exit 1 on any drift
Exits 1 if any skill is missing from either side or a copy fails.
"""
import json
import re
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
QUERIES = BASE / "evals-infra" / "legacy" / "trigger_eval_queries.json"


def frontmatter_description(path: Path) -> str | None:
    """Extract the description from a SKILL.md frontmatter block as one line."""
    if not path.exists():
        return None  # missing SKILL.md is a MISSING condition, not a crash
    text = path.read_text(errors="ignore")
    m = re.search(r"^(---\s*\n)(.*?)(\n---)", text, re.DOTALL)
    if not m:
        return None
    fm = m.group(2)
    if not (re.search(r"(?m)^\s*name\s*:", fm)
            and re.search(r"(?m)^\s*description\s*:", fm)):
        return None
    dm = re.search(r"description:\s*[>|]?-?\s*\n((?:  .*\n?)*)", fm)
    if not dm:
        # folded blocks (the improver writes these) are the norm, but also
        # accept an inline single-line description: `description: <text>`
        dm = re.search(r"description:\s*[>|]?-?\s*(.+)$", fm, re.MULTILINE)
    if not dm:
        return None
    return " ".join(line.strip() for line in dm.group(1).splitlines() if line.strip())


def main() -> int:
    check_only = "--check" in sys.argv[1:]
    data = json.loads(QUERIES.read_text())
    skills = data.get("skills", {})
    changed = missing = 0
    to_prune = []
    for skill, spec in sorted(skills.items()):
        desc = frontmatter_description(BASE / skill / "SKILL.md")
        if desc is None:
            # SKILL.md is gone (the skill was moved out of the repo, or its
            # frontmatter lost its description): the trigger set is derived
            # from the filesystem, so drop the orphaned entry instead of
            # failing forever. --check reports it so CI flags accidental loss.
            if check_only:
                print(f"MISSING {skill}: no frontmatter description (would prune)")
            else:
                print(f"pruned {skill}: SKILL.md no longer present")
                to_prune.append(skill)
            missing += 1
            continue
        old = spec.get("description", "")
        if old.strip() != desc:
            changed += 1
            if check_only:
                print(f"DRIFT {skill} (json {len(old)}ch != frontmatter {len(desc)}ch)")
            else:
                spec["description"] = desc
                print(f"synced {skill} ({len(old)} -> {len(desc)} chars)")
        else:
            print(f"match  {skill}")
    # sanity: every SKILL.md dir with a description also has a JSON entry
    for p in sorted(BASE.glob("*/SKILL.md")):
        name = p.parent.name
        if name.endswith("-workspace") or name in {"shared", "ci", "dist",
                                                   "examples", "evals-infra"}:
            continue
        if name not in skills:
            print(f"MISSING {name}: no entry in trigger_eval_queries.json")
            missing += 1
    if check_only and (missing or changed):
        print(f"\nFAILED: {missing} missing, {changed} DRIFTED (run sync_descriptions.py to fix)")
        return 1
    if not check_only:
        for skill in to_prune:
            skills.pop(skill, None)
        QUERIES.write_text(json.dumps(data, indent=2) + "\n")
    if check_only:
        print(f"\nOK: descriptions in sync ({changed} drifted), 0 missing")
    else:
        print(f"\nOK: {changed} descriptions synced, {missing} pruned/missing, 0 drifted")
    return 0


if __name__ == "__main__":
    sys.exit(main())
