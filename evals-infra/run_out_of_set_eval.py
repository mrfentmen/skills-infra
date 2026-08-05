#!/usr/bin/env python3
"""Out-of-set cross-skill routing eval: sheet -> score -> grade.

The in-set trigger eval (real_trigger_eval.py / run_real_trigger_eval.py)
asks YES/NO per skill per query, and its 240 queries were tuned against the
descriptions - so 1.000 there is an UPPER bound. This eval is the harder
generalization test: 50 prompts the descriptions were never tuned on, and
the model must route EACH prompt to exactly ONE skill (or 'none').

Dataset:   evals-infra/legacy/out_of_set_prompts.json
           (60 prompts, 2 per skill + 2 none; each tagged
            paraphrase / boundary / trap / none)
Sheet:     evals-infra/legacy/out_of_set_eval_sheet.md
           (all 29 descriptions + 60 prompts in a seeded shuffle)
Decisions: evals-infra/legacy/out_of_set_decisions.json
           ({"1": "haiku", "2": "none", ...}, keyed by sheet position)
Report:    evals-infra/legacy/out_of_set_eval_report.md

Metrics:   top-1 routing accuracy, per-type accuracy, per-skill (label)
           precision/recall/F1 with macro average over all 30 labels
           (29 skills + 'none'), and the top confusion pairs.

Modes mirror run_real_trigger_eval.py:
  --scorer "CMD"   shell command; sheet path + instructions path appended
                   as quoted args; prints decisions JSON on stdout
  (default)        wait mode: poll the decisions file (--timeout, default 900s)
  --decisions FILE grade an existing file
  --no-wait        never poll: use existing decisions or fail
  --quiet          suppress progress prints

Run:  python3 evals-infra/run_out_of_set_eval.py [--scorer CMD]
      [--decisions FILE] [--timeout SECONDS] [--no-wait] [--quiet]
"""
import json
import random
import shlex
import subprocess
import sys
import time
from pathlib import Path

from real_trigger_eval import BASE, LEGACY, load_data

PROMPTS = LEGACY / "out_of_set_prompts.json"
SHEET = LEGACY / "out_of_set_eval_sheet.md"
REPORT = LEGACY / "out_of_set_eval_report.md"
DECISIONS = LEGACY / "out_of_set_decisions.json"
INSTR = LEGACY / "out_of_set_eval_prompt.md"

NONE_ALIASES = {"none", "no-skill", "no skill", "no-skill", "n/a", "na",
                "none of these", "no match", "no-matching-skill", "skip"}


def shuffled_order(n: int):
    """Deterministic permutation of prompt positions (seed fixed)."""
    return random.Random("out-of-set-routing-eval").sample(range(n), n)


def normalize_answer(v) -> str:
    """Coerce a model answer to a canonical label (skill name or 'none')."""
    s = str(v).strip().lower().replace("_", "-")
    if s in NONE_ALIASES:
        return "none"
    return s.replace(" ", "-").replace(".", "")


def load_prompts():
    return json.loads(PROMPTS.read_text())["prompts"]


def emit_sheet() -> None:
    skills = load_data()
    prompts = load_prompts()
    out = ["# Out-of-Set Cross-Skill Routing Sheet (blind)",
           "",
           f"Below are ALL {len(skills)} skill descriptions. Then "
           f"{len(prompts)} prompts, numbered, in a scrambled order.",
           "For each prompt pick the ONE skill whose description best fits "
           "the request - or 'none' if no skill fits at all.",
           "This is routing: the winning skill must fire on that prompt "
           "and no other skill should.",
           "", "## Available skills", ""]
    for name in sorted(skills):
        out.append(f"**{name}:** {skills[name]['description'].strip()}")
        out.append("")
    out.append("## Prompts")
    out.append("")
    for pos, orig in enumerate(shuffled_order(len(prompts)), 1):
        out.append(f"{pos}. {prompts[orig]['prompt']}")
    out.append("")
    SHEET.write_text("\n".join(out))
    print(f"Wrote {SHEET.relative_to(BASE.parent)} ({len(skills)} skills, "
          f"{len(prompts)} prompts, shuffled, no ground truth shown)")


def extract_json(text: str) -> dict:
    """Parse decisions JSON out of scorer stdout (tolerates fences/prose)."""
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
    cmd = f"{scorer_cmd} {shlex.quote(str(SHEET))} {shlex.quote(str(INSTR))}"
    proc = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    if proc.returncode != 0:
        sys.exit(f"scorer command failed (exit {proc.returncode}): {cmd}\n"
                 f"--- stderr ---\n{proc.stderr[:500]}")
    return extract_json(proc.stdout)


