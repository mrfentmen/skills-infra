# Real Trigger-Eval Report

- Scored by: model under test (decisions in `real_trigger_decisions_keyword.json`)
- Set: 29 skills, 290 queries

## Aggregate (macro = mean of per-skill precision/recall)

| Scope | Skills | Precision | Recall | F1 |
|---|---|---|---|---|
| **Full set** | 29 | 1.000 | 0.924 | 0.961 |
| **Original 17** (excl. 12 poetic forms) | 17 | 1.000 | 0.871 | 0.931 |

## Per-skill (TP/FP/FN, precision/recall/F1)

| Skill | TP | FP | FN | Prec | Rec | F1 |
|---|---|---|---|---|---|---|
| artistic-creative | 5 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| biomimicry | 5 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| choka (newer form) | 5 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| cosmic-horror | 4 | 0 | 1 | 1.00 | 0.80 | 0.89 |
| dodoitsu (newer form) | 5 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| esoteric-programming | 5 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| glitch-art | 1 | 0 | 4 | 1.00 | 0.20 | 0.33 |
| gogyohka (newer form) | 5 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| haibun (newer form) | 5 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| haiku | 5 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| katauta (newer form) | 5 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| lunes (newer form) | 5 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| mathematical-elegance | 5 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| minimalist-zen | 5 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| monoku (newer form) | 5 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| no-bullshit | 2 | 0 | 3 | 1.00 | 0.40 | 0.57 |
| psych | 3 | 0 | 2 | 1.00 | 0.60 | 0.75 |
| quantum-computing | 5 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| renaissance | 5 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| renga (newer form) | 5 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| retro-computing | 5 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| sedoka (newer form) | 5 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| senryu (newer form) | 5 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| sijo (newer form) | 5 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| smoker | 5 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| steampunk | 5 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| tanka (newer form) | 5 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| terry-davis | 5 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| zen-calligraphy | 4 | 0 | 1 | 1.00 | 0.80 | 0.89 |

## Disagreements (prediction != ground truth)

- `cosmic-horror` Q2 missed: "Write a forbidden knowledge tome simulator"
- `glitch-art` Q2 missed: "Write a pixel sorting algorithm for images"
- `glitch-art` Q3 missed: "Create a visual interference pattern generator"
- `glitch-art` Q7 missed: "Create a data bending tool that corrupts files aesthetically"
- `glitch-art` Q8 missed: "I want code that creates visual glitches"
- `no-bullshit` Q1 missed: "Create a real API endpoint with actual database calls"
- `no-bullshit` Q4 missed: "Give me working code, not theoretical examples"
- `no-bullshit` Q8 missed: "I need actual working code, not pseudocode or examples"
- `psych` Q3 missed: "I want algorithmic art that evolves and changes"
- `psych` Q6 missed: "Create code that generates complex behavior from simple rules"
- `zen-calligraphy` Q7 missed: "Create a haiku generator for code comments"

Total disagreements: 11 of 290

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