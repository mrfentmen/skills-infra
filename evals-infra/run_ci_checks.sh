#!/bin/sh
# CI gate for the skills evals harness.
#
# Every check here exits non-zero on failure; the script aggregates them so
# GitHub Actions (and any pre-commit hook) can treat a non-zero exit as
# "don't merge".
#
# Usage:
#   evals-infra/run_ci_checks.sh                 # run all checks, verbose
#   evals-infra/run_ci_checks.sh --quiet         # only print failures
#   CHECKS=overlap evals-infra/run_ci_checks.sh  # run one check (overlap|audit|eval|sync|all)
#   MIN_SCORE=0.75 evals-infra/run_ci_checks.sh  # override the audit floor
#
# Exit codes: 0 = all checks passed, 1 = at least one check failed.

set -u

DIR="$(cd "$(dirname "$0")" && pwd)"
PY="${PYTHON:-python3}"
QUIET=0
[ "${1:-}" = "--quiet" ] && QUIET=1

# Per-skill quality floor for the static audit (all 29 skills score 1.00
# today, so this only trips on genuine regressions).
MIN_SCORE="${MIN_SCORE:-0.75}"
# Which checks to run: all | overlap | audit | eval | sync | variants
CHECKS="${CHECKS:-all}"

failed=0

check() {
    name="$1"
    shift
    if [ "$QUIET" -eq 0 ]; then
        printf '\n==> %s\n' "$name"
    fi
    out="$(mktemp "${TMPDIR:-/tmp}/ci-check.XXXXXX")"
    if "$@" >"$out" 2>&1; then
        [ "$QUIET" -eq 0 ] && printf 'PASS: %s\n' "$name"
    else
        printf 'FAIL: %s\n' "$name"
        cat "$out"
        failed=1
    fi
    rm -f "$out"
}

want() {
    [ "$CHECKS" = "all" ] || [ "$CHECKS" = "$1" ]
}

# 1. Trigger-overlap gate: query-set edits must not reintroduce coin-flips
#    (a true query hitting >=2 of another skill's terms) or self-check
#    violations (a false query hitting its own skill's terms).
if want overlap; then
    check "trigger-overlap (query-set hygiene)" \
        "$PY" "$DIR/trigger_overlap_check.py"
fi

# 2. Static skill audit: every SKILL.md must clear the quality floor.
if want audit; then
    check "static skill audit (--min-score $MIN_SCORE)" \
        "$PY" "$DIR/static_skill_audit.py" --min-score "$MIN_SCORE"
fi

# 3. Description re-sync: the descriptions embedded in
#    trigger_eval_queries.json must match each SKILL.md frontmatter
#    (real_trigger_eval.py shows those JSON copies to the model under test).
#    --check is a dry run that exits 1 on drift without writing, so an edit
#    to any SKILL.md description that skips sync_descriptions.py fails here.
if want sync; then
    check "description sync (SKILL.md frontmatter <-> trigger_eval_queries.json)" \
        "$PY" "$DIR/sync_descriptions.py" --check
fi

# 3b. Dash sweep: em dashes (U+2014) / en dashes (U+2013) are banned from
#     all page-facing text (SKILL.md frontmatter descriptions, SKILL.md
#     bodies, generated repo READMEs). Guards the GitHub repo pages.
if want sync; then
    check "dash sweep (no em/en dashes in page-facing text)" \
        "$PY" "$DIR/dash_sweep.py"
fi

# 4. Real trigger-eval reproducibility: when a model has scored the set
#    (committed real_trigger_decisions.json), the one-command pipeline must
#    re-run cleanly against the CURRENT query set + descriptions, regenerating
#    the sheet and re-grading the same decisions must reproduce the report
#    (0 disagreements for a perfect run). Skipped (with a notice) when there
#    are no committed decisions yet.
if want eval; then
    if [ -f "$DIR/legacy/real_trigger_decisions.json" ]; then
        check "real trigger-eval reproducible (re-grade committed decisions)" \
            "$PY" "$DIR/run_real_trigger_eval.py" --no-wait --quiet
    else
        printf "[skip] real-eval reproducibility: no committed decisions (re-grade runs once decisions exist)\n"
    fi
    if [ -f "$DIR/legacy/out_of_set_decisions.json" ]; then
        check "out-of-set routing eval reproducible (re-grade committed decisions)" \
            "$PY" "$DIR/run_out_of_set_eval.py" --no-wait --quiet
    else
        printf "[skip] out-of-set routing: no committed decisions (re-grade runs once decisions exist)\n"
    fi
    # Keyword-router side-by-side artifacts are regenerated deterministically
    # from the committed decisions, so a stale committed keyword report fails
    # here (not just an uncommitted-edit diff).
    if [ -f "$DIR/legacy/real_trigger_decisions_keyword.json" ]; then
        check "keyword-router real-eval report reproducible (re-grade committed decisions)" \
            "$PY" "$DIR/run_real_trigger_eval.py" --no-wait \
            --decisions "$DIR/legacy/real_trigger_decisions_keyword.json" --quiet
    fi
    if [ -f "$DIR/legacy/out_of_set_decisions_keyword.json" ]; then
        check "keyword-router out-of-set report reproducible (re-grade committed decisions)" \
            "$PY" "$DIR/run_out_of_set_eval.py" --no-wait \
            --decisions "$DIR/legacy/out_of_set_decisions_keyword.json" --quiet
    fi
fi

# 5. Generated artifacts must not drift from the checks' output. The checks
#    above just regenerated them, so a non-empty git diff means the COMMITTED
#    copy is stale and the PR must regenerate + commit it. Skipped when not
#    in a git checkout (e.g. a bare source tree).
if want sync && git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
    check "generated artifacts in sync (git diff --exit-code)" \
        sh -c "git diff --exit-code -- evals-infra/legacy/trigger_overlap_report.md SKILL_AUDIT.json evals-infra/legacy/real_trigger_eval_sheet.md evals-infra/legacy/real_trigger_eval_report.md evals-infra/legacy/real_trigger_eval_prompt.md evals-infra/legacy/out_of_set_eval_sheet.md evals-infra/legacy/out_of_set_eval_report.md evals-infra/legacy/out_of_set_eval_prompt.md evals-infra/legacy/real_trigger_eval_report_keyword.md evals-infra/legacy/out_of_set_eval_report_keyword.md evals-infra/legacy/real_trigger_decisions_keyword.json evals-infra/legacy/out_of_set_decisions_keyword.json"
fi

# 6. Distinct variance variants: run-2/run-3 must exist, differ from the
#    canonical with_skill output and from each other, and still pass every
#    assertion. Guards the "zero variance spread" claim from meaning "copied
#    files": a variant edit that stops passing (or a copy that stopped being
#    distinct) fails here.
if want variants || want sync; then
    check "distinct variance variants (run-2/run-3 distinct + passing)" \
        "$PY" "$DIR/gen_distinct_variants.py" --check
fi

if [ "$failed" -eq 1 ]; then
    printf '\nCI GATE FAILED - see the FAIL lines above.\n' >&2
    exit 1
fi

printf '\nCI gate passed (trigger-overlap + static audit + description sync + real-eval reproducibility + artifact sync + distinct variants).\n'
exit 0
