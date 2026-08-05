#!/usr/bin/env python3
"""One-command real trigger-eval pipeline: sheet -> score -> grade.

The raw protocol (real_trigger_eval.py) needs three separate steps with a
model in the middle. This script turns that into a single invocation:

    python3 evals-infra/run_real_trigger_eval.py

Modes (score step):

1. Pluggable scorer (best for CI / unattended runs):
       python3 evals-infra/run_real_trigger_eval.py --scorer "my_scorer.sh"
   --scorer takes a SHELL command (so `"my_tool --flag"` works); the sheet
   path and the instructions path are appended to it as two shell-quoted
   arguments, so the scorer reads $1 (sheet) and $2 (instructions) and
   prints the decisions JSON on stdout. Fenced ```json blocks / prose
   around the JSON are tolerated. Its stdout is parsed, written to the
   decisions file, then graded.

2. Wait mode (default): the sheet + instructions are written, and this
   script polls the decisions file until a model has scored it (default
   timeout 900s, or --timeout 0 to fail immediately if absent). This is how
   an interactive session scores: read the sheet, write the decisions JSON.

3. Existing decisions: --decisions FILE grades an existing file without
   waiting (also how CI re-grades the committed decisions). --no-wait means
   "never poll": use the existing decisions file or fail.

Everything downstream is deterministic: the sheet's per-skill shuffle is
seeded by the skill name, so re-running sheet + grade reproduces the same
sheet and the same report from the same decisions.

Run:  python3 evals-infra/run_real_trigger_eval.py
      [--scorer CMD] [--decisions FILE] [--timeout SECONDS] [--no-wait]
      [--quiet]
Exits 1 if the scorer fails, the decisions are missing/malformed, or grading
fails.
"""
import json
import shlex
import subprocess
import sys
import time
from pathlib import Path

from real_trigger_eval import (BASE, LEGACY, REPORT, SHEET,
                               emit_sheet, grade, load_data)

DECISIONS = LEGACY / "real_trigger_decisions.json"
PROMPT = LEGACY / "real_trigger_eval_prompt.md"

INSTRUCTIONS = """\
# Real Trigger-Eval: scoring instructions (for the model under test)

Read the blind sheet at {sheet}, and NOTHING ELSE about the query set.

For every skill section, you will see the skill's description followed by
10 numbered queries. The queries are shuffled, so position carries no
signal. For each query decide, based ONLY on the description: would this
skill's trigger fire on that request?

Mark YES if the description would fire on that request, NO if not.

Output EXACTLY one JSON object on stdout, no prose, no markdown fences:

    {{"<skill>": {{"1": 1, "2": 0...}}...}}

where each value is 1 (YES) or 0 (NO) keyed by the sheet's query number
(1..10). The compact string form {{"<skill>": "1111100000"}} (10 chars,
0/1) is also accepted.

Your answer must cover every skill in the sheet.
"""


def extract_json(text: str) -> dict:
    """Parse decisions JSON out of scorer stdout (tolerates fences/prose).

    Fence lines are dropped wherever they appear, then the whole thing is
    tried; if that fails, the first {...} block is sniffed out. Only a JSON
    object counts, a scorer returning a bare list/string is a clean error.
    """
    lines = [l for l in text.strip().splitlines()
             if not l.strip().startswith("```")]
    stripped = "\n".join(lines).strip()
    for probe in (stripped, text):
        try:
            parsed = json.loads(probe)
            if isinstance(parsed, dict):
                return parsed
        except json.JSONDecodeError:
            pass
    # last resort: the first {...} block, whatever surrounds it
    start, end = stripped.find("{"), stripped.rfind("}")
    if start != -1 and end > start:
        try:
            parsed = json.loads(stripped[start:end + 1])
            if isinstance(parsed, dict):
                return parsed
        except json.JSONDecodeError:
            pass
    sys.exit("scorer output is not a JSON decisions object.\n"
             f"--- stdout (first 500 chars) ---\n{stripped[:500]}")


