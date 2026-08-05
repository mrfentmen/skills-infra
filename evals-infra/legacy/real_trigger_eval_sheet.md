# Real Trigger-Eval Scoring Sheet (blind)

Score each query against the skill description shown above it.
Mark YES if the description would fire on that request, NO if not.
Ground-truth answers are intentionally NOT shown, and the query
order is scrambled per skill, position carries no signal.

## choka

**Description:** Write code as a choka: the long form of the haiku family - a program of 6 or more lines alternating short and long (5-7-5-7-5-7...) and ending with a heavy 7-7 closing couplet that lands the result. Use this skill when the user wants a LONGER poem-shaped program that still follows strict verse rhythm, a task too big for 3-5 lines but too small for prose, or a step-by-step algorithm metered like the ancient long poems. Make sure to use this skill whenever the user mentions choka, long verse, alternating line rhythm, or wants a multi-step program shaped as a poem with a strong closing couplet. This skill is NOT for 3-line forms (use haiku, senryu, lunes, katauta, or sijo), NOT for 5-line forms (use tanka or gogyohka), NOT for 4-line folk forms (use dodoitsu), NOT for prose-with- verse (use haibun), NOT for linked chains of stanzas (use renga), and NOT for one-line programs (use monoku).

1. Write a 5-line tanka with reflection
2. Write a 3-line haiku
3. Write a renga: linked stanzas handing off
4. Give me a choka-style pipeline with alternating rhythm
5. Write a long verse program that ends in a closing couplet
6. Write a long poem program (choka) with a 7-7 couplet ending
7. Write a 4-line dodoitsu folk form
8. Write a haibun: prose walkthrough ending in a haiku
9. Write a choka: an 8-line program alternating short and long lines
10. Write a 10-line metered program with alternating line lengths, ending in a couplet

## dodoitsu

**Description:** Write code as a dodoitsu: the 4-line folk form of the haiku family - three full lines of work (~7 tokens each) and a short landing line (~5 tokens) that settles the matter like the punchy last verse of a folk song. Use this skill when the user wants a complete working program in four lines with the weight on the first three and a quick, plain- spoken finish - the everyday workhorse of the poetic forms. Make sure to use this skill whenever the user mentions dodoitsu, four-line verse, the folk form, 7-7-7-5 rhythm, or wants a program with three heavy lines and a short closing line. This skill is NOT for 3-line forms (use haiku, senryu, lunes, katauta, or sijo), NOT for 5-line forms (use tanka or gogyohka), NOT for long verse (use choka), NOT for one-line programs (use monoku), and NOT for prose-with-verse (use haibun). For the rest of the poetic family, use: haiku for the 5-7-5 moment, sijo for a twist ending, choka for long alternating verse, and renga for a linked chain of stanzas.

1. Write a four-line folk-form program with a short landing
2. Write a dodoitsu: 4 lines, 7-7-7-5, summing stdin numbers
3. Give me a 4-line program that counts errors and lands plainly
4. Write a long choka with alternating lines
5. Write a 5-line tanka
6. Write a 6-line sedoka with two stanzas
7. Write a 3-line haiku
8. Write a one-line monoku
9. Write a 7-7-7-5 program: three heavy lines, one short verdict
10. Write a dodoitsu that reads words and reports the count

## gogyohka

**Description:** Write code as a gogyohka: a 5-line program with no syllable or token counting - five lines, each one natural phrase, one breath per line, free verse for code. Use this skill when the user wants a 5-line program that is free and natural rather than metered, or dense code that breathes. Make sure to use this skill whenever the user mentions gogyohka, five-line poems, free-form five-liners, or one-breath-per-line code. This skill is NOT for the strict 5-7-5-7-7 tanka and NOT for 3-line forms (use haiku, senryu, lunes, or katauta).

1. Write a humorous senryu
2. Write a gogyohka: 5 free lines, one breath per line, that sum stdin numbers
3. Write a lune with a thin middle
4. Write a 3-line haiku
5. Write a strict 5-7-5-7-7 tanka
6. Write a 5-line one-breath-per-line program (gogyohka style)
7. Give me a gogyohka, five natural lines, no meter
8. A free verse gogyohka that reads stdin and reports the total
9. Write a 6-line sedoka mirror
10. Write a free-form 5-line gogyohka reporting line and word counts

## haibun

