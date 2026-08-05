#!/usr/bin/env python3
"""
Grade evaluation outputs against the objective assertions declared in
eval_metadata.json. Writes grading.json into each run directory.

Run:  python3 evals-infra/grade_evals.py [workspace-root]
      (default workspace root: skills/ dir, scans *-workspace/iteration-*)
"""
import json
import re
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent


def check_assertion(assertion: dict, content: str) -> dict:
    """Evaluate one assertion against output text."""
    check = assertion.get("check", "keywords")
    params = assertion.get("params", {})
    lowered = content.lower()

    if check == "keywords":
        keywords = [k.lower() for k in params.get("keywords", [])]
        min_count = params.get("min_count", 2)
        # Word-boundary matching: `sid` must not match inside "inside",
        # `gate` must not match inside "aggregate". re.escape handles
        # keywords with spaces/hyphens ("wave function", "8-bit", "5-7-5").
        found = [k for k in keywords
                 if re.search(r"\b" + re.escape(k) + r"\b", lowered)]
        passed = len(found) >= min_count
        evidence = (f"found {len(found)}/{min_count} required keywords: "
                    + ", ".join(found[:6]))
    elif check == "regex_any":
        patterns = params.get("patterns", [])
        matched = [p for p in patterns if re.search(p, content, re.IGNORECASE)]
        passed = len(matched) > 0
        evidence = ("matched: " + matched[0]) if matched else "no pattern matched"
    elif check == "line_count":
        max_lines = params.get("max")
        min_lines = params.get("min")
        lines = [l for l in content.splitlines() if l.strip()]
        fences = [i for i, l in enumerate(lines) if l.strip().startswith("```")]
        if len(fences) >= 2:
            # count only lines inside fenced blocks when fences are present
            code_lines = [l for k, l in enumerate(lines)
                          if any(fences[j] < k < fences[j + 1]
                                 for j in range(0, len(fences) - 1, 2))]
        else:
            code_lines = lines
        n = len(code_lines)
        if min_lines is not None and max_lines is not None:
            passed = min_lines <= n <= max_lines
            evidence = f"{n} code lines (min {min_lines}, max {max_lines})"
        elif min_lines is not None:
            passed = n >= min_lines
            evidence = f"{n} code lines (min {min_lines})"
        else:
            max_lines = max_lines if max_lines is not None else 5
            passed = n <= max_lines
            evidence = f"{n} code lines (max {max_lines})"
    elif check == "forbidden":
        patterns = params.get("patterns", [])
        hits = [p for p in patterns if re.search(p, content, re.IGNORECASE)]
        passed = len(hits) == 0
        evidence = ("forbidden: " + ", ".join(hits)) if hits else "no placeholders found"
    elif check == "min_count_regex":
        # Count lines/occurrences matching a pattern; pass when >= min.
        # Presence-based: verifies the element exists, not its semantics.
        pattern = params.get("pattern", "")
        min_count = params.get("min", 2)
        matches = re.findall(pattern, content, re.MULTILINE)
        passed = len(matches) >= min_count
        evidence = f"{len(matches)} match(es) (min {min_count})"
    elif check == "last_lines_regex":
        # Search only the LAST n non-blank lines (e.g. a 3-line haiku
        # landing must be a poetic print, not mid-script boilerplate).
        # Fences are stripped like line_count / max_line_length so a
        # trailing ``` in a fenced output cannot displace the real ending.
        pattern = params.get("pattern", "")
        n = params.get("n", 3)
        lines = [l for l in content.splitlines() if l.strip()]
        fences = [i for i, l in enumerate(lines) if l.strip().startswith("```")]
        if len(fences) >= 2:
            lines = [l for k, l in enumerate(lines)
                     if any(fences[j] < k < fences[j + 1]
                            for j in range(0, len(fences) - 1, 2))]
        tail = "\n".join(lines[-n:])
        matched = bool(re.search(pattern, tail, re.IGNORECASE))
        passed = matched
        evidence = ("matched in final lines" if matched
                    else "no match in final lines")
    elif check == "max_line_length":
        max_len = params.get("max", 80)
        lines = [l for l in content.splitlines() if l.strip()]
        fences = [i for i, l in enumerate(lines) if l.strip().startswith("```")]
        if len(fences) >= 2:
            lines = [l for k, l in enumerate(lines)
                     if any(fences[j] < k < fences[j + 1]
                            for j in range(0, len(fences) - 1, 2))]
        longest = max((len(l) for l in lines), default=0)
        passed = longest <= max_len
        evidence = f"longest line {longest} chars (max {max_len})"
    else:
        passed, evidence = False, f"unknown check {check}"

    return {"text": assertion.get("text", ""), "passed": passed, "evidence": evidence}


def grade_run(outputs_dir: Path, metadata: dict) -> dict:
    """Grade all output files in outputs_dir against metadata assertions."""
    files = sorted(outputs_dir.glob("*")) if outputs_dir.exists() else []
    content = ""
    for f in files:
        try:
            content += f.read_text(errors="ignore") + "\n"
        except Exception:
            continue

    expectations = [check_assertion(a, content) for a in metadata.get("assertions", [])]
    passed = sum(1 for e in expectations if e["passed"])
    total = len(expectations)
    return {
        "expectations": expectations,
        "passed": passed,
        "total": total,
        "score": (passed / total) if total else 0,
        "output_files": [str(f.relative_to(BASE)) for f in files],
    }


def main() -> None:
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else BASE
    graded, skipped = 0, 0
    for meta_path in sorted(root.glob("*-workspace/iteration-*/eval-*/eval_metadata.json")):
        metadata = json.loads(meta_path.read_text())
        eval_dir = meta_path.parent
        for variant in ("with_skill", "without_skill"):
            outputs_dir = eval_dir / variant / "outputs"
            if not (outputs_dir.exists() and any(outputs_dir.iterdir())):
                skipped += 1
                continue
            grading = grade_run(outputs_dir, metadata)
            (eval_dir / variant).mkdir(parents=True, exist_ok=True)
            (eval_dir / variant / "grading.json").write_text(
                json.dumps(grading, indent=2))
            graded += 1
    print(f"Graded {graded} runs, skipped {skipped} (missing outputs)")


if __name__ == "__main__":
    main()