def run_scorer(scorer_cmd: str) -> dict:
    """Run the pluggable scorer and parse its stdout as decisions JSON."""
    cmd = f"{scorer_cmd} {shlex.quote(str(SHEET))} {shlex.quote(str(PROMPT))}"
    proc = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    if proc.returncode != 0:
        sys.exit(f"scorer command failed (exit {proc.returncode}): {cmd}\n"
                 f"--- stderr ---\n{proc.stderr[:500]}")
    return extract_json(proc.stdout)


def validate_decisions(decisions: dict) -> None:
    # Mirrors grade()'s checks so a bad scorer never leaves a corrupt
    # decisions file on disk (validate happens BEFORE the write).
    skills = load_data()
    missing = [s for s in skills if s not in decisions]
    if missing:
        sys.exit(f"decisions missing for skills: {', '.join(sorted(missing))}")
    unknown = [s for s in decisions if s not in skills]
    if unknown:
        sys.exit(f"decisions contain unknown skills: "
                 f"{', '.join(sorted(unknown))}")
    for name, pred in decisions.items():
        n = len(skills[name]["eval_queries"])
        if isinstance(pred, str):
            if not (len(pred) == n and set(pred) <= {"0", "1"}):
                sys.exit(f"malformed decisions for {name}: expected a {n}-char "
                         f"0/1 string or a {{'1': ..}} dict, got {pred!r}")
            continue
        if not isinstance(pred, dict):
            sys.exit(f"malformed decisions for {name}: expected dict, "
                     f"got {type(pred).__name__}")
        missing_pos = [p for p in range(1, n + 1) if str(p) not in pred]
        if missing_pos:
            sys.exit(f"decisions for {name} missing sheet positions: "
                     f"{missing_pos}")


def main() -> int:
    args = sys.argv[1:]
    scorer = None
    decisions_path = DECISIONS
    timeout = 900
    no_wait = False
    quiet = False
    i = 0
    while i < len(args):
        a = args[i]
        if a == "--scorer":
            i += 1
            scorer = args[i]
        elif a == "--decisions":
            i += 1
            decisions_path = Path(args[i])
        elif a == "--timeout":
            i += 1
            timeout = int(args[i])
        elif a == "--no-wait":
            no_wait = True
        elif a == "--quiet":
            quiet = True
        else:
            sys.exit(f"unknown argument: {a}")
        i += 1

    # 1. sheet
    emit_sheet()
    PROMPT.write_text(INSTRUCTIONS.format(sheet=SHEET.relative_to(BASE.parent)))
    if not quiet:
        print(f"Instructions: {PROMPT.relative_to(BASE.parent)}")

    # 2. score
    if scorer:
        if not quiet:
            print(f"Scoring via: {scorer}")
        decisions = run_scorer(scorer)
        validate_decisions(decisions)
        decisions_path.write_text(json.dumps(decisions, indent=2) + "\n")
        if not quiet:
            print(f"Wrote decisions: {decisions_path.relative_to(BASE.parent)}")
    elif no_wait:
        if not decisions_path.exists():
            sys.exit(f"no decisions file at {decisions_path} and --no-wait "
                     "set (score the sheet first, then re-run)")
    else:
        deadline = time.monotonic() + timeout
        waited = 0.0
        if not quiet:
            print(f"Waiting for decisions at {decisions_path.relative_to(BASE.parent)} "
                  f"(timeout {timeout}s) ...")
        while not decisions_path.exists():
            now = time.monotonic()
            if now >= deadline:
                sys.exit(f"timed out after {timeout}s waiting for decisions "
                         f"at {decisions_path}. Score the sheet "
                         f"(see {PROMPT.relative_to(BASE.parent)}) and re-run.")
            time.sleep(min(5, max(0.0, deadline - now)))
            waited += min(5, max(0.0, deadline - now))
        if not quiet and waited > 0:
            print(f"Decisions appeared after {waited:.0f}s, grading.")

    # 3. grade (report follows the decisions file so a --decisions run
    # never clobbers the committed baseline report)
    report_path = REPORT
    if decisions_path.name != DECISIONS.name:
        report_path = decisions_path.resolve().with_name(
            decisions_path.name.replace("decisions", "eval_report")
            .replace(".json", ".md"))
    grade(decisions_path, report_path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
