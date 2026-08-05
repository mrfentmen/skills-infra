# skills-infra

The shared helpers and evaluation harness behind the 24 themed Claude Code
skills (`mrfentmen/<skill>`). Kept separate so the skill repos stay lean.

## Layout

- `shared/` — helper modules the skills reference: `ascii_canvas.py`
  (ASCII canvas, lines/circles/ink-density), `box_drawing.py` (box headers),
  `rng.py` (seeded RNG + distributions)
- `evals-infra/` — the eval harness (see `evals-infra/HOW_TO_RUN_EVALS.md`):
  scaffold → grade → check-runnability → aggregate → viewer, plus the static
  skill audit, trigger-overlap check, and the real (model-scored) trigger eval
- `package_skills.py` — layout-aware `.skill` packager: monorepo mode
  (`skills/`) and single-skill mode (per-skill repo root)
- `ci/audit-and-package.yml` — the GitHub Actions template deployed to every
  per-skill repo: static audit (quality gate) → repackage → auto-commit back

## How the skill repos use this

`push_all_skills.sh` (in the skills monorepo) copies `shared/` into each skill
repo and snapshots `package_skills.py` + `static_skill_audit.py` into
`.github/scripts/` so the Audit & Package workflow is self-contained.
