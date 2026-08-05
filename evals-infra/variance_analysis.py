#!/usr/bin/env python3
"""
Variance analysis: measure the score spread of with-skill vs baseline
samples.

Each eval has N pre-authored variant samples (run-1 .. run-N output dirs
under each variant; scaffold_evals.py creates the dirs, the author writes
the variants, then this script grades every sample). The score of a sample
is the fraction of the eval's assertions it passes (reusing
 grade_evals.grade_run). The report lists, per skill:

  with-skill   mean / stdev / min-max / range across the N runs
  baseline     mean / stdev / min-max / range across the N runs
  delta        with_mean - baseline_mean
  stability    with_stdev vs baseline_stdev (lower is more consistent)

This answers "is the skill's 1.00 stable across samples, or lucky?" A skill
that compresses reliably should show low with-skill stdev; a baseline that
happens to fit the budget once shows high stdev.

Note: samples are HAND-AUTHORED variants, not independent stochastic LLM
generations, so the spread measures robustness across implementation
approaches, not sampling noise. Zero with-skill spread means every
reasonable implementation of the form passes; it is not a statement about
LLM generation variance.

Usage:
  python3 evals-infra/variance_analysis.py [--skills a b c] [--iteration 3]
      [--runs 3] [--root DIR] [--out FILE] [--quiet]

  --runs N       how many run-N dirs to grade per variant (default 3)
  --skills ...   restrict to these skill names (default: all workspaces)
  --iteration N  restrict to one iteration (default: latest found)
  --out FILE     report path (default: VARIANCE_REPORT.md next to root)
  --quiet        print only the summary table

Run dirs missing for a variant are skipped and reported; if no run-N dirs
exist at all for a variant, the canonical outputs/ dir is graded as run-1.
"""
import argparse
import json
import statistics
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import grade_evals  # reuse check_assertion / grade_run

BASE = Path(__file__).resolve().parent.parent


def collect_run_scores(eval_dir: Path, metadata: dict, variant: str,
                       runs: int) -> tuple[list, list]:
    """Grade each run-N of a variant. Returns (scores, missing_runs)."""
    scores, missing = [], []
    variant_dir = eval_dir / variant
    run_dirs = [variant_dir / f"run-{r}" for r in range(1, runs + 1)]
    if not any(d.exists() for d in run_dirs):
        # no run-N dirs: fall back to the canonical outputs/ as a single run
        out = variant_dir / "outputs"
        if out.exists() and any(out.iterdir()):
            return [grade_evals.grade_run(out, metadata)["score"]], []
        return [], [f"{variant}/outputs"]
    for r, d in enumerate(run_dirs, 1):
        out = d / "outputs"
        if out.exists() and any(out.iterdir()):
            scores.append(grade_evals.grade_run(out, metadata)["score"])
        else:
            missing.append(f"{variant}/run-{r}")
    return scores, missing


