# Cross-Skill Trigger-Overlap Report

- Skills: 24 | Queries: 240

## Strong overlaps (true query hits >=2 of another skill's terms) — 0

- none

## Weak overlaps (1 term — boundary cases worth knowing) — 40

- `biomimicry` x `minimalist-zen`:
    - "Implement a simple neural network from scratch" via ['simple']
- `biomimicry` x `psych`:
    - "Implement a simple neural network from scratch" via ['neural']
- `cosmic-horror` x `mathematical-elegance`:
    - "Create a non-Euclidean geometry simulator" via ['euclidean']
- `cosmic-horror` x `terry-davis`:
    - "I want code with Lovecraftian cosmic horror themes" via ['cosmic']
- `esoteric-programming` x `terry-davis`:
    - "Create an obfuscated calculator" via ['obfuscated']
- `glitch-art` x `artistic-creative`:
    - "I want code that creates visual glitches" via ['visual']
    - "Create a visual interference pattern generator" via ['visual']
- `gogyohka` x `tanka`:
    - "Write a free-form 5-line gogyohka reporting line and word counts" via ['5-line']
    - "Write a 5-line one-breath-per-line program (gogyohka style)" via ['5-line']
- `haibun` x `haiku`:
    - "Write a prose-and-haiku program that walks through log lines and ends " via ['haiku']
    - "A story-shaped program (haibun) that reads stdin and ends in a haiku" via ['haiku']
- `katauta` x `haiku`:
    - "Give me a 3-line half-poem addressed to its subject (katauta)" via ['3-line']
- `lunes` x `haiku`:
    - "Write a lunes-style 3-line program with a 3-token punch middle line" via ['3-line']
- `mathematical-elegance` x `artistic-creative`:
    - "I want beautiful code that's mathematically pure" via ['beautiful']
- `mathematical-elegance` x `psych`:
    - "Write a Mandelbrot set visualization with mathematical commentary" via ['mandelbrot']
- `minimalist-zen` x `mathematical-elegance`:
    - "Create a minimalist Fibonacci function with zen clarity" via ['fibonacci']
- `minimalist-zen` x `renaissance`:
    - "Create a minimalist Fibonacci function with zen clarity" via ['fibonacci']
- `psych` x `artistic-creative`:
    - "I want algorithmic art that evolves and changes" via ['art']
    - "Write a fractal generator with mind-bending visual effects" via ['visual']
- `psych` x `biomimicry`:
    - "Create a neural network visualization with emergent behavior" via ['neural network']
- `psych` x `mathematical-elegance`:
    - "Write a psychedelic Mandelbrot set generator with emergent patterns" via ['mandelbrot']
- `psych` x `minimalist-zen`:
    - "Create code that generates complex behavior from simple rules" via ['simple']
- `renaissance` x `artistic-creative`:
    - "Create mathematical art with classical aesthetics" via ['art']
- `renaissance` x `mathematical-elegance`:
    - "Write a golden ratio visualization generator" via ['golden ratio']
    - "Create mathematical art with classical aesthetics" via ['mathematical']
- `retro-computing` x `artistic-creative`:
    - "Write a pixel art generator for old computer graphics" via ['art']
- `sedoka` x `katauta`:
    - "A sedoka 5-7-7 / 5-7-7: a pass and its reverse pass" via ['5-7-7']
- `senryu` x `haiku`:
    - "Write a senryu: 3-line funny Python code about why estimates are wrong" via ['3-line']
    - "Write a witty 3-line senryu about a developer's commit excuses" via ['3-line']
    - "Write a 3-line program with a punchline about user behavior (senryu st" via ['3-line']
- `smoker` x `no-bullshit`:
    - "I need war room code that actually works in production" via ['actually works']
    - "Write production-ready code with that graveyard shift energy" via ['production-ready']
- `smoker` x `renaissance`:
    - "Give me the veteran engineer perspective on this problem" via ['perspective']
- `steampunk` x `artistic-creative`:
    - "Write a gear mechanism simulator with ASCII art" via ['art']
- `tanka` x `haiku`:
    - "I want a 5-7-5-7-7 tanka: first sum the list, then show the spread" via ['5-7-5']
- `tanka` x `katauta`:
    - "I want a 5-7-5-7-7 tanka: first sum the list, then show the spread" via ['5-7-7']
- `zen-calligraphy` x `artistic-creative`:
    - "Write a brush stroke generator in ASCII art" via ['art']
- `zen-calligraphy` x `haiku`:
    - "Create a haiku generator for code comments" via ['haiku']
- `zen-calligraphy` x `minimalist-zen`:
    - "Create a zen garden simulator" via ['zen']
    - "I want code with meditative, zen-like simplicity" via ['zen']

## Self-check violations (false query hits its own terms) — 0

- none — every false query stays clear of its own skill

## False-query routing (what each false query points at)

- `biomimicry` -> {'minimalist-zen': 1, 'retro-computing': 1}
- `esoteric-programming` -> {'minimalist-zen': 1}
- `gogyohka` -> {'tanka': 1, 'haiku': 1, 'sedoka': 1, 'senryu': 1, 'lunes': 1}
- `haibun` -> {'haiku': 1, 'tanka': 1, 'senryu': 1, 'sedoka': 1, 'lunes': 1}
- `haiku` -> {'esoteric-programming': 1, 'minimalist-zen': 1, 'tanka': 1, 'no-bullshit': 1, 'senryu': 1}
- `katauta` -> {'haiku': 1, 'senryu': 1, 'tanka': 1, 'sedoka': 1}
- `lunes` -> {'haiku': 1, 'senryu': 1, 'tanka': 1, 'katauta': 1, 'minimalist-zen': 1}
- `mathematical-elegance` -> {'retro-computing': 1, 'minimalist-zen': 1}
- `no-bullshit` -> {'minimalist-zen': 1}
- `quantum-computing` -> {'renaissance': 1}
- `renaissance` -> {'retro-computing': 1, 'minimalist-zen': 1}
- `sedoka` -> {'haiku': 2, 'tanka': 1, 'senryu': 1, 'lunes': 1}
- `senryu` -> {'haiku': 2, 'tanka': 1, 'sedoka': 1}
- `smoker` -> {'minimalist-zen': 1}
- `tanka` -> {'haiku': 1, 'senryu': 1, 'lunes': 1, 'katauta': 1}
- `terry-davis` -> {'minimalist-zen': 2, 'no-bullshit': 1}
