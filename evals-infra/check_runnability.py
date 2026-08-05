#!/usr/bin/env python3
"""
Verify that every eval output, with_skill AND without_skill, actually runs.

This is the "it must actually work" gate that the keyword assertions can't
check. For each output file it:

  - detects the language by extension (.py.c.js)
  - compiles C files to a temp binary
  - runs the program with a per-run timeout, probing stdin progressively:
    empty -> numbers -> words (stdin-reading programs legitimately need input)
  - treats a `serve_forever` program that is still alive at the timeout as
    "running" (a server that stays up is a working server). Caveat: this
    heuristic cannot distinguish a hung program from a healthy server; the
    two servers in the eval set were additionally verified by hand.
  - records ran/exit/error per file in runnability.json next to grading.json

Caveats: timeout means "presumed hung", not "proven broken", a
slow-but-working program that exceeds the timeout on all probes is reported
non-runnable, so raise --timeout for such cases. Outputs are executed FOR
REAL (e.g. the haiku server binds port 8000), so don't run the check while
a conflicting process already holds that resource.

Scores are NOT changed by this script, it reports verification only.

Usage:  python3 evals-infra/check_runnability.py [--timeout SECONDS] [--root DIR]
"""
import argparse
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
NUM_INPUT = "1\n2\n3\n4\n5\n"
WORD_INPUT = "the quick brown fox jumps\n"
SERVER_MARKERS = ("serve_forever")
# Only source files are checked; by-product artifacts (tune.wav, frames.png,
# output.bin …) that programs legitimately write next to their source must
# not count against the gate.
CODE_EXTS = (".py", ".js", ".c", ".go", ".sh")


def prepare(path: Path):
    """Return (language, run-command-or-error, tmpdir-or-None).

    The tmpdir (C binaries) is returned so the caller can clean it up.
    """
    ext = path.suffix.lower()
    if ext == ".py":
        return "python", [sys.executable, str(path)], None
    if ext == ".js":
        node = shutil.which("node")
        if not node:
            return "js", "no node binary", None
        return "js", [node, str(path)], None
    if ext == ".go":
        go = shutil.which("go")
        if not go:
            return "go", "no go binary", None
        return "go", [go, "run", str(path)], None
    if ext == ".sh":
        return "sh", ["bash", str(path)], None
    if ext == ".c":
        cc = shutil.which("cc") or shutil.which("gcc") or shutil.which("clang")
        if not cc:
            return "c", "no C compiler", None
        tmpdir = Path(tempfile.mkdtemp(prefix="bf-runnability-"))
        tmp = tmpdir / "a.out"
        cp = subprocess.run([cc, str(path), "-o", str(tmp)],
                            capture_output=True, timeout=60, text=True)
        if cp.returncode != 0:
            shutil.rmtree(tmpdir, ignore_errors=True)
            return "c", f"compile error: {cp.stderr.strip()[:200]}", None
        return "c", [str(tmp)], tmpdir
    return ext or "?", "unsupported file type", None


def probe(cmd: list, timeout: int, is_server: bool):
    """Try empty/numbers/words stdin; return a result dict."""
    attempts = []
    last_stderr = ""
    for label, data in (("empty", ""), ("numbers", NUM_INPUT), ("words", WORD_INPUT)):
        try:
            p = subprocess.run(cmd, input=data, capture_output=True,
                               timeout=timeout, text=True)
        except subprocess.TimeoutExpired:
            if is_server:
                return {"ran": True, "input": label,
                        "note": "server stayed up until timeout",
                        "attempts": attempts + [f"{label}:timeout(server ok)"]}
            attempts.append(f"{label}:timeout")
            continue
        except OSError as e:
            attempts.append(f"{label}:{e}")
            continue
        last_stderr = p.stderr
        if p.returncode == 0:
            return {"ran": True, "input": label, "attempts": attempts,
                    "note": ""}
        attempts.append(f"{label}:exit-{p.returncode}")
    return {"ran": False, "input": None, "attempts": attempts,
            "error": last_stderr.strip()[:200]}


def rel(path: Path) -> str:
    """Path relative to BASE, falling back to the absolute path (e.g. --root elsewhere)."""
    try:
        return str(path.relative_to(BASE))
    except ValueError:
        return str(path)


def check_file(path: Path, timeout: int, tmpdirs: list) -> dict:
    lang, cmd, tmpdir = prepare(path)
    if tmpdir is not None:
        tmpdirs.append(tmpdir)
    if not isinstance(cmd, list):
        return {"file": rel(path), "language": lang, "ran": False, "reason": cmd}
    is_server = any(m in path.read_text(errors="ignore") for m in SERVER_MARKERS)
    result = probe(cmd, timeout, is_server)
    return {"file": rel(path), "language": lang,
            "ran": result["ran"], "input": result["input"],
            "attempts": result["attempts"],
            "note": result.get("note", ""), "error": result.get("error", "")}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--timeout", type=int, default=20, help="per-run timeout (s)")
    ap.add_argument("--root", type=Path, default=BASE,
                    help="workspace root to scan (default: skills/)")
    args = ap.parse_args()

    checked = failed = 0
    failures = []
    tmpdirs = []
    try:
        for meta_path in sorted(args.root.glob("*-workspace/iteration-*/eval-*/eval_metadata.json")):
            eval_dir = meta_path.parent
            for variant in ("with_skill", "without_skill"):
                # the canonical outputs/ dir plus any variance-analysis
                # run-N/outputs dirs (scaffolded with `scaffold_evals.py N R`)
                out_dirs = [eval_dir / variant / "outputs"]
                out_dirs += sorted(
                    (eval_dir / variant).glob("run-*/outputs"))
                for out_dir in out_dirs:
                    files = sorted(f for f in out_dir.glob("*")
                                   if f.suffix.lower() in CODE_EXTS) if out_dir.exists() else []
                    if not files:
                        continue
                    results = [check_file(f, args.timeout, tmpdirs) for f in files]
                    ran = sum(1 for r in results if r["ran"])
                    checked += len(results)
                    for r in results:
                        if not r["ran"]:
                            failed += 1
                            failures.append(r)
                    (out_dir.parent / "runnability.json").write_text(json.dumps({
                        "ran": ran, "total": len(results), "files": results,
                        "all_run": ran == len(results)}, indent=2))
    finally:
        for d in tmpdirs:
            shutil.rmtree(d, ignore_errors=True)

    print(f"Checked {checked} output files: {checked - failed} runnable, "
          f"{failed} not runnable")
    if failures:
        print("\nNon-runnable files:")
        for f in failures:
            print(f"  - {f['file']} [{f['language']}] {f.get('reason') or f.get('error')} "
                  f"(attempts: {f.get('attempts')})")
        sys.exit(1)
    print("All outputs run.")


if __name__ == "__main__":
    main()
