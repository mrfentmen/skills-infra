#!/usr/bin/env python3
"""
Real trigger-eval: precision/recall of the trigger-eval query set when scored
by an actual MODEL reading the descriptions, not by keyword simulation.

Protocol
--------
1)  python3 evals-infra/real_trigger_eval.py sheet
    -> writes evals-infra/legacy/real_trigger_eval_sheet.md
       (every skill's frontmatter description + its 10 queries, numbered,
       with NO ground-truth flags). Queries are DETERMINISTICALLY SHUFFLED
       per skill (seed = skill name) so position carries no signal, the
       5-true/5-false ordering of the source JSON is destroyed.
2)  A model reads ONLY the sheet and marks each query "trigger / don't
    trigger" for that skill, producing a decisions JSON keyed by sheet
    position (1..10):
       { "<skill>": {"1": 1, "2": 0...} }        (1/0 or yes/no)
       or the compact form: { "<skill>": "1111100000" }  (10 chars, 0/1)
3)  python3 evals-infra/real_trigger_eval.py grade [decisions.json]
    -> applies the SAME seeded shuffle to map sheet positions back to the
       source query order, compares against should_trigger ground truth,
       computes per-skill precision / recall / F1 and macro-averaged
       aggregates (full set + original-17 subset, the 7 poetic forms
       added later are tagged NEWER_FORMS),
       writes evals-infra/legacy/real_trigger_eval_report.md

The decisions file is a durable artifact: anyone can re-score the sheet with
a different (e.g. genuinely blind) model and re-grade without rerunning
the scoring.

For a one-command version of all three steps (sheet -> score -> grade) with
an optional pluggable scorer, see run_real_trigger_eval.py.

Scoring note: TP = predicted trigger AND should_trigger; FP = predicted
trigger, should not; FN = should trigger, not predicted. Precision with no
positive predictions is 0 (not NaN). Exits 1 on missing/malformed decisions
or unknown skills.
"""
import json
import random
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent
LEGACY = BASE / "legacy"
DATA = LEGACY / "trigger_eval_queries.json"
SHEET = LEGACY / "real_trigger_eval_sheet.md"
REPORT = LEGACY / "real_trigger_eval_report.md"

# Forms added after the original 17-skill set. Original-17 subset = all
# skills minus these (haiku was already in the original 17).
NEWER_FORMS = {"tanka", "senryu", "lunes", "katauta", "sedoka", "haibun",
               "gogyohka", "monoku", "sijo", "choka", "dodoitsu", "renga"}


def shuffled_indices(name: str, n: int):
    """Deterministic per-skill permutation of query positions 0..n-1."""
    return random.Random(name).sample(range(n), n)


def load_data():
    return json.loads(DATA.read_text())["skills"]


def emit_sheet() -> None:
    skills = load_data()
    out = ["# Real Trigger-Eval Scoring Sheet (blind)",
           "",
           "Score each query against the skill description shown above it.",
           "Mark YES if the description would fire on that request, NO if not.",
           "Ground-truth answers are intentionally NOT shown, and the query",
           "order is scrambled per skill, position carries no signal.",
           ""]
    for name, spec in sorted(skills.items()):
        qs = spec["eval_queries"]
        out.append(f"## {name}")
        out.append("")
        out.append(f"**Description:** {spec['description'].strip()}")
        out.append("")
        for pos, orig in enumerate(shuffled_indices(name, len(qs)), 1):
            out.append(f"{pos}. {qs[orig]['query']}")
        out.append("")
    SHEET.write_text("\n".join(out))
    n = sum(len(s["eval_queries"]) for s in skills.values())
    print(f"Wrote {SHEET.relative_to(BASE.parent)} ({len(skills)} skills, "
          f"{n} queries, shuffled, no ground truth shown)")


def parse_decision(v):
    if isinstance(v, bool):
        return v
    if isinstance(v, (int, float)):
        return bool(v)
    s = str(v).strip().lower()
    if s in {"1", "yes", "y", "true", "on"}:
        return True
    if s in {"0", "no", "n", "false", "off"}:
        return False
    raise ValueError(f"cannot parse decision: {v!r}")


