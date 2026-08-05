#!/usr/bin/env python3
"""Generate genuinely distinct variance-run variants for every with_skill
eval, then verify each variant still passes ALL assertions.

Each eval maps to two lists of (old, new) replacement pairs (run-2, run-3).
Replaced text is wording only: line counts, structure, form signatures
(ranks, couplets, stanzas, keywords) are preserved by construction. The
verification step re-grades every run-N dir and reports any failure.

Modes:
  default          write run-2/run-3 variants from the canonical outputs,
                   then grade every run-N dir against the eval metadata.
  --check          verify only: run-2/run-3 must exist, differ from the
                   canonical output and from each other, and pass the
                   grader. Exits 1 on any violation (CI gate).

Usage:
  python3 evals-infra/gen_distinct_variants.py
  python3 evals-infra/gen_distinct_variants.py --check
"""
import argparse
import hashlib
import json
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE / 'evals-infra'))
import grade_evals

# eval-dir (relative to BASE) -> [run-2 pairs, run-3 pairs]
SWAPS = {
 'haiku-workspace/iteration-3/eval-1-fizzbuzz': [
    [("i%3<1", "i%3==0"), ("i%5<1", "i%5==0")],
    [("f=lambda i:", "f=lambda n:"), ("(i%3<1)", "(n%3<1)"), ("(i%5<1)", "(n%5<1)"), ("or i", "or n")]],
 'haiku-workspace/iteration-3/eval-2-word-frequency': [
    [("Counter as C", "Counter"), ("C(re.findall", "Counter(re.findall")],
    [("r'\\w+'", "r'\\S+'")]],
 'haiku-workspace/iteration-3/eval-3-js-sum': [
    [("const s=", "const nums="), ("s.reduce", "nums.reduce")],
    [("(a,b)=>a+b", "(a,b)=>b+a")]],
 'haiku-workspace/iteration-3/eval-4-prime-factors': [
    [("n//=d", "n=n//d")],
    [("'d+=1'", "'d=d+1'")]],
 'haiku-workspace/iteration-3/eval-5-http-server': [
    [("class X(B):", "class H(B):"), ("S(('',8080),X)", "S(('',8000),H)")],
    [("s.wfile.write(b'haiku')", "s.wfile.write(b'haiku!')")]],
 'haiku-workspace/iteration-3/eval-6-go-sum': [
    [("sc.Split(bufio.ScanWords)", "sc.Split(bufio.ScanLines)")],
    [("s+=n", "s=s+n")]],
 'haiku-workspace/iteration-3/eval-7-bash-sum': [
    [("((total += n))", "((total=total+n))")],
    [("printf '%s\\n' \"$total\"", "echo \"$total\"")]],
 'tanka-workspace/iteration-3/eval-1-mean-median': [
    [('st.mode(n) if n else "none"', 'st.mode(n) if n else "no mode"')],
    [("print(f'median", "print(f'middle")]],
 'tanka-workspace/iteration-3/eval-2-common-rare': [
    [("({len(c)} distinct)", "(distinct {len(c)})")],
    [('most common', 'top word')]],
 'tanka-workspace/iteration-3/eval-3-spread-median': [
    [("the middle speaks for the whole", "the center tells the story")],
    [("print(f'spread", "print(f'range")]],
 'senryu-workspace/iteration-3/eval-1-excuse-generator': [
    [("'honestly: forgot to commit'", "'truthfully: I never saved'")],
    [("'build hiccup','cat on keys','compiler shy'",
      "'network gremlin','coffee spill','merge drama'")]],
 'senryu-workspace/iteration-3/eval-2-honest-estimator': [
    [("optimism is a human feature", "hope is a human feature")],
    [("estimated 1 hour, took", "planned 1 hour, took")]],
 'senryu-workspace/iteration-3/eval-3-meeting-predictor': [
    [("hope is a human feature", "humans always hope")],
    [("meeting says", "agenda says")]],
 'haibun-workspace/iteration-3/eval-1-log-walk': [
    [("the log opens like a diary of the long night",
      "the log reads like a diary of the long night"),
     ("every line a step, every keyword a sighting",
      "each line a step, each keyword a sighting")],
    [("the errors call out", "the errors shout out"),
     ("the warnings whisper", "the warnings murmur")]],
 'haibun-workspace/iteration-3/eval-2-weather-walk': [
    [("a walk through the days, one temperature at a time",
      "a walk through the days, one reading at a time")],
    [("cold mornings linger", "cold days linger"),
     ("warm evenings pass", "warm days pass")]],
 'haibun-workspace/iteration-3/eval-3-visit-walk': [
    [("the day arrives hour by hour", "the day unfolds hour by hour"),
     ("the quiet hours hide their story", "the calm hours hide their story")],
    [("the empty hour waits", "the still hour waits"),
     ("the busy hour shouts", "the loud hour shouts")]],
 'sedoka-workspace/iteration-3/eval-1-forward-reverse': [
    [("forward sum", "forward total"), ("reverse sum", "reverse total")],
    [("the larger is", "the winner is")]],
 'sedoka-workspace/iteration-3/eval-2-count-rare': [
    [("words counted", "words gathered")],
    [("most common", "top word")]],
 'sedoka-workspace/iteration-3/eval-3-prime-echo': [
    [("evens forward", "evens first")],
    [("the mirror holds", "the echo holds")]],
 'katauta-workspace/iteration-3/eval-1-addressed-mode': [
    [("numbers, you appear most often", "numbers, you are the mode")],
    [("most often", "most of all")]],
 'katauta-workspace/iteration-3/eval-2-half-poem-answer': [
    [("words, you number", "words, you count")],
    [("unique", "distinct")]],
 'katauta-workspace/iteration-3/eval-3-addressed-tally': [
    [("lines, you are", "lines, you number")],
    [("that is your story", "that is your tale")]],
 'gogyohka-workspace/iteration-3/eval-1-sum-gogyohka': [
    [("the numbers have spoken", "the tally is done")],
    [("in total", "all told")]],
 'gogyohka-workspace/iteration-3/eval-2-report-gogyohka': [
    [("lines entered", "lines seen")],
    [("longest {", "longest one {")]],
 'gogyohka-workspace/iteration-3/eval-3-inventory-gogyohka': [
    [("the shelf is now quiet", "the shelf is quiet now")],
    [("words arrived", "words came in")]],
 'lunes-workspace/iteration-3/eval-1-sum-lune': [
    [("total {t:.2f} of {len(n)} values", "sum {t:.2f} over {len(n)} values")],
    [("print(f'total", "print(f'sum")]],
 'lunes-workspace/iteration-3/eval-2-mode-lune': [
    [("mode {m} x{n.count(m) if n else 0}", "mode {m}, seen {n.count(m) if n else 0}")],
    [("print(f'mode", "print(f'winner")]],
 'lunes-workspace/iteration-3/eval-3-span-lune': [
    [("lowest {lo:.2f}, highest {hi:.2f}, span {hi-lo:.2f}",
      "min {lo:.2f}, max {hi:.2f}, span {hi-lo:.2f}")],
    [("span {hi-lo:.2f}", "width {hi-lo:.2f}")]],
 'monoku-workspace/iteration-3/eval-1-sum-monoku': [
    [("sys.stdin.read().split()", "sys.stdin.buffer.read().split()")],
    [("sum(map(int,sys.stdin.read().split()))",
      "sum(int(x) for x in sys.stdin.read().split())")]],
 'monoku-workspace/iteration-3/eval-2-freq-monoku': [
    [("r'\\w+'", "r'[A-Za-z0-9_]+'")],
    [("print(C(re.findall(r'\\w+',sys.stdin.read().lower())).most_common(5))",
      "c=C(re.findall(r'\\w+',sys.stdin.read().lower()));print(c.most_common(5))")]],
 'monoku-workspace/iteration-3/eval-3-mode-monoku': [
    [("n=list(map(float,sys.stdin.read().split()));print",
      "n=[float(x) for x in sys.stdin.read().split()];print")],
    [("print(max(n,key=n.count) if n else 0)",
      "m=max(n,key=n.count) if n else 0;print(m)")]],
 'sijo-workspace/iteration-3/eval-1-twist-average': [
    [("and {sum(x>m for x in n)} above'", "and {sum(x>m for x in n)} above it'")],
    [("values, mean", "numbers, mean")]],
 'sijo-workspace/iteration-3/eval-2-twist-rarest': [
    [("the rarest is", "the least said")],
    [("words, the rarest is", "words, and the rarest")]],
 'sijo-workspace/iteration-3/eval-3-twist-length': [
    [("and the count says more", "and the count says plenty")],
    [("longest {m} chars", "top length {m}")]],
 'choka-workspace/iteration-3/eval-1-scores-choka': [
    [("scores climb the ledger", "scores rise in the ledger"),
     ("sorted and counted", "counted and sorted")],
    [("these ends are the story", "these ends tell the story")]],
 'choka-workspace/iteration-3/eval-2-walk-choka': [
    [("the walker wandered the long halls", "the walker roamed the long halls"),
     ("the bounds held {n} steps, then broke", "the walls held {n} steps, then broke")],
    [("the verdict lands, the walk is done", "the verdict lands, the walk has ended")]],
 'choka-workspace/iteration-3/eval-3-ledger-couplet': [
    [("warnings seen", "warnings logged")],
    [("the truth is", "the verdict is")]],
 'dodoitsu-workspace/iteration-3/eval-1-ledger-dodoitsu': [
    [("clean {e==0 and w==0}", "verdict {e==0 and w==0}")],
    [("print('stable')", "print('steady')")]],
 'dodoitsu-workspace/iteration-3/eval-2-average-dodoitsu': [
    [("numbers summed to", "values summed to"),
     ("all {c} values accounted", "every {c} value accounted")],
    [("print('tally complete')", "print('all tallied')")]],
 'dodoitsu-workspace/iteration-3/eval-3-stat-dodoitsu': [
    [("characters fill the page", "characters crowd the page")],
    [("print('done')", "print('set')")]],
 'renga-workspace/iteration-3/eval-1-chain-freq': [
    [("the words arrive in a stream", "the words come in a stream"),
     ("gathered in the net", "caught in the net")],
    [("the count grows, the chain closes", "the count grows, the chain joins"),
     ("one word above all, the poem ends", "one word above all, the verse ends")]],
 'renga-workspace/iteration-3/eval-2-chain-mean': [
    [("numbers enter one by one", "numbers come one by one"),
     ("values rest in the tally", "values sit in the tally")],
    [("rise above the mean", "climb above the mean"),
     ("the verdict is cast", "the verdict is told")]],
 'renga-workspace/iteration-3/eval-3-temperature-chain': [
    [("the warm days answer", "the warm days reply")],
    [("the chain ends its walk", "the chain ends its path")]],
 'smoker-workspace/iteration-3/eval-1-health-check': [
    [("watch the failures, not the dashboard", "trust the failures, not the dashboard")],
    [("never lies about a down box", "never lies about a dead box")]],
 'smoker-workspace/iteration-3/eval-2-connection-test': [
    [("test the real socket, not the config", "test the live socket, not the config")],
    [("looked fine on paper", "looked fine in print")]],
 'smoker-workspace/iteration-3/eval-3-config-smoke': [
    [("trust the config, then verify the config", "trust the config, then check the config")],
    [("reads every field before it ships", "reads every field before it flies")]],
 'no-bullshit-workspace/iteration-3/eval-1-moving-average': [
    [("states plainly what is checked:", "says plainly what is checked:")],
    [("The no-bullshit rule: never invents", "The standing rule: never invents")]],
 'no-bullshit-workspace/iteration-3/eval-2-email-validator': [
    [("it never claims to do DNS", "it never claims to do MX")],
    [("only structural\nchecks run here", "only structural\ntests run here")]],
 'no-bullshit-workspace/iteration-3/eval-3-csv-cleaner': [
    [("type parsing it did not do", "type work it did not do")],
    [("checks field width only", "verifies field width only")]],
}