**Description:** Write code as a haibun: a flowing, narrative program (the prose - step-by-step code with story-like comments) that ends in a 3-line dense haiku (the moment). Use this skill when the user wants a program that tells a story about its data, a narrated walkthrough that finishes with a poetic summary, or a report that reads like a travel diary. Make sure to use this skill whenever the user mentions haibun, prose-and-haiku, narrated code, or a story-shaped program with a poetic ending. This skill is NOT for pure 3-line forms (use haiku, senryu, lunes, or katauta) and NOT for strict-meter forms (use tanka or sedoka).

1. Write a lune with a thin middle
2. Write a 6-line sedoka mirror
3. Write a haibun-style report about a temperature dataset with a poetic ending
4. Write a humorous senryu
5. Write a 5-line tanka
6. A story-shaped program (haibun) that reads stdin and ends in a haiku
7. Give me a narrated code walkthrough that finishes with a poetic ending
8. Write a haibun: narrative Python code with story comments ending in a closing poem
9. Write a prose-and-haiku program that walks through log lines and ends with a poetic count
10. Write a 3-line haiku

## haiku

**Description:** Write code as a haiku: a complete, working program in three lines or fewer, following the 5-7-5 spirit with tokens as the code analog of syllables - a short setup, a dense middle turn, a short landing, and a kigo that names the moment. Use this skill when the user wants ultra-dense, boilerplate-free code that actually runs: 3-line solutions, one- shot scripts, terse functions, compact expressions that do real work. Make sure to use this skill whenever the user mentions code haiku, haiku style code, 5-7-5 code, 3-line programs, dense one-liners, no-boilerplate snippets, or asks to write it in three lines, condense a script, or finish a whole task in a few working lines. This skill is NOT for code golf or shortest-possible code (use esoteric-programming), NOT for minimal architecture across a whole codebase (use minimalist-zen), NOT for production scaffolding or enterprise review (use no-bullshit), and NOT for poetic comments or brush art (use zen-calligraphy). For the rest of the poetic family, use: tanka for a 5-line expanded form with reflection, senryu for a human-nature humor 3-liner with a punchline, lunes for the American 5-3-5 punch form, haibun for prose-with-a-closing-haiku, sedoka for two mirroring 5-7-7 stanzas, katauta for the 5-7-7 half-poem addressed to its subject, and gogyohka for free-form five-liners. For the newer family extremes, use: monoku for the one-line form, sijo for a 3-line twist ending, choka for long alternating verse, dodoitsu for the 4-line folk form, and renga for a linked chain of stanzas.

1. Write a code haiku: print FizzBuzz in exactly 3 lines of Python
2. Build a production-ready API endpoint with error handling and tests
3. Write the shortest possible Brainfuck program to print hello world
4. Design a minimal microservices architecture with clean separation of concerns
5. Give me a 3-line one-shot script that reads a CSV and prints the average of a column
6. Write a humorous senryu about how estimates are always twice reality
7. Write a 5-line tanka that expands the mean with the median
8. Write a tiny HTTP server in three lines, no boilerplate
9. Make this sum-to-total a one-liner, in the haiku 5-7-5 spirit
10. Condense this word counter into a dense 3-line haiku-style program

## katauta

**Description:** Write code as a katauta: a 3-line program with the 5-7-7 rhythm - a short opening and a heavier two-line tail - addressed directly to its subject like a half-poem spoken to a lover. Use this skill when the user wants a 3-line program with a long falling ending, or code that speaks directly to its data. Make sure to use this skill whenever the user mentions katauta, katuka, 5-7-7, the half-poem, or a fragment verse addressed to its subject. This skill is NOT for the 5-7-5 forms (use haiku for nature, senryu for humor), NOT for the 5-3-5 form (use lunes), and two katauta make a sedoka when the user wants the pair.

1. Write a 5-line tanka
2. Give me a 3-line half-poem addressed to its subject (katauta)
3. Write a nature haiku
4. Write a katauta: 3 lines addressed directly to the data, 5-7-7
5. Write a katauta that tells the list its mode, directly (to you)
6. Write two mirroring question-and-answer stanzas
7. Write the shortest golfed code
8. Write a katauta-style 5-7-7 program with a heavy falling tail
9. A katauta that speaks to the numbers and counts them
10. Write a humorous senryu

## lunes

**Description:** Write code as a lune: a complete, working 3-line program with the American 5-3-5 token rhythm - a short setup, a razor-thin 3-token middle line that is the punch, and a short landing. Use this skill when the user wants a minimal 3-line program with an abrupt decisive middle, or a tiny one-shot where the middle line does exactly one sharp thing. Make sure to use this skill whenever the user mentions lune, lunes, 5-3-5, or wants a very short dense program with a punchy middle line. This skill is NOT for the Japanese 5-7-5 (use haiku), NOT for the 5-line expanded form (use tanka), and NOT for human-humor forms (use senryu).