def grade(decisions_path: Path) -> None:
    # Report follows the decisions file, so scoring with a different
    # --decisions never clobbers the committed baseline report.
    report_path = REPORT
    if decisions_path.name != DECISIONS.name:
        report_path = decisions_path.resolve().with_name(
            decisions_path.name.replace("decisions", "eval_report")
            .replace(".json", ".md"))
    prompts = load_prompts()
    order = shuffled_order(len(prompts))
    try:
        raw = json.loads(decisions_path.read_text())
    except FileNotFoundError:
        sys.exit(f"decisions file not found: {decisions_path}")
    except json.JSONDecodeError as e:
        sys.exit(f"decisions file is not valid JSON: {e}")
    if not isinstance(raw, dict):
        sys.exit("decisions must be a JSON object keyed by sheet position")

    skills = sorted(load_data())
    labels = skills + ["none"]
    preds = {}
    invalid = []
    for pos in range(1, len(prompts) + 1):
        key = str(pos)
        if key not in raw:
            sys.exit(f"decision missing for prompt {pos}")
        ans = normalize_answer(raw[key])
        if ans not in labels:
            invalid.append((pos, raw[key], ans))
            ans = "<invalid>"  # sentinel: never equals any target
        preds[pos] = ans
    extra = sorted(set(raw) - {str(p) for p in range(1, len(prompts) + 1)})
    if extra:
        print(f"WARNING: decisions contain extra keys ignored: {extra}")

    # per-prompt: correct / wrong, with target for the confusion table
    rows = []
    for pos, orig in enumerate(order, 1):
        p = prompts[orig]
        rows.append((pos, p, preds[pos]))

    n = len(prompts)
    correct = sum(1 for _, p, a in rows if a == p["target"])
    acc = correct / n

    # per-label TP/FP/FN (multiclass one-vs-rest over 25 labels)
    stats = {}
    for label in labels:
        tp = sum(1 for _, p, a in rows if a == label and p["target"] == label)
        fp = sum(1 for _, p, a in rows if a == label and p["target"] != label)
        fn = sum(1 for _, p, a in rows if p["target"] == label and a != label)
        prec = tp / (tp + fp) if (tp + fp) else 0.0
        rec = tp / (tp + fn) if (tp + fn) else 0.0
        f1 = (2 * prec * rec / (prec + rec)) if (prec + rec) else 0.0
        stats[label] = (tp, fp, fn, prec, rec, f1)
    m_prec = sum(s[3] for s in stats.values()) / len(labels)
    m_rec = sum(s[4] for s in stats.values()) / len(labels)
    m_f1 = (2 * m_prec * m_rec / (m_prec + m_rec)) if (m_prec + m_rec) else 0.0

    # per-type accuracy
    types = sorted({p["type"] for p in prompts})
    type_acc = {}
    for t in types:
        sub = [r for r in rows if r[1]["type"] == t]
        type_acc[t] = (sum(1 for _, p, a in sub if a == p["target"]),
                       len(sub))

    # confusion pairs (target -> predicted, wrong only)
    conf = {}
    for _, p, a in rows:
        if a != p["target"]:
            key = f"{p['target']} -> {a}"
            conf[key] = conf.get(key, 0) + 1

    lines = ["# Out-of-Set Cross-Skill Routing Report", "",
             f"- Dataset: {n} prompts (2 per skill + 2 none), never tuned on",
             f"- Decisions: `{decisions_path.name}`",
             "", "## Headline", "",
             f"**Top-1 routing accuracy: {acc:.3f} ({correct}/{n})**", "",
             "| Scope | Precision | Recall | F1 |",
             "|---|---|---|---|",
             f"| Macro ({len(labels)} labels = {len(skills)} skills + none) | "
             f"{m_prec:.3f} | {m_rec:.3f} | {m_f1:.3f} |",
             ""]
    lines += ["## Per-type accuracy", "",
              "| Type | Correct | Total | Accuracy |", "|---|---|---|---|"]
    for t in types:
        c, tot = type_acc[t]
        lines.append(f"| {t} | {c} | {tot} | {c/tot:.3f} |")
    lines += ["", "## Per-label (TP/FP/FN, precision/recall/F1)", "",
              "| Label | TP | FP | FN | Prec | Rec | F1 |",
              "|---|---|---|---|---|---|---|"]
    for label in labels:
        tp, fp, fn, prec, rec, f1 = stats[label]
        lines.append(f"| {label} | {tp} | {fp} | {fn} | {prec:.2f} | "
                     f"{rec:.2f} | {f1:.2f} |")
    lines += ["", "## Confusion pairs (wrong routes)", ""]
    if conf:
        for k, cnt in sorted(conf.items(), key=lambda x: -x[1]):
            lines.append(f"- {cnt}x  {k}")
    else:
        lines.append("- none - perfect routing")
    if invalid:
        lines += ["", "## Invalid answers (not a skill name / none)", ""]
        for pos, raw_ans, norm in invalid:
            lines.append(f"- Prompt {pos}: {raw_ans!r} (normalized to "
                         f"{norm!r}, counted wrong)")
    fragile = {p["id"]: (p["prompt"], p["target"]) for p in prompts
               if p["id"] in {"p02", "p06", "p28", "p34",
                               "p52", "p54", "p56", "p58", "p60"}}
    lines += ["", "## Caveats", "",
              "- The model that authored the decisions also authored the "
              "prompts (or their ground truth), so a high score is an UPPER "
              "bound; a genuinely blind model will usually score lower.",
              "- 'Paraphrase' prompts avoid literal trigger phrases, so "
              "routing must come from reading the descriptions, not "
              "keyword matching. 'Boundary' prompts sit between sibling "
              "skills; 'trap' prompts carry vocabulary that lures toward "
              "the WRONG skill; 'none' prompts no skill should fire on.",
              "- Per-label precision/recall/F1 is coarse here (2 positives "
              "per skill, so F1 moves in steps of ~0.17); the robust "
              "headline metrics are top-1 routing accuracy and per-type "
              "accuracy.",
              "- The fragile calls - where a defensible router could pick "
              "the other skill: ",
              "  ".join(f"{pid} ({target} vs the lure): \"{prompt[:60]}\""
                      for pid, (prompt, target) in sorted(fragile.items())) + "."]
    report_path.write_text("\n".join(lines))

    print(f"ROUTING accuracy: {acc:.3f} ({correct}/{n})")
    print(f"Macro P/R/F1 ({len(labels)} labels): {m_prec:.3f} / {m_rec:.3f} / {m_f1:.3f}")
    for t in types:
        c, tot = type_acc[t]
        print(f"  {t:<12} {c}/{tot} ({c/tot:.3f})")
    if invalid:
        print(f"WARNING: {len(invalid)} invalid answers (see report)")
    try:
        rel = report_path.relative_to(BASE.parent)
    except ValueError:  # decisions file outside the project (e.g. /tmp)
        rel = report_path
    print(f"Report: {rel}")


