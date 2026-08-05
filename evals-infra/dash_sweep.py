#!/usr/bin/env python3
"""
Dash sweep: fail if any em dash (U+2014), en dash (U+2013), or reference
 to "claude" appears in page-facing text.

This guards the GitHub repo pages, which render exactly these surfaces:

  - the repo description (About section) - set by push_all_skills.sh /
    push_infra_repo.sh to ASCII-only "AI coding skill: X", so it is clean
    by construction; this check covers the local sources it is derived
    from,
  - the SKILL.md frontmatter `description` (shown when the skill is
    listed / picked up by a tool),
  - the SKILL.md body (the skill's instructions, shown on the page),
  - the generated per-repo README.md (the repo homepage body).

Box-drawing / shade characters used by ASCII-art examples (0x2550-0x2593)
are intentional art and NOT flagged. Only U+2014 (em dash), U+2013 (en
dash), and the word "claude" (case-insensitive) are rejected, per the repo
convention that prose stays platform-neutral with plain hyphens.

Run:  python3 evals-infra/dash_sweep.py [root]
Exit: 0 = clean, 1 = at least one violation found (paths + lines printed).
"""
import re
import subprocess
import sys
from pathlib import Path

EM, EN = "\u2014", "\u2013"
BASE = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 \
    else Path(__file__).resolve().parent.parent


def find_dashes(text: str) -> list:
    """Find lines containing an em/en dash or the word 'claude'."""
    hits = []
    for i, line in enumerate(text.splitlines(), 1):
        if any(ch in line for ch in (EM, EN)) or "claude" in line.lower():
            hits.append((i, line.strip()[:120]))
    return hits


def main() -> int:
    bad = 0
    frontmatter_re = re.compile(r"^---\s*\n(.*?)\n---", re.DOTALL)

    for p in sorted(BASE.glob("*/SKILL.md")):
        if "-workspace" in str(p):
            continue
        text = p.read_text(errors="ignore")
        m = frontmatter_re.search(text)
        if m:
            desc_lines = []
            for line in m.group(1).splitlines():
                s = line.strip()
                if s.startswith("description:"):
                    desc_lines.append(s)
            for s in desc_lines:
                for ch in (EM, EN):
                    if ch in s:
                        print(f"{p} frontmatter description: {s[:120]}")
                        bad += 1
        for ln, snippet in find_dashes(text):
            print(f"{p}:{ln}: {snippet}")
            bad += 1

    # READMEs are generated per repo; regenerate to a temp file and check,
    # so a dash introduced into the generator (not just the skills) trips.
    gen = BASE / "ci" / "generate_repo_readme.py"
    tmp = Path("/tmp") / "dash-sweep-readme.md"
    if gen.exists():
        for d in sorted(BASE.iterdir()):
            if d.is_dir() and (d / "SKILL.md").exists() and \
                    "-workspace" not in d.name:
                r = subprocess.run([sys.executable, str(gen), str(d), str(tmp)],
                                   capture_output=True, text=True)
                if r.returncode != 0:
                    print(f"README generation failed for {d.name}: "
                          f"{r.stderr.strip()[:120]}")
                    bad += 1
                    continue
                for ln, snippet in find_dashes(tmp.read_text(errors="ignore")):
                    print(f"{d.name} README:{ln}: {snippet}")
                    bad += 1

    print(f"dash sweep: {bad} violation(s) (em dash U+2014 / en dash U+2013 / "
          "'claude' in page-facing text)")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
