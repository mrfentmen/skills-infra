# Real Trigger-Eval Report

- Scored by: model under test (decisions in `real_trigger_decisions.json`)
- Set: 17 skills, 170 queries

## Aggregate (macro = mean of per-skill precision/recall)

| Scope | Skills | Precision | Recall | F1 |
|---|---|---|---|---|
| **Full set** | 17 | 1.000 | 1.000 | 1.000 |
| **Original 17** (excl. 12 poetic forms) | 5 | 1.000 | 1.000 | 1.000 |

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
| no-bullshit | 5 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| psych | 5 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| renga (newer form) | 5 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| sedoka (newer form) | 5 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| senryu (newer form) | 5 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| sijo (newer form) | 5 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| smoker | 5 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| tanka (newer form) | 5 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| terry-davis | 5 | 0 | 0 | 1.00 | 1.00 | 1.00 |

## Disagreements (prediction != ground truth)


Total disagreements: 0 of 170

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