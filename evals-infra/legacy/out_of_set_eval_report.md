# Out-of-Set Cross-Skill Routing Report

- Dataset: 60 prompts (2 per skill + 2 none), never tuned on
- Decisions: `out_of_set_decisions.json`

## Headline

**Top-1 routing accuracy: 1.000 (60/60)**

| Scope | Precision | Recall | F1 |
|---|---|---|---|
| Macro (30 labels = 29 skills + none) | 1.000 | 1.000 | 1.000 |

## Per-type accuracy

| Type | Correct | Total | Accuracy |
|---|---|---|---|
| boundary | 20 | 20 | 1.000 |
| none | 2 | 2 | 1.000 |
| paraphrase | 29 | 29 | 1.000 |
| trap | 9 | 9 | 1.000 |

## Per-label (TP/FP/FN, precision/recall/F1)

| Label | TP | FP | FN | Prec | Rec | F1 |
|---|---|---|---|---|---|---|
| artistic-creative | 2 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| biomimicry | 2 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| choka | 2 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| cosmic-horror | 2 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| dodoitsu | 2 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| esoteric-programming | 2 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| glitch-art | 2 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| gogyohka | 2 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| haibun | 2 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| haiku | 2 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| katauta | 2 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| lunes | 2 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| mathematical-elegance | 2 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| minimalist-zen | 2 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| monoku | 2 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| no-bullshit | 2 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| psych | 2 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| quantum-computing | 2 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| renaissance | 2 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| renga | 2 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| retro-computing | 2 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| sedoka | 2 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| senryu | 2 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| sijo | 2 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| smoker | 2 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| steampunk | 2 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| tanka | 2 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| terry-davis | 2 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| zen-calligraphy | 2 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| none | 2 | 0 | 0 | 1.00 | 1.00 | 1.00 |

## Confusion pairs (wrong routes)

- none - perfect routing

## Caveats

- The model that authored the decisions also authored the prompts (or their ground truth), so a high score is an UPPER bound; a genuinely blind model will usually score lower.
- 'Paraphrase' prompts avoid literal trigger phrases, so routing must come from reading the descriptions, not keyword matching. 'Boundary' prompts sit between sibling skills; 'trap' prompts carry vocabulary that lures toward the WRONG skill; 'none' prompts no skill should fire on.
- Per-label precision/recall/F1 is coarse here (2 positives per skill, so F1 moves in steps of ~0.17); the robust headline metrics are top-1 routing accuracy and per-type accuracy.
- The fragile calls - where a defensible router could pick the other skill: 
p02 (artistic-creative vs the lure): "Make an artwork where color fields slowly morph under the pu"  p06 (cosmic-horror vs the lure): "Write code suffused with reverence for an ancient, cosmic po"  p28 (psych vs the lure): "Algorithmic art that feels like a hallucination, colors blee"  p34 (retro-computing vs the lure): "A tiny demo scene for a 1986 home computer, complete with th"  p52 (monoku vs the lure): "I want the most extreme brevity: the entire program on one l"  p54 (sijo vs the lure): "A three-line poem in the Korean tradition with a closing cou"  p56 (choka vs the lure): "A long metered poem that reads like an epic - but I still wa"  p58 (dodoitsu vs the lure): "A short folk-style program: three full lines of work and a o"  p60 (renga vs the lure): "A social poem: many hands, each stanza continues where the l".