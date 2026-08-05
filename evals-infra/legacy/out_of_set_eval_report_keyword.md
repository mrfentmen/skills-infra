# Out-of-Set Cross-Skill Routing Report

- Dataset: 60 prompts (2 per skill + 2 none), never tuned on
- Decisions: `out_of_set_decisions_keyword.json`

## Headline

**Top-1 routing accuracy: 0.167 (10/60)**

| Scope | Precision | Recall | F1 |
|---|---|---|---|
| Macro (30 labels = 29 skills + none) | 0.179 | 0.167 | 0.173 |

## Per-type accuracy

| Type | Correct | Total | Accuracy |
|---|---|---|---|
| boundary | 5 | 20 | 0.250 |
| none | 2 | 2 | 1.000 |
| paraphrase | 1 | 29 | 0.034 |
| trap | 2 | 9 | 0.222 |

## Per-label (TP/FP/FN, precision/recall/F1)

| Label | TP | FP | FN | Prec | Rec | F1 |
|---|---|---|---|---|---|---|
| artistic-creative | 0 | 2 | 2 | 0.00 | 0.00 | 0.00 |
| biomimicry | 0 | 0 | 2 | 0.00 | 0.00 | 0.00 |
| choka | 0 | 1 | 2 | 0.00 | 0.00 | 0.00 |
| cosmic-horror | 0 | 0 | 2 | 0.00 | 0.00 | 0.00 |
| dodoitsu | 0 | 0 | 2 | 0.00 | 0.00 | 0.00 |
| esoteric-programming | 0 | 0 | 2 | 0.00 | 0.00 | 0.00 |
| glitch-art | 0 | 1 | 2 | 0.00 | 0.00 | 0.00 |
| gogyohka | 0 | 1 | 2 | 0.00 | 0.00 | 0.00 |
| haibun | 0 | 0 | 2 | 0.00 | 0.00 | 0.00 |
| haiku | 1 | 2 | 1 | 0.33 | 0.50 | 0.40 |
| katauta | 0 | 0 | 2 | 0.00 | 0.00 | 0.00 |
| lunes | 0 | 0 | 2 | 0.00 | 0.00 | 0.00 |
| mathematical-elegance | 0 | 0 | 2 | 0.00 | 0.00 | 0.00 |
| minimalist-zen | 0 | 1 | 2 | 0.00 | 0.00 | 0.00 |
| monoku | 0 | 1 | 2 | 0.00 | 0.00 | 0.00 |
| no-bullshit | 0 | 0 | 2 | 0.00 | 0.00 | 0.00 |
| psych | 0 | 0 | 2 | 0.00 | 0.00 | 0.00 |
| quantum-computing | 0 | 0 | 2 | 0.00 | 0.00 | 0.00 |
| renaissance | 0 | 0 | 2 | 0.00 | 0.00 | 0.00 |
| renga | 0 | 0 | 2 | 0.00 | 0.00 | 0.00 |
| retro-computing | 0 | 0 | 2 | 0.00 | 0.00 | 0.00 |
| sedoka | 1 | 1 | 1 | 0.50 | 0.50 | 0.50 |
| senryu | 0 | 0 | 2 | 0.00 | 0.00 | 0.00 |
| sijo | 1 | 0 | 1 | 1.00 | 0.50 | 0.67 |
| smoker | 1 | 0 | 1 | 1.00 | 0.50 | 0.67 |
| steampunk | 1 | 0 | 1 | 1.00 | 0.50 | 0.67 |
| tanka | 1 | 1 | 1 | 0.50 | 0.50 | 0.50 |
| terry-davis | 0 | 1 | 2 | 0.00 | 0.00 | 0.00 |
| zen-calligraphy | 2 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| none | 2 | 38 | 0 | 0.05 | 1.00 | 0.10 |

## Confusion pairs (wrong routes)

- 2x  minimalist-zen -> none
- 2x  renaissance -> none
- 2x  haibun -> none
- 2x  monoku -> none
- 2x  esoteric-programming -> none
- 2x  glitch-art -> none
- 2x  psych -> artistic-creative
- 2x  no-bullshit -> none
- 2x  quantum-computing -> none
- 2x  mathematical-elegance -> none
- 2x  choka -> none
- 2x  artistic-creative -> none
- 2x  terry-davis -> none
- 1x  senryu -> none
- 1x  biomimicry -> minimalist-zen
- 1x  renga -> none
- 1x  renga -> choka
- 1x  lunes -> haiku
- 1x  retro-computing -> none
- 1x  dodoitsu -> monoku
- 1x  katauta -> none
- 1x  gogyohka -> tanka
- 1x  katauta -> sedoka
- 1x  cosmic-horror -> none
- 1x  biomimicry -> none
- 1x  senryu -> haiku
- 1x  gogyohka -> none
- 1x  sijo -> none
- 1x  smoker -> none
- 1x  dodoitsu -> none
- 1x  cosmic-horror -> terry-davis
- 1x  sedoka -> none
- 1x  steampunk -> none
- 1x  retro-computing -> glitch-art
- 1x  tanka -> gogyohka
- 1x  lunes -> none
- 1x  haiku -> none

## Caveats

- The model that authored the decisions also authored the prompts (or their ground truth), so a high score is an UPPER bound; a genuinely blind model will usually score lower.
- 'Paraphrase' prompts avoid literal trigger phrases, so routing must come from reading the descriptions, not keyword matching. 'Boundary' prompts sit between sibling skills; 'trap' prompts carry vocabulary that lures toward the WRONG skill; 'none' prompts no skill should fire on.
- Per-label precision/recall/F1 is coarse here (2 positives per skill, so F1 moves in steps of ~0.17); the robust headline metrics are top-1 routing accuracy and per-type accuracy.
- The fragile calls - where a defensible router could pick the other skill: 
p02 (artistic-creative vs the lure): "Make an artwork where color fields slowly morph under the pu"  p06 (cosmic-horror vs the lure): "Write code suffused with reverence for an ancient, cosmic po"  p28 (psych vs the lure): "Algorithmic art that feels like a hallucination, colors blee"  p34 (retro-computing vs the lure): "A tiny demo scene for a 1986 home computer, complete with th"  p52 (monoku vs the lure): "I want the most extreme brevity: the entire program on one l"  p54 (sijo vs the lure): "A three-line poem in the Korean tradition with a closing cou"  p56 (choka vs the lure): "A long metered poem that reads like an epic - but I still wa"  p58 (dodoitsu vs the lure): "A short folk-style program: three full lines of work and a o"  p60 (renga vs the lure): "A social poem: many hands, each stanza continues where the l".