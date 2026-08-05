# Real Trigger-Eval Report

- Scored by: model under test (decisions in `real_trigger_decisions_keyword.json`)
- Set: 17 skills, 170 queries

## Aggregate (macro = mean of per-skill precision/recall)

| Scope | Skills | Precision | Recall | F1 |
|---|---|---|---|---|
| **Full set** | 17 | 1.000 | 0.941 | 0.970 |
| **Original 17** (excl. 12 poetic forms) | 5 | 1.000 | 0.800 | 0.889 |

## Per-skill (TP/FP/FN, precision/recall/F1)

| Skill | TP | FP | FN | Prec | Rec | F1 |
|---|---|---|---|---|---|---|
| choka (newer form) | 5 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| dodoitsu (newer form) | 5 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| gogyohka (newer form) | 5 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| haibun (newer form) | 5 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| haiku | 5 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| katauta (newer form) | 5 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| lunes (newer form) | 5 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| monoku (newer form) | 5 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| no-bullshit | 2 | 0 | 3 | 1.00 | 0.40 | 0.57 |
| psych | 3 | 0 | 2 | 1.00 | 0.60 | 0.75 |
| renga (newer form) | 5 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| sedoka (newer form) | 5 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| senryu (newer form) | 5 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| sijo (newer form) | 5 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| smoker | 5 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| tanka (newer form) | 5 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| terry-davis | 5 | 0 | 0 | 1.00 | 1.00 | 1.00 |

## Disagreements (prediction != ground truth)

- `no-bullshit` Q1 missed: "Create a real API endpoint with actual database calls"
- `no-bullshit` Q4 missed: "Give me working code, not theoretical examples"
- `no-bullshit` Q8 missed: "I need actual working code, not pseudocode or examples"
- `psych` Q3 missed: "I want algorithmic art that evolves and changes"
- `psych` Q6 missed: "Create code that generates complex behavior from simple rules"

Total disagreements: 5 of 170

## Caveats

- Scores reflect the model that authored the decisions file. If
  that model built or previously reviewed the query set, this is
  an UPPER bound, a genuinely blind model will usually score
  lower. Re-score the sheet with any other model and re-run
  `grade` to compare.
- The sheet shuffles queries per skill (deterministic seed =
  skill name), so positional patterns in the source JSON cannot
  leak through the ordering.
- 'Original 17' = current set minus the 12 poetic forms added
  later (tanka, senryu, lunes, katauta, sedoka, haibun,
  gogyohka, monoku, sijo, choka, dodoitsu, renga); haiku was
  part of the original 17.