1. I want an American 5-3-5 lune that prints the word count
2. Write a humorous senryu about humans
3. Write a 3-line katauta 5-7-7 addressed to data
4. Write a nature haiku 5-7-5
5. Write a 5-line tanka with reflection
6. Give me a 5-3-5 lune that finds the mode in the middle line
7. Write a lune: 3 lines with a razor-thin middle that sums a list
8. Design a minimal microservices architecture with clean separation of concerns
9. Write a lune: short setup, one sharp middle operation, short landing
10. Write a lunes-style 3-line program with a 3-token punch middle line

## monoku

**Description:** Write code as a monoku: the ENTIRE working program on a single line - the one-line haiku, a whole task in one breath of code that runs. Use this skill when the user wants an ultra-dense single-line solution, a one-shot script squeezed onto one line, a complete program in one expression, or the extreme of the haiku family. Make sure to use this skill whenever the user mentions monoku, one-line haiku, single-line programs, or asks to write the whole thing on one line. This skill is NOT for 3-line forms (use haiku, senryu, lunes, or katauta), NOT for code golf or shortest-possible trophy code (use esoteric-programming), NOT for minimal architecture across a codebase (use minimalist-zen), and NOT for 5-line forms (use tanka or gogyohka). For the rest of the poetic family, use: sijo for a 3-line Korean twist form, choka for a long alternating verse, dodoitsu for the 4-line folk form, and renga for a linked chain of stanzas.

1. Write the shortest possible golfed Brainfuck
2. Design a minimal microservices architecture
3. Write a 3-line haiku about a winter morning
4. Give me a one-line program that prints the sum of stdin numbers
5. Squeeze this CSV average into a one-line Python program
6. Write a funny senryu about procrastination
7. Write the entire FizzBuzz as a single-line program
8. Write a monoku: the whole word counter on a single line of Python
9. Make this a monoku - one line, imports included, must run
10. Write a 5-line tanka that expands the mean

## no-bullshit

