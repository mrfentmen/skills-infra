#!/usr/bin/env python3
"""
Aggregate grading.json files into per-skill benchmark.json + benchmark.md,
plus a combined ALL_SKILLS benchmark.

Iteration-aware: gradings are grouped by iteration (iteration-1, iteration-2...)
so later iterations NEVER pollute earlier ones. The headline fields kept for
viewer compatibility reflect the LATEST iteration; per-iteration breakdowns and
the improvement delta (iteration-1 -> latest) are included for measuring
whether harder prompts changed the skill's measured effect.

Run:  python3 evals-infra/aggregate_benchmark.py [workspace-root]
"""
import json
import re
import statistics
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
EVAL_RE = re.compile(r"iteration-(\d+)/eval-([^/]+)/(\w+)/grading\.json")


def load_gradings(ws: Path) -> dict:
    """Return {iteration: {variant: [{"eval":..., "grading":...}]}}."""
    by_iter: dict = {}
    for variant in ("with_skill", "without_skill"):
        for path in sorted(ws.glob(f"iteration-*/eval-*/{variant}/grading.json")):
            m = EVAL_RE.search(str(path))
            if not m:
                continue
            iteration, eval_name = m.group(1), m.group(2)
            grading = json.loads(path.read_text())
            by_iter.setdefault(iteration, {"with_skill": [], "without_skill": []})
            by_iter[iteration][variant].append({"eval": eval_name, "grading": grading})
    return by_iter


def stats(rows: list) -> dict:
    scores = [r["grading"]["score"] for r in rows]
    return {
        "evals": len(scores),
        "mean_score": round(statistics.mean(scores), 3) if scores else 0.0,
        "pass_rate": round(sum(1 for s in scores if s == 1.0) / len(scores), 3) if scores else 0.0,
        "stdev": round(statistics.stdev(scores), 3) if len(scores) > 1 else 0.0,
    }


def runnable(ws: Path, iteration: str, variant: str):
    """Aggregate runnability.json files for ONE iteration into 'ran/total'."""
    ran = total = 0
    for path in sorted(ws.glob(f"iteration-{iteration}/eval-*/{variant}/runnability.json")):
        d = json.loads(path.read_text())
        ran += d.get("ran", 0)
        total += d.get("total", 0)
    return f"{ran}/{total}" if total else None


