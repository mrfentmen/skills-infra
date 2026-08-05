#!/usr/bin/env python3
"""
Aggregate grading.json files into per-skill benchmark.json + benchmark.md,
plus a combined ALL_SKILLS benchmark.

Reports BOTH variants (with_skill vs without_skill) and the delta, so the
headline number answers "did the skill change the output at all?".
"""
import json
import re
import statistics
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
EVAL_RE = re.compile(r"iteration-\d+/eval-([^/]+)/(\w+)/grading\.json")


def load_gradings(ws: Path) -> dict:
    rows = {"with_skill": [], "without_skill": []}
    for variant in rows:
        for path in sorted(ws.glob(f"iteration-*/eval-*/{variant}/grading.json")):
            m = EVAL_RE.search(str(path))
            if not m:
                continue
            grading = json.loads(path.read_text())
            rows[variant].append({"eval": m.group(1), "grading": grading})
    return rows


def stats(rows: list) -> dict:
    scores = [r["grading"]["score"] for r in rows]
    return {
        "evals": len(scores),
        "mean_score": round(statistics.mean(scores), 3) if scores else 0.0,
        "pass_rate": round(sum(1 for s in scores if s == 1.0) / len(scores), 3) if scores else 0.0,
        "stdev": round(statistics.stdev(scores), 3) if len(scores) > 1 else 0.0,
    }


def runnable(ws: Path, variant: str):
    """Aggregate runnability.json files into 'ran/total' (None if not run)."""
    ran = total = 0
    for path in sorted(ws.glob(f"iteration-*/eval-*/{variant}/runnability.json")):
        d = json.loads(path.read_text())
        ran += d.get("ran", 0)
        total += d.get("total", 0)
    return f"{ran}/{total}" if total else None


def main() -> None:
    all_skills = {}
    for ws in sorted(BASE.glob("*-workspace")):
        skill = ws.name.replace("-workspace", "")
        rows = load_gradings(ws)
        if not rows["with_skill"]:
            continue
        w, wout = stats(rows["with_skill"]), stats(rows["without_skill"])
        delta = round(w["mean_score"] - wout["mean_score"], 3)
        wr = runnable(ws, "with_skill")
        wrout = runnable(ws, "without_skill")
        summary = {
            "skill": skill,
            "with_skill": w,
            "without_skill": wout,
            "with_runnable": wr,
            "without_runnable": wrout,
            "delta_mean": delta,
            "delta_pct": round(delta / wout["mean_score"] * 100, 1) if wout["mean_score"] else 0.0,
            # backward-compatible fields used by the viewer
            "evals": w["evals"],
            "mean_score": w["mean_score"],
            "pass_rate": w["pass_rate"],
            "stdev": w["stdev"],
            "rows": rows["with_skill"] + rows["without_skill"],
        }
        all_skills[skill] = summary
        (ws / "benchmark.json").write_text(json.dumps(summary, indent=2))

        md = [f"# {skill} benchmark", "",
              f"- Evals graded: {w['evals']} with-skill, {wout['evals']} baseline",
              f"- With-skill:   mean {w['mean_score']:.2f}, pass {w['pass_rate']:.0%}",
              f"- Baseline:     mean {wout['mean_score']:.2f}, pass {wout['pass_rate']:.0%}",
              f"- Delta:        {delta:+.2f} ({summary['delta_pct']:+.1f}%)", ""]
        if wr and wrout:
            md.append(f"- Runnable:     with-skill {wr}, baseline {wrout}")
            md.append("")
        for variant in ("with_skill", "without_skill"):
            for r in rows[variant]:
                md.append(f"- {variant:<12} {r['eval']}: "
                          f"{r['grading']['passed']}/{r['grading']['total']}")
        (ws / "benchmark.md").write_text("\n".join(md))

    out = ["# All-Skills Benchmark (real run results)", ""]
    for skill, s in sorted(all_skills.items()):
        run = ""
        if s.get("with_runnable"):
            run = f" — runnable {s['with_runnable']}|{s['without_runnable']}"
        out.append(f"- **{skill}**: with-skill {s['with_skill']['mean_score']:.2f} vs "
                   f"baseline {s['without_skill']['mean_score']:.2f} "
                   f"(delta {s['delta_mean']:+.2f}) — {s['evals']} evals{run}")
    (BASE / "ALL_SKILLS_BENCHMARK.md").write_text("\n".join(out))
    print(f"Aggregated benchmarks for {len(all_skills)} skills")


if __name__ == "__main__":
    main()
