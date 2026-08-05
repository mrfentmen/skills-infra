#!/usr/bin/env python3
"""
Build a standalone HTML evaluation viewer for all skills' real-run results.
Usage: python3 evals-infra/build_viewer.py [workspace-root]
"""
import html
import json
import re
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent

TEMPLATE = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Skill Evaluation Viewer</title>
<style>
  :root { --bg:#0f1115; --panel:#171a21; --fg:#e6e6e6; --mut:#8b93a3;
          --acc:#7c5cff; --ok:#3fb950; --bad:#f85149; --border:#2a2f3a; }
  * { box-sizing: border-box; }
  body { margin:0; font:15px/1.55 -apple-system,Segoe UI,Roboto,sans-serif;
         background:var(--bg); color:var(--fg); }
  header { padding:20px 28px; border-bottom:1px solid var(--border);
           background:linear-gradient(135deg,#171a21,#1c1428); }
  header h1 { margin:0; font-size:20px; }
  header p { margin:6px 0 0; color:var(--mut); font-size:13px; }
  nav { display:flex; gap:8px; flex-wrap:wrap; padding:14px 28px;
        border-bottom:1px solid var(--border); position:sticky; top:0;
        background:rgba(15,17,21,.96); z-index:5; }
  nav button { background:var(--panel); color:var(--fg); border:1px solid var(--border);
        padding:7px 12px; border-radius:8px; cursor:pointer; font-size:13px; }
  nav button:hover { border-color:var(--acc); }
  main { max-width:1100px; margin:0 auto; padding:24px 28px 80px; }
  .eval { background:var(--panel); border:1px solid var(--border);
          border-radius:12px; padding:18px 20px; margin-bottom:18px; }
  .eval h3 { margin:0 0 4px; font-size:15px; }
  .prompt { color:var(--mut); font-size:13px; margin-bottom:12px; }
  pre { background:#0b0d12; border:1px solid var(--border); border-radius:8px;
        padding:12px; overflow:auto; font:12px/1.5 ui-monospace,Menlo,monospace;
        max-height:420px; white-space:pre-wrap; }
  .badge { display:inline-block; padding:2px 9px; border-radius:99px;
           font-size:11px; font-weight:600; margin-right:6px; }
  .badge.ok { background:rgba(63,185,80,.15); color:var(--ok); }
  .badge.no { background:rgba(248,81,73,.15); color:var(--bad); }
  .badge.variant { background:rgba(124,92,255,.15); color:var(--acc); }
  table { border-collapse:collapse; width:100%; font-size:13px; }
  th,td { text-align:left; padding:8px 10px; border-bottom:1px solid var(--border); }
  th { color:var(--mut); font-weight:600; }
  .grid2 { display:grid; grid-template-columns:1fr 1fr; gap:18px; }
  @media (max-width:800px){ .grid2 { grid-template-columns:1fr; } }
</style></head><body>
<header><h1>Skill Evaluation Viewer</h1>
<p>Real-run outputs, assertion grades, and benchmark deltas.</p></header>
<nav><button onclick="location.hash='#benchmark'">Benchmark</button>
__NAV_BUTTONS__</nav>
<main>
<h2 id="benchmark">Benchmark</h2>
<table><tr><th>Skill</th><th>Evals</th><th>With-skill</th><th>Baseline</th><th>Delta</th><th>Pass rate</th><th>Std dev</th></tr>
__BENCH_ROWS__
</table>
<h2>Per-eval results</h2>
__EVALS__
</main></body></html>
"""


def render_assertions(grading: dict) -> str:
    rows = []
    for e in grading.get("expectations", []):
        cls = "ok" if e["passed"] else "no"
        rows.append(
            f'<span class="badge {cls}">{"PASS" if e["passed"] else "FAIL"}</span>'
            f' {html.escape(e["text"])} <span style="color:var(--mut)">'
            f'({html.escape(e.get("evidence",""))})</span>')
    return "<br>".join(rows)


def render_variant(eval_dir: Path, variant: str) -> str:
    out_dir = eval_dir / variant / "outputs"
    files = sorted(out_dir.glob("*")) if out_dir.exists() else []
    body = []
    for f in files:
        try:
            text = f.read_text(errors="ignore")
        except Exception:
            text = ""
        body.append(f"<pre><strong>{html.escape(f.name)}</strong>\n"
                    f"{html.escape(text[:6000])}</pre>")
    if not body:
        body.append('<p style="color:var(--mut)">no outputs</p>')
    grading_path = eval_dir / variant / "grading.json"
    grade_html = ""
    if grading_path.exists():
        grading = json.loads(grading_path.read_text())
        score = grading.get("score", 0)
        grade_html = (f'<p><span class="badge variant">{variant}</span>'
                      f' <span class="badge {"ok" if score>=.8 else "no"}">'
                      f'{score:.0%}</span></p>'
                      f'{render_assertions(grading)}')
    return (f'<div class="eval"><h3>{variant}</h3>{grade_html}{"".join(body)}</div>')


def main() -> None:
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else BASE
    nav, evals_html, bench_rows = [], [], []
    for meta_path in sorted(root.glob("*-workspace/iteration-*/eval-*/eval_metadata.json")):
        metadata = json.loads(meta_path.read_text())
        eval_dir = meta_path.parent
        skill = eval_dir.parent.parent.name.replace("-workspace", "")
        name = f"{skill}: {metadata.get('eval_name','')}"
        slug = re.sub(r"[^A-Za-z0-9_-]+", "-", name)
        nav.append(f'<button onclick="location.hash=\'#{slug}\'">'
                   f'{html.escape(name)}</button>')
        prompt = html.escape(metadata.get("prompt", ""))
        evals_html.append(
            f'<div class="eval" id="{slug}">'
            f'<h3>{html.escape(metadata.get("eval_name",""))} '
            f'<span class="badge variant">{html.escape(skill)}</span></h3>'
            f'<p class="prompt"><strong>Prompt:</strong> {prompt}</p>'
            f'<div class="grid2">{render_variant(eval_dir, "with_skill")}'
            f'{render_variant(eval_dir, "without_skill")}</div></div>')

    for bm_path in sorted(root.glob("*-workspace/benchmark.json")):
        bm = json.loads(bm_path.read_text())
        if "skill" not in bm or "rows" not in bm:
            continue  # stale/old-schema benchmark files
        w = bm.get("with_skill", {})
        wout = bm.get("without_skill", {})
        bench_rows.append(
            f"<tr><td>{html.escape(bm['skill'])}</td><td>{bm['evals']}</td>"
            f"<td>{w.get('mean_score', bm['mean_score']):.2f}</td>"
            f"<td>{wout.get('mean_score', 0):.2f}</td>"
            f"<td>{bm.get('delta_mean', 0):+.2f}</td>"
            f"<td>{bm['pass_rate']:.0%}</td>"
            f"<td>{bm['stdev']:.2f}</td></tr>")

    html_out = (TEMPLATE
                .replace("__NAV_BUTTONS__", "\n".join(nav))
                .replace("__BENCH_ROWS__", "\n".join(bench_rows))
                .replace("__EVALS__", "\n".join(evals_html)))
    dest = BASE / "ALL_SKILLS_EVALUATION_VIEWER.html"
    dest.write_text(html_out)
    print(f"Viewer written to {dest} ({len(nav)} evals)")


if __name__ == "__main__":
    main()
