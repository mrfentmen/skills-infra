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
    elif check == "line_rank":
        # Structural form signature: a specific line must be the shortest
        # (lune: razor-thin middle; dodoitsu: short 7-7-7-5 landing) or
        # the longest (sijo: long sweeping lines) of all code lines.
        rank = params.get("rank", 1)  # 0-based index; -1 = last line
        comparison = params.get("comparison", "shortest")
        lines = [l for l in content.splitlines() if l.strip()]
        fences = [i for i, l in enumerate(lines) if l.strip().startswith("```")]
        if len(fences) >= 2:
            lines = [l for k, l in enumerate(lines)
                     if any(fences[j] < k < fences[j + 1]
                            for j in range(0, len(fences) - 1, 2))]
        idx = rank if rank >= 0 else len(lines) + rank
        if idx < 0 or idx >= len(lines) or len(lines) < 2:
            passed, evidence = False, f"line {idx + 1} missing among {len(lines)} lines"
        else:
            target = len(lines[idx])
            others = [len(l) for k, l in enumerate(lines) if k != idx]
            if comparison == "shortest":
                passed = target < min(others)
                evidence = (f"line {idx + 1} len {target} vs others {others}"
                            + (" (shortest)" if passed else " (NOT shortest)"))
            elif comparison == "longest":
                passed = target > max(others)
                evidence = (f"line {idx + 1} len {target} vs others {others}"
                            + (" (longest)" if passed else " (NOT longest)"))
            else:
                passed, evidence = False, f"unknown comparison {comparison}"
    elif check == "closing_couplet":
        # Choka-style ending: the final lines are a couplet, similar in
        # length to each other and both longer than the median middle
        # line, because they land the poem's result.
        n = params.get("n", 2)
        tolerance = params.get("tolerance", 0.4)
        lines = [l for l in content.splitlines() if l.strip()]
        fences = [i for i, l in enumerate(lines) if l.strip().startswith("```")]
        if len(fences) >= 2:
            lines = [l for k, l in enumerate(lines)
                     if any(fences[j] < k < fences[j + 1]
                            for j in range(0, len(fences) - 1, 2))]
        if len(lines) < n + 1:
            passed, evidence = False, f"need {n + 1}+ lines, got {len(lines)}"
        else:
            couplet = [len(lines[i]) for i in range(len(lines) - n, len(lines))]
            rest = sorted(len(l) for l in lines[:-n])
            median = rest[len(rest) // 2] if rest else 0
            hi, lo = max(couplet), min(couplet)
            rel = (hi - lo) / hi if hi else 0
            both_long = all(c >= median for c in couplet)
            passed = both_long and rel <= tolerance
            evidence = (f"couplet {couplet} vs median {median}, "
                        f"rel diff {rel:.2f}, long={both_long}")
    elif check == "stanzas":
        # Renga: the poem is 3+ blank-line-separated stanzas, and a pivot
        # identifier (the thread) is reused across at least two stanzas.
        min_blocks = params.get("min_blocks", 3)
        require_pivot = params.get("pivot_reuse", True)
        raw_lines = content.splitlines()
        code = [l for l in raw_lines if not l.strip().startswith("```")]
        blocks, cur = [], []
        for l in code:
            if l.strip() == "":
                if cur:
                    blocks.append(cur)
                    cur = []
            else:
                cur.append(l)
        if cur:
            blocks.append(cur)
        passed = len(blocks) >= min_blocks
        pivot = False
        if passed and require_pivot:
            import keyword
            stop = set(keyword.kwlist) | {
                "import", "from", "print", "sys", "return", "if", "else",
                "elif", "while", "for", "in", "def", "class", "lambda",
                "not", "and", "or", "is", "None", "True", "False", "as"}
            idents = []
            for b in blocks:
                s = set(re.findall(r"\b[a-zA-Z_]\w*\b", "\n".join(b))) - stop
                idents.append(s)
            for i in range(len(idents)):
                for j in range(i + 1, len(idents)):
                    if idents[i] & idents[j]:
                        pivot = True
                        break
            passed = passed and pivot
            evidence = f"{len(blocks)} stanzas, pivot reuse={pivot}"
        else:
            evidence = f"{len(blocks)} stanzas (min {min_blocks})"
    elif check == "logic_lines":
        # Count LOGIC lines only; language-mandated ceremony is free:
        # shebangs, package/import lines (incl. multi-line import blocks),
        # func main() wrappers, bare braces, comment-only lines, and bash
        # block keywords (done/fi/do/then/else) do not count. Used for the
        # cross-language haiku evals (Go, Bash) where ceremony would
        # otherwise blow the line budget.
        max_logic = params.get("max")
        count = 0
        in_import = False
        for l in content.splitlines():
            s = l.strip()
            if not s:
                continue
            if in_import:
                if s == ")":
                    in_import = False
                continue
            if s.startswith("#!") or s.startswith("#") or s.startswith("//"):
                continue
            if re.match(r"^import\s*\(", s):
                in_import = True
                continue
            if re.match(r"^import\b|^package\s+[A-Za-z_]", s):
                continue
            if re.match(r"^func\s+\w+\s*\([^)]*\)\s*\{?$", s):
                continue
            if s in ("{", "}", ")", "done", "fi", "do", "then", "else",
                     "elif", "esac"):
                continue
            count += 1
        passed = count <= max_logic
        evidence = f"{count} logic lines (max {max_logic})"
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