def main() -> None:
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else BASE
    all_skills = {}
    for ws in sorted(root.glob("*-workspace")):
        skill = ws.name.replace("-workspace", "")
        by_iter = load_gradings(ws)
        if not by_iter:
            continue
        # Skip workspace dirs from other experiments that lack proper
        # eval-*/eval_metadata.json layout (no gradings found => skipped above).
        latest_iter = sorted(by_iter)[-1]
        iterations = {}
        for iteration, rows in by_iter.items():
            w, wout = stats(rows["with_skill"]), stats(rows["without_skill"])
            delta = round(w["mean_score"] - wout["mean_score"], 3)
            iterations[iteration] = {
                "with_skill": w,
                "without_skill": wout,
                "with_runnable": runnable(ws, iteration, "with_skill"),
                "without_runnable": runnable(ws, iteration, "without_skill"),
                "delta_mean": delta,
                "delta_pct": round(delta / wout["mean_score"] * 100, 1) if wout["mean_score"] else 0.0,
            }
        latest = iterations[latest_iter]
        # Improvement vs iteration-1 (if it exists and has a baseline mean).
        it1 = iterations.get("1")
        improvement = None
        if it1 and it1["without_skill"]["mean_score"]:
            improvement = {
                "baseline_mean_1": it1["without_skill"]["mean_score"],
                "baseline_mean_latest": latest["without_skill"]["mean_score"],
                "baseline_delta": round(latest["without_skill"]["mean_score"] - it1["without_skill"]["mean_score"], 3),
                "with_skill_mean_1": it1["with_skill"]["mean_score"],
                "with_skill_mean_latest": latest["with_skill"]["mean_score"],
            }
        summary = {
            "skill": skill,
            # backward-compatible headline fields (latest iteration)
            "with_skill": latest["with_skill"],
            "without_skill": latest["without_skill"],
            "with_runnable": latest["with_runnable"],
            "without_runnable": latest["without_runnable"],
            "delta_mean": latest["delta_mean"],
            "delta_pct": latest["delta_pct"],
            "evals": latest["with_skill"]["evals"],
            "mean_score": latest["with_skill"]["mean_score"],
            "pass_rate": latest["with_skill"]["pass_rate"],
            "stdev": latest["with_skill"]["stdev"],
            # new: per-iteration + improvement
            "iterations": iterations,
            "latest_iteration": latest_iter,
            "improvement_vs_iteration_1": improvement,
            "rows": by_iter[latest_iter]["with_skill"] + by_iter[latest_iter]["without_skill"],
        }
        all_skills[skill] = summary
        (ws / "benchmark.json").write_text(json.dumps(summary, indent=2))

        md = [f"# {skill} benchmark", ""]
        for iteration in sorted(iterations):
            it = iterations[iteration]
            md.append(f"## iteration-{iteration}")
            md.append(f"- Evals graded: {it['with_skill']['evals']} with-skill, {it['without_skill']['evals']} baseline")
            md.append(f"- With-skill:   mean {it['with_skill']['mean_score']:.2f}, pass {it['with_skill']['pass_rate']:.0%}")
            md.append(f"- Baseline:     mean {it['without_skill']['mean_score']:.2f}, pass {it['without_skill']['pass_rate']:.0%}")
            md.append(f"- Delta:        {it['delta_mean']:+.2f} ({it['delta_pct']:+.1f}%)")
            if it["with_runnable"] and it["without_runnable"]:
                md.append(f"- Runnable:     with-skill {it['with_runnable']}, baseline {it['without_runnable']}")
            md.append("")
            for variant in ("with_skill", "without_skill"):
                for r in by_iter[iteration][variant]:
                    md.append(f"- {variant:<12} {r['eval']}: "
                              f"{r['grading']['passed']}/{r['grading']['total']}")
            md.append("")
        if improvement:
            md.append(f"## Improvement vs iteration-1")
            md.append(f"- Baseline mean: {improvement['baseline_mean_1']:.2f} -> {improvement['baseline_mean_latest']:.2f} "
                      f"({improvement['baseline_delta']:+.2f})")
            md.append(f"- With-skill mean: {improvement['with_skill_mean_1']:.2f} -> {improvement['with_skill_mean_latest']:.2f}")
        (ws / "benchmark.md").write_text("\n".join(md))

    out = ["# All-Skills Benchmark (real run results)", "",
           "Format per skill: latest iteration with-skill vs baseline, with the",
           "iteration-1 -> latest baseline change in parentheses (harder prompts",
           "should push baselines DOWN if the skill is carrying the task).", ""]
    for skill, s in sorted(all_skills.items()):
        run = ""
        if s.get("with_runnable"):
            run = f", runnable {s['with_runnable']}|{s['without_runnable']}"
        imp = ""
        if s.get("improvement_vs_iteration_1"):
            b = s["improvement_vs_iteration_1"]
            imp = f" [baseline it1 {b['baseline_mean_1']:.2f} -> it{int(s['latest_iteration'])} {b['baseline_mean_latest']:.2f}]"
        out.append(f"- **{skill}**: with-skill {s['with_skill']['mean_score']:.2f} vs "
                   f"baseline {s['without_skill']['mean_score']:.2f} "
                   f"(delta {s['delta_mean']:+.2f}), {s['evals']} evals{imp}{run}")
    (root / "ALL_SKILLS_BENCHMARK.md").write_text("\n".join(out))
    print(f"Aggregated benchmarks for {len(all_skills)} skills (iteration-aware)")


if __name__ == "__main__":
    main()
