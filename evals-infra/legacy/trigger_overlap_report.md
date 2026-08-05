# Cross-Skill Trigger-Overlap Report

- Skills: 17 | Queries: 170

## Strong overlaps (true query hits >=2 of another skill's terms), 0

- none

## Weak overlaps (1 term, boundary cases worth knowing), 24

- `gogyohka` x `tanka`:
    - "Write a free-form 5-line gogyohka reporting line and word counts" via ['5-line']
    - "Write a 5-line one-breath-per-line program (gogyohka style)" via ['5-line']
- `haibun` x `haiku`:
    - "Write a prose-and-haiku program that walks through log lines and ends " via ['haiku']
    - "A story-shaped program (haibun) that reads stdin and ends in a haiku" via ['haiku']
- `katauta` x `haiku`:
    - "Give me a 3-line half-poem addressed to its subject (katauta)" via ['3-line']
- `lunes` x `dodoitsu`:
    - "Write a lune: short setup, one sharp middle operation, short landing" via ['short landing']
- `lunes` x `haiku`:
    - "Write a lunes-style 3-line program with a 3-token punch middle line" via ['3-line']
- `psych` x `artistic-creative`:
    - "I want algorithmic art that evolves and changes" via ['art']
    - "Write a fractal generator with mind-bending visual effects" via ['visual']
- `psych` x `biomimicry`:
    - "Create a neural network visualization with emergent behavior" via ['neural network']
- `psych` x `minimalist-zen`:
    - "Create code that generates complex behavior from simple rules" via ['simple']
- `renga` x `choka`:
    - "Write a chain poem in code (renga) alternating 5-7-5 and 7-7 stanzas" via ['alternating']
- `renga` x `haiku`:
    - "Write a chain poem in code (renga) alternating 5-7-5 and 7-7 stanzas" via ['5-7-5']
- `sedoka` x `katauta`:
    - "A sedoka 5-7-7 / 5-7-7: a pass and its reverse pass" via ['5-7-7']
- `senryu` x `haiku`:
    - "Write a senryu: 3-line funny Python code about why estimates are wrong" via ['3-line']
    - "Write a witty 3-line senryu about a developer's commit excuses" via ['3-line']
    - "Write a 3-line program with a punchline about user behavior (senryu st" via ['3-line']
- `sijo` x `haiku`:
    - "Give me a 3-line Korean-style program with a surprise ending" via ['3-line']
    - "Make a twist-ending 3-line program, sijo style, must run" via ['3-line']
- `smoker` x `no-bullshit`:
    - "I need war room code that actually works in production" via ['actually works']
    - "Write production-ready code with that graveyard shift energy" via ['production-ready']
- `smoker` x `renaissance`:
    - "Give me the veteran engineer perspective on this problem" via ['perspective']
- `tanka` x `haiku`:
    - "I want a 5-7-5-7-7 tanka: first sum the list, then show the spread" via ['5-7-5']
- `tanka` x `katauta`:
    - "I want a 5-7-5-7-7 tanka: first sum the list, then show the spread" via ['5-7-7']

## Self-check violations (false query hits its own terms), 0

- none, every false query stays clear of its own skill

## False-query routing (what each false query points at)

- `choka` -> {'haibun': 1, 'haiku': 1, 'renga': 1, 'dodoitsu': 1, 'tanka': 1} (5/5 routed)
- `dodoitsu` -> {'haiku': 1, 'tanka': 1, 'sedoka': 1, 'monoku': 1, 'choka': 1} (5/5 routed)
- `gogyohka` -> {'tanka': 1, 'haiku': 1, 'sedoka': 1, 'senryu': 1, 'lunes': 1} (5/5 routed)
- `haibun` -> {'haiku': 1, 'tanka': 1, 'senryu': 1, 'sedoka': 1, 'lunes': 1} (5/5 routed)
- `haiku` -> {'esoteric-programming': 1, 'minimalist-zen': 1, 'tanka': 1, 'no-bullshit': 1, 'senryu': 1} (5/5 routed)
- `katauta` -> {'haiku': 1, 'senryu': 1, 'tanka': 1, 'sedoka': 1, 'esoteric-programming': 1} (5/5 routed)
- `lunes` -> {'haiku': 1, 'senryu': 1, 'tanka': 1, 'katauta': 1, 'minimalist-zen': 1} (5/5 routed)
- `monoku` -> {'haiku': 1, 'tanka': 1, 'esoteric-programming': 1, 'minimalist-zen': 1, 'senryu': 1} (5/5 routed)
- `no-bullshit` -> {'minimalist-zen': 1} (1/5 routed)
    - unrouted: 'Explain how authentication works'
    - unrouted: 'What are the best practices for API design?'
    - unrouted: 'Help me understand this code snippet'
    - unrouted: 'Create a diagram of the system architecture'
- `psych` -> {} (0/5 routed)
    - unrouted: 'Write a sorting algorithm'
    - unrouted: 'Create a REST API with proper authentication'
    - unrouted: 'Write a database migration script'
    - unrouted: 'Help me optimize this function for better performance'
    - unrouted: 'Create a user authentication system'
- `renga` -> {'sedoka': 1, 'haiku': 1, 'choka': 1, 'haibun': 1, 'tanka': 1} (5/5 routed)
- `sedoka` -> {'haiku': 2, 'tanka': 1, 'senryu': 1, 'lunes': 1} (5/5 routed)
- `senryu` -> {'haiku': 2, 'tanka': 1, 'sedoka': 1} (4/5 routed)
    - unrouted: 'Write production code with error handling and tests'
- `sijo` -> {'haiku': 1, 'senryu': 1, 'monoku': 1, 'tanka': 1, 'sedoka': 1} (5/5 routed)
- `smoker` -> {'minimalist-zen': 1, 'retro-computing': 1} (2/5 routed)
    - unrouted: 'Explain the concept of inheritance in OOP'
    - unrouted: "What's the difference between SQL and NoSQL?"
    - unrouted: 'Create a tutorial for beginners'
- `tanka` -> {'haiku': 1, 'senryu': 1, 'lunes': 1, 'esoteric-programming': 1, 'katauta': 1} (5/5 routed)
- `terry-davis` -> {'minimalist-zen': 2, 'no-bullshit': 1} (3/5 routed)
    - unrouted: 'Help me refactor this legacy code to follow best practices'
    - unrouted: 'Create a responsive web dashboard with modern UI'

- Completeness: 85/85 false queries accounted for (70 routed to a real sibling, 15 unrouted clean negatives). Routed targets always come from the sibling skill list; routing uses looser (word-prefix) matching than the gate's strict word-boundary overlap checks, so the two sections may disagree on an edge query.
