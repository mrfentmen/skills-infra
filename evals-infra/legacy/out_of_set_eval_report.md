# Out-of-Set Cross-Skill Routing Report

- Dataset: 60 prompts (2 per skill + 2 none), never tuned on
- Decisions: `out_of_set_decisions.json`

## Headline

**Top-1 routing accuracy: 0.600 (36/60)**

| Scope | Precision | Recall | F1 |
|---|---|---|---|
| Macro (18 labels = 17 skills + none) | 1.000 | 1.000 | 1.000 |

## Per-type accuracy

| Type | Correct | Total | Accuracy |
|---|---|---|---|
| boundary | 13 | 20 | 0.650 |
| none | 2 | 2 | 1.000 |
| paraphrase | 17 | 29 | 0.586 |
| trap | 4 | 9 | 0.444 |

## Per-label (TP/FP/FN, precision/recall/F1)

| Label | TP | FP | FN | Prec | Rec | F1 |
|---|---|---|---|---|---|---|
| choka | 2 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| dodoitsu | 2 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| gogyohka | 2 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| haibun | 2 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| haiku | 2 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| katauta | 2 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| lunes | 2 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| monoku | 2 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| no-bullshit | 2 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| psych | 2 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| renga | 2 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| sedoka | 2 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| senryu | 2 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| sijo | 2 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| smoker | 2 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| tanka | 2 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| terry-davis | 2 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| none | 2 | 0 | 0 | 1.00 | 1.00 | 1.00 |

## Confusion pairs (wrong routes)

- 2x  minimalist-zen -> <invalid>
- 2x  renaissance -> <invalid>
- 2x  biomimicry -> <invalid>
- 2x  zen-calligraphy -> <invalid>
- 2x  retro-computing -> <invalid>
- 2x  esoteric-programming -> <invalid>
- 2x  glitch-art -> <invalid>
- 2x  cosmic-horror -> <invalid>
- 2x  quantum-computing -> <invalid>
- 2x  steampunk -> <invalid>
- 2x  mathematical-elegance -> <invalid>
- 2x  artistic-creative -> <invalid>

## Invalid answers (not a skill name / none)

- Prompt 2: 'minimalist-zen' (normalized to 'minimalist-zen', counted wrong)
- Prompt 4: 'renaissance' (normalized to 'renaissance', counted wrong)
- Prompt 5: 'biomimicry' (normalized to 'biomimicry', counted wrong)
- Prompt 9: 'zen-calligraphy' (normalized to 'zen-calligraphy', counted wrong)
- Prompt 12: 'retro-computing' (normalized to 'retro-computing', counted wrong)
- Prompt 13: 'esoteric-programming' (normalized to 'esoteric-programming', counted wrong)
- Prompt 14: 'glitch-art' (normalized to 'glitch-art', counted wrong)
- Prompt 17: 'minimalist-zen' (normalized to 'minimalist-zen', counted wrong)
- Prompt 20: 'zen-calligraphy' (normalized to 'zen-calligraphy', counted wrong)
- Prompt 23: 'renaissance' (normalized to 'renaissance', counted wrong)
- Prompt 24: 'cosmic-horror' (normalized to 'cosmic-horror', counted wrong)
- Prompt 25: 'biomimicry' (normalized to 'biomimicry', counted wrong)
- Prompt 30: 'quantum-computing' (normalized to 'quantum-computing', counted wrong)
- Prompt 34: 'steampunk' (normalized to 'steampunk', counted wrong)
- Prompt 37: 'cosmic-horror' (normalized to 'cosmic-horror', counted wrong)
- Prompt 38: 'mathematical-elegance' (normalized to 'mathematical-elegance', counted wrong)
- Prompt 41: 'steampunk' (normalized to 'steampunk', counted wrong)
- Prompt 44: 'quantum-computing' (normalized to 'quantum-computing', counted wrong)
- Prompt 46: 'retro-computing' (normalized to 'retro-computing', counted wrong)
- Prompt 47: 'artistic-creative' (normalized to 'artistic-creative', counted wrong)
- Prompt 50: 'artistic-creative' (normalized to 'artistic-creative', counted wrong)
- Prompt 56: 'mathematical-elegance' (normalized to 'mathematical-elegance', counted wrong)
- Prompt 57: 'esoteric-programming' (normalized to 'esoteric-programming', counted wrong)
- Prompt 59: 'glitch-art' (normalized to 'glitch-art', counted wrong)

## Caveats

- The model that authored the decisions also authored the prompts (or their ground truth), so a high score is an UPPER bound; a genuinely blind model will usually score lower.
- 'Paraphrase' prompts avoid literal trigger phrases, so routing must come from reading the descriptions, not keyword matching. 'Boundary' prompts sit between sibling skills; 'trap' prompts carry vocabulary that lures toward the WRONG skill; 'none' prompts no skill should fire on.
- Per-label precision/recall/F1 is coarse here (2 positives per skill, so F1 moves in steps of ~0.17); the robust headline metrics are top-1 routing accuracy and per-type accuracy.
- The fragile calls - where a defensible router could pick the other skill: 
p02 (artistic-creative vs the lure): "Make an artwork where color fields slowly morph under the pu"  p06 (cosmic-horror vs the lure): "Write code suffused with reverence for an ancient, cosmic po"  p28 (psych vs the lure): "Algorithmic art that feels like a hallucination, colors blee"  p34 (retro-computing vs the lure): "A tiny demo scene for a 1986 home computer, complete with th"  p52 (monoku vs the lure): "I want the most extreme brevity: the entire program on one l"  p54 (sijo vs the lure): "A three-line poem in the Korean tradition with a closing cou"  p56 (choka vs the lure): "A long metered poem that reads like an epic - but I still wa"  p58 (dodoitsu vs the lure): "A short folk-style program: three full lines of work and a o"  p60 (renga vs the lure): "A social poem: many hands, each stanza continues where the l".