def grade(decisions_path: Path, report_path: Path = REPORT) -> None:
    skills = load_data()
    try:
        decisions = json.loads(decisions_path.read_text())
    except FileNotFoundError:
        sys.exit(f"decisions file not found: {decisions_path}")
    except json.JSONDecodeError as e:
        sys.exit(f"decisions file is not valid JSON: {e}")

    missing = [s for s in skills if s not in decisions]
    if missing:
        sys.exit(f"decisions missing for skills: {', '.join(sorted(missing))}")
    unknown = [s for s in decisions if s not in skills]
    if unknown:
        sys.exit(f"decisions contain unknown skills: "
                 f"{', '.join(sorted(unknown))}")

    # Normalize: compact "1111100000" (10 chars, positions 1..n) -> dict
    for name, pred in list(decisions.items()):
        n = len(skills[name]["eval_queries"])
        if isinstance(pred, str) and not (len(pred) == n
                                          and set(pred) <= {"0", "1"}):
            sys.exit(f"malformed decisions for {name}: expected {n} "
                     f"0/1 answers (string) or a {{'1': ..}} dict, "
                     f"got {pred!r}")
        if isinstance(pred, str):
            decisions[name] = {str(i + 1): int(c) for i, c in enumerate(pred)}

    lines = ["# Real Trigger-Eval Report",
             "",
             f"- Scored by: model under test (decisions in "
             f"`{decisions_path.name}`)",
             f"- Set: {len(skills)} skills, "
             f"{sum(len(s['eval_queries']) for s in skills.values())} queries",
             ""]

    rows = []
    for name in sorted(skills):
        spec = skills[name]
        qs = spec["eval_queries"]
        pred = decisions[name]
        perm = shuffled_indices(name, len(qs))  # sheet position -> source idx
        tp = fp = fn = 0
        for pos in range(1, len(qs) + 1):
            key = str(pos)
            if key not in pred:
                sys.exit(f"decision missing for {name} Q{pos}")
            got = parse_decision(pred[key])
            want = qs[perm[pos - 1]]["should_trigger"]
            if got and want:
                tp += 1
            elif got and not want:
                fp += 1
            elif not got and want:
                fn += 1
        prec = tp / (tp + fp) if (tp + fp) else 0.0
        rec = tp / (tp + fn) if (tp + fn) else 0.0
        f1 = (2 * prec * rec / (prec + rec)) if (prec + rec) else 0.0
        rows.append((name, tp, fp, fn, prec, rec, f1))

    def macro(subset_rows):
        ps = [r[4] for r in subset_rows]
        rs = [r[5] for r in subset_rows]
        prec = sum(ps) / len(ps)
        rec = sum(rs) / len(rs)
        f1 = (2 * prec * rec / (prec + rec)) if (prec + rec) else 0.0
        return prec, rec, f1

    p_all, r_all, f_all = macro(rows)
    orig_rows = [r for r in rows if r[0] not in NEWER_FORMS]
    p_17, r_17, f_17 = macro(orig_rows)

    lines += ["## Aggregate (macro = mean of per-skill precision/recall)",
              "",
              "| Scope | Skills | Precision | Recall | F1 |",
              "|---|---|---|---|---|",
              f"| **Full set** | {len(rows)} | {p_all:.3f} | {r_all:.3f} | "
              f"{f_all:.3f} |",
              f"| **Original 17** (excl. 12 poetic forms) | {len(orig_rows)} | "
              f"{p_17:.3f} | {r_17:.3f} | {f_17:.3f} |",
              ""]

    lines += ["## Per-skill (TP/FP/FN, precision/recall/F1)",
              "",
              "| Skill | TP | FP | FN | Prec | Rec | F1 |",
              "|---|---|---|---|---|---|---|"]
    for name, tp, fp, fn, prec, rec, f1 in rows:
        mark = " (newer form)" if name in NEWER_FORMS else ""
        lines.append(f"| {name}{mark} | {tp} | {fp} | {fn} | "
                     f"{prec:.2f} | {rec:.2f} | {f1:.2f} |")
    lines.append("")

    # Disagreements: every decision that differed from ground truth
    lines += ["## Disagreements (prediction != ground truth)", ""]
    n_miss = 0
    for name, tp, fp, fn, prec, rec, f1 in rows:
        spec = skills[name]
        qs = spec["eval_queries"]
        pred = decisions[name]
        perm = shuffled_indices(name, len(qs))
        for pos in range(1, len(qs) + 1):
            got = parse_decision(pred[str(pos)])
            want = qs[perm[pos - 1]]["should_trigger"]
            if got != want:
                n_miss += 1
                lines.append(f"- `{name}` Q{pos} "
                             f"{'over-triggered' if got else 'missed'}: "
                             f"\"{qs[perm[pos - 1]]['query'][:80]}\"")
    lines.append("")
    lines += [f"Total disagreements: {n_miss} of "
              f"{sum(len(s['eval_queries']) for s in skills.values())}",
              "",
              "## Caveats",
              "",
              "- Scores reflect the model that authored the decisions file. If",
              "  that model built or previously reviewed the query set, this is",
              "  an UPPER bound, a genuinely blind model will usually score",
              "  lower. Re-score the sheet with any other model and re-run",
              "  `grade` to compare.",
              "- The sheet shuffles queries per skill (deterministic seed =",
              "  skill name), so positional patterns in the source JSON cannot",
              "  leak through the ordering.",
              "- 'Original 17' = current set minus the 12 poetic forms added",
              "  later (tanka, senryu, lunes, katauta, sedoka, haibun,",
              "  gogyohka, monoku, sijo, choka, dodoitsu, renga); haiku was",
              "  part of the original 17."]
    report_path.write_text("\n".join(lines))

    print(f"FULL  set ({len(rows)}): precision {p_all:.3f} | recall "
          f"{r_all:.3f} | F1 {f_all:.3f}")
    print(f"ORIG  subset ({len(orig_rows)}): precision {p_17:.3f} | recall "
          f"{r_17:.3f} | F1 {f_17:.3f}")
    try:
        rel = report_path.relative_to(BASE.parent)
    except ValueError:  # decisions file outside the project (e.g. /tmp)
        rel = report_path
    print(f"Per-skill table + disagreements in {rel}")


def main() -> None:
    cmd = sys.argv[1] if len(sys.argv) > 1 else "grade"
    if cmd == "sheet":
        emit_sheet()
    elif cmd == "grade":
        dp = Path(sys.argv[2]) if len(sys.argv) > 2 else \
            LEGACY / "real_trigger_decisions.json"
        grade(dp)
    else:
        sys.exit(f"unknown command: {cmd} (use 'sheet' or 'grade [file]')")


if __name__ == "__main__":
    main()