def stats(scores: list) -> dict:
    if not scores:
        return {"n": 0, "mean": None, "stdev": None, "min": None, "max": None,
                "range": None}
    mean = statistics.mean(scores)
    stdev = statistics.stdev(scores) if len(scores) > 1 else 0.0
    return {"n": len(scores), "mean": round(mean, 3),
            "stdev": round(stdev, 3), "min": min(scores), "max": max(scores),
            "range": round(max(scores) - min(scores), 3)}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--skills", nargs="*", default=None)
    ap.add_argument("--iteration", type=str, default=None)
    ap.add_argument("--runs", type=int, default=3)
    ap.add_argument("--root", type=Path, default=BASE)
    ap.add_argument("--out", type=Path, default=None)
    ap.add_argument("--quiet", action="store_true")
    args = ap.parse_args()

    skills = set(args.skills) if args.skills else None
    # iteration: default to the LATEST iteration found across workspaces
    iterations = set()
    for mp in args.root.glob("*-workspace/iteration-*/eval-*/eval_metadata.json"):
        iterations.add(next(p for p in mp.parts if p.startswith("iteration-"))
                        [len("iteration-"):])
    if args.iteration:
        iterations = {args.iteration}
    if not iterations:
        print("no eval workspaces found", file=sys.stderr)
        sys.exit(1)

    per_skill = {}
    all_missing = []
    for meta_path in sorted(args.root.glob("*-workspace/iteration-*/eval-*/eval_metadata.json")):
        parts = meta_path.parts
        # .../<skill>-workspace/iteration-N/eval-X-name/eval_metadata.json
        skill = meta_path.parent.parent.parent.name[:-len("-workspace")]
        iteration = next(p for p in parts if p.startswith("iteration-"))[
            len("iteration-"):]
        if skills is not None and skill not in skills:
            continue
        if iteration not in iterations:
            continue
        metadata = json.loads(meta_path.read_text())
        eval_name = f"{metadata['eval_id']}-{metadata['eval_name']}"
        wscores, wmiss = collect_run_scores(meta_path.parent, metadata,
                                            "with_skill", args.runs)
        bscores, bmiss = collect_run_scores(meta_path.parent, metadata,
                                            "without_skill", args.runs)
        all_missing += wmiss + bmiss
        per_skill.setdefault(skill, {"evals": [], "w": [], "b": []})
        per_skill[skill]["evals"].append((eval_name, wscores, bscores))
        per_skill[skill]["w"] += wscores
        per_skill[skill]["b"] += bscores

    if not per_skill:
        print("no evals matched", file=sys.stderr)
        sys.exit(1)

    out_path = args.out or (args.root / "VARIANCE_REPORT.md")
    lines = []
    lines.append("# Variance Analysis (score spread across sampled runs)")
    lines.append("")
    lines.append(f"- Method: {args.runs} hand-authored variant samples per "
                 "variant; a sample's score = fraction of assertions passed "
                 "(same grader as grade_evals).")
    lines.append(f"- Iteration analyzed: {', '.join(sorted(iterations))}")
    lines.append(f"- Skills: {len(per_skill)}")
    if all_missing:
        lines.append(f"- Missing runs (skipped): {len(all_missing)} "
                     f"({', '.join(sorted(set(all_missing))[:6])}...)")
    lines.append("")
    lines.append("| skill | with mean | with stdev | with range | baseline mean | baseline stdev | baseline range | delta |")
    lines.append("|---|---|---|---|---|---|---|---|")
    for skill in sorted(per_skill):
        ws, bs = stats(per_skill[skill]["w"]), stats(per_skill[skill]["b"])
        delta = (round(ws["mean"] - bs["mean"], 3)
                 if ws["mean"] is not None and bs["mean"] is not None else None)
        lines.append(
            f"| {skill} | {ws['mean']} | {ws['stdev']} | {ws['range']} | "
            f"{bs['mean']} | {bs['stdev']} | {bs['range']} | {delta} |")
    lines.append("")
    lines.append("## Per-eval run scores")
    lines.append("")
    for skill in sorted(per_skill):
        lines.append(f"### {skill}")
        lines.append("")
        lines.append("| eval | with runs | baseline runs |")
        lines.append("|---|---|---|")
        for eval_name, wscores, bscores in sorted(per_skill[skill]["evals"]):
            wfmt = ", ".join(f"{s:.2f}" for s in wscores) if wscores else "missing"
            bfmt = ", ".join(f"{s:.2f}" for s in bscores) if bscores else "missing"
            lines.append(f"| {eval_name} | {wfmt} | {bfmt} |")
        lines.append("")
    out_path.write_text("\n".join(lines) + "\n")

    if not args.quiet:
        print(f"wrote {out_path} ({len(per_skill)} skills, "
              f"{args.runs} runs/variant)")
        for skill in sorted(per_skill):
            ws, bs = stats(per_skill[skill]["w"]), stats(per_skill[skill]["b"])
            print(f"  {skill:<14} with {ws['mean']}±{ws['stdev']} "
                  f"(n={ws['n']}) | base {bs['mean']}±{bs['stdev']} (n={bs['n']})")


if __name__ == "__main__":
    main()