def main() -> int:
    args = sys.argv[1:]
    scorer = None
    decisions_path = DECISIONS
    timeout = 900
    no_wait = quiet = False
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

    emit_sheet()
    skills = load_data()
    prompts = load_prompts()
    INSTR.write_text(
        "Read the routing sheet at {sheet}.\n"
        "For each of the {n} numbered prompts, pick the ONE skill (from the "
        "{k} listed above) whose description best fits - or 'none' if no "
        "skill fits. The winning skill must be the one that would fire; if "
        "several could, choose the most specific.\n"
        "Output EXACTLY one JSON object on stdout, no prose:\n"
        '    {{"1": "skill-name-or-none", "2": "...", ...}}\n'
        "Cover all {n} prompts.\n".format(
            sheet=SHEET.relative_to(BASE.parent),
            n=len(prompts), k=len(skills)))

    if scorer:
        if not quiet:
            print(f"Scoring via: {scorer}")
        decisions = run_scorer(scorer)
        decisions_path.write_text(json.dumps(decisions, indent=2) + "\n")
        if not quiet:
            print(f"Wrote decisions: {decisions_path.relative_to(BASE.parent)}")
    elif no_wait:
        if not decisions_path.exists():
            sys.exit(f"no decisions file at {decisions_path} and --no-wait "
                     "set (score the sheet first, then re-run)")
    else:
        deadline = time.monotonic() + timeout
        if not quiet:
            print(f"Waiting for decisions at "
                  f"{decisions_path.relative_to(BASE.parent)} "
                  f"(timeout {timeout}s) ...")
        while not decisions_path.exists():
            now = time.monotonic()
            if now >= deadline:
                sys.exit(f"timed out after {timeout}s waiting for decisions "
                         f"at {decisions_path}. Score the sheet "
                         f"(see {INSTR.relative_to(BASE.parent)}) and re-run.")
            time.sleep(min(5, max(0.0, deadline - now)))

    grade(decisions_path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