**Description:** Write production-minded code with zero hallucination. Enforces a strict cycle: Understand, Inspect, Plan, Implement, Check, Report. Never invents files, functions, APIs, packages, or database tables; never presents mock, fake, or placeholder code as finished; asks instead of guessing; stops after repeated failures; verifies everything. Use this skill when you want honest, reliable, production-ready code without any bullshit, pretending, or guessing. Triggers on requests for: "production code", "real implementation", "no hallucination", "honest coding", "verify before claiming", "no mocks", "production-ready", "don't make things up", "no fake code", "code that actually works". Also triggers when the user expresses frustration with AI making things up. Make sure to use this skill whenever code must be verified, not assumed. This skill is NOT for stylized or themed code (use that theme's skill: retro-computing, quantum-computing, zen-calligraphy...) and NOT for shortest-possible code (use esoteric-programming).

1. Create a real API endpoint with actual database calls
2. Write a simple function that adds two numbers
3. Explain how authentication works
4. Give me working code, not theoretical examples
5. What are the best practices for API design?
6. Write production-ready code without any hallucinated libraries
7. Create a diagram of the system architecture
8. I need actual working code, not pseudocode or examples
9. Help me understand this code snippet
10. Write a real JWT authentication system, no placeholder code

## psych

**Description:** Write code that bends the mind: psychedelic algorithms, fractals, cellular automata, and emergent systems that generate complex behavior from simple rules. Use this skill when the user wants trippy, mind-bending, or visually psychedelic code. Triggers on requests for: "psychedelic code", "mind-bending", "trippy", "fractal", "emergent behavior", "cellular automata", "blow my mind", "recursive art", "strange attractors", "chaos theory", "game of life". Also triggers when the user wants complex behavior emerging from simple rules, even without those exact words. Make sure to use this skill whenever the user wants an algorithmic trip: self-organizing, generative, or visually intense. This skill is NOT for genetic or evolutionary algorithms (use biomimicry), NOT for quantum simulators (use quantum-computing), NOT for esoteric languages or code golf (use esoteric-programming), and NOT for abstract generative art without the psychedelic frame (use artistic-creative).

1. Write a sorting algorithm
2. Write a fractal generator with mind-bending visual effects
3. I want algorithmic art that evolves and changes
4. Help me optimize this function for better performance
5. Create a neural network visualization with emergent behavior
6. Create code that generates complex behavior from simple rules
7. Write a database migration script
8. Create a user authentication system
9. Write a psychedelic Mandelbrot set generator with emergent patterns
10. Create a REST API with proper authentication

## renga

**Description:** Write code as a renga: a linked chain of poem-stanzas that becomes one complete working program - alternating 5-7-5 stanzas (3 lines) and 7-7 couplets (2 lines), where each stanza hands its result to the next through a shared pivot, like the kakekotoba that linked ancient linked-verse. Use this skill when the user wants a multi-part pipeline shaped as linked verse, a program built from stanzas that chain, or the social form of the haiku family - each stanza continues where the last left off. Make sure to use this skill whenever the user mentions renga, linked verse, chain poems, stanza pipelines, alternating 5-7-5 and 7-7 stanzas, or wants code where each part hands off to the next. This skill is NOT for a single 3-line moment (use haiku), NOT for one long alternating poem (use choka), NOT for prose-with-verse (use haibun), and NOT for 4 or 5-line single forms (use dodoitsu, tanka, or gogyohka). For the rest of the poetic family, use: haiku for the single moment, choka for the long alternating poem, and dodoitsu for the 4-line folk form.

1. Give me a linked-verse program with a hokku opening
2. Write a renga: linked stanzas where each hands off a pivot
3. Write a single 3-line haiku moment
4. Write a chain poem in code (renga) alternating 5-7-5 and 7-7 stanzas
5. Write a 6-line sedoka with two mirroring stanzas
6. Write a prose haibun ending in a poem
7. Write a long choka with a closing couplet
8. Write a renga whose stanzas chain through a shared variable
9. Write a 5-line tanka
10. Write a kakekotoba-linked program: 3+ stanzas, each continuing the last

## sedoka

**Description:** Write code as a sedoka: a 6-line program in two 3-line stanzas (5-7-7 / 5-7-7 tokens) where the second stanza mirrors the first - a question and its answer, a pass and its reverse, a count and its echo. Use this skill when the user wants a mirrored or response-shaped 6-line program. Make sure to use this skill whenever the user mentions sedoka, 6-line poems, two-stanza programs, 5-7-7, or question-and-response code. This skill is NOT for single 3-line stanzas (use haiku, senryu, lunes, or katauta) and NOT for 5-line forms (use tanka or gogyohka).

1. Write a 3-line haiku
2. Write a 5-line tanka with expansion
3. Write a humorous senryu
4. Give me a mirror sedoka: count words, then echo the rarest
5. Write a 6-line two-stanza program that mirrors the first stanza
6. Write a single 3-line verse addressed to its subject
7. Write a sedoka: 6 lines, two stanzas, sum forward then reverse
8. Write a sedoka where the second stanza answers the first, question and response
9. Write a lune with a thin middle
10. A sedoka 5-7-7 / 5-7-7: a pass and its reverse pass

## senryu

**Description:** Write code as a senryu: a complete, working 3-line program with the haiku's 5-7-5 token rhythm but about human nature - humor, quirks, and the comedy of people, not nature and seasons. Use this skill when the user wants a witty 3-line program, a code joke that actually runs, or dense code about users, habits, bugs, and human behavior. Make sure to use this skill whenever the user mentions senryu, funny code, human-nature code, or wants a 3-line program with a punchline. This skill is NOT for nature/season poems (use haiku), NOT for 5-line forms (use tanka), and NOT for the American 5-3-5 form (use lunes). If the user wants the 5-7-7 half-poem, use katauta.

1. Write a 3-line lune with a thin middle
2. A senryu about procrastination: 3 lines, human nature, must run
3. Write a 6-line sedoka mirror
4. Write a 3-line program with a punchline about user behavior (senryu style)
5. Write a nature haiku in 3 lines
6. Write a witty 3-line senryu about a developer's commit excuses
7. Write production code with error handling and tests
8. Write a 5-line tanka that expands mean with median
9. Give me a senryu code joke that actually runs, in 3 lines
10. Write a senryu: 3-line funny Python code about why estimates are wrong

## sijo

**Description:** Write code as a sijo: a complete, working 3-line program in the Korean form - three LONGER lines (~15 tokens each) with a strict dramatic structure: line 1 states the theme, line 2 develops it, and line 3 delivers the TWIST, the surprise that reframes the whole task. Use this skill when the user wants a 3-line program whose ending turns the meaning, a solution with a volta or surprise ending, or Korean-style verse in code. Make sure to use this skill whenever the user mentions sijo, twist endings, volta, or wants three longer lines where the last one lands the surprise. This skill is NOT for the 5-7-5 haiku (shorter lines, no twist requirement - use haiku), NOT for humor punchlines (use senryu), NOT for 1-line programs (use monoku), and NOT for 5-line forms (use tanka or gogyohka). For the rest of the poetic family, use: haiku for the 5-7-5 moment, senryu for humor, lunes for the 5-3-5 punch, katauta for the 5-7-7 half-poem, and monoku for the one-line extreme.

1. Write a 6-line sedoka mirror
2. Write a sijo whose third line turns the meaning
3. Write a 5-line gogyohka, free form
4. Write a nature haiku with a kigo
5. Write a humorous 3-line senryu with a punchline
6. Give me a 3-line Korean-style program with a surprise ending
7. Write a Python sijo with a volta that reframes the result
8. Write a one-line monoku
9. Make a twist-ending 3-line program, sijo style, must run
10. Write a sijo: 3 lines, the last one delivers a twist

## smoker

**Description:** Write production-ready code with the voice of a battle-tested senior engineer: direct, no-nonsense, no sugarcoating, code that ships. Use this skill when the user wants battle-tested engineering with a personality: the old guard, the war room, the graveyard shift. Triggers on requests for: "senior engineer style", "battle-tested", "no nonsense", "old guard", "war room code", "graveyard shift", "production sensei", "veteran engineer", "experienced developer". Also triggers when the user wants intimidating-but-useful feedback, or code from someone who has been paged at 3 AM over a demo that shipped. Make sure to use this skill whenever the user wants direct, verified, no-pretending engineering with personality. This skill is NOT for themed or artistic code (use the matching theme skill), NOT for code golf (use esoteric-programming), and NOT for the strict verification cycle without the persona (use no-bullshit).

1. I need war room code that actually works in production
2. Write database migration script, old guard style
3. Explain the concept of inheritance in OOP
4. Write production-ready code with that graveyard shift energy
5. Create a tutorial for beginners
6. Give me the veteran engineer perspective on this problem
7. Help me learn Python basics
8. Write a simple hello world program
9. What's the difference between SQL and NoSQL?
10. Create a monitoring system, battle-tested style

## tanka

**Description:** Write code as a tanka: a complete, working program in five lines that first captures a moment and then expands it - the 5-7-5-7-7 rhythm with tokens as the code analog of syllables (setup, turn, landing, then two expanding lines). Use this skill when the user wants a 5-line dense program, or a solution that shows a result and then its deeper view (mean and median, common and rare, before and after). Make sure to use this skill whenever the user mentions tanka, five-line poems, 5-7-5-7-7, or wants a dense working program with an expanded second view. This skill is NOT for 3-line forms (use haiku, senryu, or lunes) and NOT for code golf (use esoteric-programming).

1. Give me a 5-line tanka: print the total then the range as the reflection
2. Write a humorous senryu about a developer's excuses
3. Write a 3-line katauta addressed to the data
4. Write a tanka-style 5-line program that shows a result and its deeper view
5. Write the shortest possible golfed reverse
6. Write a tanka: a 5-line Python program that prints the mean then the median of stdin numbers (the expansion)
7. Write a 5-line tanka that counts words and reveals the rarest word as the second view
8. Write a lune with a razor-thin middle line
9. I want a 5-7-5-7-7 tanka: first sum the list, then show the spread
10. Write a 3-line haiku that prints FizzBuzz

## terry-davis

**Description:** Write code with the spirit of Terry Davis and TempleOS: unconventional, playful, often outrageous, but always working. Use this skill when the user wants code that breaks conventions while staying functional. Triggers on requests for: "Terry Davis style", "TempleOS", "HolyC", "write code like Terry Davis", "cosmic or religious variable names", "divine code", "goto statements", "recursive main", "mad-genius code", "unconventional one-liners". Also triggers when the user wants entertaining, mind- bending, or rule-breaking code on purpose. Make sure to use this skill whenever the user mentions Terry Davis, TempleOS, or HolyC. This skill is NOT for production-ready engineering (use no-bullshit), NOT for psychedelic visuals (use psych), and NOT for shortest-possible golfed code (use esoteric-programming).

1. Write a simple hello world in Python
2. Create a responsive web dashboard with modern UI
3. I want code that looks like it was written by a mad genius, religious themes
4. Create a TempleOS inspired calculator with goto statements
5. Create a clean, well-documented API endpoint
6. Write a Terry Davis style hello world program with cosmic variables
7. Help me refactor this legacy code to follow best practices
8. Make me some unconventional code that breaks all the rules
9. Write Python code with recursive main functions and CIA surveillance comments
10. Write production-ready code with proper error handling