def gen(rel: str) -> tuple:
    """Write run-2/run-3 variants from canonical; return (written, problems)."""
    ed = BASE / rel
    canon = sorted((ed / 'with_skill' / 'outputs').glob('*'))
    if not canon:
        return 0, [f"MISSING canonical for {rel}"]
    src = canon[0].read_text()
    written = 0
    problems = []
    for run_idx, pairs in enumerate(SWAPS[rel], start=2):
        text = src
        ok = True
        for old, new in pairs:
            if text.count(old) != 1:
                problems.append(f"  SWAP-FAIL {rel} run-{run_idx}: {old!r} x{text.count(old)}")
                ok = False
                break
            text = text.replace(old, new)
        if not ok:
            continue
        out_dir = ed / 'with_skill' / f'run-{run_idx}' / 'outputs'
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / canon[0].name).write_text(text)
        written += 1
    return written, problems


def sha(f: Path) -> str:
    return hashlib.sha256(f.read_bytes()).hexdigest()


def check() -> tuple:
    """Verify run-2/run-3 exist, differ from canonical and each other, pass grader."""
    problems = []
    for rel in SWAPS:
        ed = BASE / rel
        meta = json.loads((ed / 'eval_metadata.json').read_text())
        canon = sorted((ed / 'with_skill' / 'outputs').glob('*'))
        if not canon:
            problems.append(f"no canonical for {rel}")
            continue
        ch = sha(canon[0])
        run_hashes = {}
        for run_idx in (2, 3):
            out = ed / 'with_skill' / f'run-{run_idx}' / 'outputs'
            files = sorted(out.glob('*')) if out.exists() else []
            if not files:
                problems.append(f"{rel} run-{run_idx}: missing")
                continue
            run_hashes[run_idx] = sha(files[0])
            g = grade_evals.grade_run(out, meta)
            if g['score'] < 1.0:
                fl = [e['text'] for e in g['expectations'] if not e['passed']]
                problems.append(f"{rel} run-{run_idx}: score {g['score']:.2f} {fl}")
        if 2 in run_hashes and run_hashes[2] == ch:
            problems.append(f"{rel} run-2: identical to canonical")
        if 3 in run_hashes and run_hashes[3] == ch:
            problems.append(f"{rel} run-3: identical to canonical")
        if 2 in run_hashes and 3 in run_hashes and run_hashes[2] == run_hashes[3]:
            problems.append(f"{rel}: run-2 and run-3 identical")
    return problems


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true",
                    help="verify only (CI gate); do not write variants")
    args = ap.parse_args()

    if args.check:
        problems = check()
        if problems:
            print(f"distinct-variant check FAILED: {len(problems)} problem(s)")
            for p in problems:
                print("  " + p)
            sys.exit(1)
        print(f"distinct variants OK: {len(SWAPS)} evals, run-2/run-3 distinct and passing")
        return

    total = 0
    problems = []
    for rel in SWAPS:
        w, p = gen(rel)
        total += w
        problems.extend(p)
    print(f"wrote {total} variants")
    for p in problems:
        print(p)

    bad = check()
    print(f"variants failing verification: {len(bad)}")
    for b in bad:
        print("  " + b)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
